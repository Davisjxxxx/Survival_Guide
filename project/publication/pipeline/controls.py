"""Executable visual-production controls: rejected-asset matching and a text screen.

Why this exists: rejected photographs were "fixed" by cropping, enlarging, annotating and
renaming the same photograph, and QA only compared exact duplicates inside one PDF.
``check_candidate`` compares a candidate image with every file in the rejected-asset registry:

  exact_bytes        file sha256
  exact_pixels       sha256 of the decoded RGB pixels (survives re-encoding and re-containering)
  source_identifier  a source id / URL / input-image path or hash named in the provenance record
  perceptual         64-bit dHash / pHash, also against the mirrored image, Hamming <= 8
  crop_or_edit       SIFT keypoints + Lowe ratio test + RANSAC homography (crop, enlarge, rotate,
                     mirror, recolor, annotate)

Any hit is a FAIL.  The closest non-matching scores are returned for reviewer visibility.
``detect_text`` is an optional PaddleOCR (CPU) screen; when it cannot run it reports NOT_RUN and
never PASS.  Runtime dependencies: numpy, Pillow, cv2 (PaddleOCR is imported lazily).
Matching uses only the stored hashes and .npz fingerprints, never the registered source files, so it
works in a checkout that lacks the untracked originals and the release PDF. Thresholds were calibrated
on real replays, synthetic edits and 286 unrelated repository images (unrelated pairs: at most 7 SIFT
inliers and at least 11 Hamming bits; photometric edits: at most 6 bits); test_controls.py prints the numbers.
"""

import hashlib
import json
import os
import re
import zipfile
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_REGISTRY = REPO_ROOT / "project/publication/rejected/REJECTED_ASSETS.json"

PERCEPTUAL_MAX_HAMMING = 8               # of 64 bits, min over dHash/pHash incl. mirror
LOWE_RATIO = 0.75
SIFT_MIN_INLIERS = 12                    # RANSAC homography inliers
SIFT_MIN_RATIO = 0.30                    # inliers / ratio-test matches
FEATURE_MAX_SIDE = 1600                  # features are computed on a copy with long side <= this
FEATURE_MAX_KEYPOINTS = 1500
FEATURE_GRID = (4, 4)                    # per-cell keypoint quota keeps coverage for crops of large images
OCR_FAIL_CONFIDENCE = 0.80
OCR_FAIL_MIN_ALNUM = 3
OCR_MAX_SIDE = 2560                      # larger images are downscaled for OCR (bounds time and memory)

STATUSES = ("OWNER_REJECTED", "QA_REJECTED", "DOCTRINE_NONCOMPLIANT")
SCOPES = ("explicit", "chapter_version", "doctrine")
BASES = ("owner_verbatim", "agent_paraphrase", "visible_defect")
CUSTODY = ("repo", "local_untracked", "release_asset")
ROLES = ("source", "derivative")
CREDIT_KEYS = ("creator", "licence", "source_url")


class RegistryError(ValueError):
    """The registry, or a fingerprint file it references, is missing or malformed."""


# ---------------------------------------------------------------------------------------------
# Decoding and hashing
# ---------------------------------------------------------------------------------------------

def sha256_file(path):
    with open(path, "rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def _pil_to_rgb(im):
    """PIL image -> uint8 RGB. Palette/alpha are resolved (alpha over white); 16-bit uses the high byte."""
    if im.mode == "P":
        im = im.convert("RGBA" if "transparency" in im.info else "RGB")
    if im.mode in ("I;16", "I;16L", "I;16B", "I;16N", "I", "F"):
        data = np.asarray(im)
        if data.dtype.kind == "f":
            data = data * (255 if data.max() <= 1 else 1)
        elif data.max() > 255:
            data = data >> 8
        gray = np.clip(data, 0, 255).astype(np.uint8)
        return np.dstack([gray] * 3)
    if im.mode in ("RGBA", "LA", "PA", "RGBa", "La"):
        rgba = im.convert("RGBA")
        im = Image.alpha_composite(Image.new("RGBA", rgba.size, (255, 255, 255, 255)), rgba)
    return np.array(im.convert("RGB"))


def _cv_to_rgb(arr):
    """cv2 IMREAD_UNCHANGED array (BGR/BGRA/gray, 8/16-bit or float) -> uint8 RGB."""
    if arr.dtype == np.uint16:
        arr = (arr >> 8).astype(np.uint8)
    elif arr.dtype != np.uint8:
        arr = np.clip(arr * (255 if arr.max() <= 1 else 1), 0, 255).astype(np.uint8)
    if arr.ndim == 2:
        return np.dstack([arr] * 3)
    if arr.shape[2] == 4:
        alpha = arr[:, :, 3:4].astype(np.float32) / 255.0
        arr = (arr[:, :, :3] * alpha + 255.0 * (1.0 - alpha)).round().astype(np.uint8)
    return np.ascontiguousarray(arr[:, :, ::-1])


def load_rgb(path):
    """Decode a still image (JPEG, PNG, TIFF, ...) to an HxWx3 uint8 RGB array.

    EXIF orientation is applied (what a viewer shows). Pillow decodes first; cv2 is the fallback
    for formats Pillow rejects, such as 16-bit RGB TIFF.
    """
    path = str(path)
    try:
        with Image.open(path) as im:
            im.load()
            return _pil_to_rgb(ImageOps.exif_transpose(im))
    except Exception as exc:
        raw = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_UNCHANGED)
        if raw is None:
            raise ValueError(f"cannot decode {path}: {exc}") from exc
        return _cv_to_rgb(raw)


def _hex64(bits):
    return f"{int(''.join('1' if b else '0' for b in bits.ravel()), 2):016x}"


def dhash(gray):
    """64-bit difference hash: 9x8 area-resampled gray, bit = right pixel brighter than left."""
    small = cv2.resize(gray, (9, 8), interpolation=cv2.INTER_AREA)
    return _hex64(small[:, 1:] > small[:, :-1])


def phash(gray):
    """64-bit DCT hash: 32x32 area-resampled gray, 8x8 low-frequency block (DC column skipped) vs its median."""
    small = cv2.resize(gray, (32, 32), interpolation=cv2.INTER_AREA).astype(np.float32)
    low = cv2.dct(small)[:8, 1:9]
    return _hex64(low > np.median(low))


def hamming(a, b):
    return (int(a, 16) ^ int(b, 16)).bit_count()


def _fingerprint(path, rgb):
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    flipped = np.ascontiguousarray(gray[:, ::-1])
    height, width = gray.shape
    return {
        "sha256": sha256_file(path),
        "pixel_sha256": hashlib.sha256(f"{width}x{height}:".encode() + rgb.tobytes()).hexdigest(),
        "dhash": dhash(gray), "phash": phash(gray),
        "dhash_mirror": dhash(flipped), "phash_mirror": phash(flipped),
        "size": [width, height],
    }


def fingerprint(path):
    """File sha256, pixel_sha256 (sha256 of '<w>x<h>:' + decoded RGB bytes), dHash/pHash (+ mirrored), size."""
    return _fingerprint(path, load_rgb(path))


def save_thumbnail(src, out_path, long_side=512, quality=82):
    """Reference thumbnail (JPEG, long side <= 512 px; never upscaled)."""
    rgb = src if isinstance(src, np.ndarray) else load_rgb(src)
    thumb = Image.fromarray(rgb)
    thumb.thumbnail((long_side, long_side), Image.LANCZOS)
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    thumb.save(out_path, "JPEG", quality=quality, optimize=True)


# ---------------------------------------------------------------------------------------------
# SIFT features: crop / enlarge / rotate / annotate / recolor robust matching
# ---------------------------------------------------------------------------------------------

def _balanced(keypoints, size):
    """Strongest keypoints under a per-cell quota (FEATURE_GRID), topped up with the best of the rest.

    A global top-N lets textured regions crowd out the rest, so a crop of a large image would have few
    reference keypoints; the quota keeps every region represented.
    """
    order = lambda k: (-k.response, k.pt[1], k.pt[0])
    cells = {}
    for kp in sorted(keypoints, key=order):
        cell = (min(int(kp.pt[0] / size[0] * FEATURE_GRID[0]), FEATURE_GRID[0] - 1),
                min(int(kp.pt[1] / size[1] * FEATURE_GRID[1]), FEATURE_GRID[1] - 1))
        cells.setdefault(cell, []).append(kp)
    quota = FEATURE_MAX_KEYPOINTS // (FEATURE_GRID[0] * FEATURE_GRID[1])
    chosen = [kp for members in cells.values() for kp in members[:quota]]
    spare = sorted((kp for members in cells.values() for kp in members[quota:]), key=order)
    return sorted(chosen + spare[:max(0, FEATURE_MAX_KEYPOINTS - len(chosen))], key=order)


def extract_features(src, mirror=False):
    """Up to ~1500 strongest SIFT keypoints of a gray copy resized to long side <= 1600 px.

    Returns arrays: xy (normalised 0-1 of the resized copy), size, angle, desc (uint8), plus
    image_size (original w,h) and feature_size (resized w,h). ``mirror`` flips the image first.
    """
    rgb = src if isinstance(src, np.ndarray) else load_rgb(src)
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    height, width = gray.shape
    if mirror:
        gray = np.ascontiguousarray(gray[:, ::-1])
    scale = min(1.0, FEATURE_MAX_SIDE / max(height, width))
    if scale < 1.0:
        gray = cv2.resize(gray, (round(width * scale), round(height * scale)), interpolation=cv2.INTER_AREA)
    fh, fw = gray.shape
    sift = cv2.SIFT_create()
    keypoints = _balanced(sift.detect(gray, None), (fw, fh))
    desc = None
    if keypoints:
        keypoints, desc = sift.compute(gray, keypoints)
    if desc is None:
        keypoints, desc = [], np.zeros((0, 128), np.float32)
    return {
        "xy": np.array([(k.pt[0] / fw, k.pt[1] / fh) for k in keypoints], np.float32).reshape(-1, 2),
        "size": np.array([k.size for k in keypoints], np.float32),
        "angle": np.array([k.angle for k in keypoints], np.float32),
        "desc": np.clip(np.rint(desc), 0, 255).astype(np.uint8),
        "image_size": np.array([width, height], np.int32),
        "feature_size": np.array([fw, fh], np.int32),
    }


def _write_npz(path, arrays):
    """np.load-compatible compressed archive with fixed timestamps, so re-registering is byte-stable."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, array in arrays.items():
            info = zipfile.ZipInfo(f"{name}.npy", date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            with archive.open(info, "w") as handle:
                np.lib.format.write_array(handle, np.asarray(array), allow_pickle=False)


def save_features(path, npz_path):
    """Compute the SIFT fingerprint of an image file and store it as a compressed .npz."""
    _write_npz(npz_path, extract_features(path))


def load_features(npz_path):
    with np.load(npz_path, allow_pickle=False) as archive:
        return {key: archive[key] for key in archive.files}


@lru_cache(maxsize=128)
def _features_cached(path, mtime_ns):
    return load_features(path)


def _plausible(homography, cand_size, ref_size):
    """Reject degenerate homographies: the mapped candidate must be a convex quad of sane area."""
    w, h = (float(v) for v in cand_size)
    quad = cv2.perspectiveTransform(np.float32([[[0, 0], [w, 0], [w, h], [0, h]]]), homography)[0]
    if not np.isfinite(quad).all() or not cv2.isContourConvex(quad):
        return False
    return 0.01 < cv2.contourArea(quad) / float(ref_size[0] * ref_size[1]) < 100.0


def _float_descriptors(side):
    """float32 copy of the uint8 descriptors, cached on the feature dict (and refreshed if ``desc`` is replaced)."""
    if side.get("_f32_src") is not side["desc"]:
        side["_f32"], side["_f32_src"] = side["desc"].astype(np.float32), side["desc"]
    return side["_f32"]


def _match_once(cand, ref):
    out = {"good": 0, "inliers": 0, "inlier_ratio": 0.0}
    if len(cand["desc"]) < 4 or len(ref["desc"]) < 2:
        return out
    pairs = cv2.BFMatcher(cv2.NORM_L2).knnMatch(_float_descriptors(cand), _float_descriptors(ref), k=2)
    best = {}                                    # one match per reference keypoint
    for pair in pairs:
        if len(pair) == 2 and pair[0].distance < LOWE_RATIO * pair[1].distance:
            if pair[0].trainIdx not in best or pair[0].distance < best[pair[0].trainIdx].distance:
                best[pair[0].trainIdx] = pair[0]
    good = list(best.values())
    out["good"] = len(good)
    if len(good) < 4:
        return out
    src = cand["xy"][[m.queryIdx for m in good]] * cand["feature_size"]
    dst = ref["xy"][[m.trainIdx for m in good]] * ref["feature_size"]
    threshold = max(3.0, 0.005 * float(max(ref["feature_size"])))
    homography, mask = cv2.findHomography(src, dst, cv2.RANSAC, threshold)
    if homography is None or not _plausible(homography, cand["feature_size"], ref["feature_size"]):
        return out
    inliers = int(mask.sum())
    out.update(inliers=inliers, inlier_ratio=round(inliers / len(good), 4))
    return out


_FLIP_BINS = (8 - np.arange(8)) % 8


def mirrored_features(features):
    """Features of the horizontally mirrored image, derived from the stored features alone (no pixels).

    SIFT descriptors are not flip invariant, but mirroring has an exact counterpart in the descriptor: in
    OpenCV's layout, index ((row_bin * 4 + col_bin) * 8 + orientation_bin), the row bins of the keypoint's
    rotated frame are reversed and the orientation bins negated; x becomes 1 - x and the angle 180 - angle.
    On the test photographs this recovers 88-95 % of the inliers of a true re-extraction.
    """
    cells = features["desc"].reshape(-1, 4, 4, 8)[:, ::-1]
    return {"xy": features["xy"] * np.float32([-1, 1]) + np.float32([1, 0]),
            "size": features["size"], "angle": ((180.0 - features["angle"]) % 360.0).astype(np.float32),
            "desc": np.ascontiguousarray(cells[..., _FLIP_BINS]).reshape(-1, 128),
            "image_size": features["image_size"], "feature_size": features["feature_size"]}


def candidate_features(src):
    """Candidate-side features: the image and its true horizontal mirror, re-extracted from the flipped pixels."""
    rgb = src if isinstance(src, np.ndarray) else load_rgb(src)
    return {**extract_features(rgb), "mirror": extract_features(rgb, mirror=True)}


def match_features(candidate_features, reference_features):
    """Lowe ratio test (0.75) + RANSAC homography, also with the mirrored candidate.

    The mirrored candidate is ``candidate_features["mirror"]`` when present (candidate_features() re-extracts
    it from the flipped image); otherwise it is derived from the features themselves (mirrored_features()), so
    plain extract_features() / load_features() output works too.
    Returns good, inliers, inlier_ratio, mirrored and match (inliers/ratio over the thresholds).
    """
    best = {**_match_once(candidate_features, reference_features), "mirrored": False}
    flipped = candidate_features.get("mirror")
    if flipped is None:
        flipped = mirrored_features(candidate_features)
    other = _match_once(flipped, reference_features)
    if other["inliers"] > best["inliers"]:
        best = {**other, "mirrored": True}
    best["match"] = best["inliers"] >= SIFT_MIN_INLIERS and best["inlier_ratio"] >= SIFT_MIN_RATIO
    return best


# ---------------------------------------------------------------------------------------------
# Registry
# ---------------------------------------------------------------------------------------------

_HEX64, _HEX16 = re.compile(r"^[0-9a-f]{64}$"), re.compile(r"^[0-9a-f]{16}$")
_ENTRY_STR = ("asset_id", "chapter", "decision_ref", "rejected_on", "reason")
_FILE_STR = ("path", "features", "thumb")


_LOCAL_ABSOLUTE = re.compile(r"^(/|~|[A-Za-z]:[\\/]|\\\\)")  # POSIX, home, Windows drive, UNC


def validate_registry(registry):
    """Return a list of schema problems (empty when the registry is well formed)."""
    problems = []
    if not isinstance(registry, dict) or not isinstance(registry.get("registry_version"), str):
        return ["registry_version missing"]
    entries = registry.get("entries")
    if not isinstance(entries, list):
        return ["entries must be a list"]
    seen = set()
    for index, entry in enumerate(entries):
        tag = f"entries[{index}]"
        if not isinstance(entry, dict):
            problems.append(f"{tag} is not an object")
            continue
        tag = str(entry.get("asset_id") or tag)
        problems += [f"{tag}: {k} missing" for k in _ENTRY_STR if not isinstance(entry.get(k), str) or not entry[k]]
        for key, allowed in (("status", STATUSES), ("rejection_scope", SCOPES), ("reason_basis", BASES)):
            if entry.get(key) not in allowed:
                problems.append(f"{tag}: {key} must be one of {allowed}")
        if tag in seen:
            problems.append(f"{tag}: duplicate asset_id")
        seen.add(tag)
        if not isinstance(entry.get("source_identifiers"), list):
            problems.append(f"{tag}: source_identifiers must be a list")
        if not isinstance(entry.get("files"), list) or not entry["files"]:
            problems.append(f"{tag}: files must be a non-empty list")
            continue
        for rec in entry["files"]:
            name = f"{tag}/{rec.get('path') if isinstance(rec, dict) else '?'}"
            if not isinstance(rec, dict):
                problems.append(f"{name}: not an object")
                continue
            problems += [f"{name}: {k} missing" for k in _FILE_STR if not isinstance(rec.get(k), str) or not rec[k]]
            problems += [f"{name}: {k} must be 64 hex" for k in ("sha256", "pixel_sha256") if not _HEX64.match(str(rec.get(k)))]
            problems += [f"{name}: {k} must be 16 hex" for k in ("dhash", "phash", "dhash_mirror", "phash_mirror") if not _HEX16.match(str(rec.get(k)))]
            for key in _FILE_STR:
                if isinstance(rec.get(key), str) and _LOCAL_ABSOLUTE.match(rec[key]):
                    problems.append(f"{name}: {key} is an absolute local path; record repo-relative paths only")
            if rec.get("custody") not in CUSTODY or rec.get("role") not in ROLES:
                problems.append(f"{name}: custody/role invalid")
            credit = rec.get("credit")
            if not isinstance(credit, dict) or not all(isinstance(credit.get(k), str) and credit[k].strip() for k in CREDIT_KEYS):
                problems.append(f"{name}: credit must give creator, licence and source_url")
            if not (isinstance(rec.get("size"), list) and len(rec["size"]) == 2):
                problems.append(f"{name}: size must be [w, h]")
    return problems


def load_registry(path=DEFAULT_REGISTRY, root=None):
    """Load and validate the registry. ``root`` resolves repo-relative fingerprint paths (default: repo root)."""
    try:
        registry = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise RegistryError(f"cannot read registry {path}: {exc}") from exc
    problems = validate_registry(registry)
    if problems:
        raise RegistryError(f"invalid registry {path}: " + "; ".join(problems[:8]))
    registry["_root"] = str(root or REPO_ROOT)
    return registry


def registry_subset(registry, include=None, exclude=(), keep_file=None):
    """Registry restricted to some asset_ids and/or files (used for replays and negative controls)."""
    entries = []
    for entry in registry["entries"]:
        if (include is not None and entry["asset_id"] not in include) or entry["asset_id"] in exclude:
            continue
        files = [f for f in entry["files"] if keep_file is None or keep_file(f)]
        if files:
            entries.append({**entry, "files": files})
    return {**registry, "entries": entries}


_SOURCE_KEYS = {"source_identifier", "source_identifiers", "source_id", "source_ids", "source_url",
                "source_urls", "source", "sources", "original_url", "origin", "url"}
_INPUT_KEYS = _SOURCE_KEYS | {"path", "file", "sha256", "id"}


def _norm_id(value):
    value = re.sub(r"^sha256:", "", str(value).strip().lower())
    value = re.sub(r"^https?://(www\.)?", "", value)
    return re.sub(r"\s+", " ", value).rstrip("/")


def provenance_identifiers(provenance):
    """Normalised source identifiers a provenance record names (source keys and input_images)."""
    found = set()

    def take(value):
        if isinstance(value, str):
            found.add(_norm_id(value))
        elif isinstance(value, (list, tuple)):
            for item in value:
                take(item)

    for key, value in (provenance or {}).items():
        if key.lower() in _SOURCE_KEYS:
            take(value)
        elif key == "input_images":
            for item in value if isinstance(value, list) else []:
                if isinstance(item, dict):
                    for k, v in item.items():
                        if k.lower() in _INPUT_KEYS:
                            take(v)
                else:
                    take(item)
    found.discard("")
    return found


def _registry_identifiers(entry, rec):
    ids = {_norm_id(i) for i in entry["source_identifiers"]}
    return ids | {_norm_id(rec["path"]), rec["sha256"], rec["pixel_sha256"]}


def _identifier_hit(known, named):
    for have in known:
        for want in named:
            if have == want or (len(have) >= 12 and have in want):
                return want
    return None


_HASH_PAIRS = (("dhash", "dhash"), ("phash", "phash"), ("dhash_mirror", "dhash"),
               ("phash_mirror", "phash"), ("dhash", "dhash_mirror"), ("phash", "phash_mirror"))


def _closest_hash(cand, rec):
    return min((hamming(cand[a], rec[b]), f"{a}~{b}") for a, b in _HASH_PAIRS)


def _reference_features(rec, root):
    path = Path(root) / rec["features"]
    try:
        return _features_cached(str(path), path.stat().st_mtime_ns)
    except (OSError, ValueError) as exc:
        raise RegistryError(f"fingerprint file missing or unreadable for {rec['path']}: {path} ({exc})") from exc


def check_candidate(image_path, registry, provenance=None):
    """Compare a candidate image with every registered rejected file.

    ``registry`` is a loaded registry (load_registry) or a path to one. Returns
    ``{"status": "PASS"|"FAIL", "matches": [...], "closest": {...}, "scores": [...], ...}``;
    every match names asset_id, file and method. A broken registry raises RegistryError (never PASS).
    """
    reg = registry if isinstance(registry, dict) else load_registry(registry)
    root = reg.get("_root", str(REPO_ROOT))
    rgb = load_rgb(image_path)
    cand = _fingerprint(image_path, rgb)
    features = candidate_features(rgb)
    named = provenance_identifiers(provenance)
    matches, scores = [], []
    for entry in reg["entries"]:
        for rec in entry["files"]:
            def hit(method, **detail):
                matches.append({"asset_id": entry["asset_id"], "file": rec["path"], "method": method,
                                "status": entry["status"], "rejection_scope": entry["rejection_scope"], "detail": detail})
            if cand["sha256"] == rec["sha256"]:
                hit("exact_bytes", sha256=cand["sha256"])
            if cand["pixel_sha256"] == rec["pixel_sha256"]:
                hit("exact_pixels", pixel_sha256=cand["pixel_sha256"])
            identifier = _identifier_hit(_registry_identifiers(entry, rec), named)
            if identifier:
                hit("source_identifier", identifier=identifier)
            distance, pair = _closest_hash(cand, rec)
            if distance <= PERCEPTUAL_MAX_HAMMING:
                hit("perceptual", hamming=distance, pair=pair, threshold=PERCEPTUAL_MAX_HAMMING)
            sift = match_features(features, _reference_features(rec, root))
            if sift["match"]:
                hit("crop_or_edit", **{k: sift[k] for k in ("good", "inliers", "inlier_ratio", "mirrored")})
            scores.append({"asset_id": entry["asset_id"], "file": rec["path"], "min_hamming": distance,
                           "hash_pair": pair, "sift": {k: sift[k] for k in ("good", "inliers", "inlier_ratio", "mirrored")}})
    return {
        "status": "FAIL" if matches else "PASS",
        "candidate": {"sha256": cand["sha256"], "pixel_sha256": cand["pixel_sha256"], "size": cand["size"]},
        "matches": matches,
        "closest": {"perceptual": sorted(scores, key=lambda s: s["min_hamming"])[:3],
                    "sift": sorted(scores, key=lambda s: (-s["sift"]["inliers"], -s["sift"]["inlier_ratio"]))[:3]},
        "scores": scores,
        "thresholds": {"perceptual_max_hamming": PERCEPTUAL_MAX_HAMMING, "lowe_ratio": LOWE_RATIO,
                       "sift_min_inliers": SIFT_MIN_INLIERS, "sift_min_inlier_ratio": SIFT_MIN_RATIO},
        "registry_version": reg["registry_version"],
        "files_checked": len(scores),
    }


# ---------------------------------------------------------------------------------------------
# Text screen (PaddleOCR on CPU, optional)
# ---------------------------------------------------------------------------------------------

_OCR = None


def _ocr_engine():
    """One lazily created CPU PaddleOCR engine; raises when PaddleOCR or its models are unavailable."""
    global _OCR
    if _OCR is None:
        os.environ.setdefault("PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", "True")
        os.environ.setdefault("CUDA_VISIBLE_DEVICES", "")           # keep the GPU free for other workloads
        for variable in ("OMP_NUM_THREADS", "MKL_NUM_THREADS"):     # without this Paddle fans out over every core
            os.environ.setdefault(variable, "4")
        from paddleocr import PaddleOCR
        _OCR = PaddleOCR(use_doc_orientation_classify=False, use_doc_unwarping=False,
                         use_textline_orientation=False, device="cpu", cpu_threads=4)
    return _OCR


def _bbox(box):
    """[x0, y0, x1, y1] from either an (x0, y0, x1, y1) box or a polygon of points."""
    values = np.asarray(box, dtype=float).reshape(-1)
    if values.size == 4:
        return [int(v) for v in values]
    points = values.reshape(-1, 2)
    return [int(points[:, 0].min()), int(points[:, 1].min()), int(points[:, 0].max()), int(points[:, 1].max())]


def _ocr_version():
    try:
        import paddleocr
        return getattr(paddleocr, "__version__", "unknown")
    except Exception:
        return "unknown"


def detect_text(image_path):
    """OCR the image. FAIL: any detection with confidence >= 0.80 and >= 3 alphanumeric characters.

    WARN: weaker detections, listed for the human reviewer. PASS: none. NOT_RUN: PaddleOCR could not
    be imported or errored; the reason is returned and NOT_RUN is never a pass.
    """
    try:
        engine = _ocr_engine()
        rgb = load_rgb(image_path)
        scale = min(1.0, OCR_MAX_SIDE / max(rgb.shape[:2]))
        if scale < 1.0:
            rgb = cv2.resize(rgb, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
        pages = list(engine.predict(np.ascontiguousarray(rgb[:, :, ::-1])))
    except Exception as exc:
        return {"status": "NOT_RUN", "reason": f"{type(exc).__name__}: {exc}", "detections": []}
    detections = []
    for page in pages:
        res = page["res"] if "res" in page else page
        boxes = res["rec_boxes"] if "rec_boxes" in res else res["rec_polys"]
        for text, score, box in zip(res["rec_texts"], res["rec_scores"], boxes):
            text = str(text).strip()
            if not text:
                continue
            alnum = sum(ch.isalnum() for ch in text)
            failing = float(score) >= OCR_FAIL_CONFIDENCE and alnum >= OCR_FAIL_MIN_ALNUM
            detections.append({"text": text, "confidence": round(float(score), 4), "alnum_chars": alnum,
                               "box": [round(v / scale) for v in _bbox(box)], "severity": "FAIL" if failing else "WARN"})
    status = "FAIL" if any(d["severity"] == "FAIL" for d in detections) else "WARN" if detections else "PASS"
    return {"status": status, "engine": f"paddleocr {_ocr_version()} (cpu)", "detections": detections,
            "rules": {"fail_confidence": OCR_FAIL_CONFIDENCE, "fail_min_alnum_chars": OCR_FAIL_MIN_ALNUM}}
