#!/usr/bin/env python3
"""Check packaged primitive-first masters and exercise selected offline browser journeys."""
import argparse
import csv
import re
import unicodedata
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import shutil
from urllib.parse import unquote, urlsplit

import pymupdf
from playwright.sync_api import sync_playwright

from build_foundations import ROOT, require
from build_primitive_masters import EDITION_NAMES, FIELD_ORDER, read_json


class DocumentLinks(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.images = 0

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if "id" in data:
            require(data["id"] not in self.ids, f'Duplicate fragment {data["id"]}')
            self.ids.add(data["id"])
        key = "href" if tag in ("a", "link") else "src" if tag in ("img", "script") else None
        if key and key in data:
            self.links.append((tag, data[key]))
        if tag == "img":
            self.images += 1
            require(data.get("alt", "").strip(), f'Missing alt text for {data.get("src")}')


def inspect_links(package, pages):
    cache = {}

    def parsed(path):
        if path not in cache:
            page = DocumentLinks()
            page.feed(path.read_text(encoding="utf-8"))
            cache[path] = page
        return cache[path]

    checked = 0
    for source in pages:
        for tag, value in parsed(source).links:
            uri = urlsplit(value)
            if uri.scheme or uri.netloc:
                require(tag == "a" and uri.scheme == "https", f"Remote runtime dependency {source}: {value}")
                continue
            relative = unquote(uri.path)
            target = source.parent / relative if relative else source
            target = target.resolve()
            require(target.is_relative_to(package) and target.is_file(), f"Broken local link {source}: {value}")
            if uri.fragment and target.suffix == ".html":
                require(unquote(uri.fragment) in parsed(target).ids, f"Broken anchor {source}: {value}")
            checked += 1
    return checked


def browser_case(browser, file, widths, links=()):
    page = browser.new_page(offline=True)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("requestfailed", lambda request: errors.append(request.url))
    external = []
    page.on("request", lambda request: external.append(request.url)
            if not request.url.startswith(("file:", "data:")) else None)
    try:
        for width in widths:
            page.set_viewport_size({"width": width, "height": 900})
            page.goto(file.as_uri(), wait_until="load")
            geometry = page.evaluate("""async () => {
              await document.fonts.ready;
              await Promise.all([...document.images].map(img => img.decode()));
              return {
                width: document.documentElement.scrollWidth,
                escapes: [...document.querySelectorAll('.sheet article, .sheet figure, .sheet aside, .folio')]
                  .some(e => e.getBoundingClientRect().right > innerWidth + 1)
              };
            }""")
            require(geometry["width"] <= width and not geometry["escapes"], f"Horizontal overflow: {file} at {width}")
        for link in links:
            page.locator(f'a[href="{link}"]').first.click()
            page.wait_for_load_state("load")
            page.evaluate("Promise.all([...document.images].map(img => img.decode()))")
            require(page.url.endswith(link.lstrip(".")) or page.url.endswith(link), f"Navigation failed: {file} -> {link}")
            page.go_back(wait_until="load")
        require(not errors and not external, f"Failed offline navigation: {file}: {errors} {external}")
    finally:
        page.close()


def check_edition(browser, output, kind):
    folder = (output / kind).resolve()
    reader = folder / "reader"
    pdf = folder / f"survival-field-guide-{kind}.pdf"
    receipt = read_json(folder / "MASTER-RECEIPT.json")
    expected = read_json(ROOT / "editions" / kind / "manifest.json")
    card_ids = set(expected["page_ids"])
    folios = receipt["folios"]
    with (folder / "records/allocation.tsv").open() as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    require({row["source_page"] for row in rows} == card_ids and len(rows) == len(card_ids),
            "Allocation crosswalk differs from original seasonal manifest")
    operational = {row["source_page"] for row in rows if row["reader_folio"]}
    directories = {key for key in folios if key.startswith("directory-")}
    all_ids = set(FIELD_ORDER) | operational | directories
    require(set(folios) == all_ids, "Reader folio or allocation coverage error")
    files = set(reader.glob("*.html"))
    require({path.stem for path in files} == all_ids | {"index"}, "Reader HTML membership error")
    files.add(folder / "references.html")
    files.update((folder / "records").glob("*.html"))
    total_links = inspect_links(folder, sorted(files))
    archive_files = sorted((folder / "reference-library").rglob("*.html"))
    archive_links = inspect_links(folder, archive_files)
    require(sha256(pdf.read_bytes()).hexdigest() == receipt["PDF"]["sha256"], "PDF checksum mismatch")
    def norm(value):
        return re.sub(r"\s+", "", unicodedata.normalize("NFKC", value)).casefold()
    with pymupdf.open(pdf) as doc:
        require(len(doc) == len(set(folios.values())) + 1 == receipt["PDF"]["pages"], "PDF page count drift")
        require({link["page"] + 1 for link in doc[0].get_links() if "page" in link}
                >= {folios[key] for key in FIELD_ORDER} | {folios[k] for k in directories if k.endswith("-1")},
                "Print contents lack a field or chapter directory destination")
        bookmarks = doc.get_toc()
        require(len(bookmarks) == len(all_ids) + 1, "Incomplete PDF outline")
        title_by_key = {k: title for k, (_,title,_) in zip(sorted(folios, key=folios.get), bookmarks[1:], strict=True)}
        deep_links = set()
        for key, number in folios.items():
            page = doc[number-1]
            require(norm(title_by_key[key]) in norm(page.get_text()), f"Wrong printed title at {number}")
            if key.startswith("directory-"):
                deep_links.update(link.get("page", -1)+1 for link in page.get_links())
            require(not any(link.get("uri","").startswith(("file:", "/tmp/")) for link in page.get_links()),
                    f"Local build path in printed links on {number}")
        require(deep_links >= {folios[key] for key in operational}, "Topic missing from printed index")
        for cid, target in (("Z15-P13","exhaust"), ("Z10-P03","bleeding"), ("Z04-P02","snow-water")):
            if cid in operational:
                require(any(link.get("page") == folios[target]-1 for link in doc[folios[cid]-1].get_links()),
                        f"Broken PDF field route {cid} -> {target}")
    samples = ("index", "first-actions", "shelter", "friction-fire", "boil", "snow-water",
               "known-food", "bleeding", "exhaust", "fresh-air", "Z15-P13", "Z08-P45")
    widths = (320, 390, 768, 1440)
    for key in samples:
        links = ("first-actions.html", "exhaust.html", "Z15-P13.html") if key == "index" else ()
        browser_case(browser, reader / f"{key}.html", widths, links)
    browser_case(browser, folder / "references.html", widths, ("reader/index.html",))
    return {
        "edition": EDITION_NAMES[kind], "html_files_checked": len(files),
        "local_links_checked": total_links, "reference_links_checked": archive_links,
        "reference_html_files": len(archive_files), "PDF_pages": receipt["PDF"]["pages"],
        "browser_cases": len(samples) + 1, "viewport_widths": widths,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with sync_playwright() as pw:
        chrome = shutil.which("google-chrome") or shutil.which("chromium")
        browser = pw.chromium.launch(executable_path=chrome)
        try:
            pilot = ROOT / "pilot"
            pilot_links = inspect_links(pilot, [pilot / "index.html"])
            browser_case(browser, pilot / "index.html", (320, 390, 768, 1440), ("#shelter", "#fire", "#water", "#winter"))
            results = [check_edition(browser, args.output, kind) for kind in EDITION_NAMES]
        finally:
            browser.close()
    print(json.dumps({"status": "PASS", "pilot_local_links": pilot_links, "masters": results}, indent=2))


if __name__ == "__main__":
    main()
