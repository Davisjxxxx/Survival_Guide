"""Re-verify every promoted asset: gate conditions plus a fresh rejected-asset screen.

Each folder under project/publication/assets/ holds an ASSET.json manifest naming its image,
provenance, automated screen and visual QA records. The gate must pass, and the image must
still clear the current registry, so a later rejection that matches a promoted asset fails CI.

    python project/publication/pipeline/verify_assets.py
"""

import json
import subprocess
import sys
from pathlib import Path

PIPELINE = Path(__file__).resolve().parent
ASSETS = PIPELINE.parent / "assets"
REGISTRY = PIPELINE.parent / "rejected" / "REJECTED_ASSETS.json"
REQUIRED = ("scene_id", "status", "image", "provenance", "automated", "visual_qa")

sys.path.insert(0, str(PIPELINE))
from controls import check_candidate, load_registry  # noqa: E402


NON_PROMOTED_AUDIT_STATUSES = {
    "OWNER_REJECTED",
    "VISUAL_CORRECTIVE_ACTION_AWAITING_OWNER_ACCEPTANCE",
}


def verify(manifest_path, registry):
    folder = manifest_path.parent
    manifest = json.loads(manifest_path.read_text())
    problems = [f"manifest missing {key}" for key in REQUIRED if key not in manifest]
    if problems:
        return problems
    if manifest.get("status") in NON_PROMOTED_AUDIT_STATUSES:
        # Preserved rejected asset audit check: confirm the preserved rejected image IS blocked by the registry
        # and is NOT promoted to chapter use.
        if manifest.get("promoted") is True:
            problems.append(f"non-promoted audit asset has promoted=true ({manifest['status']})")
        rejected_file = folder / manifest["image"]
        if not rejected_file.is_file():
            problems.append(f"preserved rejected asset missing on disk: {manifest['image']}")
        else:
            screen = check_candidate(str(rejected_file), registry)
            if screen["status"] != "FAIL":
                problems.append("preserved rejected asset is not blocked by REJECTED_ASSETS.json")
        return problems
    gate = subprocess.run(
        [sys.executable, str(PIPELINE / "gate.py"),
         "--image", str(folder / manifest["image"]),
         "--provenance", str(folder / manifest["provenance"]),
         "--automated", str(folder / manifest["automated"]),
         "--visual-qa", str(folder / manifest["visual_qa"])],
        capture_output=True, text=True)
    if gate.returncode != 0:
        problems.append("gate failed: " + (gate.stdout + gate.stderr).strip().replace("\n", " | "))
    provenance = json.loads((folder / manifest["provenance"]).read_text())
    screen = check_candidate(str(folder / manifest["image"]), registry, provenance)
    if screen["status"] != "PASS":
        problems.append(f"registry screen {screen['status']}: {json.dumps(screen.get('matches'))[:400]}")
    return problems


def main():
    manifests = sorted(ASSETS.glob("*/ASSET.json"))
    if not manifests:
        print("No promoted assets.")
        return 0
    registry = load_registry(str(REGISTRY))
    failed = 0
    for manifest in manifests:
        problems = verify(manifest, registry)
        name = manifest.parent.name
        if problems:
            failed += 1
            print(f"FAIL {name}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"PASS {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
