"""Admission gate: exit 0 only when provenance, the automated screen and the independent visual QA all hold.

    python gate.py --image FILE --provenance PROVENANCE.json --automated AUTOMATED.json
                   --visual-qa VISUAL_QA.json [--registry REJECTED_ASSETS.json]

Every failing condition is listed; the exit code is 1 unless there is none.

  provenance  required keys and generator fields present; medium is original_generated_photorealistic or
              original_photograph; sha256 matches the image; pixels match the image; scene_brief_sha256
              matches the scene file on disk; input_images is empty or lists only tracked repository files
              that are not rejected assets; created_utc is a UTC timestamp.
  automated   candidate_sha256 matches and overall is PASS (its checks must agree). The gate also re-runs the
              registry check itself, so an edited automated record cannot admit a rejected asset.
  visual QA   candidate_sha256 matches; reviewer_id is present and differs from the producer_id; Q1-Q9 are all
              present, each PASS with non-empty evidence; overall is PASS.

Neither record can override the other: a visual FAIL blocks an automated PASS and the reverse.
"""

import argparse
import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

import controls

REQUIRED = ("asset_id", "candidate_id", "medium", "sha256", "pixels", "scene_brief", "scene_brief_sha256",
            "identity_profile", "generator", "prompt", "input_images", "producer_id", "created_utc")
GENERATOR = ("engine", "engine_version", "workflow_sha256", "model_file", "model_sha256", "model_licence",
             "seed", "steps", "sampler", "width", "height")
MEDIA = ("original_generated_photorealistic", "original_photograph")
QA_CRITERIA = ("Q1_distinct_from_rejected", "Q2_photographic_realism", "Q3_physical_accuracy",
               "Q4_instructional_clarity_without_annotation", "Q5_resource_doctrine", "Q6_regional_identity",
               "Q7_no_text_marks_or_annotation", "Q8_people_and_hands", "Q9_print_scale")
V2_MIN_SCORES = {
    "photographic_authenticity": 4,
    "equipment_authenticity": 5,
    "physical_feasibility": 5,
    "procedural_accuracy": 5,
    "instructional_clarity": 5,
    "wilderness_practicality": 4,
    "composition_and_legibility": 4,
    "publication_readiness": 4,
}
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def _has_text(value):
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple)):
        return any(_has_text(v) for v in value)
    if isinstance(value, dict):
        return any(_has_text(v) for v in value.values())
    return False


def _present(container, key):
    value = container.get(key) if isinstance(container, dict) else None
    return value is not None and not (isinstance(value, str) and not value.strip()) and value != {}


def _same_id(a, b):
    return str(a).strip().casefold() == str(b).strip().casefold()


def _load(path, label, reasons):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        reasons.append(f"{label}: cannot read {path}: {exc}")
        return None
    if not isinstance(data, dict):
        reasons.append(f"{label}: top level must be a JSON object")
        return None
    return data


def _pixels(value):
    if isinstance(value, (list, tuple)) and len(value) == 2 and all(isinstance(v, int) for v in value):
        return tuple(value)
    if isinstance(value, dict) and isinstance(value.get("width"), int) and isinstance(value.get("height"), int):
        return value["width"], value["height"]
    match = re.fullmatch(r"\s*(\d+)\s*[x×]\s*(\d+)\s*", value) if isinstance(value, str) else None
    return (int(match[1]), int(match[2])) if match else None


def _tracked(root, relative):
    try:
        done = subprocess.run(["git", "-C", str(root), "ls-files", "--error-unmatch", "--", relative],
                              capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.SubprocessError):
        return None
    return done.returncode == 0


def _check_input_images(items, root, registry, reasons):
    if not isinstance(items, list):
        reasons.append("provenance: input_images must be a list")
        return
    for item in items:
        spec = item if isinstance(item, dict) else {"path": item}
        name = spec.get("path")
        if not isinstance(name, str) or not name.strip() or "://" in name:
            reasons.append(f"provenance: input image {item!r} is not a repository file path")
            continue
        path = (root / name).resolve()
        if not path.is_relative_to(root.resolve()) or not path.is_file():
            reasons.append(f"provenance: input image {name} is not an existing file inside the repository")
            continue
        relative = path.relative_to(root.resolve()).as_posix()
        if _tracked(root, relative) is not True:
            reasons.append(f"provenance: input image {name} is not a tracked repository asset")
        if spec.get("sha256") and spec["sha256"] != controls.sha256_file(path):
            reasons.append(f"provenance: input image {name} sha256 differs from the recorded value")
        try:
            hits = controls.check_candidate(path, registry)["matches"] if registry else []
        except Exception as exc:
            reasons.append(f"provenance: input image {name} could not be screened: {exc}")
            continue
        for hit in hits[:3]:
            reasons.append(f"provenance: input image {name} is a rejected asset ({hit['asset_id']}, {hit['method']})")


def _check_print_scale(image, scene, reasons):
    """Enforce the scene brief's placement.min_pixels (300 ppi at the placed width) independently of screen.py flags."""
    try:
        need = _pixels(json.loads(scene.read_text(encoding="utf-8")).get("placement", {}).get("min_pixels"))
    except (ValueError, AttributeError, OSError):
        return
    if need is None:
        return
    try:
        height, width = controls.load_rgb(image).shape[:2]
    except Exception:
        return                                   # decoding failures are reported by the pixels check
    if width < need[0] or height < need[1]:
        reasons.append(f"provenance: image {width}x{height} is below the scene brief's print minimum {need[0]}x{need[1]}")


def check_provenance(image, prov, provenance_dir, root, registry, reasons):
    missing = [k for k in REQUIRED if k not in prov or (k != "input_images" and not _present(prov, k))]
    if missing:
        reasons.append("provenance: missing required keys: " + ", ".join(missing))
    generator = prov.get("generator")
    if generator is not None and not isinstance(generator, dict):
        reasons.append("provenance: generator must be an object")
    elif isinstance(generator, dict):
        absent = [k for k in GENERATOR if not _present(generator, k)]
        if absent:
            reasons.append("provenance: generator lacks " + ", ".join(absent))
        for key in ("workflow_sha256", "model_sha256"):
            if _present(generator, key) and not HEX64.match(str(generator[key])):
                reasons.append(f"provenance: generator.{key} is not a sha256 hex digest")
    if "medium" in prov and prov["medium"] not in MEDIA:
        reasons.append(f"provenance: medium {prov['medium']!r} is not one of {', '.join(MEDIA)}")
    if _present(prov, "sha256") and prov["sha256"] != controls.sha256_file(image):
        reasons.append("provenance: sha256 does not match the image file")
    if _present(prov, "pixels"):
        want = _pixels(prov["pixels"])
        try:
            height, width = controls.load_rgb(image).shape[:2]
        except Exception as exc:
            reasons.append(f"provenance: image cannot be decoded: {exc}")
        else:
            if want is None:
                reasons.append("provenance: pixels must be [width, height]")
            elif tuple(want) != (width, height):
                reasons.append(f"provenance: pixels {list(want)} do not match the image ({width}x{height})")
    if _present(prov, "scene_brief"):
        name = str(prov["scene_brief"])
        scene = next((p for p in (root / name, provenance_dir / name) if p.is_file()), None)
        if scene is None:
            reasons.append(f"provenance: scene_brief {name} not found on disk")
        elif not _present(prov, "scene_brief_sha256") or prov["scene_brief_sha256"] != controls.sha256_file(scene):
            reasons.append("provenance: scene_brief_sha256 does not match the scene file on disk")
        if scene is not None:
            _check_print_scale(image, scene, reasons)
    if "input_images" in prov:
        _check_input_images(prov["input_images"], root, registry, reasons)
    if _present(prov, "created_utc"):
        try:
            stamp = dt.datetime.fromisoformat(str(prov["created_utc"]).replace("Z", "+00:00"))
            if stamp.utcoffset() != dt.timedelta(0):
                raise ValueError("not UTC")
        except ValueError:
            reasons.append("provenance: created_utc must be an ISO 8601 UTC timestamp")


def check_automated(auto, sha, reasons):
    recorded = auto.get("candidate_sha256")
    if recorded is None and isinstance(auto.get("candidate"), dict):
        recorded = auto["candidate"].get("sha256")
    if recorded != sha:
        reasons.append("automated: candidate_sha256 does not match the image file")
    if auto.get("overall") != "PASS":
        reasons.append(f"automated: overall is {auto.get('overall')!r}, not PASS")
    allowed = {"registry": ("PASS",), "text": ("PASS", "WARN"), "resolution": ("PASS",)}
    for name, ok in allowed.items():
        status = ((auto.get("checks") or {}).get(name) or {}).get("status")
        if status not in ok:
            reasons.append(f"automated: checks.{name}.status is {status!r}, which is not admissible")


def check_visual_qa(qa, sha, producer, reasons):
    if qa.get("candidate_sha256") != sha:
        reasons.append("visual_qa: candidate_sha256 does not match the image file")
    reviewer = qa.get("reviewer_id")
    if not _has_text(reviewer):
        reasons.append("visual_qa: reviewer_id missing")
    elif producer and _same_id(reviewer, producer):
        reasons.append("visual_qa: reviewer_id equals the producer_id; the reviewer must be independent")
    recorded = qa.get("producer_id")                      # the QA record also names the producer
    if _has_text(recorded) and _has_text(reviewer) and _same_id(reviewer, recorded):
        reasons.append("visual_qa: reviewer_id equals the producer_id recorded in the QA record")
    if _has_text(recorded) and producer and not _same_id(recorded, producer):
        reasons.append("visual_qa: producer_id differs from the provenance producer_id")
    use_v2 = str(qa.get("gate_version", "")).startswith("2.") or "scored_criteria" in qa
    if use_v2:
        raw = qa.get("scored_criteria")
        raw = raw if isinstance(raw, dict) else {}
        failed = []
        for key, min_score in V2_MIN_SCORES.items():
            item = raw.get(key)
            if not isinstance(item, dict):
                reasons.append(f"visual_qa: v2 criterion {key} missing")
                failed.append(key)
                continue
            score = item.get("score")
            if isinstance(score, bool) or not isinstance(score, int) or not (0 <= score <= 5):
                reasons.append(f"visual_qa: v2 criterion {key} score {score!r} must be an integer 0..5")
                failed.append(key)
            elif score < min_score:
                reasons.append(f"visual_qa: v2 criterion {key} score {score} is below mandatory minimum {min_score} (non-compensatory)")
                failed.append(key)
            if not _has_text(item.get("evidence")):
                reasons.append(f"visual_qa: v2 criterion {key} has no written evidence")
        defects = qa.get("unresolved_critical_defects")
        if not isinstance(defects, list):
            reasons.append("visual_qa: unresolved_critical_defects must be a list")
        elif defects:
            reasons.append(f"visual_qa: {len(defects)} unresolved critical technical or safety defect(s) present")
        if qa.get("full_resolution_inspected") is not True:
            reasons.append("visual_qa: full_resolution_inspected must be true")
        if qa.get("specialist_verification_disclaimer") is not True:
            reasons.append("visual_qa: specialist_verification_disclaimer must be true (automated visual reasoning is not specialist verification)")
        owner_status = str(qa.get("owner_approval_status", "")).strip().upper()
        if owner_status != "APPROVED":
            reasons.append(f"visual_qa: owner_approval_status is {qa.get('owner_approval_status')!r}, not APPROVED")
        overall = str(qa.get("overall", "")).strip().upper()
        if overall != "PASS":
            reasons.append(f"visual_qa: overall is {qa.get('overall')!r}, not PASS")
        elif failed or (isinstance(defects, list) and defects):
            reasons.append("visual_qa: overall PASS contradicts failed mandatory v2 criteria or unresolved critical defects")
        return
    raw = qa.get("criteria")
    if isinstance(raw, list):
        raw = {str(i.get("id") or i.get("key") or i.get("criterion")): i for i in raw if isinstance(i, dict)}
    raw = raw if isinstance(raw, dict) else {}
    failed = []
    for key in QA_CRITERIA:
        item = raw.get(key, raw.get(key.split("_")[0]))
        if not isinstance(item, dict):
            reasons.append(f"visual_qa: criterion {key} missing")
            continue
        result = str(item.get("result", "")).strip().upper()
        if result != "PASS":
            failed.append(key)
            reasons.append(f"visual_qa: criterion {key} result is {item.get('result')!r}, not PASS")
        elif not _has_text(item.get("evidence")):
            reasons.append(f"visual_qa: criterion {key} has no evidence")
    overall = str(qa.get("overall", "")).strip().upper()
    if overall != "PASS":
        reasons.append(f"visual_qa: overall is {qa.get('overall')!r}, not PASS")
    elif failed:
        reasons.append("visual_qa: overall PASS contradicts failing criteria")


def run_gate(image, provenance_path, automated_path, visual_qa_path, registry_path=None, root=controls.REPO_ROOT):
    """Return the list of reasons the asset is not admitted (empty list: admitted)."""
    reasons, image, root = [], Path(image), Path(root)
    if not image.is_file():
        return [f"image: {image} not found"]
    sha = controls.sha256_file(image)
    prov = _load(provenance_path, "provenance", reasons)
    auto = _load(automated_path, "automated", reasons)
    qa = _load(visual_qa_path, "visual_qa", reasons)
    registry = None
    try:
        registry = controls.load_registry(registry_path or controls.DEFAULT_REGISTRY)
    except controls.RegistryError as exc:
        reasons.append(f"registry: {exc}")
    if prov is not None:
        check_provenance(image, prov, Path(provenance_path).resolve().parent, root, registry, reasons)
    if auto is not None:
        check_automated(auto, sha, reasons)
    if qa is not None:
        check_visual_qa(qa, sha, (prov or {}).get("producer_id"), reasons)
    if registry is not None:
        try:
            found = controls.check_candidate(image, registry, prov)
        except Exception as exc:
            reasons.append(f"registry: re-check failed: {type(exc).__name__}: {exc}")
        else:
            for match in found["matches"]:
                reasons.append(f"registry: the image matches rejected asset {match['asset_id']} "
                               f"({match['file']}) by {match['method']}")
    return reasons


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--image", type=Path, required=True)
    parser.add_argument("--provenance", type=Path, required=True)
    parser.add_argument("--automated", type=Path, required=True)
    parser.add_argument("--visual-qa", type=Path, required=True)
    parser.add_argument("--registry", type=Path, help="rejected-asset registry (default: the repository registry)")
    args = parser.parse_args(argv)
    reasons = run_gate(args.image, args.provenance, args.automated, args.visual_qa, args.registry)
    for reason in reasons:
        print(f"FAIL  {reason}")
    print(f"GATE {'FAIL' if reasons else 'PASS'}  {args.image.name}  ({len(reasons)} reason{'s' * (len(reasons) != 1)})")
    return 1 if reasons else 0


if __name__ == "__main__":
    sys.exit(main())
