"""Record rendered evidence for the two Neon correction candidates."""

import argparse
from collections import Counter
import csv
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
    "CR-013": ["water-source-options", "water-media-assembly", "water-optional-media",
               "water-clarifier-flow", "water-clean-zones", "Z04-P01", "Z04-P18", "Z04-P25", "Z04-P41"],
    "CR-014": ["water-primitive-vessels"],
    "CR-018": ["shelter-quinzhee", "Z02-P39", "Z02-P41", "Z02-P42", "Z02-P43"],
    "CR-007": ["Z10-P46", "Z12-P06"],
    "CR-008": ["Z12-P14", "lake-ice-core-comparison"],
    "CR-010": ["Z01-P06", "Z01-P07", "Z01-P12"],
    "CR-012": ["Z05-P123-field", "winter-plant-photos"],
    "CR-015": ["Z08-P38", "Z09-P12"],
    "CR-019": ["Z11-P11", "Z11-P21", "Z11-P67"],
    "CR-020": ["Z04-P44", "Z04-P03"],
    "CR-021": ["Z02-P47", "Z09-P35"],
    "CR-024": ["Z14-P23", "Z14-P28", "Z14-P29", "Z14-P60", "Z14-P73", "Z14-P76"],
    "CR-031": ["Z07-P14", "Z07-P17", "Z07-P21", "Z07-P23", "Z07-P25"],
    "CR-034": ["Z02-P09", "Z02-P27", "Z02-P37", "Z02-P55"],
    "CR-025": [],
    "CR-027": ["handwash-outdoor", "water-clean-zones"],
    "CR-035": ["utilities-without-power", "Z13-P06"],
    "CR-036": [f"Z05-P{number:02d}" for number in
               [18, 27, 31, 33, 36, 43, 45, 46, 52, 53, 58, 59, 63, 66, 73, 74, 75, 83, 88, 89, 123]],
    "CR-039": ["Z04-P26", "water-stone-boiling"],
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


def raster_repetition(pdf):
    images = Counter(image["digest"] for page in pdf for image in page.get_image_info(hashes=True))
    return sum(images.values()), sum(images.values()) - len(images)


def html_missing(base):
    missing = []
    for page in [base / "references.html", *sorted((base / "reader").glob("*.html"))]:
        for tag in BeautifulSoup(page.read_text(), "html.parser").select("a[href], img[src], link[href]"):
            rel = urlsplit(tag.get("href") or tag.get("src"))
            if not rel.scheme and rel.path and not (page.parent / unquote(rel.path)).is_file():
                missing.append((page.name, rel.path))
    return missing


def check(edition, base, before, previous_folios=None):
    receipt = read_json(base / "NEON-RECEIPT.json")
    previous = html_index(before, previous_folios or receipt["before_folios"])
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
            if (key, filename) != ("fresh-air", "cold-warm.jpg"):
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
        placements, repeats = raster_repetition(pdf)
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
    with pymupdf.open(before / file_name(edition)) as pdf:
        checkpoint_placements, checkpoint_repeats = raster_repetition(pdf)
    return receipt, changed, {
        "pdf_pages": receipt["pdf_validation"]["pages"], "links": links,
        "broken_local_reader_links": len(missing), "broken_print_destinations": unresolved,
        "named_retired_operational_placements": retired, "consecutive_duplicate_views": repeated_pairs,
        "offline_only_print_strings": dead_reference, "raster_placements": placements,
        "raster_repetitions": repeats,
        "raster_repetition_rate": round(repeats / placements, 4),
        "raster_repetition_below_ten_percent": repeats * 10 < placements,
        "checkpoint_raster_repetition_rate": round(checkpoint_repeats / checkpoint_placements, 4),
        "substantive_changes": len(changed), "opening_actions_flagged_for_manual_review": comms_risk,
        "holds_preserved": True,
    }


def register_rows(receipts, baseline, cross_links, unillustrated):
    refs = read_json(DATA / "dispositions.json")
    disposition = read_json(DATA / "closure-status.json")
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
        if key == "CR-036":
            ids.add("winter-plant-photos")
        if key == "CR-041":
            ids.update(read_json(DATA / "shared-action-details.json"))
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
        ids.update(k + suffix for k in list(ids) for suffix in ("-views", "-sequence", "-field") if k + suffix in union)
        row["affected_topic_inventory"] = "; ".join(sorted(ids))
        row["implementation"] = refs[key][0]
        row["remaining_limitations"] = refs[key][1]
        row["disposition"] = disposition.get(key, "PARTIAL")
        row["closure_evidence"] = ""
        if row["disposition"] == "CLOSED":
            row["closure_evidence"] = refs[key][2]
        for kind, receipt in receipts.items():
            for field, target in [("before_folios", "before"), ("folios", "after")]:
                values = receipt[field]
                locations = (f"{topic}={values[topic]}" for topic in sorted(ids) if topic in values)
                row[f"{kind}_{target}_folio_map"] = "; ".join(locations)
            if "checkpoint_folios" in receipt:
                values = receipt["checkpoint_folios"]
                row[f"{kind}_checkpoint_folio_map"] = "; ".join(
                    f"{topic}={values[topic]}" for topic in sorted(ids) if topic in values
                )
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
        ("CR-001", "Z12-P05"), ("CR-002", "Z14-P48"), ("CR-004", "Z04-P47"), ("CR-004", "Z12-P46"),
        ("CR-008", "Z12-P18"), ("CR-009", "sanitation-cathole-check"), ("CR-013", "water-natural-filter"),
        ("CR-013", "water-clarifier-flow"), ("CR-014", "water-primitive-vessels"), ("CR-015", "Z09-P12"),
        ("CR-017", "friction-fire"), ("CR-020", "Z04-P38"), ("CR-021", "Z02-P47"),
        ("CR-022", "Z10-P20"), ("CR-026", "Z10-P38"), ("CR-028", "Z11-P41")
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
                    numbers = receipt.get("checkpoint_folios", receipt[map_key]) if phase == "before" else receipt[map_key]
                    number = 1 if key == "contents" else numbers.get(key)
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
    for name in ("NEON_CORRECTION_REGISTER_CLOSURE.csv", "render-validation.json", "rendered-pages.csv",
                 "closure-counts.json", "preliminary-visual-checks.csv", "cross-reference-results.csv"):
        shutil.copyfile(evidence / name, out / name)
    (out / "START-HERE.txt").write_text(
        "Neon correction candidate - comparative visual evidence\n"
        "The candidate remains open for independent acceptance. Contact sheets show selected page pairs at small scale.\n"
        "Use the closure register and rendered-pages.csv to find full-resolution evidence in the accompanying folder.\n",
        encoding="utf-8",
    )
    manifest(out)
    archive(destination, members(out))


def collect_visual_findings(evidence, delivery, receipts):
    """Index actually reviewed procedural artwork against the final rendered folios."""
    source = DATA / "visual-findings.csv"
    with source.open(newline="", encoding="utf-8") as stream:
        assessments = list(csv.DictReader(stream))
    seen = 0
    with (evidence / "preliminary-visual-checks.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["edition", "topic", "folio", "check", "visible_action", "remaining_visual_limit", "assets"])
        for kind, receipt in receipts.items():
            articles = html_index(delivery / kind, (a["topic"] for a in assessments))
            for row in assessments:
                key = row["topic"]
                if key not in articles:
                    continue
                assets = [Path(img["src"]).name for img in articles[key].select("img")]
                if not assets and row["check"] != "BLOCKED":
                    raise ValueError(f"Missing reviewed artwork: {kind}/{key}")
                writer.writerow([kind, key, receipt["folios"][key], row["check"],
                                 row["visible_action"], row["remaining_visual_limit"], "; ".join(assets)])
                seen += 1
        plates = read_json(DATA / "procedure-plates.json")
        with (DATA / "plate-visual-checks.csv").open(newline="", encoding="utf-8") as reviewed:
            results = list(csv.DictReader(reviewed))
        for kind, receipt in receipts.items():
            for finding in results:
                parent = finding["parent"]
                if parent not in receipt["folios"]:
                    continue
                filename = plates[parent]["image"][0]
                matches = []
                for suffix in ("-views", "-sequence"):
                    key = parent + suffix
                    page = delivery / kind / "reader" / (key + ".html")
                    if key not in receipt["folios"] or not page.exists():
                        continue
                    card = BeautifulSoup(page.read_text(), "html.parser").article
                    if any(Path(img["src"]).name == filename for img in card.select("img")):
                        matches.append(key)
                if len(matches) != 1:
                    raise ValueError(f"Ambiguous reviewed plate: {kind}/{parent}: {matches}")
                key = matches[0]
                writer.writerow([kind, key, receipt["folios"][key], finding["check"],
                                 finding["visible_action"], finding["remaining_visual_limit"], filename])
                seen += 1
    return seen


def collect_cross_references(evidence, delivery, receipts):
    reviews = read_json(DATA / "cross-reference-review.json")
    targets = {target for review in reviews.values() for target, _, _ in review["checkpoint_target_review"]}
    targets.update(review["supported_action"][0] for review in reviews.values() if review.get("supported_action"))
    fields = ("edition", "topic", "source_folio", "checkpoint_destination", "checkpoint_action_review",
              "current_destination", "destination_folio", "rendered_label", "destination_artwork")
    with (evidence / "cross-reference-results.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(fields)
        for kind, receipt in receipts.items():
            articles = html_index(delivery / kind, receipt["folios"])
            for source in sorted(set(articles) | set(reviews)):
                review = reviews.get(source, {"checkpoint_target_review": []})
                article = articles.get(source)
                for target, verdict, _ in review["checkpoint_target_review"]:
                    writer.writerow([kind, source, receipt["folios"].get(source), target, verdict, "", "", "", ""])
                if article is None:
                    continue
                for anchor in article.select(".related a[href]"):
                    label = anchor.get_text(" ", strip=True)
                    if not label.startswith(("Illustrated", "Background")):
                        continue
                    key = Path(anchor["href"]).stem
                    art = [Path(img["src"]).name for img in articles[key].select("img")] if key in articles else []
                    if label.startswith("Illustrated") and not art:
                        raise ValueError(f"Illustrated action has no artwork: {kind}/{source} → {key}")
                    writer.writerow([kind, source, receipt["folios"][source], "", "", key,
                                     receipt["folios"].get(key), label, "; ".join(art)])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-season", type=Path, required=True)
    parser.add_argument("--winter", type=Path, required=True)
    parser.add_argument("--delivery", type=Path, required=True)
    parser.add_argument("--evidence", type=Path, required=True)
    parser.add_argument("--cross-links", type=Path, required=True)
    parser.add_argument("--unillustrated", type=Path, required=True)
    parser.add_argument("--compact", type=Path)
    parser.add_argument("--checkpoint", type=Path, help="Verified previous Neon edition folder containing both builds")
    args = parser.parse_args()
    args.evidence.mkdir(parents=True)
    baseline = {"three-season": args.three_season, "winter": args.winter}
    receipts, changes, quality = {}, {}, {}
    comparison = {key: args.checkpoint / key if args.checkpoint else source for key, source in baseline.items()}
    for key, source in comparison.items():
        old = None
        if args.checkpoint:
            old = read_json(source / "NEON-RECEIPT.json")
            expected = {
                "three-season": ("872a2a926482a438516514ea504f5f7e84b829d1", "10a72c40423109927ff0ea7728f158365777ef6b0d4b0d95575f6da275144104"),
                "winter": ("71fb2b86b1f6cad29e02af8d0927621fcadbe12d", "c282c65a6f43c9945d58ee2808b7568bfe330e921609feff8763427c9af21b60"),
            }[key]
            if (old["source_commit"], digest(source / file_name(key))) != expected:
                raise ValueError(f"Unexpected continuation checkpoint for {key}")
        receipts[key], changes[key], quality[key] = check(
            key, args.delivery / key, source, old["folios"] if old else None
        )
        if old:
            receipts[key]["checkpoint_folios"] = old["folios"]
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
            previous_number = receipt.get("checkpoint_folios", receipt["before_folios"])
            selections = [
                ("before", comparison[kind],
                 set(changed) | (set(previous_number) - set(receipt["folios"])) | {"contents"},
                 previous_number | {"contents": 1}),
                ("after", args.delivery / kind, set(changed) | {"contents"}, receipt["folios"] | {"contents": 1}),
            ]
            for mark, base, keys, folios in selections:
                directory = args.evidence / "pages" / kind / mark
                for key, number, name in render(directory, base / file_name(kind), sorted(keys), folios):
                    writer.writerow([kind, mark, key, number, f"pages/{kind}/{mark}/{name}"])
    reviewed = collect_visual_findings(args.evidence, args.delivery, receipts)
    collect_cross_references(args.evidence, args.delivery, receipts)
    status_counts = Counter(row["disposition"] for row in rows)
    if sum(status_counts.values()) != 45:
        raise ValueError("Incomplete correction register")
    (args.evidence / "closure-counts.json").write_text(json.dumps(status_counts, indent=2) + "\n")
    manifest(args.evidence)
    print(f"{len(rows)} groups, {reviewed} edition-specific preliminary visual checks", flush=True)
    if args.compact:
        handle_compact(args.evidence, args.compact, receipts)


if __name__ == "__main__":
    main()
