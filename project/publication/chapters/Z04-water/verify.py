"""Verify the exact emergency-water PDF and its active photo records."""

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

import fitz

CHAPTER = Path(__file__).resolve().parent
PUBLICATION = CHAPTER.parents[1]
sys.path.insert(0, str(PUBLICATION))

from verify_editorial_controls import field_issues, repeated_images

OPERATIVE_TEXT = (
    "Emergency drinking water",
    "Treat the water even if it looks clear.",
    "Boiling will not make those hazards safe.",
    "Removing grit does not make the water safe.",
    "At or below 6,500 ft",
    "Above 6,500 ft",
    "1 minute",
    "3 minutes",
    "restart the timing.",
    "Cool in the same pot",
    "Use it soon after cooling.",
    "If raw water gets in, stop using the batch.",
    "call or signal for rescue.",
)


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def require(check, reason):
    if not check:
        raise SystemExit(f"FAIL: {reason}")


def check_assets(require_originals, version):
    source = (CHAPTER / "chapter.html").read_text()
    referenced = re.findall(r'<img src="assets/([^"]+)" alt="[^"]+"', source)
    with (PUBLICATION / "ASSET_REGISTRY.csv").open(newline="") as registry:
        photos = [
            row for row in csv.DictReader(registry)
            if row["chapter"] == "Z04-water" and row["standards_version"] == version
        ]
    require(len(referenced) == 5, "expected five HTML images with alt text")
    require(set(referenced) == {photo["file"] for photo in photos}, "asset registration mismatch")
    require(len({photo["source_sha256"] for photo in photos}) == len(photos), "shared original")
    require(len({photo["purpose"] for photo in photos}) == len(photos), "repeated assigned purpose")
    originals = 0
    for photo in photos:
        require(photo["rights_evidence"] and photo["limits"], photo["file"])
        require(digest(CHAPTER / "assets" / photo["file"]) == photo["derivative_sha256"], photo["file"])
        original = CHAPTER / "assets/originals" / photo["source_file"]
        if original.is_file():
            require(digest(original) == photo["source_sha256"], photo["source_file"])
            originals += 1
        else:
            require(not require_originals, f"missing original {photo['source_file']}")
    return originals


def check_pdf(path, version):
    photos = []
    resolution = []
    field_text = []
    print_area = fitz.Rect(38, 27, 574, 771)
    with fitz.open(path) as document:
        require(len(document) == 3, "expected two instructional pages and one appendix")
        require(document.xref_get_key(document.pdf_catalog(), "StructTreeRoot")[0] == "xref", "missing tag tree")
        objects = [document.xref_object(index) for index in range(1, document.xref_length())]
        require(sum("/S /Figure" in obj and "/Alt " in obj for obj in objects) == 5, "expected five figure alts")
        for page, count in zip(document, (2, 3, 0)):
            page_number = page.number + 1
            require(page.rect == fitz.Rect(0, 0, 612, 792), f"page {page_number} is not Letter")
            require(page.get_fonts(), f"page {page_number} has no font resources")
            for word in page.get_text("words"):
                require(print_area.contains(fitz.Rect(word[:4])), f"page {page_number} outside print area: {word[4]}")
            page_text = page.get_text()
            if count == 0:
                require("Sources and image rights" in page_text and version in page_text, "missing appendix")
                require(page.get_links(), "missing appendix citations")
            else:
                field_text.append(page_text)
                issues = list(field_issues(page))
                require(not issues, f"page {page_number}: {', '.join(issues)}")
            images = page.get_image_info(hashes=True)
            require(len(images) == count, f"page {page_number} photo count")
            photos.extend(images)
            for image in images:
                box = fitz.Rect(image["bbox"])
                require(page.rect.contains(box), f"page {page_number} image out of bounds")
                resolution.append(round(72 * min(image["width"] / box.width, image["height"] / box.height)))
    require(not repeated_images(photos), "HF04 unapproved repeated photo")
    require(min(resolution) >= 200, "rendered photo resolution below 200 ppi")
    normalized = " ".join(" ".join(field_text).split())
    for phrase in OPERATIVE_TEXT:
        require(phrase in normalized, f"missing operative text: {phrase}")
    return min(resolution)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--expected-sha256", required=True)
    parser.add_argument("--require-originals", action="store_true")
    args = parser.parse_args()
    sha256 = digest(args.candidate)
    require(sha256 == args.expected_sha256, "candidate SHA-256 mismatch")
    version = json.loads((PUBLICATION / "ACCEPTANCE_CRITERIA.json").read_text())["standards_version"]
    originals = check_assets(args.require_originals, version)
    minimum_ppi = check_pdf(args.candidate, version)
    print(f"PASS · standards {version} · SHA-256 {sha256}")
    print("Two tagged Letter reader folios with separated rights appendix. Field audit-marker and link checks clean.")
    print(f"Five unique photo purposes, figure descriptions and derivative hashes. Checked {originals} original hashes.")
    print(f"Minimum photo resolution {minimum_ppi} ppi. Checked geometry and {len(OPERATIVE_TEXT)} operative phrases.")


if __name__ == "__main__":
    main()
