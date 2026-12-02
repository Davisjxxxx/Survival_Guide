#!/usr/bin/env python3
"""Read-only verification of a generated seasonal HTML reader and its local links."""
import argparse
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import sys

KINDS = {"three_season": "three-season", "winter": "winter"}

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        key = "href" if tag in ("a", "link") else "src" if tag in ("img", "script") else None
        if key and key in d:
            self.urls.append(d[key])

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--edition", required=True, choices=tuple(KINDS))
    p.add_argument("--output", required=True, type=Path, help="Generated seasonal output root")
    p.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--vehicle-revision", action="store_true")
    args = p.parse_args()
    output = args.output.resolve()
    source = args.source.resolve()
    reader = output / "reader"
    manifest = json.loads((source / "editions" / KINDS[args.edition] / "manifest.json").read_text())
    expected = set(manifest["page_ids"])
    pages = json.loads((reader / "page-manifest.json").read_text())
    assets = json.loads((reader / "asset-manifest.json").read_text())
    ids = [p["id"] for p in pages]
    errors = []
    if len(ids) != manifest["expected_page_count"] or len(ids) != len(set(ids)) or set(ids) != expected:
        errors.append("Page selection/count differs from approved manifest")
    if any(p.get("publication") != "HOLD" for p in pages):
        errors.append("Page publication HOLD missing")
    if set(a["page"] for a in assets) != expected:
        errors.append("Artwork manifest incomplete/duplicate")
    original_assets = json.loads((source / "foundations/reader/asset-manifest.json").read_text())
    by_id = {a["page"]: a for a in original_assets}
    for item in assets:
        cid = item["page"]
        old = by_id.get(cid)
        if args.vehicle_revision and cid == "Z15-P13" and old:
            old = dict(old)
            old["sha256"] = "d314ac378e6a083cf57db570dcca57b8b3e9d07453a309eefbfc652c50f4bf0e"
            old["provenance"] = "a9a1ae9de1ed110f87835a8199bc6fb362bcb9a7; foundations/visual/v02_technical/revised/Z15-P13.svg; subsequent label correction"
        if old != item:
            errors.append("Artwork metadata changed for " + cid)
            continue
        asset = (reader / item["file"]).resolve()
        if not asset.is_relative_to(reader.resolve()) or not asset.is_file() or sha256(asset.read_bytes()).hexdigest() != item["sha256"]:
            errors.append("Artwork missing/changed for " + cid)

    htmls = [reader / (cid + ".html") for cid in ids]
    htmls += [reader / "index.html", reader / "directory.html"]
    htmls += sorted((reader / "zones").glob("*/index.html"))
    visited = Counter()
    for doc in htmls:
        if not doc.is_file():
            errors.append("Missing HTML page: " + str(doc))
            continue
        parser = Links()
        parser.feed(doc.read_text(encoding="utf-8"))
        for url in parser.urls:
            if url.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            path = url.split("#", 1)[0].split("?", 1)[0]
            if not path:
                continue
            destination = (doc.parent / path).resolve()
            if not destination.is_relative_to(reader.resolve()) or not destination.is_file():
                errors.append("Missing/escaping local link: " + str(doc.relative_to(reader)) + " -> " + url)
            visited[url] += 1
    expected_files = {cid + ".html" for cid in ids}
    actual_files = {p.name for p in reader.glob("Z??-[PR]*.html")}
    if expected_files != actual_files:
        errors.append("Unexpected or missing generated page HTML")
    receipt = json.loads((output / "BUILD_RECEIPT.json").read_text())
    if receipt.get("edition") != args.edition or receipt.get("publication") != "HOLD":
        errors.append("Build receipt identity/HOLD mismatch")
    report = {
        "status": "PASS" if not errors else "FAIL",
        "edition": args.edition, "pages": len(ids),
        "artwork_hashes_checked": len(assets), "html_files_checked": len(htmls),
        "local_link_uses_checked": sum(visited.values()),
        "publication": "HOLD", "error_count": len(errors), "errors": errors[:100],
        "limits": "Local-link and hash checks only; does not establish browser accessibility, tagged PDF fidelity, or specialist approval"
    }
    print(json.dumps(report, indent=2))
    return int(bool(errors))

if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}))
        sys.exit(1)
