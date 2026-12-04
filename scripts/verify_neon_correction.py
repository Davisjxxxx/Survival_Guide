"""Record rendered evidence for the two Neon correction candidates."""

import argparse
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import shutil
import re
from urllib.parse import unquote, urlsplit

from bs4 import BeautifulSoup
import pymupdf
from PIL import Image, ImageDraw, ImageFont

from build_neon_correction import DATA, RETIRED, file_name, read_json
from package_corrected_three_season import archive, digest, manifest, members


EXTRA_SCOPE = {
    "CR-013": ["water-source-options"],
    "CR-014": ["water-primitive-vessels"],
    "CR-018": ["shelter-quinzhee"],
    "CR-025": [],
    "CR-035": ["utilities-without-power", "Z13-P06"],
    "CR-036": [f"Z05-P{number:02d}" for number in
               [18, 27, 31, 33, 36, 43, 45, 46, 52, 53, 58, 59, 63, 66, 73, 74, 75, 83, 88, 89, 123]],
    "CR-043": ["canning-print-reference"] + [f"Z14-P{n:02d}" for n in (*range(45, 63), 70, 71, 72)],
    "CR-044": ["winter", "exhaust", "fresh-air"],
}
CROSS_KEY = re.compile(r"\bZ\d{2}-P\d{2,3}(?:-views)?\b")
CALL_OR_RULE = re.compile(r"\b(?:911|EMS|SAR|Poison Control|where permitted|where allowed|lawful|approved toilets)\b", re.I)


def html_index(base, keys):
    articles = {}
    for key in keys:
        path = base / "reader" / f"{key}.html"
        if path.is_file():
            articles[key] = BeautifulSoup(path.read_text(), "html.parser").article
    return articles


def proof_links(pdf):
    unresolved = 0
    links = 0
    for page in pdf:
        for link in page.get_links():
            if link["kind"] == pymupdf.LINK_GOTO:
                links += 1
                if not 0 <= link.get("page", -1) < len(pdf):
                    unresolved += 1
            elif link["kind"] == pymupdf.LINK_NAMED:
                links += 1
                if not link.get("nameddest") and link.get("page") is None:
                    unresolved += 1
    return links, unresolved


def html_missing(base):
    missing = []
    for page in [base / "references.html", *sorted((base / "reader").glob("*.html"))]:
        for tag in BeautifulSoup(page.read_text(), "html.parser").select("a[href], img[src], link[href]"):
            rel = urlsplit(tag.get("href") or tag.get("src"))
            if not rel.scheme and rel.path and not (page.parent / unquote(rel.path)).is_file():
                missing.append((page.name, rel.path))
    return missing


def check(edition, base, before):
    receipt = read_json(base / "NEON-RECEIPT.json")
    previous = html_index(before, receipt["before_folios"])
    current = html_index(base, receipt["folios"])
    assets = base / "reader/assets"
    retired = []
    direct = {}
    repeated_pairs = []
    changed = {}
    comms_risk = []
    for key, article in current.items():
        filenames = {Path(img["src"]).name for img in article.select("img")}
        direct[key] = filenames
        for filename in filenames & RETIRED:
            if key == "Z14-P46" and filename == "pressure-cooker.jpg" and article.select_one(".rejected-canner .rejection-mark"):
                continue
            if (key, filename) not in {("fresh-air", "cold-warm.jpg"), ("Z10-P50", "cooling-training.jpg")}:
                retired.append([key, filename])
        scope = article.select_one("ol.procedure > li") or article.select_one("figcaption p")
        if scope and CALL_OR_RULE.search(scope.get_text(" ", strip=True)):
            comms_risk.append(key)

        def substantive(node):
            for tag in node.select("footer, .evidence"):
                tag.decompose()
            for tag in node.select("a"):
                if re.search(r"\bp\. \d+", tag.get_text()):
                    tag.string = re.sub(r"\bp\. \d+", "p.", tag.get_text())
            text = re.sub(r"\b(?:See page|p\.) \d+", "p.", " ".join(node.stripped_strings))
            return text, [img["src"] for img in node.select("img")]

        if key not in previous or substantive(article) != substantive(previous[key]):
            changed[key] = receipt["folios"][key]

    for key, images in direct.items():
        if key.endswith("-views"):
            parent = direct.get(key.removesuffix("-views"), set())
            hashes = {digest(assets / name) for name in parent}
            if any(digest(assets / name) in hashes for name in images):
                repeated_pairs.append(key)
    missing = html_missing(base)
    with pymupdf.open(base / file_name(edition)) as pdf:
        images = Counter(sha256(image["digest"]).hexdigest() for page in pdf
                         for image in page.get_image_info(hashes=True))
        placements = sum(images.values())
        dead_reference = sum("(offline reference)" in page.get_text() for page in pdf)
        links, unresolved = proof_links(pdf)
        cover = pdf[0].get_text()
        if edition == "three-season":
            assert "Autumn and cold-weather preparation supplement" in cover
            assert receipt["folios"]["winter"] > receipt["folios"]["Z15-P01"]
        else:
            assert receipt["folios"]["winter"] < receipt["folios"]["Z01-P01"]
        assert "ROLLING BOIL" in pdf[receipt["folios"]["water-natural-filter"] - 1].get_text()
        folio_mismatch = []
        for key, n in receipt["folios"].items():
            footer = [block[4] for block in pdf[n - 1].get_text("blocks")
                      if block[1] >= 725 and block[-1] == 0]
            if not any(str(n) in re.split(r"\s+", block.strip()) for block in footer):
                folio_mismatch.append([key, n, footer])
    if digest(before / "records/technical-holds.json") != digest(base / "records/technical-holds.json"):
        raise ValueError(f"Changed technical holds: {edition}")
    if missing or retired or repeated_pairs or dead_reference or unresolved or folio_mismatch:
        raise ValueError(
            f"{edition}: missing={missing[:10]}, retired={retired[:10]}, duplicates={repeated_pairs[:10]}, "
            f"dead print={dead_reference}, broken print={unresolved}, folios={folio_mismatch[:10]}"
        )
    return receipt, changed, {
        "pdf_pages": receipt["pdf_validation"]["pages"], "links": links,
        "broken_local_reader_links": len(missing), "broken_print_destinations": unresolved,
        "named_retired_operational_placements": retired, "consecutive_duplicate_views": repeated_pairs,
        "offline_only_print_strings": dead_reference, "raster_placements": placements,
        "raster_repetitions": placements - len(images),
        "raster_repetition_rate": round((placements - len(images)) / placements, 4),
        "substantive_changes": len(changed), "opening_actions_flagged_for_manual_review": comms_risk,
        "holds_preserved": True,
    }


def register_rows(receipts, baseline, cross_links, unillustrated):
    refs = read_json(DATA / "dispositions.json")
    topics = {kind: set(receipt["folios"]) for kind, receipt in receipts.items()}
    union = set.union(*topics.values())
    old_topics = {kind: set(receipt["before_folios"]) for kind, receipt in receipts.items()}
    winter_only = old_topics["winter"] - old_topics["three-season"]
    winter_cards = html_index(baseline["winter"], winter_only)
    non_zone_keys = {key for key in union if not key.startswith(("Z", "directory-"))}
    with (DATA / "NEON_CORRECTION_REGISTER.csv").open(newline="", encoding="utf-8") as stream:
        register = list(csv.DictReader(stream))
    for row in register:
        key = row["correction_id"]
        ids = set(CROSS_KEY.findall(row["stable_technique_id"]))
        ids.update(k for k in non_zone_keys if re.search(
            rf"(?<![\w-]){re.escape(k)}(?![\w-])", row["stable_technique_id"]))
        ids.update(EXTRA_SCOPE.get(key, []))
        if key == "CR-025":
            before = receipts["winter"]["before_folios"]
            ids.update(winter_only)
            ids.update(k for k in old_topics["three-season"] if k.endswith("-views") and k.removesuffix("-views") in before)
        if key == "CR-035":
            ids.update(k for k in union if k.startswith(("Z13-", "Z15-")))
        if key == "CR-041":
            ids.update(item["technique_id"] for item in cross_links)
        if key == "CR-042":
            ids.update(item[0] for item in unillustrated["practical"])
            ids.update(k for k, card in winter_cards.items() if not card.select("img"))
        if key == "CR-044":
            for rec in receipts.values():
                ids.update(k for k in rec["before_folios"] if not k.startswith(("Z", "directory-")))
        if key == "CR-045":
            for kind, folder in baseline.items():
                for topic, tag in html_index(folder, receipts[kind]["before_folios"]).items():
                    if CALL_OR_RULE.search(tag.get_text(" ", strip=True)):
                        ids.add(topic)
        ids &= union | set.union(*(set(receipt["before_folios"]) for receipt in receipts.values()))
        ids.update(k + "-views" for k in list(ids) if k + "-views" in union)
        row["affected_topic_inventory"] = "; ".join(sorted(ids))
        row["implementation"] = refs[key][0]
        row["remaining_limitations"] = refs[key][1]
        row["disposition"] = "OPEN — PARTIAL IMPLEMENTATION"
        for kind, receipt in receipts.items():
            for field, target in [("before_folios", "before"), ("folios", "after")]:
                values = receipt[field]
                locations = (f"{topic}={values[topic]}" for topic in sorted(ids) if topic in values)
                row[f"{kind}_{target}_folio_map"] = "; ".join(locations)
    return register


def render(base, pdf_path, keys, numbers):
    base.mkdir(parents=True, exist_ok=True)
    with pymupdf.open(pdf_path) as pdf:
        rendered = {}
        for key in keys:
            if key not in numbers:
                continue
            n = numbers[key]
            if n not in rendered:
                path = base / f"p{n:04d}.png"
                pdf[n - 1].get_pixmap(dpi=150, alpha=False).save(path)
                rendered[n] = path.name
            yield key, n, rendered[n]


def handle_compact(evidence, destination, receipts):
    """Make compact page-pair sheets while preserving full page PNG evidence."""
    out = evidence / "compact"
    out.mkdir()
    short = [
        ("CR-001", "Z10-P42"), ("CR-002", "Z14-P46"), ("CR-003", "Z10-P17"),
        ("CR-004", "boil"), ("CR-006", "Z04-P33"), ("CR-008", "water-barriers"),
        ("CR-009", "sanitation"), ("CR-010", "first-actions"),
        ("CR-013", "water-natural-filter"), ("CR-018", "shelter-debris-hut"),
        ("CR-021", "Z09-P35"), ("CR-022", "bleeding"), ("CR-024", "food-primitive-preservation"),
        ("CR-039", "snow-water"), ("CR-044", "contents"), ("CR-044", "exhaust")
    ]
    font = ImageFont.truetype("DejaVuSans.ttf", 22)
    small = ImageFont.truetype("DejaVuSans.ttf", 16)
    for kind, receipt in receipts.items():
        for idx in range(0, len(short), 4):
            sheet = Image.new("RGB", (1196, 1700), "white")
            draw = ImageDraw.Draw(sheet)
            draw.text((27, 18), f"{kind.title()} · before and after · review candidate", fill="#192920", font=font)
            for offset, (group, key) in enumerate(short[idx:idx + 4]):
                x = 24 + 581 * (offset % 2)
                y = 65 + 807 * (offset // 2)
                draw.text((x, y), f"{group} · {key}", fill="#192920", font=font)
                for i, (phase, map_key) in enumerate([("before", "before_folios"), ("after", "folios")]):
                    number = 1 if key == "contents" else receipt[map_key].get(key)
                    file = evidence / "pages" / kind / phase / f"p{number or 0:04d}.png"
                    draw.text((x, y + 33 + i * 380),
                              f"{phase.title()} · p. {number}" if number else "Before · new topic",
                              fill="#33473b", font=small)
                    if file.exists():
                        with Image.open(file) as page:
                            page.thumbnail((520, 348))
                            sheet.paste(page, (x + (520 - page.width) // 2, y + 56 + i * 380))
                    elif number:
                        draw.text((x, y + 68 + i * 380), "Page listed in the register", fill="#444", font=small)
            sheet.save(out / f"{kind}-{idx // 4 + 1}.jpg", quality=87)
    for name in ("NEON_CORRECTION_REGISTER_CLOSURE.csv", "render-validation.json", "rendered-pages.csv"):
        shutil.copyfile(evidence / name, out / name)
    (out / "START-HERE.txt").write_text(
        "Neon correction candidate - comparative visual evidence\n"
        "The candidate remains open for independent acceptance. Contact sheets show selected page pairs at small scale.\n"
        "Use the closure register and rendered-pages.csv to find full-resolution evidence in the accompanying folder.\n",
        encoding="utf-8",
    )
    manifest(out)
    archive(destination, members(out))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-season", type=Path, required=True)
    parser.add_argument("--winter", type=Path, required=True)
    parser.add_argument("--delivery", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--cross-links", type=Path, required=True)
    parser.add_argument("--unillustrated", type=Path, required=True)
    parser.add_argument("--compact", type=Path)
    args = parser.parse_args()
    args.evidence.mkdir(parents=True)
    baseline = {"three-season": args.three_season, "winter": args.winter}
    receipts, changes, quality = {}, {}, {}
    for key, source in baseline.items():
        receipts[key], changes[key], quality[key] = check(key, args.delivery / key, source)
    rows = register_rows(receipts, baseline, read_json(args.cross_links), read_json(args.unillustrated))
    path = args.evidence / "NEON_CORRECTION_REGISTER_CLOSURE.csv"
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (args.evidence / "render-validation.json").write_text(json.dumps(quality, indent=2) + "\n")
    with (args.evidence / "rendered-pages.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["edition", "version", "topic", "pdf_page", "relative_png"])
        for kind, changed in changes.items():
            receipt = receipts[kind]
            selections = [
                ("before", baseline[kind], set(changed) | set(receipt["dropped_views"]) | {"contents"},
                 receipt["before_folios"] | {"contents": 1}),
                ("after", args.delivery / kind, set(changed) | {"contents"}, receipt["folios"] | {"contents": 1}),
            ]
            for mark, base, keys, folios in selections:
                directory = args.evidence / "pages" / kind / mark
                for key, number, name in render(directory, base / file_name(kind), sorted(keys), folios):
                    writer.writerow([kind, mark, key, number, f"pages/{kind}/{mark}/{name}"])
    manifest(args.evidence)
    if args.compact:
        handle_compact(args.evidence, args.compact, receipts)


if __name__ == "__main__":
    main()
