"""Build the chapter review and disposition registers from two actual deliveries."""

import argparse
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from html import escape
from pathlib import Path

import cairosvg
import pymupdf
from bs4 import BeautifulSoup
from PIL import Image

SOURCE = Path(__file__).resolve().parents[1] / "editions/three-season/visuals"


def read(p):
    return json.loads(p.read_text())


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def csvfile(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def chapter(key):
    return key[:3] if re.match(r"Z\d\d-", key) else "Opening"


def unique(values):
    return " | ".join(dict.fromkeys(str(v) for v in values if v))


def asset_class(name, title):
    if not name.endswith(".svg"):
        return (
            "Documentary photograph"
            if "training" in name
            else "Original raster field figure"
        )
    if name.startswith("plate-Z05") or name.startswith("plate-Z08"):
        return "Conceptual material or species panel"
    if name.startswith(("plate-Z10", "plate-Z12", "plate-Z15")):
        return "Conceptual hazard or response panel"
    if name.startswith(("plate-Z09", "plate-Z11")):
        return "Flat tool or navigation schematic"
    if name.startswith(("plate-Z06", "plate-Z07")):
        return "Wildlife or regulatory panel"
    return "Conceptual setup, equipment or procedure panel"


def mini(src, dest):
    if dest.exists():
        return
    if src.suffix == ".svg":
        src = io.BytesIO(cairosvg.svg2png(url=str(src), output_width=1080))
    with Image.open(src) as im:
        im.thumbnail((1100, 1050))
        im.convert("RGB").save(dest, quality=81, method=3)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("baseline", "corrected", "review"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    base, out, review = map(Path.resolve, (args.baseline, args.corrected, args.review))
    for name in ("before", "after", "chapters", "pages-before", "pages-after"):
        (review / name).mkdir(exist_ok=True, parents=True)
    old = read(base / "MASTER-RECEIPT.json")
    new = read(out / "MASTER-RECEIPT.json")
    catalog = read(out / "records/visual-credits.json")
    rules = read(SOURCE / "placements.json")
    baseline = read(SOURCE / "baseline-placements.json")
    rows, subjects = [], []
    actual = defaultdict(list)
    articles = {}
    for key, folio in sorted(new["folios"].items(), key=lambda kv: kv[1]):
        if key.startswith("directory-"):
            continue
        soup = BeautifulSoup(
            (out / "reader" / (key + ".html")).read_text(), "html.parser"
        )
        art = soup.article
        articles[key] = art
        for img in art.select("img"):
            n = Path(img["src"]).name
            actual[key].append(n)
            mini(out / "reader/assets" / n, review / "after" / (n + ".webp"))
    for r in baseline:
        key, original, h = r["key"], r["original"], r["sha256"]
        assert digest(base / "reader/assets" / original) == h
        target = rules[key + "/" + original]
        ent = catalog.get(target, {})
        disposition = (
            "REMOVE"
            if target == "REMOVE"
            else "KEEP"
            if ent["sha256"] == h
            else "REPLACE"
        )
        if target != "REMOVE":
            assert target in actual[key], (key, target)
        mini(
            base / "reader/assets" / original, review / "before" / (original + ".webp")
        )
        rows.append(
            dict(
                technique_id=key,
                chapter=chapter(key),
                original_folio=old["folios"][key],
                corrected_folio=new["folios"][key],
                title=articles[key].h2.get_text(" ", strip=True),
                original=original,
                original_sha256=h,
                original_class=asset_class(original, r["caption"]),
                disposition=disposition,
                corrected="" if target == "REMOVE" else target,
                corrected_sha256=ent.get("sha256", ""),
                medium=ent.get("medium", ""),
                steps_or_detail=ent.get(
                    "detail", "Underlying instructions retained in the field topic."
                ),
                source=ent.get("source", ""),
                credit=ent.get("credit", ""),
                limitations=ent.get("limitations", "") or "",
                winter_id_title_and_source_hash_match=r["winter_match"],
            )
        )
    for key, names in actual.items():
        for n in names:
            if any(x["technique_id"] == key and x["corrected"] == n for x in rows):
                continue
            ent = catalog[n]
            rows.append(
                dict(
                    technique_id=key,
                    chapter=chapter(key),
                    original_folio=old["folios"].get(key.removesuffix("-views"), ""),
                    corrected_folio=new["folios"][key],
                    title=articles[key].h2.get_text(" ", strip=True),
                    original="",
                    original_sha256="",
                    original_class="",
                    disposition="ADD",
                    corrected=n,
                    corrected_sha256=ent["sha256"],
                    medium=ent["medium"],
                    steps_or_detail=ent["detail"],
                    source=ent["source"],
                    credit=ent.get("credit", ""),
                    limitations=ent.get("limitations", "") or "",
                    winter_id_title_and_source_hash_match=False,
                )
            )
    rows.sort(key=lambda r: r["corrected_folio"])
    csvfile(review / "placements.csv", rows)
    originals = defaultdict(list)
    for r in rows:
        if r["original_sha256"]:
            originals[r["original_sha256"]].append(r)
    register = []
    for h, rs in originals.items():
        counts = Counter(r["disposition"] for r in rs)
        reg = {
            k: unique(r[k] for r in rs)
            for k in (
                "original",
                "original_class",
                "chapter",
                "technique_id",
                "original_folio",
                "corrected_folio",
                "corrected",
                "corrected_sha256",
                "medium",
                "steps_or_detail",
                "source",
                "credit",
                "limitations",
            )
        }
        register.append(
            dict(
                original_sha256=h,
                disposition=next(x for x in ("KEEP", "REPLACE", "REMOVE") if counts[x]),
                **reg,
                original_locations=len(rs),
                inspection="Baseline image inventoried. Corrected placement reconciled with final HTML and PDF folio. Editorial review scope is recorded separately.",
            )
        )
    csvfile(review / "visual-disposition.csv", register)
    added = []
    for h in sorted({v["sha256"] for v in catalog.values()} - set(originals)):
        matches = [r for r in rows if r["corrected_sha256"] == h]
        added.append(
            dict(
                sha256=h,
                **{
                    k: unique(r[k] for r in matches)
                    for k in (
                        "corrected",
                        "technique_id",
                        "corrected_folio",
                        "medium",
                        "steps_or_detail",
                        "source",
                        "credit",
                        "limitations",
                    )
                },
            )
        )
    csvfile(review / "new-visuals.csv", added)
    for key, art in articles.items():
        if key.endswith("-views"):
            continue
        related = []
        for link in art.select("a[href]"):
            dest = link["href"]
            target = Path(dest).stem
            if dest.endswith(".pdf") and "manuals/" in dest:
                related.append(dest)
            elif (
                target in actual
                and actual[target]
                and target != key
                and link.find_parent("p", class_="related")
            ):
                related.append(target)
        state = (
            "Direct field figure"
            if actual[key]
            else "Linked illustrated detail"
            if related
            else "Text with no verified illustrated procedure link"
        )
        subjects.append(
            dict(
                technique_id=key,
                chapter=chapter(key),
                original_folio=old["folios"].get(key, ""),
                corrected_folio=new["folios"][key],
                title=art.h2.get_text(" ", strip=True),
                coverage=state,
                figures=unique(actual[key]),
                related=unique(related),
                steps=unique(
                    n.get_text(" ", strip=True)
                    for n in art.select(".procedure li, .panel h3")
                ),
                qualification="An asset or link establishes availability. Full procedural sufficiency requires review of the specific actions, views and limitations.",
            )
        )
    csvfile(review / "technique-coverage.csv", subjects)
    archive = []
    for r in read(base / "reference-library/reader/asset-manifest.json"):
        p = base / "reference-library/reader" / r["file"]
        assert digest(p) == r["sha256"]
        archive.append(
            dict(
                asset=r["file"],
                sha256=r["sha256"],
                technique_id=r["page"],
                disposition="REMOVE",
                result="Historical conceptual SVG withdrawn from the separate reference reading copy.",
            )
        )
    for p in (base / "reference-library/reader/maps").iterdir():
        if not p.is_file():
            continue
        matches = [
            f.stem
            for f in (base / "reference-library/reader").glob("Z*.html")
            if "maps/" + p.name in f.read_text()
        ]
        archive.append(
            dict(
                asset="maps/" + p.name,
                sha256=digest(p),
                technique_id=unique(matches),
                disposition="KEEP",
                result="Documentary map retained.",
            )
        )
    csvfile(review / "reference-disposition.csv", archive)
    counts = Counter(r["disposition"] for r in register)
    classes = defaultdict(Counter)
    for r in register:
        classes[r["original_class"]][r["disposition"]] += 1
    unique_media = {v["sha256"]: v["medium"] for v in catalog.values()}
    class_counts = dict(Counter(unique_media.values()))
    coverage = Counter(s["coverage"] for s in subjects)
    summary = dict(
        original_unique=len(originals),
        baseline_placements=len(baseline),
        original_dispositions=dict(counts),
        corrected_unique=len(unique_media),
        new_to_edition_unique=len(added),
        corrected_placements=sum(map(len, actual.values())),
        corrected_medium=class_counts,
        original_classes=classes,
        techniques=len(subjects),
        coverage=coverage,
        corrected_pages=new["PDF"]["pages"],
        baseline_pages=old["PDF"]["pages"],
        reference_dispositions=Counter(r["disposition"] for r in archive),
        winter_matched_original_placements=sum(r["winter_match"] for r in baseline),
        specialist_holds=new["held_technical_sheets"],
    )
    (review / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n"
    )
    css = """body{font:17px/1.5 system-ui;color:#23352e;max-width:1000px;margin:30px auto;padding:0 18px}a{color:#12584a}h1,h2{line-height:1.15}figure{margin:0}img{display:block;max-width:100%;max-height:210px;object-fit:contain}figcaption,small{font-size:.85em}.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:12px}section{padding:12px 0;border-bottom:1px solid #ccc}details{margin:8px 0}summary{cursor:pointer}td,th{text-align:left;padding:4px 12px;border-bottom:1px solid #ddd}@media(max-width:650px){body{font-size:15px}.pair{gap:5px}}"""
    (review / "style.css").write_text(css)

    def head(title, sub=False):
        return (
            '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'
            + escape(title)
            + '</title><link rel="stylesheet" href="'
            + ("../" if sub else "")
            + 'style.css"><main><h1>'
            + escape(title)
            + "</h1>"
        )

    index = [
        head("Three-Season visual review"),
        f'<p>{len(originals)} original field figures in {len(baseline)} placements. {counts["KEEP"]} kept, {counts["REPLACE"]} replaced and {counts["REMOVE"]} removed.</p><p>Each chapter contains the complete placement register with before and after images and the rendered PDF pages. The coverage table identifies subjects that still lack an illustrated procedure link.</p><p><a href="visual-disposition.csv">Original figures</a> · <a href="placements.csv">Every placement</a> · <a href="new-visuals.csv">New figures and sources</a> · <a href="technique-coverage.csv">Technique coverage</a> · <a href="reference-disposition.csv">Separate reference figures</a> · <a href="summary.json">Counts by class</a></p>',
    ]
    docs = [
        pymupdf.open(base / "survival-field-guide-three-season.pdf"),
        pymupdf.open(out / "survival-field-guide-three-season.pdf"),
    ]

    def facsimile(i, page):
        d = "pages-after" if i else "pages-before"
        fp = review / d / (str(page) + ".webp")
        if not fp.exists():
            pix = docs[i][page - 1].get_pixmap(dpi=112, alpha=False)
            Image.frombytes("RGB", (pix.width, pix.height), pix.samples).save(
                fp, quality=78, method=2
            )
        return "../" + d + "/" + fp.name

    index.append(
        "<h2>Pages identified at acceptance review</h2><table><tr><th>Topic</th><th>Delivered PDF</th><th>Corrected PDF</th><th>Detail</th></tr>"
    )
    for page in (6, 7, 9, 16, 68, 75, 84, 146):
        for key, old_page in old["folios"].items():
            if old_page != page or key not in articles:
                continue
            title = escape(articles[key].h2.get_text(" ", strip=True))
            new_page = new["folios"][key]
            detail = new["folios"].get(key + "-views")
            detail_link = (
                f'<a href="{facsimile(1,detail)[3:]}">p. {detail}</a>' if detail else ""
            )
            index.append(
                f'<tr><td>{title}</td><td><a href="{facsimile(0,page)[3:]}">p. {page}</a></td><td><a href="{facsimile(1,new_page)[3:]}">p. {new_page}</a></td><td>{detail_link}</td></tr>'
            )
    index.append("</table><h2>Chapters</h2>")
    for c in ["Opening"] + sorted({r["chapter"] for r in rows} - {"Opening"}):
        name = (
            "First field lessons"
            if c == "Opening"
            else articles[
                next(s["technique_id"] for s in subjects if s["chapter"] == c)
            ]
            .select_one(".kicker")
            .get_text(" ", strip=True)
        )
        records = [r for r in rows if r["chapter"] == c]
        ss = [s for s in subjects if s["chapter"] == c]
        gaps = sum("no verified" in s["coverage"] for s in ss)
        index.append(
            f'<section><a href="chapters/{c}.html">{escape(name)}</a> · {len(records)} placement records · {gaps} topics without a verified illustrated link</section>'
        )
        html = [head(name, True), '<p><a href="../index.html">All chapters</a></p>']
        bytopic = defaultdict(list)
        for r in records:
            bytopic[r["technique_id"]].append(r)

        def view(folder, n, label):
            if not n:
                return "<p>" + escape(label) + "</p>"
            u = f"../{folder}/{escape(n,quote=True)}.webp"
            return f'<figure><a href="{u}"><img loading="lazy" src="{u}" alt="{escape(label,quote=True)}"></a><figcaption>{escape(label)}</figcaption></figure>'

        for ix, (key, rs) in enumerate(bytopic.items()):
            first = rs[0]
            op = first["original_folio"]
            np = first["corrected_folio"]
            html.append(
                f'<details {"open" if ix==0 else ""}><summary>{escape(first["title"])} · {escape(key)} · p. {np}</summary><p>'
            )
            if op:
                html.append(f'<a href="{facsimile(0,op)}">Original PDF p. {op}</a> · ')
            html.append(f'<a href="{facsimile(1,np)}">Corrected PDF p. {np}</a></p>')
            for r in rs:
                html.append(
                    "<section><strong>"
                    + r["disposition"]
                    + '</strong><div class="pair">'
                    + view(
                        "before", r["original"], r["original"] or "New visual position"
                    )
                    + view(
                        "after",
                        r["corrected"],
                        r["steps_or_detail"] if r["corrected"] else "Panel removed",
                    )
                    + "</div></section>"
                )
            html.append("</details>")
        html.append("</main></html>")
        (review / "chapters" / (c + ".html")).write_text("".join(html))
    (review / "index.html").write_text("".join(index) + "</main></html>")
    for d in docs:
        d.close()
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
