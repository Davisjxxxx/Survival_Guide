"""Automated screen of one candidate image: rejected-asset registry, embedded text, resolution.

    python screen.py IMAGE --registry REJECTED_ASSETS.json [--provenance PROVENANCE.json]
                     [--min-width N --min-height N] --out automated.json

Writes the automated record that gate.py consumes: the candidate sha256, each check's status and
details, and ``overall``:

  PASS        registry PASS, text PASS or WARN (WARN detections are listed for the human reviewer),
              resolution PASS
  FAIL        any check failed
  INCOMPLETE  a check could not run (text NOT_RUN, unreadable registry); never a pass

Embedded metadata keys (PNG text chunks, EXIF, TIFF tags, ...) are recorded for information only.
The exit code is 0 only for PASS. Automated PASS never overrides the independent visual QA record.
"""

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

from PIL import ExifTags, Image, TiffTags

import controls


def display_path(path):
    """Repository-relative path inside the checkout, else the bare file name: records are public."""
    resolved = Path(path).resolve()
    try:
        return resolved.relative_to(controls.REPO_ROOT.resolve()).as_posix()
    except ValueError:
        return resolved.name


def metadata_keys(path):
    """Names of embedded metadata fields; presence is informational, values are not recorded."""
    keys = set()
    try:
        with Image.open(path) as im:
            keys |= {str(k) for k in im.info}
            keys |= {f"exif:{ExifTags.TAGS.get(k, k)}" for k in im.getexif()}
            keys |= {f"tiff:{TiffTags.lookup(k).name}" for k in getattr(im, "tag_v2", {})}
    except Exception:
        pass
    return sorted(keys)


def resolution_check(image, min_width=0, min_height=0):
    try:
        height, width = controls.load_rgb(image).shape[:2]
    except Exception as exc:
        return {"status": "FAIL", "problems": [f"cannot decode image: {exc}"]}
    problems = [f"{name} {value} < required {need}"
                for name, value, need in (("width", width, min_width), ("height", height, min_height)) if value < need]
    result = {"status": "FAIL" if problems else "PASS", "size": [width, height],
              "min_width": min_width or None, "min_height": min_height or None, "problems": problems}
    if not (min_width or min_height):
        result["note"] = "no minimum dimensions supplied; resolution is not constrained"
    return result


def registry_check(image, registry_path, provenance):
    try:
        registry = controls.load_registry(registry_path)
        found = controls.check_candidate(image, registry, provenance)
    except Exception as exc:
        return {"status": "ERROR", "reason": f"{type(exc).__name__}: {exc}"}
    return {"status": found["status"], "matches": found["matches"], "closest": found["closest"],
            "thresholds": found["thresholds"], "files_checked": found["files_checked"],
            "registry": {"path": display_path(registry_path), "sha256": controls.sha256_file(registry_path),
                         "version": found["registry_version"], "entries": len(registry["entries"])}}


def overall_status(registry, text, resolution):
    if "FAIL" in (registry, text, resolution):
        return "FAIL"
    if registry == "PASS" and resolution == "PASS" and text in ("PASS", "WARN"):
        return "PASS"
    return "INCOMPLETE"


def screen_image(image, registry_path=controls.DEFAULT_REGISTRY, provenance_path=None,
                 min_width=0, min_height=0, text_check=None):
    """Run every automated check and return the automated record (see module docstring)."""
    provenance = json.loads(Path(provenance_path).read_text(encoding="utf-8")) if provenance_path else None
    checks = {
        "registry": registry_check(image, registry_path, provenance),
        "text": (text_check or controls.detect_text)(image),
        "resolution": resolution_check(image, min_width, min_height),
        "metadata": {"status": "INFO", "keys": metadata_keys(image),
                     "note": "embedded metadata presence is informational"},
    }
    return {
        "tool": "screen.py",
        "candidate": display_path(image),
        "candidate_sha256": controls.sha256_file(image),
        "screened_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "checks": checks,
        "overall": overall_status(checks["registry"]["status"], checks["text"]["status"], checks["resolution"]["status"]),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("image", type=Path)
    parser.add_argument("--registry", type=Path, default=controls.DEFAULT_REGISTRY)
    parser.add_argument("--provenance", type=Path)
    parser.add_argument("--min-width", type=int, default=0)
    parser.add_argument("--min-height", type=int, default=0)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    report = screen_image(args.image, args.registry, args.provenance, args.min_width, args.min_height)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    checks = report["checks"]
    print(f"{args.image.name}  sha256 {report['candidate_sha256'][:16]}  registry={checks['registry']['status']}  "
          f"text={checks['text']['status']}  resolution={checks['resolution']['status']}  OVERALL={report['overall']}")
    for match in checks["registry"].get("matches", []):
        print(f"  registry match {match['asset_id']}  {match['file']}  [{match['method']}]")
    if checks["text"]["status"] == "NOT_RUN":
        print(f"  text screen did not run: {checks['text']['reason']}")
    for item in checks["text"].get("detections", []):
        print(f"  text {item['severity']} {item['text']!r} conf {item['confidence']}")
    return 0 if report["overall"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
