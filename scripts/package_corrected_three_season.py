"""Package the corrected Three-Season PDF, offline reader and review evidence."""

import csv
import argparse
import hashlib
import json
import shutil
from html import escape
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile

PDF_NAME = "Three-Season-Survival-Guide-Corrected.pdf"


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def manifest(root, name="SHA256SUMS.txt"):
    target = root / name
    files = sorted(p for p in root.rglob("*") if p.is_file() and p != target)
    target.write_text(
        "".join(f"{digest(p)}  {p.relative_to(root).as_posix()}\n" for p in files)
    )


def archive(dest, members):
    """Verify uncompressed member bytes against original files before delivery."""
    with ZipFile(dest, "x") as z:
        for relative, path in sorted(members.items()):
            method = (
                ZIP_STORED
                if path.suffix.lower()
                in {".jpg", ".jpeg", ".png", ".pdf", ".webp", ".zip"}
                else ZIP_DEFLATED
            )
            z.write(
                path,
                relative,
                compress_type=method,
                compresslevel=4 if method == ZIP_DEFLATED else None,
            )
    with ZipFile(dest) as z:
        assert set(z.namelist()) == set(members)
        for name, path in members.items():
            with z.open(name) as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != digest(path):
                    raise ValueError(f"Archive verification failed for {name}")


def members(root, prefix=""):
    return {
        prefix + p.relative_to(root).as_posix(): p
        for p in root.rglob("*")
        if p.is_file()
    }


def review_evidence(review):
    source = (
        Path(__file__).resolve().parents[1]
        / "production/three-season-corrected/rendered-observations.json"
    )
    observations = json.loads(source.read_text())
    with (review / "placements.csv").open() as stream:
        rows = [
            r
            for r in csv.DictReader(stream)
            if r["technique_id"] in observations and r["corrected"]
        ]
    with (review / "individual-review.csv").open("w", newline="") as stream:
        fields = [
            "technique_id",
            "corrected_folio",
            "corrected",
            "corrected_sha256",
            "observation",
        ]
        writer = csv.DictWriter(stream, fields)
        writer.writeheader()
        for r in rows:
            writer.writerow(
                {
                    k: r[k] if k != "observation" else observations[r["technique_id"]]
                    for k in fields
                }
            )
    checked = len({r["corrected_sha256"] for r in rows})
    with (review / "technique-coverage.csv").open() as stream:
        gaps = [r for r in csv.DictReader(stream) if "no verified" in r["coverage"]]
    requested = {
        "Z02-P19",
        "Z02-P31",
        "Z04-P38",
        "Z06-P13",
        "Z06-P26",
        "Z09-P35",
        "Z09-P38",
        "Z10-P18",
        "Z10-P21",
        "Z10-P24",
        "Z10-P55",
        "Z11-P25",
        "Z12-P51",
        "Z13-P28",
        "Z14-P12",
        "Z14-P64",
    }
    important = [r for r in gaps if r["technique_id"] in requested]
    html = (
        "<h2>Remaining instructional gaps</h2><p>"
        + str(len(gaps))
        + " field topics have no verified direct or linked illustration. The table identifies examples where hand position, sequence, physical relationships or material choice matter.</p><table><tr><th>Chapter topic</th><th>Corrected page</th></tr>"
    )
    for r in important:
        html += (
            "<tr><td>"
            + escape(r["title"])
            + "</td><td>"
            + r["corrected_folio"]
            + "</td></tr>"
        )
    html += (
        '</table><p><a href="technique-coverage.csv">All topics and coverage</a> · <a href="individual-review.csv">Specific editorial observations for '
        + str(checked)
        + ' unique figures</a> · <a href="render-validation.json">Full rendering checks</a> · <a href="inspection-scope.txt">Inspection scope</a></p>'
    )
    index = review / "index.html"
    index.write_text(index.read_text().replace("</main>", html + "</main>"))
    return checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("product", "review", "qa", "destination"):
        parser.add_argument(name, type=Path)
    a = parser.parse_args()
    dest = a.destination
    dest.mkdir(exist_ok=True, parents=True)
    q = json.loads((a.qa / "results.json").read_text())
    if q["unresolved"]:
        raise ValueError("The candidate has unresolved geometry or integrity failures")
    s = json.loads((a.review / "summary.json").read_text())
    reader = dest / "Three-Season-Corrected-Offline"
    review = dest / "Three-Season-Visual-Review"
    standalone = dest / PDF_NAME
    names = [
        standalone,
        reader,
        review,
        dest / "Three-Season-Corrected-Offline.zip",
        dest / "Three-Season-Visual-Review.zip",
        dest / "Three-Season-Visual-Disposition.zip",
        dest / "Three-Season-Visual-Disposition.csv",
        dest / "Three-Season-Reference-Resource.zip",
        dest / "Three-Season-SHA256SUMS.txt",
    ]
    if any(p.exists() for p in names):
        raise FileExistsError("Use a new destination to preserve earlier deliveries")
    shutil.copytree(a.product, reader)
    src_pdf = reader / "survival-field-guide-three-season.pdf"
    if digest(src_pdf) != q["corrected_pdf_sha256"]:
        raise ValueError("QA and print PDF differ")
    standalone.hardlink_to(src_pdf)
    shutil.copytree(a.review, review)
    shutil.copy2(a.qa / "results.json", review / "render-validation.json")
    shutil.copy2(a.qa / "geometry.json", review / "page-geometry.json")
    (reader / "START-HERE.txt").write_text(
        "Open reader/index.html for the field guide or references.html for the separate source library. The illustrated canning manuals are in reference-library/manuals. Local navigation and illustrations work with Wi-Fi turned off. Field-topic identifiers match the chapter review.\n"
    )
    (review / "inspection-scope.txt").write_text(
        f"All {s['original_unique']} original field visual hashes were registered across {s['baseline_placements']} uses. The corrected edition contains {s['corrected_unique']} unique field visuals. Every PDF page was rasterized and every field-reader HTML file was opened offline at both tested widths. The editorial checks also included the original source galleries, selected full-size assets and rendered procedure pages. An exhaustive individual readable-resolution editorial inspection count is unavailable. The coverage CSV includes every field topic. Its direct and linked categories indicate access to pictures. They do not certify a complete ten-part demonstration. The {s['specialist_holds']} technical holds remain in force. Digital regional specimens document individual identifications. Edibility still requires qualified local identification.\n"
    )
    review_evidence(review)
    manifest(reader)
    manifest(review)
    registers = {p.name: p for p in review.glob("*.csv")}
    for name in ("summary.json", "render-validation.json", "inspection-scope.txt"):
        registers[name] = review / name
    shutil.copy2(review / "visual-disposition.csv", names[6])
    archive(names[5], registers)
    archive(names[4], members(review))
    resource = members(reader / "reference-library", "reference-library/")
    resource.update(members(reader / "records", "records/"))
    # Evidence pages and records link back into the field edition.
    resource.update(members(reader / "reader", "reader/"))
    resource["references.html"] = reader / "references.html"
    archive(names[7], resource)
    product = members(reader)
    product.update(members(review, "visual-review/"))
    archive(names[3], product)
    loose = {str(p.relative_to(dest)): p for p in (standalone, *names[3:8])}
    loose.update(members(reader, reader.name + "/"))
    loose.update(members(review, review.name + "/"))
    names[8].write_text(
        "".join(f"{digest(p)}  {k}\n" for k, p in sorted(loose.items()))
    )
    print(
        f"{len(product)} verified complete-package members; {len(loose)} checksummed deliverables and component files"
    )


if __name__ == "__main__":
    main()
