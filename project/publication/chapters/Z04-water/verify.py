"""Check the exact Z04 print candidate and its locally registered visual sources."""

import argparse
import csv
import hashlib
import json
import re
from pathlib import Path

import fitz

CHAPTER = Path(__file__).resolve().parent
PUBLICATION = CHAPTER.parents[1]
SAFETY_PHRASES = (
    "Treat the water even if it looks clear.",
    "Boiling and field disinfection cannot make those hazards safe.",
    "Clearer water is still raw",
    "At or below 6,500 ft",
    "Above 6,500 ft",
    "1 minute",
    "3 minutes",
    "filter rated to remove parasites followed by a disinfectant labeled for drinking water",
    "dose and contact time",
    "Cap the bottle tightly.",
    "If raw water gets in, stop using the batch.",
)


def digest(path):
    return hashlib.file_digest(path.open("rb"), "sha256").hexdigest()


def require(check, reason):
    if not check:
        raise SystemExit(f"FAIL: {reason}")


def check_assets(require_originals, version):
    source = (CHAPTER / "chapter.html").read_text()
    paths = set(re.findall(r'<img src="assets/([^"]+)" alt="[^"]+"', source))
    with (PUBLICATION / "ASSET_REGISTRY.csv").open(newline="") as registry:
        photos = [row for row in csv.DictReader(registry) if row["chapter"] == "Z04-water"]
    require(paths == {photo["file"] for photo in photos}, "photo list or alt text differs")
    originals = 0
    for photo in photos:
        require(photo["standards_version"] == version and photo["rights_evidence"], photo["file"])
        require(digest(CHAPTER / "assets" / photo["file"]) == photo["derivative_sha256"], photo["file"])
        original = CHAPTER / "assets/originals" / photo["source_file"]
        if original.is_file():
            require(digest(original) == photo["source_sha256"], photo["source_file"])
            originals += 1
        else:
            require(not require_originals, f"missing original {photo['source_file']}")
    diagrams = re.findall(r'<svg\b.*?</svg>', source, re.S)
    require(len(diagrams) == 1 and 'role="img" aria-label=' in diagrams[0], "diagram label")
    control = json.loads((CHAPTER / "DIAGRAM_PROVENANCE.json").read_text())
    require(control["standards_version"] == version, "diagram standards version")
    require(hashlib.sha256(diagrams[0].encode()).hexdigest() == control["sha256"], "diagram hash")
    return originals


def check_pdf(path):
    photo_resolution = []
    photo_digests = set()
    text = []
    with fitz.open(path) as document:
        require(len(document) == 2, "expected two pages")
        require(document.xref_get_key(document.pdf_catalog(), "StructTreeRoot")[0] == "xref", "missing tag tree")
        objects = [document.xref_object(index) for index in range(1, document.xref_length())]
        require(sum("/S /Figure" in obj and "/Alt " in obj for obj in objects) == 6, "expected six figure alts")
        for page, count in zip(document, (2, 3)):
            require(page.rect == fitz.Rect(0, 0, 612, 792), f"page {page.number + 1} is not Letter")
            require(page.get_fonts(), f"page {page.number + 1} has no font resources")
            text.append(page.get_text())
            print_area = fitz.Rect(34, 25, 578, 771)
            for word in page.get_text("words"):
                require(print_area.contains(fitz.Rect(word[:4])), f"out of bounds text: {word[4]}")
            images = page.get_image_info(hashes=True)
            require(len(images) == count, f"page {page.number + 1} photo count")
            for image in images:
                box = fitz.Rect(image["bbox"])
                require(page.rect.contains(box), f"page {page.number + 1} out of bounds image")
                photo_digests.add(image["digest"])
                photo_resolution.append(round(72 * min(image["width"] / box.width, image["height"] / box.height)))
            foot = sorted(b[1] for b in page.get_text("blocks") if "OWNER REVIEW CANDIDATE" in b[4])
            require(len(foot) == 1, f"page {page.number + 1} candidate footer")
            last_body = max(b[3] for b in page.get_text("blocks") if b[3] < foot[0])
            require(foot[0] - last_body > 9, f"page {page.number + 1} footer clearance")
    require(len(photo_digests) == 5, "rendered photo reuse")
    require(min(photo_resolution) >= 200, "rendered photo resolution below 200 ppi")
    normalized = " ".join(" ".join(text).split())
    for phrase in SAFETY_PHRASES:
        require(phrase in normalized, f"missing operative text: {phrase}")
    return min(photo_resolution)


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
    minimum_ppi = check_pdf(args.candidate)
    print(f"PASS · standards {version} · SHA-256 {sha256}")
    print(f"2 tagged Letter pages, 6 labeled figures, 5 distinct photos, minimum {minimum_ppi} ppi.")
    print(f"5 derivative hashes, 1 diagram hash and {originals} source hashes checked.")
    print("Text and geometry, footer clearance, and 11 operative safety phrases checked.")


if __name__ == "__main__":
    main()
