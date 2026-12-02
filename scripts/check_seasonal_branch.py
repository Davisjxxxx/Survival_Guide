#!/usr/bin/env python3
"""Read-only installed-season validation. Does not build, fetch, edit, or publish."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

# Importing the existing validator must not create untracked __pycache__ files.
sys.dont_write_bytecode = True
from check_seasonal_allocation import verify_model

M22 = "eeeb79e5e1655808b4b5fe2443b9abccd8fb08c6"
SETUP = "6fa601ab83d61d52f72c93bec5208bf8c683ed1a"
TREE = "1283e3314cbf3c1349751a71f430a74e044a65c1"
PARENT = "a4d44d04963aab87c594ddfa7f81b53f49c0dc89"
REPAIR = "a9a1ae9de1ed110f87835a8199bc6fb362bcb9a7"
REVISED_SVG = "d314ac378e6a083cf57db570dcca57b8b3e9d07453a309eefbfc652c50f4bf0e"
REVISED_FILES = {"foundations/manuscripts/12-p11-z12-environments.cards", "foundations/manuscripts/16-p15-z15-disasters.cards"}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(root, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_NO_LAZY_FETCH="1")
    return subprocess.check_output(
        ["git", "--no-optional-locks", *args], cwd=root, env=env,
        stderr=subprocess.PIPE, timeout=30).decode().strip()

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    ap.add_argument("--edition", required=True, choices=["three_season", "winter"])
    ap.add_argument("--vehicle-revision", action="store_true")
    args = ap.parse_args()
    root = args.root.resolve()
    errors = []
    def check(ok, message):
        if not ok:
            errors.append(message)

    baseline = load(root / "project/seasonal/baseline.json")
    ownership = load(root / "project/seasonal/page-ownership.json")
    dependencies = load(root / "project/seasonal/page-dependencies.json")["dependencies"]
    editions = {k: load(root / "editions" / k.replace("_", "-") / "manifest.json")
                for k in ("three_season", "winter")}
    errors.extend(verify_model(ownership, editions, dependencies))
    check(baseline.get("approved_common_commit") == M22, "Incorrect M22 identity")
    check(baseline.get("expected_staged_tree") == TREE, "M22 tree record changed")
    check(baseline.get("parent_commit") == PARENT, "M22 parent record changed")
    for name, data in editions.items():
        check(data.get("common_commit") == M22, name + ": wrong common checkpoint")
        check(data.get("publication") == "HOLD", name + ": publication HOLD changed")
        check(data.get("status") == "PREPARED_MEMBERSHIP_NOT_BUILT",
              name + ": build state requires separate review")

    check(git(root, "rev-parse", M22 + "^{tree}") == TREE, "M22 tree mismatch")
    check(git(root, "rev-list", "--parents", "-n", "1", M22) == M22 + " " + PARENT,
          "M22 ancestry mismatch")
    check(git(root, "rev-parse", SETUP + "^{commit}") == SETUP, "Setup commit missing")
    if subprocess.run(["git", "merge-base", "--is-ancestor", SETUP, "HEAD"], cwd=root,
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False).returncode != 0:
        errors.append("Current HEAD is not a descendant of the approved setup commit")
    head = git(root, "rev-parse", "HEAD")
    check(not git(root, "status", "--porcelain=v1"), "Working tree is not clean")
    if args.vehicle_revision:
        check(subprocess.run(["git", "merge-base", "--is-ancestor", REPAIR, "HEAD"], cwd=root).returncode == 0, "Repair commit is not an ancestor")
        for rel in ("project/seasonal/baseline.json", "project/seasonal/page-ownership.json", "project/seasonal/page-dependencies.json", "editions/three-season/manifest.json", "editions/winter/manifest.json"):
            expected = subprocess.check_output(["git", "show", SETUP + ":" + rel], cwd=root)
            check((root / rel).read_bytes() == expected, "Approved setup metadata changed " + rel)
        svg = root / "foundations/visual/v02_technical/revised/Z15-P13.svg"
        check(svg.is_file() and sha(svg.read_bytes()) == REVISED_SVG, "Revised SVG does not match authorized correction")

    pages = load(root / "foundations/reader/page-manifest.json")
    ids = [p["id"] for p in pages]
    check(len(ids) == 1016 and len(set(ids)) == 1016, "Incorrect page count/duplicates")
    check(all(p.get("publication") == "HOLD" for p in pages), "A source page lost HOLD")
    check(set(ids) == {p["page_id"] for p in ownership["pages"]},
          "Ownership differs from manuscript page IDs")

    blocks = {}
    for file in sorted((root / "foundations/manuscripts").glob("*.cards")):
        raw = file.read_bytes()
        matches = list(re.finditer(rb"(?m)^(Z\d{2}-[PR]\d{2,3}) \|", raw))
        for i, match in enumerate(matches):
            pid = match[1].decode("ascii")
            if pid in blocks:
                errors.append("Duplicate manuscript block " + pid)
            end = matches[i+1].start() if i+1 < len(matches) else len(raw)
            blocks[pid] = sha(raw[match.start():end])
    revised_blocks = {}
    if args.vehicle_revision:
        for rel in REVISED_FILES:
            raw = subprocess.check_output(["git", "show", REPAIR + ":" + rel], cwd=root)
            matches = list(re.finditer(rb"(?m)^(Z\d{2}-[PR]\d{2,3}) \|", raw))
            for i, match in enumerate(matches):
                pid = match[1].decode("ascii")
                if pid in {"Z12-P09", "Z15-P13"}:
                    revised_blocks[pid] = sha(raw[match.start():matches[i+1].start() if i+1 < len(matches) else len(raw)])
        check(set(revised_blocks) == {"Z12-P09", "Z15-P13"}, "Repair blocks not found")
    for row in ownership["pages"]:
        expected = revised_blocks.get(row["page_id"], row["baseline_manuscript_block_sha256"])
        if blocks.get(row["page_id"]) != expected:
            errors.append("Manuscript changed " + row["page_id"])

    checked = 0
    for item in baseline["file_checks"]:
        rel = Path(item["path"])
        if rel.is_absolute() or ".." in rel.parts:
            errors.append("Unsafe baseline path " + item["path"])
            continue
        path = root / rel
        expected = item["sha256"]
        if args.vehicle_revision and item["path"] in REVISED_FILES:
            expected = sha(subprocess.check_output(["git", "show", REPAIR + ":" + item["path"]], cwd=root))
        if not path.is_file() or path.is_symlink() or sha(path.read_bytes()) != expected:
            errors.append("Frozen file missing/changed " + item["path"])
        checked += 1

    selected = set(editions[args.edition]["page_ids"])
    advance = {row["page_id"] for row in ownership["pages"] if row.get("winter_preparation")
               or row.get("three_season_preparation_inclusion")}
    if args.edition == "three_season":
        check(advance <= selected, "Three-Season omitted advance winter preparation")

    report = {
        "status": "FAIL" if errors else "PASS",
        "scope": "Read-only post-setup integrity; no reader or proof was built",
        "edition": args.edition, "head": head, "common_commit": M22,
        "setup_commit": SETUP, "pages": len(blocks), "frozen_files_checked": checked,
        "primary_counts": dict(Counter(p["primary_class"] for p in ownership["pages"])),
        "edition_counts": {k: len(v["page_ids"]) for k, v in editions.items()},
        "selected_edition_pages": len(selected), "advance_preparation_pages": len(advance),
        "publication": "HOLD", "error_count": len(errors), "errors": errors[:100]}
    print(json.dumps(report, indent=2))
    return 1 if errors else 0

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, indent=2))
        sys.exit(1)
