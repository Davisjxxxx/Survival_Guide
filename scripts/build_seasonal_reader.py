#!/usr/bin/env python3
"""Build an isolated manifest-selected seasonal REVIEW reader; never alter source outputs.

Run the existing post-setup checker separately before starting this build.
This builds the offline HTML reader only. Tagged print proofs are a separate step:
  python3 scripts/print_foundations_tagged.py --reader OUT/reader \\
      --proofs OUT/proofs --editions encyclopedia
"""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import shutil
import sys
import subprocess

sys.dont_write_bytecode = True
from build_foundations import (
    FOUND, ROOT, ZONES, require, active_zones, load_evidence, load_cards,
    load_assessments, validate_atlas_targets, validate_cross_references,
    write_card, write_index, write_zone_readers, doc, badge_html,
)
from foundation_diagrams import load_specs

KINDS = {"three_season": "three-season", "winter": "winter"}
CHECKPOINT = "eeeb79e5e1655808b4b5fe2443b9abccd8fb08c6"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def safe_output(root, chosen):
    target = chosen.expanduser().resolve()
    protected = (root.resolve(), Path.home().resolve() / "Survival_Guide",
                 Path.home().resolve() / "winter-survival-guide")
    for path in protected:
        if target == path or path in target.parents:
            raise ValueError("Seasonal output must be outside ALL source repositories/worktrees: " + str(target))
    if target.exists():
        raise ValueError("Output already exists; never replace an existing reader or proof: " + str(target))
    require(target.parent.is_dir(), "Create the external output parent directory first")
    require(not target.parent.is_symlink(), "Symlinked output parent prohibited")
    return target


def write_directory(cards, output, edition):
    """Standalone directory: no links to omitted pages or master historical archive."""
    groups = []
    for zone, title in ZONES.items():
        items = [
            '<li><a href="' + escape(card["id"]) + '.html">' +
            escape(card["id"] + " · " + card["title"]) +
            " " + badge_html(card["category"]) + "</a></li>"
            for card in cards.values() if card["zone"] == zone
        ]
        if items:
            groups.append("<section><h2>" + escape(zone + " · " + title) +
                          "</h2><ul>" + "".join(items) + "</ul></section>")
    body = (
        '<nav class="folio"><a href="index.html">Contents and search</a></nav>'
        '<main id="content"><h1>' + escape(edition) + ' · Review directory</h1>'
        '<p>Editorial review draft · Qualified specialist review pending · Publication HOLD.</p>'
        '<div class="catalog">' + "".join(groups) + "</div></main>"
    )
    (output / "directory.html").write_text(
        doc(edition + " · Review directory", body), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--edition", required=True, choices=tuple(KINDS))
    parser.add_argument("--output", required=True, type=Path,
                        help="New external output root. Must NOT exist.")
    parser.add_argument("--vehicle-revision", action="store_true")
    args = parser.parse_args()
    if args.vehicle_revision:
        subprocess.run([sys.executable, str(ROOT / "scripts/check_seasonal_branch.py"), "--root", str(ROOT), "--edition", args.edition, "--vehicle-revision"], check=True)
    kind, slug = args.edition, KINDS[args.edition]
    manifest = read_json(ROOT / "editions" / slug / "manifest.json")
    require(manifest["edition"] == kind and manifest["publication"] == "HOLD",
            "Unexpected edition identity or publication status")
    require(manifest["common_commit"] == CHECKPOINT, "Incorrect M22 ancestor")
    require(manifest["status"] == "PREPARED_MEMBERSHIP_NOT_BUILT",
            "Manifest status changed: review the current build contract")
    ids = manifest["page_ids"]
    selected = set(ids)
    require(len(ids) == manifest["expected_page_count"] == len(selected),
            "Manifest count or uniqueness mismatch")

    # Validate the entire authoring corpus first, including references to
    # pages that will not appear in this season.
    sources, claims = load_evidence()
    full = load_cards(sorted((FOUND / "manuscripts").glob("*.cards")), claims)
    validate_atlas_targets(full)
    validate_cross_references(full)
    require(selected <= set(full), "Unknown page IDs in edition selection")
    require(set(full) == {p["id"] for p in read_json(FOUND / "reader/page-manifest.json")},
            "Source and existing M22 reader page IDs differ")

    ownership = read_json(ROOT / "project/seasonal/page-ownership.json")
    deps = read_json(ROOT / "project/seasonal/page-dependencies.json")["dependencies"]
    from check_seasonal_allocation import verify_model
    both = {name: read_json(ROOT / "editions" / sl / "manifest.json")
            for name, sl in KINDS.items()}
    errors = verify_model(ownership, both, deps)
    require(not errors, "Seasonal dependencies/ownership invalid: " + "; ".join(errors[:8]))
    require(selected == set(both[kind]["page_ids"]), "Edition selection changed")
    cards = {cid: card for cid, card in full.items() if cid in selected}
    require(len(cards) == len(selected), "Selected page count mismatch")

    # Reuse VERIFIED original SVGs rather than regenerate previously approved art.
    original_assets = read_json(FOUND / "reader/asset-manifest.json")
    assets = {item["page"]: item for item in original_assets}
    require(set(cards) <= set(assets), "Source artwork inventory incomplete")
    for cid in cards:
        item = assets[cid]
        source = (FOUND / "reader" / item["file"]).resolve()
        require(source.is_relative_to((FOUND / "reader").resolve()),
                "Asset escapes original reader")
        require(source.is_file() and sha256(source.read_bytes()).hexdigest() == item["sha256"],
                "M22 artwork absent or hash changed: " + cid)
    # Reject output inside any source worktree; permit only NEW directory.
    output = safe_output(ROOT, args.output)
    specs = load_specs()
    assessments = load_assessments()
    require(set(assessments) <= set(claims), "Assessment for unknown claim")
    reader = output / "reader"
    (reader / "visuals").mkdir(parents=True)
    (reader / "maps").mkdir()
    for filename in ("library.css", "search.js"):
        shutil.copyfile(ROOT / "production/templates" / filename, reader / filename)
    shutil.copyfile(FOUND / "edition.css", reader / "edition.css")
    if any(cid in {"Z11-R04", "Z11-P12", "Z11-P19"} for cid in cards):
        shutil.copyfile(ROOT / "reader/ely-1965.jpg", reader / "maps/ely-1965.jpg")

    active = active_zones(cards.values())
    keys = list(cards)
    manifest_assets = []
    for i, cid in enumerate(keys):
        card = cards[cid]
        spec = specs.get(cid)
        pilot = (spec["type"] if spec and spec["type"] in
                 ("v01_artwork", "v02_artwork", "w2c_artwork") else False)
        write_card(card, keys[i-1] if i else None,
                   keys[i+1] if i + 1 < len(keys) else None,
                   claims, sources, reader, active, pilot=pilot, assessments=assessments)
        asset = dict(assets[cid])
        if args.vehicle_revision and cid == "Z15-P13":
            from foundation_diagrams import render_diagram
            data = render_diagram(card).encode("utf-8")
            (reader / asset["file"]).write_bytes(data)
            asset["sha256"] = sha256(data).hexdigest()
            asset["provenance"] = "a9a1ae9de1ed110f87835a8199bc6fb362bcb9a7; foundations/visual/v02_technical/revised/Z15-P13.svg; subsequent label correction"
        else:
            shutil.copyfile(FOUND / "reader" / asset["file"], reader / asset["file"])
        manifest_assets.append(asset)

    write_index(cards, reader)
    write_zone_readers(cards, reader)
    write_directory(cards, reader, slug.title().replace("-", " "))
    (reader / "page-manifest.json").write_text(
        json.dumps(list(cards.values()), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")
    (reader / "asset-manifest.json").write_text(
        json.dumps(manifest_assets, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8")
    result = {
        "status": "REVIEW_READER_BUILT_NOT_PUBLISHED",
        "edition": kind, "pages": len(cards), "original_svg_hashes_verified": len(manifest_assets),
        "m22_common_commit": CHECKPOINT, "publication": "HOLD",
        "proofs": "NOT_BUILT", "standalone_html": str(reader.resolve()),
        "vehicle_revision": args.vehicle_revision,
        "revised_asset_sha256": next((a["sha256"] for a in manifest_assets if a["page"] == "Z15-P13"), None) if args.vehicle_revision else None,
        "note": "Navigation/browser and PDF inspection still required; historical archive deliberately excluded."
    }
    (output / "BUILD_RECEIPT.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        sys.exit(1)
