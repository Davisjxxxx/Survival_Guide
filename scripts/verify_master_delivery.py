#!/usr/bin/env python3
"""Reconcile original PDFs, render contact sheets and verify complete offline archives."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from bs4 import BeautifulSoup
from PIL import Image, ImageDraw
import pymupdf

from build_foundations import ROOT, require
from build_primitive_masters import EDITION_NAMES, digest


def compare_origins(original, records):
    rows = list(csv.DictReader((records / "allocation.tsv").read_text().splitlines(), delimiter="\t"))
    original_ids = []
    with pymupdf.open(original) as pdf:
        for page in pdf:
            match = re.search(r"^(Z\d{2}-[PR]\d+) ·", page.get_text(), re.M)
            require(match, f"Missing source ID on original folio {page.number+1}")
            original_ids.append(match[1])
    require(original_ids == [row["source_page"] for row in rows], "Original PDF order or coverage mismatch")
    manuscript_ids = [cid for file in sorted((ROOT / "foundations/manuscripts").glob("*.cards"))
                      for cid in re.findall(r"^(Z\d{2}-[PR]\d+) \|", file.read_text(), re.M)]
    require(len(set(manuscript_ids)) == len(manuscript_ids), "Duplicate manuscript IDs")
    require(set(original_ids) <= set(manuscript_ids), "Original topic missing from manuscript corpus")
    return {"original_file": str(original), "original_sha256": digest(original),
            "original_pages_matched_in_order": len(rows), "unique_manuscript_topics": len(manuscript_ids)}


EQUIPMENT = {
    "ignition": r"\b(?:matches|lighter|ferrocerium)\b",
    "cutting tools": r"\b(?:knives|knife|axes?|hatchet|saws?|blade|shears)\b",
    "cordage": r"\b(?:ropes?|cord|cordage|guylines?|line|twine)\b",
    "cover": r"\b(?:tarps?|tent|sleeping bag|groundsheet)\b",
    "containers": r"\b(?:container|vessel|bottle|pot|pan|cookware|canne[rn]|bucket)\b",
    "medical supplies": r"\b(?:medicine|medication|prescription|gauze|tourniquet|epinephrine|inhaler|AED)\b",
    "power": r"\b(?:electricity|electrical|power|batter(?:y|ies)|generator)\b",
    "communications": r"\b(?:911|call|phone|radio|beacon|GPS|communicator)\b",
}


def dependency_index(reader, records):
    """A reproducible reading index. Matches include cautions and optional gear."""
    out = []
    for f in sorted(reader.glob("*.html")):
        if f.stem == "index" or f.stem.startswith("directory-"):
            continue
        soup = BeautifulSoup(f.read_text(), "html.parser")
        page = soup.article
        procedure = " ".join(el.get_text(" ", strip=True) for el in page.select(".procedure li, .panel figcaption"))
        require(procedure, f"Missing actionable instructions on {f.name}")
        figure_count = len(page.select("img"))
        matches = [label for label, pattern in EQUIPMENT.items() if re.search(pattern, procedure, re.I)]
        out.append((f.stem, page.h2.get_text(strip=True), str(figure_count), ", ".join(matches)))
    with (records / "equipment-reading-index.tsv").open("w") as stream:
        csv.writer(stream, delimiter="\t").writerows([("page", "technique", "figure_count", "terms_in_numbered_actions"), *out])
    return {"action_pages_screened": len(out), "action_pages_with_figures": sum(int(r[2]) > 0 for r in out)}


def contacts(pdf_file, folder):
    folder.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(pdf_file) as doc:
        for start in range(0, len(doc), 84):
            canvas = Image.new("RGB", (12*115, 7*162), "#cbc8bf")
            draw = ImageDraw.Draw(canvas)
            for i in range(start, min(start+84, len(doc))):
                pix = doc[i].get_pixmap(matrix=pymupdf.Matrix(.179, .179), alpha=False)
                thumb = Image.frombytes("RGB", (pix.width,pix.height), pix.samples)
                x, y = (i-start)%12*115, (i-start)//12*162
                canvas.paste(thumb, (x+2, y+2))
                draw.text((x+4, y+144), str(i+1), fill="#18231b")
            canvas.save(folder / f"{start+1:04d}.jpg", quality=85)


def package(folder, destination):
    manifest = folder / "SHA256SUMS.txt"
    files = sorted(p for p in folder.rglob("*") if p.is_file() and p != manifest)
    require(not any(p.name.startswith(".") or p.is_symlink() for p in files), "Unexpected packaging input")
    manifest.write_text("".join(f"{digest(p)}  {p.relative_to(folder).as_posix()}\n" for p in files))
    files.append(manifest)
    with ZipFile(destination, "w") as archive:
        for path in files:
            info = ZipInfo((Path(folder.name) / path.relative_to(folder)).as_posix(), (2026,12,3,0,0,0))
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=6)
    with ZipFile(destination) as archive:
        require(len(archive.infolist()) == len(files), "Package membership drift")
        for path in files:
            require(sha256(archive.read((Path(folder.name)/path.relative_to(folder)).as_posix())).hexdigest()
                    == digest(path), f"Archive bytes differ for {path.name}")
    return {"archive": str(destination), "sha256": digest(destination), "verified_members": len(files)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--originals", type=Path, required=True)
    args = parser.parse_args()
    root = args.output.resolve()
    qa = root / "QA"
    qa.mkdir(exist_ok=True)
    report = {}
    for kind, label in EDITION_NAMES.items():
        folder = root / kind
        pdf = folder / f"survival-field-guide-{kind}.pdf"
        original = args.originals / f"{label}-Survival-Guide.pdf"
        report[kind] = compare_origins(original, folder / "records")
        report[kind].update(dependency_index(folder/"reader", folder/"records"))
        contacts(pdf, qa / kind)
        report[kind]["pdf"] = str(pdf)
        report[kind]["pdf_sha256"] = digest(pdf)
        report[kind]["package"] = package(folder, root / f"Survival-Field-Guide-{label}-Offline.zip")
        print(f"{label}: archive and original inventory verified", flush=True)
    (qa / "delivery.json").write_text(json.dumps(report, indent=2)+"\n")


if __name__ == "__main__":
    main()
