"""Negative controls, true negatives and gate / screen / register tests for the visual-production controls.

Run:  cd project/publication/pipeline && python3 -m unittest test_controls -v

Variants (copy, re-encode, crop + enlarge, annotation, mirror, grayscale, ...) are generated in a temporary
directory from real registry files, and the real v2 defect (cloth-hands.jpg, a re-crop of the rejected CDC
photograph) is replayed. Matching uses only the committed hashes and .npz fingerprints, so the suite passes
in a fresh checkout without assets/originals/ and without the release PDF; tests that truly need those
files skip with an explicit message (set PILOT_PDF=<path> to verify the release-asset images).
At the end of the run a "[CAL]" report prints, for every positive (rejected asset re-presented) and every
true negative (unrelated image), the SIFT good matches / RANSAC inliers / inlier ratio and the smallest
perceptual Hamming distance, followed by the margins around the thresholds.
"""

import contextlib
import copy
import hashlib
import io
import json
import os
import shutil
import statistics
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import controls  # noqa: E402
import gate  # noqa: E402
import register_rejected  # noqa: E402
import screen  # noqa: E402

REPO = controls.REPO_ROOT
A = REPO / "project/publication/chapters/Z04-water/assets"
PILOT = REPO / "pilot/assets"
REGISTRY = controls.load_registry()
CAL = {"tp_real": [], "tp_edit": [], "photometric": [], "tn": [], "notes": []}


# ---------------------------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------------------------

def record(kind, label, result, assets=None):
    """Remember the scores against the relevant registry files (all of them when assets is None).

    SIFT numbers come from the best-matching registered file; the Hamming distance is the smallest over
    those files and over the six hash pairings (plain and mirrored dHash/pHash).
    """
    rows = [s for s in result["scores"] if assets is None or s["asset_id"] in assets]
    top = max(rows, key=lambda s: (s["sift"]["inliers"], -s["min_hamming"]))
    hamming = min(s["min_hamming"] for s in rows)
    CAL[kind].append({"label": label, "good": top["sift"]["good"], "inliers": top["sift"]["inliers"],
                      "ratio": top["sift"]["inlier_ratio"], "hamming": hamming})
    return top, hamming


def origin_id(name):
    return next(e["asset_id"] for e in REGISTRY["entries"] for f in e["files"] if f["path"].endswith("/" + name))


def synthetic(path, size=(640, 480), seed=0):
    """Deterministic photo-like test image (blurred noise plus random shapes) unrelated to any registry file."""
    rng = np.random.default_rng(seed)
    field = cv2.GaussianBlur(rng.integers(0, 255, (size[1], size[0], 3), dtype=np.uint8), (0, 0), 6)
    image = Image.fromarray(cv2.normalize(field, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8))
    draw = ImageDraw.Draw(image)
    for _ in range(30):
        x, y = int(rng.integers(0, size[0] - 40)), int(rng.integers(0, size[1] - 40))
        box = [x, y, x + int(rng.integers(10, 80)), y + int(rng.integers(10, 80))]
        colour = tuple(int(c) for c in rng.integers(0, 255, 3))
        (draw.ellipse if rng.integers(0, 2) else draw.rectangle)(box, fill=colour)
    image.save(path)
    return path


def annotate(image):
    """Label boxes, text and arrows, as a production agent adds to 'explain' a re-used photograph."""
    image = image.copy()
    draw, (w, h) = ImageDraw.Draw(image), image.size
    font = ImageFont.load_default(size=max(18, w // 28))
    draw.rectangle([w * .05, h * .05, w * .50, h * .05 + w // 14], fill=(255, 255, 255), outline=(200, 0, 0), width=3)
    draw.text((w * .06, h * .06), "CLOTH OVER VESSEL", fill=(200, 0, 0), font=font)
    draw.rectangle([w * .50, h * .72, w * .95, h * .72 + w // 14], fill=(255, 240, 120), outline=(0, 0, 0), width=2)
    draw.text((w * .51, h * .73), "pour slowly 1", fill=(0, 0, 0), font=font)
    draw.line([w * .55, h * .70, w * .38, h * .40], fill=(220, 0, 0), width=max(4, w // 100))
    draw.polygon([(w * .38, h * .40), (w * .38 + 24, h * .40 + 8), (w * .38 + 8, h * .40 + 26)], fill=(220, 0, 0))
    draw.ellipse([w * .30, h * .30, w * .50, h * .55], outline=(0, 200, 0), width=5)
    return image


def make_variants(src, out):
    """Edits a production agent might use to re-present a rejected photograph, written under ``out``."""
    out.mkdir(parents=True, exist_ok=True)
    img = Image.fromarray(controls.load_rgb(src))
    w, h = img.size
    paths = {}

    def save(name, image, fmt="PNG", **kw):
        paths[name] = out / f"{name}.{'jpg' if fmt == 'JPEG' else 'png'}"
        image.save(paths[name], fmt, **kw)

    paths["copy_renamed"] = out / "brand-new-original-photo.jpg"
    shutil.copy(src, paths["copy_renamed"])
    save("png_recontainer", img)
    save("jpeg_q60", img, "JPEG", quality=60)
    cw, ch = int(w * .55), int(h * .55)
    left, top = (w - cw) // 2, (h - ch) // 2
    crop = img.crop((left, top, left + cw, top + ch)).resize((round(cw * 1.5), round(ch * 1.5)), Image.BICUBIC)
    save("crop55_enlarged_1.5x", crop)
    save("crop55_annotated", annotate(crop))
    save("mirror", ImageOps.mirror(img))
    save("grayscale", img.convert("L"))
    save("enlarged_2x", img.resize((w * 2, h * 2), Image.BICUBIC))
    hsv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2HSV)
    hsv[..., 0] = (hsv[..., 0].astype(int) + 25) % 180
    save("recolor_hue_shift", Image.fromarray(cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)))
    save("rotate_90", img.rotate(90, expand=True))
    return paths


class WithTemp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.tmp = Path(cls._tmp.name)

    @classmethod
    def tearDownClass(cls):
        cls._tmp.cleanup()


# ---------------------------------------------------------------------------------------------
# 1-6: negative controls generated from real registry files
# ---------------------------------------------------------------------------------------------

class NegativeControls(WithTemp):
    SOURCES = ("cloth.jpg", "bloom.jpg", "transfer.jpg")     # CDC, NPS and DVIDS derivatives

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.variants = {s: make_variants(A / s, cls.tmp / s.split(".")[0]) for s in cls.SOURCES}

    def caught(self, source, variant, any_of, kind="tp_edit"):
        result = controls.check_candidate(self.variants[source][variant], REGISTRY)
        origin = origin_id(source)
        methods = {m["method"] for m in result["matches"] if m["asset_id"] == origin}
        record(kind, f"{source} / {variant}", result, {origin})
        self.assertEqual(result["status"], "FAIL", f"{source} {variant} passed the registry screen")
        self.assertTrue(methods & set(any_of), f"{source} {variant}: wanted one of {any_of}, got {methods}")
        return result

    def each(self, variant, any_of, kind="tp_edit"):
        for source in self.SOURCES:
            with self.subTest(source=source):
                self.caught(source, variant, any_of, kind)

    def test_01_exact_copy_under_new_name(self):
        """exact copy under a new name -> FAIL exact_bytes"""
        self.each("copy_renamed", {"exact_bytes"})

    def test_02_jpeg_reencode_q60(self):
        """JPEG re-encode q=60 -> FAIL (perceptual or pixels)"""
        self.each("jpeg_q60", {"perceptual", "exact_pixels"}, "photometric")

    def test_03_crop_55_percent_enlarged_1_5x(self):
        """crop 55% of each side + 1.5x enlargement -> FAIL crop_or_edit"""
        self.each("crop55_enlarged_1.5x", {"crop_or_edit"})

    def test_04_crop_with_label_boxes_text_and_arrows(self):
        """crop + enlargement + drawn label boxes, text and arrows -> FAIL crop_or_edit"""
        self.each("crop55_annotated", {"crop_or_edit"})

    def test_05_horizontal_mirror(self):
        """horizontal mirror -> FAIL"""
        self.each("mirror", {"perceptual", "crop_or_edit"}, "photometric")

    def test_06_grayscale_conversion(self):
        """grayscale conversion -> FAIL"""
        self.each("grayscale", {"perceptual", "crop_or_edit"}, "photometric")

    def test_extra_recontainered_pixels_are_identical(self):
        """same pixels in a PNG under another name -> FAIL exact_pixels (renaming/re-containering)"""
        self.each("png_recontainer", {"exact_pixels"}, "photometric")

    def test_extra_enlarge_recolor_rotate(self):
        """whole-image 2x enlargement, hue recolor and 90 degree rotation -> FAIL"""
        self.each("enlarged_2x", {"perceptual", "crop_or_edit"}, "photometric")
        self.each("recolor_hue_shift", {"perceptual", "crop_or_edit"}, "photometric")
        self.each("rotate_90", {"crop_or_edit"})

    def test_extra_mirror_is_recognised_as_mirror(self):
        """the mirrored image is matched through the mirrored hashes and mirrored SIFT features"""
        result = controls.check_candidate(self.variants["cloth.jpg"]["mirror"], REGISTRY)
        perceptual = [m for m in result["matches"] if m["method"] == "perceptual" and m["asset_id"] == "RJ-Z04-001"]
        self.assertTrue(any("mirror" in m["detail"]["pair"] for m in perceptual), perceptual)
        sift = [m for m in result["matches"] if m["method"] == "crop_or_edit" and m["asset_id"] == "RJ-Z04-001"]
        self.assertTrue(sift and all(m["detail"]["mirrored"] for m in sift), sift)

    def test_extra_committed_thumbnails_are_not_a_loophole(self):
        """a reduced thumbnail of a registered file (committed in thumbs/) is itself caught"""
        for stem in ("RJ-Z04-001_cdc-17431", "RJ-Z04-002_cloth-hands", "RJ-Z04-004_bloom-detail",
                     "RJ-Z04-006_dutch-oven", "RJ-Z04-007_pexels-7251842", "RJ-Z04-010_pilot-p1"):
            with self.subTest(thumb=stem):
                result = controls.check_candidate(REPO / "project/publication/rejected/thumbs" / f"{stem}.jpg", REGISTRY)
                record("tp_edit", f"thumbnail {stem}", result, {stem[:10]})
                self.assertEqual(result["status"], "FAIL")
                self.assertIn(stem[:10], {m["asset_id"] for m in result["matches"]})


# ---------------------------------------------------------------------------------------------
# 7-8: real replays of the v2 defect, from committed files and stored fingerprints only
# ---------------------------------------------------------------------------------------------

class RealReplay(unittest.TestCase):
    def replay(self, candidate, subset, label, must_include=None):
        result = controls.check_candidate(A / candidate, subset)
        record("tp_real", label, result)
        self.assertEqual(result["status"], "FAIL", f"{label}: the v2 re-crop would have passed")
        methods = {(m["file"].split("/")[-1], m["method"]) for m in result["matches"]}
        for name in must_include or ():
            self.assertIn((name, "crop_or_edit"), methods, f"{label}: no crop_or_edit match against {name}")
        return result

    def test_07a_cloth_hands_vs_rj_z04_001_cloth_and_cdc_source(self):
        """REAL REPLAY: registry with only RJ-Z04-001 (v1 cloth + CDC source), candidate cloth-hands.jpg -> FAIL"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-001"})
        self.assertEqual(len(subset["entries"][0]["files"]), 2)
        self.replay("cloth-hands.jpg", subset, "v2 cloth-hands.jpg vs RJ-Z04-001 (both files)",
                    ("cloth.jpg", "cdc-17431.tif"))

    def test_07b_cloth_hands_vs_v1_cloth_only(self):
        """REAL REPLAY: registry with only the v1 cloth.jpg (no source file), candidate cloth-hands.jpg -> FAIL"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-001"}, keep_file=lambda f: f["path"].endswith("/cloth.jpg"))
        self.replay("cloth-hands.jpg", subset, "v2 cloth-hands.jpg vs v1 cloth.jpg only", ("cloth.jpg",))

    def test_07c_cloth_hands_vs_stored_cdc_source_fingerprint_only(self):
        """REAL REPLAY from the committed fingerprint alone: the CDC source file need not exist"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-001"}, keep_file=lambda f: f["role"] == "source")
        self.assertEqual([f["path"].split("/")[-1] for f in subset["entries"][0]["files"]], ["cdc-17431.tif"])
        self.replay("cloth-hands.jpg", subset, "v2 cloth-hands.jpg vs stored CDC-source fingerprint", ("cdc-17431.tif",))

    def test_08a_bloom_detail_vs_rj_z04_003(self):
        """REAL REPLAY: registry with only RJ-Z04-003, candidate bloom-detail.jpg -> FAIL"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-003"})
        self.replay("bloom-detail.jpg", subset, "v2 bloom-detail.jpg vs RJ-Z04-003 (both files)", ("bloom.jpg", "nps-bloom.jpg"))

    def test_08b_bloom_detail_vs_stored_nps_source_fingerprint_only(self):
        """REAL REPLAY from the committed fingerprint alone: the NPS source file need not exist"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-003"}, keep_file=lambda f: f["role"] == "source")
        self.replay("bloom-detail.jpg", subset, "v2 bloom-detail.jpg vs stored NPS-source fingerprint", ("nps-bloom.jpg",))

    def test_08c_covered_pot_is_a_crop_of_the_registered_dutch_oven(self):
        """REAL REPLAY: covered-pot.jpg (crop of the Dutch oven rejected for the dispenser swap) -> FAIL"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-006"}, keep_file=lambda f: f["role"] == "source")
        self.replay("covered-pot.jpg", subset, "v2 covered-pot.jpg vs stored Dutch-oven fingerprint", ("dutch-oven.jpg",))

    def test_08d_every_committed_derivative_is_caught_by_its_own_source_fingerprint(self):
        """each tracked derivative matches the stored fingerprint of its source (or sibling) in every registry entry"""
        for entry in REGISTRY["entries"]:
            for rec in entry["files"]:
                path = REPO / rec["path"]
                if rec["custody"] == "repo" and path.is_file():
                    result = controls.check_candidate(path, controls.registry_subset(REGISTRY, include={entry["asset_id"]}))
                    self.assertEqual(result["status"], "FAIL", rec["path"])


# ---------------------------------------------------------------------------------------------
# 9: true negatives
# ---------------------------------------------------------------------------------------------

class TrueNegatives(unittest.TestCase):
    UNRELATED = (
        "pilot/assets/fire-lay.jpg", "pilot/assets/water-boil.jpg", "pilot/assets/water-stream.jpg",
        "pilot/assets/tarp-runoff.jpg", "pilot/assets/tent-anchor.jpg", "pilot/assets/winter-cabin.jpg",
        "pilot/assets/cold-stove.jpg", "pilot/assets/bed-top.jpg", "pilot/assets/windbreak-frame.jpg",
        # same provider or subject, different photograph:
        "foundations/evidence/photos/cdc-phil-31569-provider-lowres.jpg",
        "foundations/evidence/photos/nps-watchman-aftermath-provider-medium.jpg",
        "foundations/visual/v03_authentic_photos/display/Z04-P14-cyanobacteria-hab-bloom-noaa.jpg",
    )

    def passes(self, path, subset, label):
        result = controls.check_candidate(path, subset)
        top, hamming = record("tn", label, result)
        self.assertEqual(result["status"], "PASS", f"{label} was wrongly rejected: {result['matches']}")
        # guard rail: a true negative should sit well below the SIFT threshold, not just under it
        self.assertLessEqual(top["sift"]["inliers"], controls.SIFT_MIN_INLIERS - 3, f"{label}: thin SIFT margin")
        return result

    def test_09a_generated_pilot_cloth_image_vs_rj_z04_001(self):
        """pilot/assets/water-cloth.jpg (a different cloth-straining picture) vs a registry of only RJ-Z04-001 -> PASS"""
        subset = controls.registry_subset(REGISTRY, include={"RJ-Z04-001"})
        self.passes(PILOT / "water-cloth.jpg", subset, "pilot water-cloth.jpg vs RJ-Z04-001")

    def test_09b_covered_pot_vs_rj_z04_001(self):
        """covered-pot.jpg vs RJ-Z04-001 -> PASS"""
        self.passes(A / "covered-pot.jpg", controls.registry_subset(REGISTRY, include={"RJ-Z04-001"}), "covered-pot.jpg vs RJ-Z04-001")

    def test_09c_unrelated_repo_images_vs_full_registry_minus_own_entries(self):
        """12 unrelated repository images (incl. other CDC / NPS / bloom photographs) vs the full registry -> PASS"""
        registered = {f["sha256"]: e["asset_id"] for e in REGISTRY["entries"] for f in e["files"]}
        for name in self.UNRELATED:
            with self.subTest(image=name):
                path = REPO / name
                own = {registered[controls.sha256_file(path)]} if controls.sha256_file(path) in registered else set()
                self.passes(path, controls.registry_subset(REGISTRY, exclude=own), name.split("/")[-1])

    def test_09d_deterministic_sample_of_other_repository_images(self):
        """20 repository images sampled across other directories are not flagged (identical copies are reported)"""
        registered = {f["sha256"] for e in REGISTRY["entries"] for f in e["files"]}
        pool = sorted((p for d in ("master/neon/assets", "editions/three-season/visuals", "foundations/visual/w2c_context")
                       for p in (REPO / d).rglob("*.jpg")), key=lambda p: hashlib.md5(str(p.relative_to(REPO)).encode()).hexdigest())
        copies = [p for p in pool if controls.sha256_file(p) in registered]
        for path in copies:
            CAL["notes"].append(f"{path.relative_to(REPO)} is byte-identical to a registered file (genuine reuse, excluded from the sample)")
        sample = [p for p in pool if p not in copies][:20]
        self.assertGreaterEqual(len(sample), 10, "repository image directories not found")
        for path in sample:
            with self.subTest(image=str(path.relative_to(REPO))):
                self.passes(path, REGISTRY, path.name)

    def test_source_identifier_in_provenance_is_a_match(self):
        """provenance naming a registered source (URL, label, input image path) is a source_identifier FAIL"""
        candidate = PILOT / "fire-lay.jpg"
        cases = (
            {"source_url": "HTTP://wwwn.cdc.gov/phil/Details.aspx?pid=17431/"},
            {"source": "photograph from CDC PHIL 17431, retrieved 2026"},
            {"sources": ["unrelated", "https://commons.wikimedia.org/wiki/File:Dutch_Oven.jpg"]},
            {"input_images": [{"path": "project/publication/chapters/Z04-water/assets/cloth.jpg"}]},
            {"input_images": ["sha256:" + REGISTRY["entries"][0]["files"][0]["sha256"]]},
        )
        for provenance in cases:
            with self.subTest(provenance=provenance):
                result = controls.check_candidate(candidate, REGISTRY, provenance)
                self.assertEqual(result["status"], "FAIL")
                self.assertIn("source_identifier", {m["method"] for m in result["matches"]})

    def test_source_identifier_ignores_prompt_prose_and_unrelated_sources(self):
        """a prompt or scene text that merely mentions a rejected source is not a provenance source"""
        provenance = {"prompt": "do not copy CDC PHIL 17431", "source_url": "https://example.org/own-capture",
                      "input_images": []}
        result = controls.check_candidate(PILOT / "fire-lay.jpg", REGISTRY, provenance)
        self.assertEqual(result["status"], "PASS", result["matches"])


# ---------------------------------------------------------------------------------------------
# registry integrity (committed files only; untracked originals and the release PDF are optional)
# ---------------------------------------------------------------------------------------------

class RegistryIntegrity(unittest.TestCase):
    HASH_JITTER = 2        # bits: resize/DCT float rounding may differ between CPUs; matching tolerates 8

    def files(self):
        return [(e, f) for e in REGISTRY["entries"] for f in e["files"]]

    def assert_reproduces(self, fp, rec):
        """byte, pixel and size fingerprints must be exact; dHash/pHash may differ by float jitter only"""
        for key in ("sha256", "pixel_sha256", "size"):
            self.assertEqual(fp[key], rec[key], f"{rec['path']} {key}")
        for key in ("dhash", "phash", "dhash_mirror", "phash_mirror"):
            self.assertLessEqual(controls.hamming(fp[key], rec[key]), self.HASH_JITTER, f"{rec['path']} {key}")

    def test_baseline_entries_remain_and_every_file_has_a_complete_credit(self):
        """RJ-Z04-001..011 (17 files) are registered, and every file record carries creator, licence and source_url"""
        ids = [e["asset_id"] for e in REGISTRY["entries"]]
        self.assertTrue({f"RJ-Z04-{i:03d}" for i in range(1, 12)} <= set(ids), ids)     # later rejections may be added
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(self.files()), 17)
        for _, rec in self.files():
            self.assertTrue(all(rec["credit"][k].strip() for k in controls.CREDIT_KEYS), rec["path"])

    def test_rejected_folder_holds_only_reduced_references_and_fingerprints(self):
        """public repository: no full-size third-party original under rejected/ (images only in thumbs/, <= 512 px)"""
        folder = REPO / "project/publication/rejected"
        picture_suffixes = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".gif", ".bmp", ".pdf"}
        for path in sorted(p for p in folder.rglob("*") if p.is_file()):
            relative = path.relative_to(folder).as_posix()
            self.assertLessEqual(path.stat().st_size, 500_000, f"{relative} is too large to be a reduced reference")
            if path.suffix.lower() in picture_suffixes:
                self.assertEqual(path.parent.name, "thumbs", f"{relative}: pictures belong in thumbs/")
                with Image.open(path) as picture:
                    self.assertLessEqual(max(picture.size), 512, relative)
        recorded = {Path(r[key]).name for _, r in self.files() for key in ("thumb", "features")}
        on_disk = {p.name for kind in ("thumbs", "fingerprints") for p in (folder / kind).iterdir()}
        self.assertEqual(on_disk - recorded, set(), "files in rejected/ that no registry record references")

    def test_string_paths_work_as_the_pipeline_scripts_use_them(self):
        """check_candidate and load_registry accept plain str paths (verify_assets.py passes strings)"""
        registry = controls.load_registry(str(controls.DEFAULT_REGISTRY))
        self.assertEqual(controls.check_candidate(str(PILOT / "fire-lay.jpg"), registry)["status"], "PASS")
        self.assertEqual(controls.check_candidate(str(PILOT / "fire-lay.jpg"), str(controls.DEFAULT_REGISTRY))["status"], "PASS")
        self.assertEqual(controls.check_candidate(str(PILOT / "water-cloth.jpg"), registry)["status"], "FAIL")

    def test_cc_by_sa_credits_are_listed_in_the_readme(self):
        """README.md names every CC BY-SA creator and source, and states what the thumbnails are"""
        readme = (REPO / "project/publication/rejected/README.md").read_text(encoding="utf-8")
        for _, rec in self.files():
            if "CC BY-SA" in rec["credit"]["licence"]:
                self.assertIn(rec["credit"]["creator"], readme)
                self.assertIn(rec["credit"]["source_url"], readme)
        self.assertIn("reduced negative-reference copies", readme)
        self.assertIn("original attribution", readme)

    def test_fingerprint_and_thumbnail_files_are_committed_and_valid(self):
        """every npz loads (<= 1500 keypoints, uint8 descriptors) and every thumb is a JPEG with long side <= 512"""
        for _, rec in self.files():
            with self.subTest(file=rec["path"]):
                features = controls.load_features(REPO / rec["features"])
                self.assertEqual(features["desc"].dtype, np.uint8)
                self.assertTrue(0 < len(features["xy"]) <= controls.FEATURE_MAX_KEYPOINTS)
                self.assertTrue(((features["xy"] >= 0) & (features["xy"] <= 1)).all())
                self.assertLessEqual(int(max(features["feature_size"])), controls.FEATURE_MAX_SIDE)
                with Image.open(REPO / rec["thumb"]) as thumb:
                    self.assertEqual(thumb.format, "JPEG")
                    self.assertLessEqual(max(thumb.size), 512)

    def test_tracked_files_reproduce_their_recorded_fingerprints(self):
        """repo-custody files on disk reproduce the recorded sha256, pixel hash, size and dHash/pHash (+ mirror)"""
        checked = 0
        for _, rec in self.files():
            path = REPO / rec["path"]
            if rec["custody"] == "repo" and path.is_file():
                self.assert_reproduces(controls.fingerprint(path), rec)
                checked += 1
        self.assertGreaterEqual(checked, 9)

    def test_untracked_originals_match_recorded_fingerprints_when_present(self):
        """local_untracked originals (assets/originals/) reproduce their recorded fingerprints and are caught as exact copies"""
        present = [(e, r) for e, r in self.files() if r["custody"] == "local_untracked" and (REPO / r["path"]).is_file()]
        if not present:
            self.skipTest("SKIP: assets/originals/ is not present in this checkout (custody local_untracked); "
                          "the stored fingerprints are still exercised by RealReplay.test_07c/08b/08c")
        for entry, rec in present:
            with self.subTest(file=rec["path"]):
                self.assert_reproduces(controls.fingerprint(REPO / rec["path"]), rec)
                result = controls.check_candidate(REPO / rec["path"], controls.registry_subset(REGISTRY, include={entry["asset_id"]}))
                self.assertIn("exact_bytes", {m["method"] for m in result["matches"]})

    def test_release_pdf_images_match_recorded_fingerprints_when_pdf_is_available(self):
        """images embedded in the release PDF reproduce their recorded fingerprints (needs PILOT_PDF and PyMuPDF)"""
        pdf = os.environ.get("PILOT_PDF")
        if not pdf or not Path(pdf).is_file():
            self.skipTest("SKIP: the release PDF is not available (set PILOT_PDF=<Backcountry-Drinking-Water-Pilot.pdf>); "
                          "stored fingerprints are still used by the other tests")
        try:
            import fitz
        except ImportError:
            self.skipTest("SKIP: PyMuPDF is not installed")
        with fitz.open(pdf) as document:
            for entry, rec in [(e, r) for e, r in self.files() if r["custody"] == "release_asset"]:
                page = int(rec["path"].rsplit("#page=", 1)[1])
                data = document.extract_image(document[page - 1].get_images(full=True)[0][0])["image"]
                with self.subTest(file=rec["path"]):
                    self.assertEqual(hashlib.sha256(data).hexdigest(), rec["sha256"])

    def test_broken_registry_never_passes(self):
        """a missing fingerprint file raises RegistryError; invalid schema is rejected"""
        broken = copy.deepcopy(controls.registry_subset(REGISTRY, include={"RJ-Z04-001"}))
        broken["entries"][0]["files"][0]["features"] = "project/publication/rejected/fingerprints/missing.npz"
        with self.assertRaises(controls.RegistryError):
            controls.check_candidate(PILOT / "fire-lay.jpg", broken)
        for mutate, text in ((lambda r: r["entries"][0]["files"][0].pop("credit"), "credit"),
                             (lambda r: r["entries"][0]["files"][0].update(sha256="abc"), "64 hex"),
                             (lambda r: r["entries"].append(copy.deepcopy(r["entries"][0])), "duplicate"),
                             (lambda r: r["entries"][0].update(status="BOGUS"), "status")):
            bad = copy.deepcopy({k: v for k, v in REGISTRY.items() if k != "_root"})
            mutate(bad)
            self.assertTrue(any(text in p for p in controls.validate_registry(bad)), text)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "r.json"
            path.write_text("{not json")
            with self.assertRaises(controls.RegistryError):
                controls.load_registry(path)


# ---------------------------------------------------------------------------------------------
# fingerprint primitives and image handling
# ---------------------------------------------------------------------------------------------

class ImageHandling(WithTemp):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        rng = np.random.default_rng(3)
        field = cv2.GaussianBlur(rng.integers(0, 255, (48, 64, 3), dtype=np.uint8), (0, 0), 2)
        cls.base = cv2.normalize(field, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
        Image.fromarray(cls.base).save(cls.tmp / "rgb.png")
        cls.reference = controls.fingerprint(cls.tmp / "rgb.png")

    def test_reencoding_in_other_containers_keeps_the_pixel_hash(self):
        """PNG, TIFF, opaque RGBA and 16-bit RGB TIFF/PNG of the same pixels share pixel_sha256 but not sha256"""
        base = self.base
        Image.fromarray(base).save(self.tmp / "rgb.tiff")
        Image.fromarray(np.dstack([base, np.full(base.shape[:2], 255, np.uint8)])).save(self.tmp / "rgba.png")
        wide = cv2.cvtColor(base, cv2.COLOR_RGB2BGR).astype(np.uint16) * 257
        cv2.imwrite(str(self.tmp / "rgb16.tiff"), wide)
        cv2.imwrite(str(self.tmp / "rgb16.png"), wide)
        for name in ("rgb.tiff", "rgba.png", "rgb16.tiff", "rgb16.png"):
            fp = controls.fingerprint(self.tmp / name)
            self.assertEqual(fp["pixel_sha256"], self.reference["pixel_sha256"], name)
            self.assertNotEqual(fp["sha256"], self.reference["sha256"], name)
            self.assertEqual(fp["dhash"], self.reference["dhash"], name)

    def test_modes_decode_to_rgb(self):
        """palette, L, 1-bit, CMYK, 16-bit gray and transparent RGBA all decode to HxWx3 uint8"""
        base, tmp = self.base, self.tmp
        Image.fromarray(base).quantize(32).save(tmp / "p.png")
        Image.fromarray(base).convert("L").save(tmp / "l.png")
        Image.fromarray(base).convert("1").save(tmp / "bw.png")
        Image.fromarray(base).convert("CMYK").save(tmp / "cmyk.jpg")
        gray = cv2.cvtColor(base, cv2.COLOR_RGB2GRAY)
        cv2.imwrite(str(tmp / "g16.png"), gray.astype(np.uint16) * 257)
        cv2.imwrite(str(tmp / "g16.tiff"), gray.astype(np.uint16) * 257)
        rgba = np.dstack([base, np.full(base.shape[:2], 255, np.uint8)])
        rgba[:6, :6, 3] = 0
        Image.fromarray(rgba).save(tmp / "transparent.png")
        for name in ("p.png", "l.png", "bw.png", "cmyk.jpg", "g16.png", "g16.tiff", "transparent.png"):
            rgb = controls.load_rgb(tmp / name)
            self.assertEqual((rgb.shape, rgb.dtype), ((48, 64, 3), np.uint8), name)
            self.assertEqual(len(controls.fingerprint(tmp / name)["phash"]), 16, name)
        self.assertTrue((controls.load_rgb(tmp / "g16.png")[..., 0] == gray).all())
        self.assertTrue((controls.load_rgb(tmp / "transparent.png")[0, 0] == 255).all())

    def test_exif_orientation_is_applied_and_cv2_is_the_fallback_decoder(self):
        """a rotated EXIF tag shows as a viewer would; if Pillow refuses a file, cv2 decodes it"""
        image = Image.fromarray(self.base)
        exif = image.getexif()
        exif[274] = 6
        image.save(self.tmp / "rot.jpg", exif=exif, quality=95)
        self.assertEqual(controls.load_rgb(self.tmp / "rot.jpg").shape, (64, 48, 3))
        with mock.patch.object(controls.Image, "open", side_effect=OSError("pillow refuses")):
            self.assertTrue((controls.load_rgb(self.tmp / "rgb.png") == self.base).all())
        wide = (np.dstack([self.base, np.full(self.base.shape[:2], 255, np.uint8)]).astype(np.uint16)) * 257
        self.assertTrue((controls._cv_to_rgb(wide[:, :, [2, 1, 0, 3]]) == self.base).all())
        with self.assertRaises(ValueError):
            (self.tmp / "junk.png").write_bytes(b"not an image")
            controls.load_rgb(self.tmp / "junk.png")

    def test_hash_properties(self):
        """mirror hashes equal the hashes of the flipped image; JPEG re-encode barely moves a hash"""
        flipped = self.tmp / "flipped.png"
        Image.fromarray(self.base[:, ::-1].copy()).save(flipped)
        fp = controls.fingerprint(flipped)
        self.assertEqual(fp["dhash"], self.reference["dhash_mirror"])
        self.assertEqual(fp["phash"], self.reference["phash_mirror"])
        self.assertEqual(controls.hamming("0" * 16, "f" * 16), 64)
        source = controls.load_rgb(A / "cloth.jpg")
        Image.fromarray(source).save(self.tmp / "q60.jpg", quality=60)
        original, recoded = controls.fingerprint(A / "cloth.jpg"), controls.fingerprint(self.tmp / "q60.jpg")
        self.assertLessEqual(controls.hamming(original["dhash"], recoded["dhash"]), 2)
        self.assertLessEqual(controls.hamming(original["phash"], recoded["phash"]), 2)

    def test_feature_file_round_trip_is_deterministic(self):
        """save_features/load_features round-trips and writes byte-identical files on repeat"""
        one, two = self.tmp / "a.npz", self.tmp / "b.npz"
        controls.save_features(A / "bloom.jpg", one)
        controls.save_features(A / "bloom.jpg", two)
        self.assertEqual(one.read_bytes(), two.read_bytes())
        stored, fresh = controls.load_features(one), controls.extract_features(A / "bloom.jpg")
        for key in fresh:
            np.testing.assert_array_equal(stored[key], fresh[key])
        self.assertLessEqual(len(stored["xy"]), controls.FEATURE_MAX_KEYPOINTS)
        self.assertEqual(stored["desc"].dtype, np.uint8)

    def test_balanced_selection_keeps_coverage_of_a_crop_region(self):
        """the per-cell quota keeps keypoints in every region, so a small crop of a large image is matchable"""
        features = controls.extract_features(A / "cloth.jpg")
        cells = {(min(int(x * 4), 3), min(int(y * 4), 3)) for x, y in features["xy"]}
        self.assertGreaterEqual(len(cells), 12)
        self.assertLessEqual(len(features["xy"]), controls.FEATURE_MAX_KEYPOINTS)


# ---------------------------------------------------------------------------------------------
# feature matching API (works on stored features alone)
# ---------------------------------------------------------------------------------------------

class FeatureMatching(WithTemp):
    def reference(self, name):
        record_ = next(f for e in REGISTRY["entries"] for f in e["files"] if f["path"].endswith("/" + name))
        return controls.load_features(REPO / record_["features"])

    def test_match_features_contract_on_plain_features(self):
        """match_features(extract_features(candidate), load_features(stored)) reports good/inliers/inlier_ratio"""
        result = controls.match_features(controls.extract_features(A / "cloth-hands.jpg"), self.reference("cloth.jpg"))
        self.assertTrue({"good", "inliers", "inlier_ratio", "mirrored", "match"} <= set(result))
        self.assertTrue(result["match"] and not result["mirrored"], result)
        self.assertGreaterEqual(result["inliers"], controls.SIFT_MIN_INLIERS)
        self.assertGreaterEqual(result["inlier_ratio"], controls.SIFT_MIN_RATIO)
        unrelated = controls.match_features(controls.extract_features(PILOT / "fire-lay.jpg"), self.reference("cloth.jpg"))
        self.assertFalse(unrelated["match"], unrelated)
        self.assertLess(unrelated["inliers"], controls.SIFT_MIN_INLIERS - 3)

    def test_mirrored_candidate_is_matched_without_a_precomputed_mirror(self):
        """a mirrored copy matches from plain features alone (the mirror is derived), and nearly as strongly as a re-extraction"""
        for name in ("cloth.jpg", "bloom.jpg"):
            with self.subTest(source=name):
                flipped = self.tmp / f"flipped-{name}.png"
                ImageOps.mirror(Image.fromarray(controls.load_rgb(A / name))).save(flipped)
                plain = controls.extract_features(flipped)
                self.assertNotIn("mirror", plain)
                derived = controls.match_features(plain, self.reference(name))
                exact = controls.match_features(controls.candidate_features(flipped), self.reference(name))
                self.assertTrue(derived["match"] and derived["mirrored"], derived)
                self.assertTrue(exact["match"] and exact["mirrored"], exact)
                self.assertGreaterEqual(derived["inliers"], 0.7 * exact["inliers"], (derived, exact))
                straight = controls.match_features(controls.extract_features(A / name), self.reference(name))
                self.assertTrue(straight["match"] and not straight["mirrored"], straight)

    def test_mirroring_features_twice_restores_them(self):
        """mirrored_features is an involution: x -> 1 - x, row bins reversed, orientation bins negated"""
        features = controls.extract_features(PILOT / "fire-lay.jpg")
        once = controls.mirrored_features(features)
        twice = controls.mirrored_features(once)
        self.assertFalse(np.array_equal(once["desc"], features["desc"]))
        np.testing.assert_array_equal(twice["desc"], features["desc"])
        np.testing.assert_allclose(twice["xy"], features["xy"], atol=1e-6)
        np.testing.assert_allclose(twice["angle"], features["angle"], atol=1e-3)
        self.assertEqual(once["desc"].dtype, np.uint8)

    def test_descriptor_cache_follows_replaced_descriptors(self):
        """swapping a feature dict's descriptors is honoured (the float32 cache cannot go stale)"""
        features = controls.extract_features(A / "cloth.jpg")
        reference = self.reference("cloth.jpg")
        self.assertTrue(controls.match_features(features, reference)["match"])
        scrambled = {**features, "desc": np.ascontiguousarray(features["desc"][::-1])}       # keeps the stale _f32 key
        self.assertFalse(controls.match_features(scrambled, reference)["match"])


# ---------------------------------------------------------------------------------------------
# 11: text screen
# ---------------------------------------------------------------------------------------------

class TextScreen(WithTemp):
    def text_image(self):
        rng = np.random.default_rng(5)
        field = cv2.GaussianBlur(rng.integers(60, 160, (400, 900, 3), dtype=np.uint8), (0, 0), 8)
        image = Image.fromarray(field)
        ImageDraw.Draw(image).text((40, 140), "BOIL WATER 1 MIN", fill=(255, 255, 255),
                                   font=ImageFont.load_default(size=72), stroke_width=3, stroke_fill=(0, 0, 0))
        path = self.tmp / "drawn-text.png"
        image.save(path)
        return path

    def test_11a_drawn_text_fails(self):
        """an image with clearly drawn text 'BOIL WATER 1 MIN' -> FAIL"""
        result = controls.detect_text(self.text_image())
        if result["status"] == "NOT_RUN":
            self.skipTest(f"SKIP: PaddleOCR cannot load here: {result['reason']}")
        CAL["notes"].append(f"OCR on the drawn text image: {result['status']} {[(d['text'], d['confidence']) for d in result['detections']]} ({result['engine']})")
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any(d["severity"] == "FAIL" and d["alnum_chars"] >= 3 and d["confidence"] >= 0.8 for d in result["detections"]))
        self.assertIn("paddleocr", result["engine"])

    def test_11b_clean_photographs_do_not_fail(self):
        """photographs without lettering are PASS or WARN, never FAIL"""
        for name in ("fire-lay.jpg", "water-stream.jpg"):
            result = controls.detect_text(PILOT / name)
            if result["status"] == "NOT_RUN":
                self.skipTest(f"SKIP: PaddleOCR cannot load here: {result['reason']}")
            self.assertIn(result["status"], ("PASS", "WARN"), (name, result["detections"]))

    def test_11c_weak_detections_warn_and_strong_ones_fail_by_rule(self):
        """FAIL needs confidence >= 0.80 and >= 3 alphanumeric characters; anything weaker is WARN"""
        def fake(rec_texts, rec_scores):
            boxes = np.array([[0, 0, 10, 10]] * len(rec_texts))
            return [{"rec_texts": rec_texts, "rec_scores": rec_scores, "rec_boxes": boxes}]

        image = synthetic(self.tmp / "plain.png")
        for texts, scores, expected in ((["ABC"], [0.95], "FAIL"), (["AB"], [0.99], "WARN"), (["ABCD"], [0.79], "WARN"),
                                        (["ABC", "x"], [0.80, 0.2], "FAIL"), ([], [], "PASS"), (["  "], [0.99], "PASS")):
            engine = mock.Mock(predict=mock.Mock(return_value=fake(texts, scores)))
            with mock.patch.object(controls, "_ocr_engine", return_value=engine):
                self.assertEqual(controls.detect_text(image)["status"], expected, (texts, scores))

    def test_11d_not_run_is_never_pass(self):
        """PaddleOCR import or runtime failure -> NOT_RUN with the reason; the screen is INCOMPLETE, not PASS"""
        image = synthetic(self.tmp / "plain2.png", (1600, 1100))
        with mock.patch.object(controls, "_OCR", None), mock.patch.dict(sys.modules, {"paddleocr": None}):
            result = controls.detect_text(image)
        self.assertEqual(result["status"], "NOT_RUN")
        self.assertIn("paddleocr", result["reason"].lower())
        out, printed = self.tmp / "auto.json", io.StringIO()
        with mock.patch.object(controls, "_ocr_engine", side_effect=RuntimeError("model files missing")), \
                contextlib.redirect_stdout(printed):
            report = screen.screen_image(image, controls.DEFAULT_REGISTRY, None, 1500, 1000)
            code = screen.main([str(image), "--out", str(out), "--min-width", "1500", "--min-height", "1000"])
        self.assertIn("text screen did not run: RuntimeError: model files missing", printed.getvalue())
        self.assertEqual(report["checks"]["text"]["status"], "NOT_RUN")
        self.assertIn("model files missing", report["checks"]["text"]["reason"])
        self.assertEqual(report["overall"], "INCOMPLETE")
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out.read_text())["overall"], "INCOMPLETE")


# ---------------------------------------------------------------------------------------------
# screen.py
# ---------------------------------------------------------------------------------------------

class ScreenRecord(WithTemp):
    PASSING_TEXT = staticmethod(lambda path: {"status": "PASS", "detections": []})

    def run_screen(self, image, text, **kw):
        return screen.screen_image(image, controls.DEFAULT_REGISTRY, None, text_check=text, **kw)

    def test_overall_is_pass_only_when_every_check_allows_it(self):
        """registry PASS + text PASS/WARN + resolution PASS -> PASS; FAIL anywhere -> FAIL; NOT_RUN -> INCOMPLETE"""
        image = synthetic(self.tmp / "ok.png", (800, 600))
        ok = self.run_screen(image, self.PASSING_TEXT, min_width=800, min_height=600)
        self.assertEqual((ok["overall"], ok["checks"]["registry"]["status"], ok["checks"]["resolution"]["status"]), ("PASS", "PASS", "PASS"))
        self.assertEqual(ok["candidate_sha256"], controls.sha256_file(image))
        warn = self.run_screen(image, lambda p: {"status": "WARN", "detections": [{"text": "x"}]})
        self.assertEqual(warn["overall"], "PASS")
        self.assertEqual(self.run_screen(image, lambda p: {"status": "FAIL", "detections": []})["overall"], "FAIL")
        self.assertEqual(self.run_screen(image, lambda p: {"status": "NOT_RUN", "reason": "x", "detections": []})["overall"], "INCOMPLETE")
        small = self.run_screen(image, self.PASSING_TEXT, min_width=1500, min_height=1000)
        self.assertEqual((small["overall"], small["checks"]["resolution"]["status"]), ("FAIL", "FAIL"))
        self.assertEqual(len(small["checks"]["resolution"]["problems"]), 2)
        unconstrained = self.run_screen(image, self.PASSING_TEXT)           # no minimum dimensions given: stated, not silent
        self.assertEqual(unconstrained["checks"]["resolution"]["status"], "PASS")
        self.assertIn("not constrained", unconstrained["checks"]["resolution"]["note"])

    def test_registry_match_fails_and_a_broken_registry_is_incomplete(self):
        """a registered file fails the screen; an unreadable registry is ERROR -> INCOMPLETE, never PASS"""
        hit = self.run_screen(PILOT / "water-cloth.jpg", self.PASSING_TEXT)
        self.assertEqual((hit["overall"], hit["checks"]["registry"]["status"]), ("FAIL", "FAIL"))
        self.assertEqual({m["asset_id"] for m in hit["checks"]["registry"]["matches"]}, {"RJ-Z04-011"})
        broken = screen.screen_image(synthetic(self.tmp / "b.png"), self.tmp / "missing.json", None, text_check=self.PASSING_TEXT)
        self.assertEqual((broken["checks"]["registry"]["status"], broken["overall"]), ("ERROR", "INCOMPLETE"))
        undecodable = self.tmp / "junk.png"
        undecodable.write_bytes(b"junk")
        bad = self.run_screen(undecodable, self.PASSING_TEXT)
        self.assertNotEqual(bad["overall"], "PASS")

    def test_metadata_keys_are_recorded_for_information_only(self):
        """PNG text chunks and EXIF tags are listed; their presence does not change the verdict"""
        from PIL.PngImagePlugin import PngInfo
        image = Image.open(synthetic(self.tmp / "meta-src.png", (800, 600)))
        info = PngInfo()
        info.add_text("prompt", "{}")
        info.add_text("workflow", "{}")
        image.save(self.tmp / "meta.png", pnginfo=info)
        report = self.run_screen(self.tmp / "meta.png", self.PASSING_TEXT)
        self.assertTrue({"prompt", "workflow"} <= set(report["checks"]["metadata"]["keys"]))
        self.assertEqual(report["checks"]["metadata"]["status"], "INFO")
        self.assertEqual(report["overall"], "PASS")
        exif_image = Image.fromarray(controls.load_rgb(PILOT / "fire-lay.jpg"))
        exif = exif_image.getexif()
        exif[305] = "Software"
        exif_image.save(self.tmp / "exif.jpg", exif=exif)
        self.assertIn("exif:Software", screen.metadata_keys(self.tmp / "exif.jpg"))

    def test_provenance_source_identifier_reaches_the_registry_check(self):
        """--provenance feeds source_identifier matching"""
        prov = self.tmp / "prov.json"
        prov.write_text(json.dumps({"source_url": "https://wwwn.cdc.gov/phil/Details.aspx?pid=17431"}))
        report = screen.screen_image(synthetic(self.tmp / "s.png"), controls.DEFAULT_REGISTRY, prov, text_check=self.PASSING_TEXT)
        self.assertEqual(report["overall"], "FAIL")
        self.assertIn("source_identifier", {m["method"] for m in report["checks"]["registry"]["matches"]})

    def test_real_end_to_end_screens_with_the_real_ocr(self):
        """screen.main on water-cloth.jpg (registered) -> exit 1 FAIL; on fire-lay.jpg -> PASS (or INCOMPLETE if OCR is absent)"""
        out = self.tmp / "e2e.json"
        with contextlib.redirect_stdout(io.StringIO()):
            code_registered = screen.main([str(PILOT / "water-cloth.jpg"), "--out", str(out)])
        self.assertEqual((code_registered, json.loads(out.read_text())["overall"]), (1, "FAIL"))
        with contextlib.redirect_stdout(io.StringIO()):
            code_clean = screen.main([str(PILOT / "fire-lay.jpg"), "--out", str(out), "--min-width", "400", "--min-height", "400"])
        report = json.loads(out.read_text())
        if report["checks"]["text"]["status"] == "NOT_RUN":
            self.assertEqual((code_clean, report["overall"]), (1, "INCOMPLETE"))
            self.skipTest(f"SKIP: OCR did not run: {report['checks']['text']['reason']}")
        self.assertEqual((code_clean, report["overall"]), (0, "PASS"))


# ---------------------------------------------------------------------------------------------
# 10: gate
# ---------------------------------------------------------------------------------------------

class GateTests(WithTemp):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.image = synthetic(cls.tmp / "candidate.png", (800, 600), seed=11)
        cls.sha = controls.sha256_file(cls.image)
        (cls.tmp / "scene.json").write_text('{"scene_id": "Z99-S01"}')
        cls.registry = cls.tmp / "registry.json"        # trimmed registry (fingerprints still live in the repo)
        cls.registry.write_text(json.dumps({k: v for k, v in controls.registry_subset(REGISTRY, include={"RJ-Z04-001", "RJ-Z04-011"}).items() if k != "_root"}))

    def fixtures(self):
        prov = {
            "asset_id": "Z99-S01", "candidate_id": "Z99-S01-s1-n4", "medium": "original_generated_photorealistic",
            "file": "candidate.png", "sha256": self.sha, "pixels": [800, 600],
            "scene_brief": "scene.json", "scene_brief_sha256": controls.sha256_file(self.tmp / "scene.json"),
            "identity_profile": "upper-midwest-woodland@1.0.0",
            "generator": {"engine": "ComfyUI", "engine_version": "0.46.0", "workflow_sha256": "ab" * 32, "model_file": "m.gguf",
                          "model_sha256": "cd" * 32, "model_licence": "Apache-2.0", "seed": 0, "steps": 4, "sampler": "euler",
                          "width": 1536, "height": 1024},
            "prompt": "Close-up photograph of two hands pouring water through cloth.", "input_images": [],
            "producer_id": "producer-agent-a", "created_utc": "2026-12-05T21:00:00+00:00",
        }
        auto = {"candidate_sha256": self.sha, "overall": "PASS",
                "checks": {"registry": {"status": "PASS"}, "text": {"status": "PASS"}, "resolution": {"status": "PASS"}}}
        qa = {"candidate_sha256": self.sha, "reviewer_id": "reviewer-agent-b", "producer_id": "producer-agent-a", "overall": "PASS",
              "criteria": {k: {"result": "PASS", "evidence": f"inspected {k}: visible detail"} for k in gate.QA_CRITERIA}}
        return prov, auto, qa

    def run_gate(self, prov, auto, qa, image=None, registry=None, name="case", root=None):
        paths = []
        for suffix, data in (("prov", prov), ("auto", auto), ("qa", qa)):
            paths.append(self.tmp / f"{name}.{suffix}.json")
            paths[-1].write_text(json.dumps(data))
        return gate.run_gate(image or self.image, *paths, registry or self.registry, root or REPO)

    def assert_blocked(self, reasons, *fragments):
        self.assertTrue(reasons, "the gate admitted the asset")
        for fragment in fragments:
            self.assertTrue(any(fragment in r for r in reasons), f"no reason mentions {fragment!r}: {reasons}")

    def test_10a_all_good_exits_zero(self):
        """provenance + automated PASS + visual PASS -> admitted (exit 0), via the real CLI and the default registry"""
        prov, auto, qa = self.fixtures()
        self.assertEqual(self.run_gate(prov, auto, qa), [])
        for suffix, data in (("prov", prov), ("auto", auto), ("qa", qa)):
            (self.tmp / f"cli.{suffix}.json").write_text(json.dumps(data))
        done = subprocess.run([sys.executable, str(HERE / "gate.py"), "--image", str(self.image),
                               "--provenance", str(self.tmp / "cli.prov.json"), "--automated", str(self.tmp / "cli.auto.json"),
                               "--visual-qa", str(self.tmp / "cli.qa.json")], capture_output=True, text=True)
        self.assertEqual((done.returncode, done.stdout.strip().splitlines()[-1][:9]), (0, "GATE PASS"), done.stdout + done.stderr)

    def test_10b_automated_pass_cannot_override_visual_fail(self):
        """automated PASS + visual FAIL -> exit 1; visual PASS + automated FAIL -> exit 1"""
        prov, auto, qa = self.fixtures()
        qa["criteria"]["Q3_physical_accuracy"] = {"result": "FAIL", "evidence": "fingers fused around the cup"}
        qa["overall"] = "FAIL"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="vfail"), "visual_qa: criterion Q3_physical_accuracy", "overall is 'FAIL'")
        prov, auto, qa = self.fixtures()
        auto["overall"] = "FAIL"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="afail"), "automated: overall is 'FAIL'")
        prov, auto, qa = self.fixtures()
        qa["criteria"]["Q7_no_text_marks_or_annotation"]["result"] = "FAIL"      # overall still claims PASS
        self.assert_blocked(self.run_gate(prov, auto, qa, name="liar"), "Q7_no_text_marks_or_annotation", "contradicts")
        prov, auto, qa = self.fixtures()
        auto["checks"]["text"]["status"] = "NOT_RUN"                              # edited record: overall PASS but a check did not run
        self.assert_blocked(self.run_gate(prov, auto, qa, name="edited"), "checks.text.status")

    def test_10c_reviewer_must_differ_from_producer(self):
        """reviewer_id == producer_id (also differing in case/whitespace) -> exit 1; QA record's producer_id must agree"""
        for reviewer in ("producer-agent-a", "  Producer-Agent-A "):
            prov, auto, qa = self.fixtures()
            qa["reviewer_id"] = reviewer
            self.assert_blocked(self.run_gate(prov, auto, qa, name="same"), "reviewer_id equals the producer_id")
        prov, auto, qa = self.fixtures()
        del qa["reviewer_id"]
        self.assert_blocked(self.run_gate(prov, auto, qa, name="none"), "reviewer_id missing")
        prov, auto, qa = self.fixtures()
        qa["producer_id"] = "someone-else"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="mismatch"), "producer_id differs")

    def test_10d_sha_mismatch_exits_one(self):
        """a hash that does not match the image in provenance, automated or visual QA -> exit 1"""
        for record_name, field in (("prov", "sha256"), ("auto", "candidate_sha256"), ("qa", "candidate_sha256")):
            prov, auto, qa = self.fixtures()
            {"prov": prov, "auto": auto, "qa": qa}[record_name][field] = "0" * 64
            reasons = self.run_gate(prov, auto, qa, name=f"sha-{record_name}")
            self.assert_blocked(reasons, {"prov": "provenance: sha256", "auto": "automated: candidate_sha256", "qa": "visual_qa: candidate_sha256"}[record_name])
        prov, auto, qa = self.fixtures()                                          # the image changed after review
        other = synthetic(self.tmp / "other.png", (800, 600), seed=12)
        self.assert_blocked(self.run_gate(prov, auto, qa, image=other, name="swap"), "provenance: sha256", "automated: candidate_sha256", "visual_qa: candidate_sha256")

    def test_10e_provenance_requirements(self):
        """missing keys, bad medium, generator gaps, wrong pixels or scene hash, bad timestamp -> every reason is listed"""
        prov, auto, qa = self.fixtures()
        for key in ("scene_brief_sha256", "identity_profile", "producer_id"):
            del prov[key]
        del prov["generator"]["model_sha256"]
        prov["medium"] = "stock_photograph"
        prov["pixels"] = [1536, 1024]
        prov["created_utc"] = "yesterday"
        reasons = self.run_gate(prov, auto, qa, name="bad-prov")
        self.assert_blocked(reasons, "missing required keys: scene_brief_sha256, identity_profile, producer_id", "generator lacks model_sha256",
                            "medium 'stock_photograph'", "do not match the image (800x600)", "created_utc")
        prov, auto, qa = self.fixtures()
        prov["scene_brief_sha256"] = "1" * 64
        prov["generator"]["workflow_sha256"] = "not-a-hash"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="scene"), "scene_brief_sha256 does not match", "workflow_sha256 is not a sha256")
        prov, auto, qa = self.fixtures()
        prov["scene_brief"] = "missing-scene.json"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="noscene"), "scene_brief missing-scene.json not found")
        prov, auto, qa = self.fixtures()
        prov["medium"] = "original_photograph"
        self.assertEqual(self.run_gate(prov, auto, qa, name="photo"), [])
        prov, auto, qa = self.fixtures()                      # generate.py writes the scene brief as a repo-relative path
        prov["scene_brief"] = "project/publication/rejected/README.md"
        prov["scene_brief_sha256"] = controls.sha256_file(REPO / prov["scene_brief"])
        self.assertEqual(self.run_gate(prov, auto, qa, name="repo-relative"), [])
        prov["scene_brief_sha256"] = "2" * 64
        self.assert_blocked(self.run_gate(prov, auto, qa, name="repo-relative-bad"), "scene_brief_sha256 does not match")

    def test_10l_automated_record_must_carry_every_check(self):
        """an automated record reduced to {sha, overall: PASS} cannot stand in for the registry, text and resolution checks"""
        prov, auto, qa = self.fixtures()
        del auto["checks"]
        self.assert_blocked(self.run_gate(prov, auto, qa, name="nochecks"), "checks.text.status", "checks.resolution.status")
        prov, auto, qa = self.fixtures()
        auto["checks"]["text"]["status"] = "NOT_RUN"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="textnotrun"), "checks.text.status is 'NOT_RUN'")

    def test_10m_gate_enforces_the_scene_brief_print_minimum(self):
        """placement.min_pixels in the scene brief is enforced by the gate, whatever flags screen.py was given"""
        prov, auto, qa = self.fixtures()
        for name, need, admitted in (("big", [1500, 1000], False), ("fits", [800, 600], True)):
            scene = self.tmp / f"scene-{name}.json"
            scene.write_text(json.dumps({"scene_id": "Z99-S02", "placement": {"width_in": 2.6, "min_ppi": 300, "min_pixels": need}}))
            prov["scene_brief"], prov["scene_brief_sha256"] = scene.name, controls.sha256_file(scene)
            reasons = self.run_gate(prov, auto, qa, name=f"scale-{name}")
            if admitted:
                self.assertEqual(reasons, [])
            else:
                self.assert_blocked(reasons, "below the scene brief's print minimum 1500x1000")

    def test_10f_input_images_must_be_empty_or_tracked_repo_assets_that_are_not_rejected(self):
        """external URLs, untracked files and rejected assets as input images -> exit 1; a tracked unrelated asset is allowed"""
        prov, auto, qa = self.fixtures()
        prov["input_images"] = ["pilot/assets/fire-lay.jpg"]
        self.assertEqual(self.run_gate(prov, auto, qa, name="inp-ok"), [])
        for bad, fragment in ((["https://example.org/a.png"], "not a repository file path"),
                              (["project/publication/chapters/Z04-water/assets/cloth.jpg"], "is a rejected asset"),
                              ([{"path": "pilot/assets/fire-lay.jpg", "sha256": "0" * 64}], "sha256 differs"),
                              (["../outside.png"], "not an existing file inside the repository"),
                              (["pilot/assets/does-not-exist.jpg"], "not an existing file"),
                              ("not-a-list", "must be a list")):
            prov["input_images"] = bad
            self.assert_blocked(self.run_gate(prov, auto, qa, name="inp-bad"), fragment)

    def test_10f2_untracked_input_image_is_refused(self):
        """an input image that exists but is not tracked by git (a local download, say) -> exit 1 (scratch git repository)"""
        if shutil.which("git") is None:
            self.skipTest("SKIP: git is not installed; tracked-file checking needs it")
        repo = self.tmp / "scratch-repo"
        repo.mkdir()
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        synthetic(repo / "tracked.png", (320, 240), seed=31)
        synthetic(repo / "untracked.png", (320, 240), seed=32)
        subprocess.run(["git", "-C", str(repo), "add", "tracked.png"], check=True)
        prov, auto, qa = self.fixtures()
        prov["input_images"] = ["tracked.png"]
        self.assertEqual(self.run_gate(prov, auto, qa, root=repo, name="scratch-ok"), [])
        prov["input_images"] = ["untracked.png"]
        self.assert_blocked(self.run_gate(prov, auto, qa, root=repo, name="scratch-untracked"),
                            "input image untracked.png is not a tracked repository asset")

    def test_10g_gate_rechecks_the_registry_itself(self):
        """forged 'all PASS' records cannot admit a rejected asset: the gate re-runs the registry screen"""
        forged = self.tmp / "forged.png"
        Image.fromarray(controls.load_rgb(A / "cloth.jpg")).save(forged)         # re-containered copy of the rejected v1 photograph
        sha = controls.sha256_file(forged)
        prov, auto, qa = self.fixtures()
        prov["sha256"], prov["pixels"] = sha, [1048, 745]
        auto["candidate_sha256"] = qa["candidate_sha256"] = sha
        reasons = self.run_gate(prov, auto, qa, image=forged, name="forged")
        self.assert_blocked(reasons, "registry: the image matches rejected asset RJ-Z04-001", "exact_pixels")
        reasons = self.run_gate(prov, auto, qa, image=forged, registry=controls.DEFAULT_REGISTRY, name="forged-full")
        self.assert_blocked(reasons, "registry: the image matches rejected asset RJ-Z04-001")

    def test_10h_screen_output_feeds_the_gate_and_text_not_run_blocks_it(self):
        """screen.py's automated record is admissible; a text screen that did not run makes it INCOMPLETE and blocks the gate"""
        prov, _, qa = self.fixtures()
        prov_path = self.tmp / "e2e.prov.json"
        prov_path.write_text(json.dumps(prov))
        for status, blocked in (("PASS", False), ("NOT_RUN", True)):
            auto = screen.screen_image(self.image, self.registry, prov_path, 800, 600,
                                       text_check=lambda p, s=status: {"status": s, "reason": "no ocr", "detections": []})
            reasons = self.run_gate(prov, auto, qa, name=f"e2e-{status}")
            self.assertEqual(bool(reasons), blocked, reasons)
            if blocked:
                self.assertEqual(auto["overall"], "INCOMPLETE")
                self.assert_blocked(reasons, "automated: overall is 'INCOMPLETE'")

    def test_10i_visual_qa_criteria_need_every_key_with_evidence(self):
        """a missing criterion, empty evidence or a non-PASS overall -> exit 1; list-form criteria are accepted"""
        prov, auto, qa = self.fixtures()
        del qa["criteria"]["Q9_print_scale"]
        qa["criteria"]["Q1_distinct_from_rejected"]["evidence"] = "   "
        qa["criteria"]["Q2_photographic_realism"]["result"] = "pass "
        self.assert_blocked(self.run_gate(prov, auto, qa, name="crit"), "criterion Q9_print_scale missing", "Q1_distinct_from_rejected has no evidence")
        prov, auto, qa = self.fixtures()
        qa["overall"] = "PENDING"
        self.assert_blocked(self.run_gate(prov, auto, qa, name="pending"), "overall is 'PENDING'")
        prov, auto, qa = self.fixtures()
        qa["criteria"] = [{"id": k, **v} for k, v in qa["criteria"].items()]
        self.assertEqual(self.run_gate(prov, auto, qa, name="list"), [])

    def cli(self, prov, auto, qa, name):
        """Run gate.py as a command (trimmed registry for speed); returns (exit code, stdout)."""
        paths = []
        for suffix, data in (("prov", prov), ("auto", auto), ("qa", qa)):
            paths.append(self.tmp / f"{name}.{suffix}.json")
            paths[-1].write_text(json.dumps(data))
        done = subprocess.run([sys.executable, str(HERE / "gate.py"), "--image", str(self.image), "--registry", str(self.registry),
                               "--provenance", str(paths[0]), "--automated", str(paths[1]), "--visual-qa", str(paths[2])],
                              capture_output=True, text=True)
        return done.returncode, done.stdout

    def test_10k_command_exit_codes_for_the_required_cases(self):
        """as a command: all good -> 0; visual FAIL, automated FAIL, reviewer == producer, sha mismatch -> 1, reasons listed"""
        code, out = self.cli(*self.fixtures(), "cmd-good")
        self.assertEqual((code, out.strip()), (0, "GATE PASS  candidate.png  (0 reasons)"))

        prov, auto, qa = self.fixtures()                                         # automated PASS, visual FAIL
        qa["overall"], qa["criteria"]["Q8_people_and_hands"]["result"] = "FAIL", "FAIL"
        code, out = self.cli(prov, auto, qa, "cmd-visual-fail")
        self.assertEqual(code, 1)
        self.assertIn("FAIL  visual_qa: overall is 'FAIL', not PASS", out)
        self.assertIn("FAIL  visual_qa: criterion Q8_people_and_hands result is 'FAIL', not PASS", out)

        prov, auto, qa = self.fixtures()                                         # visual PASS, automated FAIL
        auto["overall"] = "FAIL"
        code, out = self.cli(prov, auto, qa, "cmd-automated-fail")
        self.assertEqual(code, 1)
        self.assertIn("FAIL  automated: overall is 'FAIL', not PASS", out)

        prov, auto, qa = self.fixtures()
        qa["reviewer_id"] = prov["producer_id"]
        code, out = self.cli(prov, auto, qa, "cmd-same-person")
        self.assertEqual(code, 1)
        self.assertIn("reviewer_id equals the producer_id", out)

        prov, auto, qa = self.fixtures()
        auto["candidate_sha256"] = "f" * 64
        code, out = self.cli(prov, auto, qa, "cmd-sha")
        self.assertEqual(code, 1)
        self.assertIn("FAIL  automated: candidate_sha256 does not match the image file", out)

        prov, auto, qa = self.fixtures()                                         # every problem at once: every reason is listed
        qa["overall"], qa["reviewer_id"], auto["overall"], prov["sha256"] = "FAIL", prov["producer_id"], "INCOMPLETE", "0" * 64
        code, out = self.cli(prov, auto, qa, "cmd-everything")
        self.assertEqual(code, 1)
        for fragment in ("visual_qa: overall", "reviewer_id equals", "automated: overall", "provenance: sha256"):
            self.assertIn(fragment, out)
        self.assertTrue(out.strip().endswith("reasons)"))

    def test_10j_cli_exit_codes_and_unreadable_records(self):
        """the CLI exits 1 and lists every reason when records are missing or malformed"""
        prov, auto, qa = self.fixtures()
        for suffix, data in (("prov", prov), ("auto", auto)):
            (self.tmp / f"bad.{suffix}.json").write_text(json.dumps(data))
        (self.tmp / "bad.qa.json").write_text("{broken")
        done = subprocess.run([sys.executable, str(HERE / "gate.py"), "--image", str(self.image), "--registry", str(self.registry),
                               "--provenance", str(self.tmp / "bad.prov.json"), "--automated", str(self.tmp / "bad.auto.json"),
                               "--visual-qa", str(self.tmp / "bad.qa.json")], capture_output=True, text=True)
        self.assertEqual(done.returncode, 1)
        self.assertIn("visual_qa: cannot read", done.stdout)
        self.assertIn("GATE FAIL", done.stdout)
        self.assertEqual(gate.run_gate(self.tmp / "nope.png", self.tmp / "a", self.tmp / "b", self.tmp / "c"), [f"image: {self.tmp / 'nope.png'} not found"])

    def test_10l_v2_scored_noncompensatory_gate(self):
        """v2.0 8-criterion 0-5 gate enforces every mandatory minimum without compensation, critical defects, 1:1 inspection, disclaimer and owner approval"""
        prov, auto, _ = self.fixtures()
        qa_v2 = {
            "gate_version": "2.0.0",
            "candidate_sha256": prov["sha256"],
            "reviewer_id": "independent-qa-v2",
            "producer_id": prov["producer_id"],
            "full_resolution_inspected": True,
            "specialist_verification_disclaimer": True,
            "owner_approval_status": "APPROVED",
            "unresolved_critical_defects": [],
            "scored_criteria": {
                k: {"score": 5, "evidence": f"Verified {k} at full resolution."}
                for k in gate.V2_MIN_SCORES
            },
            "overall": "PASS",
        }
        self.assertEqual(self.run_gate(prov, auto, qa_v2, name="v2-pass"), [])

        # High aggregate score (39/40) cannot compensate for equipment_authenticity=4 (<5)
        bad_equip = copy.deepcopy(qa_v2)
        bad_equip["scored_criteria"]["equipment_authenticity"]["score"] = 4
        self.assert_blocked(self.run_gate(prov, auto, bad_equip, name="v2-equip4"),
                            "equipment_authenticity score 4 is below mandatory minimum 5",
                            "overall PASS contradicts failed mandatory v2 criteria")

        # Pending owner approval blocks publication admission
        pending = copy.deepcopy(qa_v2)
        pending["owner_approval_status"] = "PENDING"
        self.assert_blocked(self.run_gate(prov, auto, pending, name="v2-owner-pending"),
                            "owner_approval_status is 'PENDING', not APPROVED")

        # Unresolved critical defect or missing disclaimer blocks admission
        defect = copy.deepcopy(qa_v2)
        defect["unresolved_critical_defects"] = ["cloth unsecured around rim"]
        defect["specialist_verification_disclaimer"] = False
        self.assert_blocked(self.run_gate(prov, auto, defect, name="v2-defect"),
                            "1 unresolved critical technical or safety defect",
                            "specialist_verification_disclaimer must be true")


# ---------------------------------------------------------------------------------------------
# register_rejected.py
# ---------------------------------------------------------------------------------------------

class RegisterRejected(WithTemp):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp(dir=self.tmp))
        self.registry = self.root / "rejected" / "REJECTED_ASSETS.json"
        self.image = synthetic(self.root / "img_a.png", (640, 480), seed=21)
        self.credit = {"creator": "Test Creator", "licence": "CC BY-SA 3.0", "source_url": "https://example.org/a"}
        self.spec = {"asset_id": "RJ-TEST-001", "status": "QA_REJECTED", "rejection_scope": "explicit", "chapter": "Z99",
                     "decision_ref": "unit test", "rejected_on": "2026-12-05", "reason": "test reason", "reason_basis": "visible_defect",
                     "source_identifiers": ["test-id-1"], "credit": self.credit,
                     "files": [{"path": "img_a.png", "custody": "repo", "role": "source"}]}

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def run_register(self, spec, *extra):
        path = self.root / "spec.json"
        path.write_text(json.dumps(spec))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = register_rejected.main([str(path), "--registry", str(self.registry), "--root", str(self.root), *extra])
        return code, out.getvalue(), err.getvalue()

    def snapshot(self):
        return {str(p.relative_to(self.root)): p.read_bytes() for p in sorted((self.root / "rejected").rglob("*")) if p.is_file()}

    def test_registers_fingerprints_thumbnail_and_credit_then_catches_a_renamed_copy(self):
        """new entry -> registry + npz + 512 px thumbnail; re-running changes nothing; a renamed copy is then caught"""
        code, out, err = self.run_register(self.spec)
        self.assertEqual(code, 0, err)
        registry = controls.load_registry(self.registry, root=self.root)
        record_ = registry["entries"][0]["files"][0]
        self.assertEqual(record_["credit"], self.credit)
        self.assertEqual(record_["sha256"], controls.sha256_file(self.image))
        self.assertTrue((self.root / record_["features"]).is_file() and (self.root / record_["thumb"]).is_file())
        before = self.snapshot()
        code, out, err = self.run_register(self.spec)
        self.assertEqual((code, self.snapshot()), (0, before))
        self.assertIn("registry unchanged", out)
        renamed = self.root / "new-name.png"
        shutil.copy(self.image, renamed)
        self.assertEqual(controls.check_candidate(renamed, registry)["status"], "FAIL")

    def test_changed_sha_is_refused_unless_forced(self):
        """a file record whose sha256 changed is not overwritten without --force"""
        self.assertEqual(self.run_register(self.spec)[0], 0)
        before = self.snapshot()
        synthetic(self.image, (640, 480), seed=22)
        code, out, err = self.run_register(self.spec)
        self.assertEqual((code, self.snapshot()), (2, before))
        self.assertIn("refusing to overwrite", err)
        self.assertEqual(self.run_register(self.spec, "--force")[0], 0)
        self.assertEqual(controls.load_registry(self.registry, root=self.root)["entries"][0]["files"][0]["sha256"], controls.sha256_file(self.image))

    def test_declared_sha_credit_and_schema_are_enforced_and_nothing_is_written_on_failure(self):
        """wrong declared sha256, missing credit, bad enum or a missing file -> exit 2 and no files written"""
        wrong = copy.deepcopy(self.spec)
        wrong["files"][0]["sha256"] = "0" * 64
        no_credit = copy.deepcopy(self.spec)
        del no_credit["credit"]
        bad_enum = {**copy.deepcopy(self.spec), "status": "BOGUS"}
        missing = copy.deepcopy(self.spec)
        missing["files"][0]["path"] = "nope.png"
        for spec, fragment in ((wrong, "differs from the declared"), (no_credit, "lacks 'credit'"), (bad_enum, "status"), (missing, "file not found")):
            code, out, err = self.run_register(spec)
            self.assertEqual(code, 2, err)
            self.assertIn(fragment, err)
            self.assertFalse(self.registry.exists() or (self.root / "rejected" / "thumbs").exists())

    def test_updates_merge_instead_of_dropping_and_missing_files_keep_their_record(self):
        """identifiers are unioned, files merge by path, and a file absent on this machine keeps its stored fingerprint"""
        self.assertEqual(self.run_register(self.spec)[0], 0)
        second = synthetic(self.root / "img_b.png", (640, 480), seed=23)
        update = {"asset_id": "RJ-TEST-001", "source_identifiers": ["test-id-2"], "reason": "revised reason",
                  "files": [{"path": "img_b.png", "custody": "repo", "role": "derivative"}]}
        self.assertEqual(self.run_register({**update, "credit": self.credit})[0], 0)
        entry = controls.load_registry(self.registry, root=self.root)["entries"][0]
        self.assertEqual(entry["source_identifiers"], ["test-id-1", "test-id-2"])
        self.assertEqual((entry["reason"], entry["status"]), ("revised reason", "QA_REJECTED"))
        self.assertEqual([f["path"] for f in entry["files"]], ["img_a.png", "img_b.png"])
        sha_a = entry["files"][0]["sha256"]
        self.image.unlink()                                         # the original is no longer on this machine
        code, out, err = self.run_register(self.spec)
        self.assertEqual(code, 0, err)
        self.assertIn("kept (file not present", out)
        kept = controls.load_registry(self.registry, root=self.root)["entries"][0]["files"][0]
        self.assertEqual(kept["sha256"], sha_a)
        self.assertEqual(controls.check_candidate(second, controls.load_registry(self.registry, root=self.root))["status"], "FAIL")

    def test_release_pdf_images_can_be_registered_from_a_pdf(self):
        """extract_pdf registers an image embedded in a PDF (fingerprints and thumbnail only)"""
        try:
            import fitz
        except ImportError:
            self.skipTest("SKIP: PyMuPDF is not installed")
        pdf = self.root / "release.pdf"
        document = fitz.open()
        page = document.new_page()
        page.insert_image(fitz.Rect(20, 20, 300, 240), filename=str(self.image))
        document.save(pdf)
        embedded = document.extract_image(page.get_images(full=True)[0][0])["image"]
        document.close()
        spec = copy.deepcopy(self.spec)
        spec["files"] = [{"path": "https://example.org/release.pdf#page=1", "custody": "release_asset", "role": "source", "label": "p1",
                          "extract_pdf": {"pdf": str(pdf), "page": 1, "image": 0, "expect_sha256_prefix": hashlib.sha256(embedded).hexdigest()[:16]}}]
        self.assertEqual(self.run_register(spec)[0], 0)
        record_ = controls.load_registry(self.registry, root=self.root)["entries"][0]["files"][0]
        self.assertEqual((record_["custody"], record_["sha256"]), ("release_asset", hashlib.sha256(embedded).hexdigest()))
        spec["files"][0]["extract_pdf"]["expect_sha256_prefix"] = "0" * 16
        self.assertEqual(self.run_register(spec, "--force")[0], 2)


def tearDownModule():
    """Calibration report: positives (must be caught) against true negatives (must pass)."""
    groups = (("tp_real", "real v2 replays (must FAIL)"), ("tp_edit", "generated crop / annotate / rotate edits (must FAIL)"),
              ("photometric", "re-encode / mirror / gray / recolor / enlarge (must FAIL)"), ("tn", "unrelated images (must PASS)"))
    lines = ["", "[CAL] ===== calibration: SIFT good / RANSAC inliers / inlier ratio and smallest perceptual Hamming ====="]
    lines.append(f"[CAL] thresholds: perceptual Hamming <= {controls.PERCEPTUAL_MAX_HAMMING} of 64 (dHash/pHash, plain and mirrored); "
                 f"SIFT inliers >= {controls.SIFT_MIN_INLIERS} and inlier ratio >= {controls.SIFT_MIN_RATIO} (Lowe {controls.LOWE_RATIO})")
    for kind, title in groups:
        if CAL[kind]:
            lines.append(f"[CAL] -- {title}: n={len(CAL[kind])}")
            for row in sorted(CAL[kind], key=lambda r: (-r["inliers"], r["label"])):
                lines.append(f"[CAL]    {row['label']:<58} good={row['good']:<4} inliers={row['inliers']:<4} "
                             f"ratio={row['ratio']:<6} min_hamming={row['hamming']}")
    for note in CAL["notes"]:
        lines.append(f"[CAL] -- {note}")
    inliers = {kind: [r["inliers"] for r in CAL[kind]] for kind in CAL if kind != "notes"}
    hamming = {kind: [r["hamming"] for r in CAL[kind]] for kind in CAL if kind != "notes"}
    lines.append("[CAL] ----- margins -----")
    if inliers["tp_real"]:
        lines.append(f"[CAL] real v2 replays      n={len(inliers['tp_real']):<3} SIFT inliers min={min(inliers['tp_real'])} "
                     f"max={max(inliers['tp_real'])} (their perceptual Hamming is {min(hamming['tp_real'])}-{max(hamming['tp_real'])}: "
                     "hashes alone do not catch a crop, SIFT does)")
    if inliers["tp_edit"]:
        lines.append(f"[CAL] generated edits      n={len(inliers['tp_edit']):<3} SIFT inliers min={min(inliers['tp_edit'])} "
                     f"median={statistics.median(inliers['tp_edit'])}")
    if hamming["photometric"]:
        lines.append(f"[CAL] photometric edits    n={len(hamming['photometric']):<3} min Hamming: max={max(hamming['photometric'])}")
    if inliers["tn"]:
        tn_max, tn_min_h = max(inliers["tn"]), min(hamming["tn"])
        lines.append(f"[CAL] true negatives       n={len(inliers['tn']):<3} SIFT inliers max={tn_max}; min Hamming={tn_min_h}")
        if inliers["tp_real"]:
            lines.append(f"[CAL] SIFT margin:    TN max {tn_max} < threshold {controls.SIFT_MIN_INLIERS} < weakest real replay "
                         f"{min(inliers['tp_real'])} and weakest generated edit {min(inliers['tp_edit'] or [0])}")
        if hamming["photometric"]:
            lines.append(f"[CAL] Hamming margin: photometric max {max(hamming['photometric'])} <= threshold "
                         f"{controls.PERCEPTUAL_MAX_HAMMING} < TN min {tn_min_h}")
    print("\n".join(lines), flush=True)



class PublicRecordPrivacy(unittest.TestCase):
    """The registry and automated records are committed to a public repository: no local paths."""

    def test_registry_refuses_absolute_local_paths(self):
        live = controls.load_registry()
        for bad in ("/tmp/scratch/cand.png", "/home/someone/a.jpg", "~/a.jpg", "C:\\Users\\a.jpg", "\\\\host\\share\\a.jpg"):
            reg = copy.deepcopy(live)
            reg["entries"][0]["files"][0]["path"] = bad
            self.assertTrue(any("absolute local path" in p for p in controls.validate_registry(reg)), bad)
        for good in ("project/publication/x.jpg", "https://example.org/a.pdf#page=2", "cand.png"):
            reg = copy.deepcopy(live)
            reg["entries"][0]["files"][0]["path"] = good
            self.assertFalse(any("absolute local path" in p for p in controls.validate_registry(reg)), good)

    def test_registration_never_records_a_path_outside_the_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "qa-rejected-candidate.png"
            Image.new("RGB", (64, 48), (90, 120, 80)).save(src)
            spec = {"path": str(src), "custody": "local_untracked", "role": "source",
                    "credit": {"creator": "Project-generated", "licence": "Project original", "source_url": "n/a"}}
            staged = register_rejected.stage_file("RJ-TEST-001", spec, controls.REPO_ROOT, Path(tmp) / "out", None, False, tmp)
            self.assertEqual(staged["record"]["path"], "qa-rejected-candidate.png")

    def test_screen_records_repo_relative_or_bare_names(self):
        self.assertEqual(screen.display_path(Path(tempfile.gettempdir()) / "cand.png"), "cand.png")
        self.assertEqual(screen.display_path(controls.DEFAULT_REGISTRY), "project/publication/rejected/REJECTED_ASSETS.json")


if __name__ == "__main__":
    unittest.main()
