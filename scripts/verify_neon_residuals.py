"""Verify preserved folios and export only the targeted confirmation pages."""

import argparse
from collections import Counter
import csv
from hashlib import sha256
from pathlib import Path
import re

import pymupdf

from build_neon_correction import file_name, parse, read_json, write_json
from build_neon_residuals import BOWSTRING, FIRST, PROHIBITED, STEPS
from package_corrected_three_season import digest
from verify_neon_correction import html_missing, raster_repetition


def image_hashes(pdf):
    """Match Neon's original metric: count each distinct image XObject once per page."""
    indexes = {}
    per_page = []
    placements = []
    for page in pdf:
        hashes = []
        for xref in dict.fromkeys(row[0] for row in page.get_images(full=True)):
            if xref not in indexes:
                indexes[xref] = sha256(pdf.extract_image(xref)["image"]).hexdigest()
            hashes.append(indexes[xref])
        per_page.append(set(hashes))
        placements.extend(hashes)
    return per_page, len(placements), len(placements) - len(set(placements))


def extract_text(page):
    return re.sub(r"\s+", " ", page.get_text()).strip()


def verify(base, final, evidence):
    receipt = read_json(final / "NEON-RECEIPT.json")
    edition = receipt["edition"]
    numbers = receipt["folios"]
    if numbers != read_json(base / "NEON-RECEIPT.json")["folios"]:
        raise ValueError("Verified folio order changed")
    changed = receipt["changed"]
    for key in numbers:
        before = base / "reader" / f"{key}.html"
        after = final / "reader" / f"{key}.html"
        if (digest(before) != digest(after)) != (key in changed):
            raise ValueError(f"Unexpected reader change: {key}")
    for name in ("records/technical-holds.json", "records/NEON_CORRECTION_REGISTER_CLOSURE.csv", "reader/index.html"):
        if digest(final / name) != digest(base / name):
            raise ValueError(f"Preservation failure for {name}")
    missing = html_missing(final)
    if missing:
        raise ValueError(f"Missing offline paths: {missing[:10]}")

    rendered = evidence / "rendered" / edition
    rendered.mkdir(parents=True)
    lookup = {number: key for key, number in numbers.items()}
    with (evidence / f"{edition}-rendered-folios.csv").open("w", newline="") as index, \
         pymupdf.open(final / file_name(edition)) as after, pymupdf.open(base / file_name(edition)) as before:
        writer = csv.writer(index)
        writer.writerow(("folio", "page", "residuals", "confirmation_png"))
        prior_hashes, prior_total, prior_repeats = image_hashes(before)
        new_hashes, total, repeats = image_hashes(after)
        if len(after) != len(before) or repeats / total > prior_repeats / prior_total:
            raise ValueError(f"Pagination or repetition regression: {repeats}/{total} vs. {prior_repeats}/{prior_total}")
        if new_hashes[24] & new_hashes[25] or new_hashes[4] & new_hashes[6]:
            raise ValueError("Consecutive bark duplication or duplicated rain/lean-to image")
        for key in ("fire", "rain", "friction-fire", *BOWSTRING):
            article = parse((final / "reader" / f"{key}.html").read_text()).article
            if key == "fire" and len(article.select(".layout .panel img")) != 3:
                raise ValueError("Fire must have three rendered panel images")
            if key in ("rain", "friction-fire") and article.select(".layout .visual-medium"):
                raise ValueError(f"Orphaned medium label on {key}")
            if key in BOWSTRING and not any(link.get("page") == numbers["fiber-ties"] - 1
                                           for link in after[numbers[key] - 1].get_links()):
                raise ValueError(f"Missing printed bowstring link on {key}")

        link_count = 0
        for number, page in enumerate(after, 1):
            key = lookup.get(number, "index")
            page_text = extract_text(page)
            if PROHIBITED.search(page_text) or "(offline reference)" in page_text.lower():
                raise ValueError(f"Stale printed reference: {key}")
            if re.match(r"^(FIELD VIEWS|ILLUSTRATED STEPS)\b", page_text) and not new_hashes[number - 1]:
                raise ValueError(f"Printed visual folio has no image: {key}")
            if key in FIRST:
                article = parse((final / "reader" / f"{key}.html").read_text()).article
                lead = article.select_one(STEPS).get_text(" ", strip=True)
                if lead != FIRST[key] or re.match(r"^(Call|Activate)\b", lead):
                    raise ValueError(f"Emergency referral leads instead of physical safety: {key}")
            for link in page.get_links():
                link_count += 1
                if not 0 <= link.get("page", -1) < len(after):
                    raise ValueError(f"Broken printed folio reference on {key}: {link}")
            if key not in changed:
                if page_text != extract_text(before[number - 1]) or new_hashes[number - 1] != prior_hashes[number - 1]:
                    raise ValueError(f"Content drift outside the target set: {key} (p. {number})")
                continue
            path = rendered / f"p{number:04d}-{key}.png"
            page.get_pixmap(dpi=150, alpha=False).save(path)
            writer.writerow((key, number, " ".join(changed[key]), path.relative_to(evidence)))
        rendered_counts = Counter(residual for identifiers in changed.values() for residual in identifiers)
        return {
            "edition": edition,
            "pages": len(after),
            "changed_folios": len(changed),
            "confirmations_per_residual": dict(sorted(rendered_counts.items())),
            "neon_raster_placements": total,
            "neon_raster_repetitions": repeats,
            "neon_raster_repetition_pct": round(100 * repeats / total, 2),
            "baseline_neon_repetition_pct": round(100 * prior_repeats / prior_total, 2),
            "all_raster_occurrences_and_repeats": raster_repetition(after),
            "verified_internal_pdf_links": link_count,
            "missing_offline_paths": 0,
            "untargeted_folio_text_and_art_equality": len(after) - len(changed),
            "technical_holds_sha256": digest(final / "records/technical-holds.json"),
            "pdf_sha256": digest(final / file_name(edition)),
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--final", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    args = parser.parse_args()
    report = verify(args.baseline, args.final, args.evidence)
    write_json(args.evidence / (report["edition"] + "-verification.json"), report)
    print(report)


if __name__ == "__main__":
    main()
