"""Install the Three-Season visual edit after assigning the approved folios."""

from pathlib import Path
import json
import shutil
import re
from html import escape

from bs4 import BeautifulSoup

SOURCE = Path(__file__).resolve().parents[1] / "editions/three-season/visuals"


def apply_three_season_visuals(articles, reader):
    catalog = json.loads((SOURCE / "catalog.json").read_text())
    decisions = json.loads((SOURCE / "placements.json").read_text())
    callouts = json.loads((SOURCE / "callouts.json").read_text())
    active = set()
    for key, article in articles.items():
        soup = BeautifulSoup(article, "html.parser")
        edit_operating_text(soup, key)
        for img in soup.select("img"):
            original = Path(img["src"]).name
            rule = decisions.get(key + "/" + original, decisions.get(original))
            if rule is None and key in additional() and original.endswith(".svg"):
                rule = "REMOVE"
            if rule is None:
                raise ValueError(f"Unreviewed visual: {key}/{original}")
            fig = img.find_parent("figure")
            caption = fig.figcaption
            if rule == "REMOVE":
                if caption.h3:
                    # Numbered panel captions contain the actual field procedure.
                    img.decompose()
                else:
                    fig.decompose()
                continue
            entry = catalog[rule]
            active.add(rule)
            img["src"] = "assets/" + rule
            if rule != original:
                img["alt"] = entry["detail"]
            if caption.h3:
                label = soup.new_tag("small", attrs={"class": "visual-medium"})
                label.string = entry["medium"]
                caption.append(label)
            else:
                description = entry["detail"]
                if rule == original:
                    description = re.sub(
                        r"^(?:Original illustration|Illustration|Training photograph|U.S. Army illustration)\.\s*",
                        "",
                        caption.get_text(" ", strip=True),
                    )
                caption.clear()
                caption.append(entry["medium"] + ". " + description)
            full_size = soup.new_tag(
                "a", href=img["src"], attrs={"class": "figure-credit"}
            )
            full_size.string = "Full-size image"
            caption.append(" ")
            caption.append(full_size)
            if entry.get("credit"):
                link = soup.new_tag(
                    "a",
                    href="../records/visual-credits.html#" + rule,
                    attrs={
                        "class": "figure-credit",
                        "aria-label": "Source and license for this figure",
                    },
                )
                link.string = "Credit"
                caption.append(" ")
                caption.append(link)
        if not soup.select_one("img") and "illustrated-card" in soup.article.get(
            "class", []
        ):
            soup.article["class"].remove("illustrated-card")
            soup.article["class"].append("text-card")
        article = str(soup)
        for old, new in callouts.get(key, {}).items():
            article = article.replace(old, new)
        articles[key] = article
    for names in additional().values():
        active.update(names)
    for name in active:
        image = SOURCE / "images" / name
        if image.is_file():
            shutil.copyfile(image, reader / "assets" / name)
        if not (reader / "assets" / name).is_file():
            raise FileNotFoundError(name)
    with (reader / "master.css").open("a") as css:
        css.write(VIEW_STYLE)
        css.write(
            "\n.visual-medium{display:block;font-size:.8em;color:#484e48}.figure-credit{font-size:.75em}.panel img{object-fit:contain;background:#f4f1e9}\n"
        )
        css.write(
            "@media print{.figure-credit{display:none}.sheet.detail.illustrated-card .figure-plate img{height:3.2in}.sheet .layout .panel img{max-height:1.98in}.sheet .lead .panel:first-child img{max-height:2.68in}.sheet.field-sequence .panel img{max-height:1.70in}}\n"
        )
    # Ship only assets actually referenced by a field page.
    for path in (reader / "assets").iterdir():
        if path.is_file() and path.name not in active:
            path.unlink()
    return active


def write_visual_references(output):
    catalog = json.loads((SOURCE / "catalog.json").read_text())
    records = output / "records"
    shutil.copyfile(SOURCE / "catalog.json", records / "visual-credits.json")
    from verify_master_delivery import EQUIPMENT
    import csv

    with (records / "equipment-reading-index.tsv").open("w", newline="") as stream:
        writer = csv.writer(stream, delimiter="\t")
        writer.writerow(
            ("page", "technique", "figure_count", "terms_in_numbered_actions")
        )
        for html in sorted((output / "reader").glob("*.html")):
            if html.stem == "index" or html.stem.startswith("directory-"):
                continue
            article = BeautifulSoup(html.read_text(), "html.parser").article
            actions = " ".join(
                el.get_text(" ", strip=True)
                for el in article.select(
                    ".procedure li, .panel figcaption, .view-steps li"
                )
            )
            terms = [
                label
                for label, pattern in EQUIPMENT.items()
                if re.search(pattern, actions, re.I)
            ]
            writer.writerow(
                (
                    html.stem,
                    article.h2.get_text(" ", strip=True),
                    len(article.select("img")),
                    ", ".join(terms),
                )
            )
    rows = []
    for name, entry in sorted(catalog.items()):
        source = entry["source"]
        source_link = escape(source)
        if source.startswith("http"):
            source_link = f'<a href="{escape(source, quote=True)}">Original source</a>'
        elif source.startswith("records/"):
            source_link = '<a href="field-art.md">Field art records</a> · <a href="ASSET_INVENTORY.md">Pilot inventory</a>'
        license_name = escape(entry.get("license", ""))
        if entry.get("license_url"):
            license_name = f'<a href="{escape(entry["license_url"], quote=True)}">{license_name}</a>'
        rows.append(
            f'<li id="{escape(name)}"><b>{escape(name)}</b> · {escape(entry["medium"])}<br>{escape(entry.get("credit", ""))} {source_link} {license_name}</li>'
        )
    (records / "visual-credits.html").write_text(
        '<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Three-Season figure credits</title><link rel="stylesheet" href="../reader/master.css">'
        '<main class="sheet"><a href="../references.html">References</a><h1>Three-Season figure credits</h1>'
        "<p>Photographs are reproduced at reader resolution. The full image, creator and reuse terms are identified in the source record. "
        "Instructional illustrations depict selected details. Source records identify the generated artwork and manual extracts.</p><ul>"
        + "".join(rows)
        + "</ul></main></html>"
    )
    # Preserve the archived action text and evidence links. The original
    # illustrated atlas remains in the preserved input master.
    library = output / "reference-library" / "reader"
    for page in library.glob("Z*.html"):
        source = page.read_text()
        pattern = r'<img\b[^>]*\bsrc="visuals/[^"]+\.svg"[^>]*>'
        cleaned, count = re.subn(pattern, "", source)
        if count:
            cleaned = cleaned.replace(
                "<figcaption>", "<figcaption>Archived figure description. ", 1
            )
            page.write_text(cleaned)
    for path in (library / "visuals").glob("*.svg"):
        path.unlink()
    (library / "visuals").rmdir()
    additions = additional()
    shutil.copytree(
        SOURCE / "reference", output / "reference-library/manuals", dirs_exist_ok=True
    )
    for key in SAFE_STORAGE:
        page = library / (key + ".html")
        if page.exists():
            html = BeautifulSoup(page.read_text(), "html.parser")
            edit_operating_text(html, key, archive=True)
            page.write_text(str(html))
    for key, images in additions.items():
        page = library / (key + ".html")
        if page.exists():
            html = BeautifulSoup(page.read_text(), "html.parser")
            destination = "../../reader/" + key + "-views.html"
            link = html.new_tag("a", href=destination)
            link.string = "View the instructional figures and specimen records"
            html.article.h1.insert_after(link)
            page.write_text(str(html))
    (output / "reference-library" / "VISUAL-EDIT.txt").write_text(
        "Three-Season evidence reading copy. Original conceptual plates are retained as descriptions only. "
        "The input manifest and build receipt describe the historical illustrated source. The Ely map extract is retained.\n"
    )


def additional():
    return json.loads((SOURCE / "additional.json").read_text())


def insert_view_sheets(articles, titles, folios, edition, additions, footer):
    catalog = json.loads((SOURCE / "catalog.json").read_text())
    lessons = json.loads((SOURCE / "demonstrations.json").read_text())
    for key, figures in additions.items():
        if key not in articles:
            continue
        view = key + "-views"
        title = titles[key]
        titles[view] = title + " · field views"
        procedure = BeautifulSoup(articles[key], "html.parser")
        link = procedure.new_tag("a", href=view + ".html")
        link.string = f"Illustrated detail · p. {folios[view]}"
        nav = procedure.new_tag("p", attrs={"class": "related"})
        nav.append(link)
        procedure.article.footer.insert_before(nav)
        articles[key] = str(procedure)
        blocks = []
        for filename in figures:
            data = catalog[filename]
            label = escape(data["detail"])
            blocks.append(
                f'<figure><a href="assets/{filename}"><img src="assets/{filename}" alt="{label}"></a><figcaption><strong>{escape(data["medium"])}.</strong> {label} <a class="figure-credit" href="../records/visual-credits.html#{filename}">Credit</a></figcaption></figure>'
            )
        row = lessons.get(key, [])
        steps = (
            '<ol class="view-steps">'
            + "".join("<li>" + escape(v) + "</li>" for v in row)
            + "</ol>"
            if row
            else ""
        )
        if key.startswith("Z05") and not steps:
            steps = '<ol class="view-steps"><li>Read the scientific name and accession before comparing specimens.</li><li>Compare the visible parts with the complete regional key and the dangerous lookalikes on the preceding page.</li><li>Leave the specimen untouched if a required part, seasonal character or expert identification is missing.</li></ol>'
        articles[view] = (
            f'<article id="{view}" class="sheet view-sheet"><header><p class="kicker">Field views · {key}</p><h2>{escape(title)}</h2></header>'
            + f'<div class="specimens figures-{len(figures)}">'
            + "".join(blocks)
            + "</div>"
            + steps
            + f'<p class="related"><a href="{key}.html">Procedure · p. {folios[key]}</a></p>'
            + footer(folios[view], edition)
            + "</article>"
        )


VIEW_STYLE = """
.specimens {display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:1rem}
.specimens figure {margin:0}.specimens img{width:100%;height:340px;object-fit:contain}
.specimens figcaption {line-height:1.35;font-size:1rem}.view-steps li{margin-bottom:.35em}
@media print{
.view-sheet h2{font-size:24pt}.specimens{gap:.12in;grid-template-columns:repeat(2,minmax(0,1fr))}
.specimens.figures-1{grid-template-columns:1fr}.specimens img{height:3.65in}
.specimens.figures-1 img{height:4.6in}.specimens.figures-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.specimens.figures-3 img{height:3.1in}.specimens figcaption,.view-steps{font-size:10.6pt}
}
"""


SAFE_STORAGE = {
    "Z06-P31": (
        "Prevent injuries around firearms",
        [
            "Treat any firearm you encounter as loaded. Leave an unfamiliar firearm alone and keep people away from it.",
            "A trained custodian should secure firearms unloaded in a locked container and keep ammunition locked separately. Keep keys and access codes away from children.",
            "For an unattended firearm, note the location from a safe distance and notify the land manager or emergency services.",
        ],
    ),
    "Z06-P32": (
        "Keep firearms secured during transport",
        [
            "Have a trained custodian secure the unloaded firearm in its case before anyone enters a vehicle or tackles an obstacle.",
            "Keep children and bystanders away from the case. Store ammunition separately and comply with current transport requirements.",
            "If the case is damaged or its contents may be obstructed, keep it secured and consult a qualified professional.",
        ],
    ),
    "Z06-P33": (
        "Make people visible on shared hunting land",
        [
            "Check the current season, trail notices and visibility requirements before entering the area.",
            "Use conspicuous clothing visible from all directions. Keep children and companions within sight and use established trails.",
            "If visibility or communication is lost, stop together on a safe route. Leave the area by the known approach if activity makes continued travel unsafe.",
        ],
    ),
    "Z06-P34": (
        "Prevent injuries from exposed archery equipment",
        [
            "Keep sharp points fully covered inside a rigid guard or closed case. Keep loose or damaged equipment away from children and walking routes.",
            "Leave unattended equipment in place. Make its location known to a trained custodian from a safe distance.",
            "Keep damaged shafts or cracked guards out of service. Arrange professional inspection before further handling.",
        ],
    ),
}


def edit_operating_text(soup, key, archive=False):
    if key in SAFE_STORAGE:
        title, steps = SAFE_STORAGE[key]
        heading = soup.article.find("h1" if archive else "h2")
        heading.string = title
        listing = soup.article.select_one("ol.actions" if archive else "ol.procedure")
        listing.clear()
        for step in steps:
            li = soup.new_tag("li")
            li.string = step
            listing.append(li)
        for node in soup.article.select(
            "p.conditions,p.lede,p.objective,p.failure,p.stop"
        ):
            node.decompose()
        if archive:
            for node in soup.article.select("figure,aside"):
                node.decompose()
    if key.startswith("Z05") and not archive:
        for string in list(soup.article.find_all(string=True)):
            text = str(string)
            text = re.sub(
                r"Document diagnostic traits of (.+?) and contrasting lookalikes under permanent consumption HOLD\.",
                r"Observe \1 and compare its dangerous lookalikes. Keep unknown specimens out of food.",
                text,
            )
            text = text.replace(
                "Unverified draft cues:", "Features to verify with a regional key:"
            )
            text = text.replace(
                "Use the comparisons and draft traits in the taxonomic register for qualified regional review.",
                "Compare multiple independent features on the same plant or fungus with a current regional key.",
            )
            text = text.replace(
                "keep WITHHELD_HOLD and check site and species protections before any specialist fieldwork.",
                "leave the specimen in place and check protections before collecting anything.",
            )
            text = text.replace(
                "Keep consumption on WITHHELD_HOLD.", "Do not eat the specimen."
            )
            text = text.replace(
                "WITHHELD_HOLD", "unsuitable for a food decision"
            ).replace("permanent consumption HOLD", "a strict no-consumption rule")
            if text != str(string):
                string.replace_with(text)


def add_reader_routes(articles, folios, titles):
    routes = json.loads((SOURCE / "routes.json").read_text())
    manual_routes = {
        45: 1,
        46: 1,
        47: 3,
        48: 1,
        49: 1,
        50: 1,
        51: 4,
        52: 1,
        53: 1,
        54: 1,
        55: 1,
        56: 1,
        57: 1,
        58: 1,
        59: 1,
        60: 1,
        61: 1,
        62: 1,
        70: 6,
        71: 6,
        72: 6,
    }
    for key, article in articles.items():
        if key.endswith("-views"):
            continue
        dests = routes.get(key, [])
        destinations = [t if t in articles else t.removesuffix("-views") for t in dests]
        destinations = [
            t for t in destinations if t in articles and "<img " in articles[t]
        ]
        volume = (
            manual_routes.get(int(key.split("P")[-1]))
            if key.startswith("Z14-P")
            else None
        )
        if not destinations and not volume:
            continue
        soup = BeautifulSoup(article, "html.parser")
        nav = soup.new_tag("p", attrs={"class": "related supplemental-route"})
        for target in destinations:
            if soup.select_one(f'a[href="{target}.html"]'):
                continue
            if nav.contents:
                nav.append(" · ")
            link = soup.new_tag("a", href=target + ".html")
            link.string = (
                titles[target].replace(" · field views", "") + f" · p. {folios[target]}"
            )
            nav.append(link)
        if volume:
            if nav.contents:
                nav.append(" · ")
            link = soup.new_tag(
                "a",
                href=f"../reference-library/manuals/USDA-Complete-Guide-to-Home-Canning-Guide-{volume}.pdf",
            )
            link.string = f"USDA canning guide {volume} (offline reference)"
            nav.append(link)
        if nav.contents:
            soup.article.footer.insert_before(nav)
            articles[key] = str(soup)


def finish_pdf(pdf, output):
    """Keep internal folio links portable and make source manuals travel with the standalone PDF."""
    for page in pdf:
        for link in page.get_links():
            if link["kind"] != 3:
                continue
            target = Path(link["file"])
            if target.suffix.lower() in (".jpg", ".png", ".webp"):
                page.delete_link(link)
            elif (output / "reference-library/manuals" / target.name).is_file():
                # A GoToE child destination addresses a named file in the attachment tree.
                pdf.xref_set_key(
                    link["xref"],
                    "A",
                    f"<</S/GoToE/D[0/Fit]/T<</R/C/N({target.name})>>>>",
                )
            else:
                raise ValueError(f"Unexpected nonportable PDF link {target.name}")
    for source in [
        output / "records/visual-credits.json",
        output / "records/visual-credits.html",
        *sorted((output / "reference-library/manuals").glob("*.pdf")),
    ]:
        pdf.embfile_add(
            source.name,
            source.read_bytes(),
            filename=source.name,
            desc=source.stem.replace("-", " "),
        )
