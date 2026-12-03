#!/usr/bin/env python3
"""Compose the two offline field masters from the corrected pilot and verified seasonal libraries."""
import argparse
from collections import Counter
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import shutil
import tempfile
import unicodedata

from bs4 import BeautifulSoup
import pymupdf
from playwright.sync_api import sync_playwright

from build_foundations import ROOT, ZONES, inline_emphasis, require

PILOT = ROOT / "pilot"
MASTER = ROOT / "master"
EDITION_NAMES = {"three-season": "Three-Season", "winter": "Winter"}
FIELD_ORDER = (
    "first-actions", "shelter", "bedding", "rain", "fiber-ties", "wood-working",
    "fire", "friction-fire", "tend", "water", "raw-water", "boil", "snow-water",
    "known-food", "bleeding", "cold-care", "heat-care", "water-barriers",
    "sanitation", "equipment-limits", "winter", "exhaust", "fresh-air",
)
PILOT_TOPICS = {
    "shelter": ("Shelter", "nps-site"), "bedding": ("Shelter", "nps-site"),
    "rain": ("Shelter", "nps-site"), "fire": ("Fire", "army-fire", "nps-fire"),
    "tend": ("Fire", "nps-fire"), "water": ("Water", "cdc-water"),
    "boil": ("Water", "cdc-water"), "winter": ("Winter vehicle", "nws-winter", "cdc-cold"),
    "exhaust": ("Winter vehicle", "nws-winter", "cdc-co"),
    "fresh-air": ("Winter vehicle", "cdc-co", "cdc-cold"),
}
TOPIC_ROUTES = {
    "Z01": ("first-actions", "Stabilize the group and use a safe landmark and a findable waiting position."),
    "Z02": ("shelter", "Use safe existing cover and a dry bed first. Keep unverified loads beside you and leave if runoff or falling material threatens."),
    "Z03": ("fire", "Start with no-fire warmth. A flame requires a permitted site, control, extinguishing water and a practiced ignition method."),
    "Z04": ("water", "Screen the source, collect without entering water and separate raw water from treated water. A safe treatment step is essential."),
    "Z05": ("known-food", "Use known safe food. Treat this as comparative study and require full positive regional identification and safe preparation before consumption."),
    "Z06": ("known-food", "Avoid speculative harvest during an emergency. Only proceed within local law with confirmed species, safe methods and capacity for safe handling and cooking."),
    "Z07": ("known-food", "Regulated equipment and training are prerequisites where required. Choose known safe food if you cannot meet identification, legal or humane-use requirements."),
    "Z08": ("wood-working", "Start with identified, loose sound materials and hand selection. Leave unknown minerals and irritating or contaminated plant material alone."),
    "Z09": ("fiber-ties", "Choose inherent fit and low-force hand work first. Unrated ties, tools and supports belong only in low-consequence tasks."),
    "Z10": ("bleeding", "Start urgent hands-on protection or first aid immediately and signal or relay for help. Never substitute improvised remedies for required medical care."),
    "Z11": ("first-actions", "Use verified terrain, a safe waiting place and non-electronic signals first. Stop if you cannot verify the route."),
    "Z12": ("water-barriers", "Use the terrain and observed conditions to avoid the hazard. No route, crossing or exposure limit can be inferred from appearance alone."),
    "Z13": ("sanitation", "Separate raw water, waste and food. Avoid live utilities, damaged structures and contaminated spaces without qualified help."),
    "Z14": ("equipment-limits", "Choose known safe food and conserve it. Skip any preservation process when safe conditions, equipment or a tested method are unavailable."),
    "Z15": ("first-actions", "Act on the immediate observable hazard and protect the group while communications are unavailable. Use scenario-specific evacuation and emergency procedures."),
    "Z16": ("known-food", "Use atlas pages for comparison and study. A drawing or photograph cannot certify a specimen, structure, route or treatment outcome."),
}
CARD_ROUTES = {
    "Z02-P03": ("bedding", "Start with dry fill from the site before using salvaged padding or carried equipment."),
    "Z02-P20": ("rain", "Identify the actual hazard before choosing cover. Natural shelter cannot provide reliable lightning protection."),
    "Z02-P32": ("rain", "Start with safe natural cover. Use sloping salvaged sheeting only where it can be securely supported. These pitches require suitable anchors."),
    "Z03-P03": ("bedding", "Use safe cover, a dry layer underneath and protection from wet first. Fire can wait."),
    "Z04-P01": ("raw-water", "Use a natural chute only for collection. Raw water still requires treatment."),
    "Z12-P09": ("winter", "Use cabin and dry insulation with the engine off. Successful contact is independent of the exhaust and safe-access checks."),
    "Z15-P13": ("exhaust", "Use cabin and dry insulation with the engine off. Suspected CO requires immediate fresh air. Contact for help when available."),
    "Z02-P51": ("exhaust", "Start with the engine off. Keep it off when the exhaust outlet cannot be safely reached, verified or kept clear."),
    "Z04-P02": ("snow-water", "Collect from land. Snowmelt is raw water and requires treatment."),
    "Z04-P47": ("boil", "Boiling needs a known heat-safe food-contact vessel and stable outdoor heat. Without them, use a known-safe supply or a suitable treatment product."),
    "Z09-P31": ("sanitation", "Use approved toilets or disposal rules first. Where burial is lawful and suitable, a deadwood digging stick or a trowel can work."),
    "Z10-P03": ("bleeding", "Apply direct pressure now. Hands or a clean cloth can work. Signal or send for emergency help while maintaining pressure."),
    "Z10-P41": ("cold-care", "Use natural wind shelter and dry ground insulation immediately and seek emergency help if symptoms worsen."),
    "Z10-P42": ("cold-care", "Use dry ground insulation and gentle core warming while seeking emergency help."),
    "Z10-P50": ("heat-care", "Start cooling as soon as heat stroke is suspected. A failed call must not delay cooling."),
    "Z11-P20": ("cold-care", "Stop losing heat and stay findable on safe ground. Use dry material and a wind barrier even if your equipment and communications fail."),
    "Z15-P46": ("first-actions", "If signals fail, act on the hazard, remain findable or use a safe in-person relay. Keep a return channel available when awaiting help."),
}
HOLD_MESSAGES = {
    "external_asset_blocked": "A qualifying diagnostic visual is still missing. Use this sheet to recognize the limitation. Do not act on an image match.",
    "source_blocked": "Source support for the specific visual or material comparison is unresolved. Keep this sheet for study only.",
    "specialist_blocked": "Qualified review of this specific visual or method is pending. Use this sheet for supervised study, and follow the applicable first-action guidance.",
}


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def document(title, body, styles=("pilot.css", "master.css")):
    links = "".join(f'<link rel="stylesheet" href="{escape(style)}">' for style in styles)
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{escape(title)}</title>{links}</head><body>{body}</body></html>'
    )


def write(path, content):
    path.write_text(content + "\n", encoding="utf-8")


def masthead(title, nav):
    return (
        '<header class="masthead"><div class="mast-inner">'
        f'<h1>{escape(title)}</h1><nav aria-label="Reader navigation">{nav}</nav></div></header>'
    )


def header(topic, title, lede, key):
    line = f'<p class="lede">{escape(lede)}</p>' if lede else ""
    return (
        f'<header><p class="kicker">{escape(topic)}</p>'
        f'<h2 id="{key}-title">{escape(title)}</h2>{line}</header>'
    )


def figure(src, alt, caption):
    return (
        f'<figure class="figure-plate"><img src="{escape(src)}" alt="{escape(alt)}">'
        f'<figcaption>{escape(caption)}</figcaption></figure>'
    )


def advice(title, info, danger=True):
    kind = " danger" if danger else ""
    return f'<aside class="advice{kind}"><h3>{escape(title)}</h3><p>{escape(info)}</p></aside>'


def folio(number, name, links=""):
    return (
        f'<footer class="folio"><span>{escape(name)} {links}</span>'
        f'<span aria-label="Page {number}">{number:02d}</span></footer>'
    )


def sheet(key, style, content):
    return f'<article class="sheet {style}" id="{key}" aria-labelledby="{key}-title">{content}</article>'


def render_lesson(lesson, number, name, graphics):
    key = lesson["id"]
    if "photo" in lesson:
        filename, alt, caption = lesson["photo"]
        plate = figure(f"assets/{filename}", alt, caption)
    else:
        plate = figure(*graphics[lesson["figure"]])
    steps = "".join(
        f'<li><strong>{escape(title)}</strong><p>{escape(body)}</p></li>'
        for title, body in lesson["steps"]
    )
    return sheet(key, f'detail {lesson["style"]}', (
        header(lesson["topic"], lesson["title"], lesson["lede"], key)
        + plate
        + f'<ol class="procedure" aria-label="Procedure">{steps}</ol>'
        + advice("Check the result and know when to stop", lesson["check"])
        + folio(number, name, '<a href="../references.html#field-sources">Lesson sources</a>')
    ))


def render_card(card, override, number, name, graphics, task, known, folios):
    cid, zone = card["id"], card["zone"]
    route, first = CARD_ROUTES.get(cid, TOPIC_ROUTES[zone])
    holds = HOLD_MESSAGES.get(task.get("state"))
    ref_url = f'../reference-library/reader/{cid}.html#evidence'
    image = "" if override.get("hold") else figure(*graphics[cid])
    action_rows = override.get("action", [row["text"] for row in card["action"]])
    if "action_order" in override:
        action_rows = [action_rows[i] for i in override["action_order"]]
    steps = "".join(
        '<li>' + linked_references(action, known) + '</li>' for action in action_rows
    )
    failure = card.get("failure")
    limits = []
    if not override.get("hold"):
        if failure:
            limits.append(("Recognize failure", override.get("failure", failure["text"])))
        limits.append(("Check the result", override.get("verify", card["verify"]["text"])))
    limits.append(("Stop or change course", override.get("stop", card["stop"]["text"])))
    checks = "".join(
        f'<p class="conditions"><strong>{title}</strong> · {linked_references(body, known)}</p>'
        for title, body in limits
    )
    qualification = advice("Review limitation", holds) if holds else ""
    prerequisites = ""
    if not override.get("hold"):
        equipment = override.get("equipment", card["equipment"])
        prerequisites = f'<p class="conditions"><strong>For this method</strong> · {escape(equipment)}</p>'
    return sheet(cid, "detail", (
        header(f'{ZONES[zone]} · {cid}', override.get("title", card["title"]),
               override.get("objective", card["objective"]), cid)
        + f'<p class="prerequisite"><strong>Start here</strong> · {escape(first)} '
          f'<a href="{route}.html">See p. {folios[route]}.</a></p>'
        + f'<p class="conditions"><strong>When it applies</strong> · {escape(override.get("applies", card["applies"]))}</p>'
        + prerequisites + qualification + image
        + f'<ol class="procedure" aria-label="Procedure">{steps}</ol>' + checks
        + folio(number, name, f'<a href="{ref_url}">Sources and notes</a>')
    ))


def linked_references(value, known):
    def link(match):
        cid = match[0]
        if cid in known:
            return f'<a href="{cid}.html">{cid}</a>'
        return cid

    return re.sub(r'\bZ\d{2}-[PR]\d{2,3}\b', link, inline_emphasis(value))


def guide_index(name, kind, fields, by_zone, numbers, titles):
    field_list = "".join(
        f'<li><a href="{key}.html">{escape(titles[key])}</a> <span>{numbers[key]}</span></li>'
        for key in fields
    )
    zone_list = "".join(
        f'<li><a href="#{zone}">{escape(ZONES[zone])}</a> <span>{numbers[cards[0]["id"]]}</span></li>'
        for zone, cards in by_zone.items()
    )
    directory = ""
    for zone, cards in by_zone.items():
        items = "".join(
            f'<li><a href="{card["id"]}.html">{escape(titles[card["id"]])}</a> '
            f'<span>{numbers[card["id"]]}</span></li>' for card in cards
        )
        directory += f'<section id="{zone}" class="topic-index"><h3>{escape(ZONES[zone])}</h3><ul class="contents">{items}</ul></section>'
    setting = (
        "Includes spring runoff, summer exposure and fall preparation for freezing conditions."
        if kind == "three-season" else
        "Includes whiteout, ice avoidance, winter water, severe cold and stranded-vehicle response."
    )
    cover = sheet("contents", "cover", (
        header("Survival Field Guide", name, setting, "contents")
        + '<p class="scope">Start with shelter, insulation, safe water and rescue using what is available. '
          'When a method needs equipment, a confirmed identification, verified conditions or trained care, stop at that limit.</p>'
        + '<h3>Field procedures</h3><ol class="contents">' + field_list + '</ol>'
        + '<h3>Technical topics</h3><ul class="contents">' + zone_list + '</ul>'
        + '<p class="status">Master candidate for qualified review. Publication on hold.</p>'
        + folio(1, name)
    ))
    guide_nav = '<a href="../references.html">References</a> <a href="../survival-field-guide-' + kind + '.pdf">Print PDF</a>'
    reader_index = (
        masthead(name, guide_nav) + f'<main>{cover}<div class="sheet"><h2>Technical directory</h2>{directory}</div></main>'
    )
    # Printed TOC points to the matching articles, not the offline directory anchors.
    for zone, cards in by_zone.items():
        cover = cover.replace(f'href="#{zone}"', f'href="#{cards[0]["id"]}"')
    return reader_index, cover


def references(output, name, lessons, sources):
    links = (
        '<a href="reader/index.html">Field guide</a>'
        '<a href="reference-library/reader/index.html">Evidence library and atlas</a>'
    )
    body = (
        '<h2>Reference resources</h2><p>Go to the evidence library for searchable source notes, card IDs and the preserved atlas. '
        'Open the review records for claim mappings, photograph custody and held material.</p>'
        '<ul><li><a href="reference-library/reader/directory.html">Seasonal evidence directory</a></li>'
        '<li><a href="records/ASSET_INVENTORY.md">Pilot image inventory</a></li>'
        '<li><a href="records/claims.tsv">Claim register</a></li>'
        '<li><a href="records/sources.tsv">Source register</a></li>'
        '<li><a href="records/W2C_COMPLETION.json">Artwork and specialist status</a></li>'
        '<li><a href="records/technical-holds.json">Holds in this edition</a></li></ul>'
        '<h3>Updates to emergency communications</h3><p>'
        '<a href="' + escape(sources["911"][1]) + '">' + escape(sources["911"][0]) + '</a></p>'
        '<h3 id="field-sources">Field lesson source map</h3><dl>'
    )
    for lesson in lessons:
        key = lesson["id"]
        refs = " · ".join(f'<a href="reference-library/reader/{cid}.html#evidence">{cid}</a>'
                          for cid in lesson["refs"] if (output / "reference-library/reader" / f"{cid}.html").exists())
        citations = " · ".join(f'<a href="{escape(sources[ref][1])}">{escape(sources[ref][0])}</a>'
                               for ref in lesson["sources"])
        body += f'<dt><a href="reader/{key}.html">{escape(lesson["title"])}</a></dt>'
        body += f'<dd>{(" · ".join(part for part in (refs, citations) if part))}</dd>'
    write(output / "references.html", document(name + " | References",
        masthead(name, links) + '<main><section class="sheet">' + body + '</dl></section></main>',
        ("reader/pilot.css", "reader/master.css")))


def unwrap_print_links(article):
    return re.sub(r'<a\b[^>]*class="screen-only"[^>]*>.*?</a>|<a\b[^>]*>Sources and notes</a>|<a\b[^>]*>Lesson sources</a>', "", article)


def print_document(browser, html, path, titles, *, exact_bookmarks=False, install_bookmarks=False):
    """Use Chrome tagged print, checking every sheet before installing the result."""
    page = browser.new_page(offline=True)
    failed = []
    page.on("requestfailed", lambda request: failed.append(request.url))
    try:
        page.goto(html.as_uri(), wait_until="load", timeout=180000)
        page.emulate_media(media="print")
        expected, images = page.evaluate("""async () => {
          await document.fonts.ready;
          await Promise.all([...document.images].map(img => img.decode()));
          if ([...document.images].some(img => !img.alt.trim())) throw Error('Missing alternative text');
          return [[...document.querySelectorAll('.sheet')].map(sheet => sheet.innerText), document.images.length];
        }""")
        require(not failed, f"Failed print resources: {failed[:8]}")
        page.pdf(path=path, print_background=True, prefer_css_page_size=True, tagged=True, outline=True)
    finally:
        page.close()
    normalize = lambda value: re.sub(r"\s+", "", unicodedata.normalize("NFKC", value)).replace("’", "'")
    with pymupdf.open(path) as pdf:
        require(len(pdf) == len(titles) == len(expected),
                f"{path.name}: got {len(pdf)} sheets, expected {len(titles)}")
        catalog = pdf.pdf_catalog()
        require(pdf.xref_get_key(catalog, "Lang") == ("string", "en") and
                pdf.xref_get_key(catalog, "StructTreeRoot")[0] == "xref", "Missing tagging or language")
        for number, (printed, body, title) in enumerate(zip(pdf, expected, titles, strict=True), 1):
            require(printed.rect == pymupdf.Rect(0, 0, 612, 792), f"Incorrect sheet size: {number}")
            # Character frequency also accommodates different extraction order in print columns.
            actual = normalize(printed.get_text())
            if Counter(normalize(body)) - Counter(actual):
                missing = Counter(normalize(body)) - Counter(actual)
                extra = Counter(actual) - Counter(normalize(body))
                raise ValueError(f"{path.name} p{number} {title}: text mismatch {missing} / {extra}")
            content = pymupdf.Rect(31, 20, 581, 770)
            for block in printed.get_text("blocks"):
                require(content.contains(pymupdf.Rect(block[:4])), f"{path.name} p{number}: text outside margins {block[:4]}")
        alt_count = sum(
            pdf.xref_get_key(xref, "S")[1] == "/Figure" and pdf.xref_get_key(xref, "Alt")[0] == "string"
            for xref in range(1, pdf.xref_length())
        )
        require(alt_count >= images, f"{path.name}: {alt_count} figure-alt tags for {images} images")
        if install_bookmarks:
            pdf.set_toc([[1, title, i] for i, title in enumerate(titles, 1)])
            pdf.saveIncr()
        bookmarks = [row for row in pdf.get_toc() if row[0] == 1]
        require(len(bookmarks) == len(titles) and [row[2] for row in bookmarks] == list(range(1, len(titles) + 1)),
                f"{path.name}: missing or out-of-order bookmarks")
        if exact_bookmarks:
            require([row[1] for row in bookmarks] == titles, "Bookmark titles drifted")
        return {"pages": len(pdf), "figure_alt_tags": alt_count, "top_level_bookmarks": len(bookmarks)}


def build_pilot(browser):
    soup = BeautifulSoup((PILOT / "index.html").read_text(encoding="utf-8"), "html.parser")
    articles = soup.select("main > article")
    titles = [article.h2.get_text() for article in articles]
    with tempfile.TemporaryDirectory(prefix="pilot-print-") as tmp:
        path = Path(tmp) / "pilot.pdf"
        result = print_document(browser, PILOT / "index.html", path, titles)
        dest = PILOT / "survival-field-guide-pilot.pdf"
        shutil.copyfile(path, dest)
    print(json.dumps({"pilot": result, "sha256": digest(dest)}), flush=True)


def build_edition(browser, base, kind):
    name = EDITION_NAMES[kind]
    output = base / kind
    reference = output / "reference-library/reader"
    reader = output / "reader"
    reader.mkdir()
    records = output / "records"
    records.mkdir()
    assets_dir = reader / "assets"
    K = ROOT / "foundations"
    shutil.copytree(PILOT / "assets", assets_dir)
    shutil.copyfile(PILOT / "reader.css", reader / "pilot.css")
    shutil.copyfile(MASTER / "reader.css", reader / "master.css")
    topics = read_json(MASTER / "lessons.json")
    guidance = read_json(MASTER / "card-guidance.json")
    lessons = {topic["id"]: topic for topic in topics}
    sources = read_json(MASTER / "sources.json")
    cards = read_json(reference / "page-manifest.json")
    approved = read_json(ROOT / "editions" / kind / "manifest.json")
    ids = {card["id"] for card in cards}
    require(ids == set(approved["page_ids"]) and len(cards) == approved["expected_page_count"],
            f"{name}: membership differs from seasonal manifest")
    artwork = {item["page"]: item for item in read_json(reference / "asset-manifest.json")}
    graphics = {}
    for card in cards:
        cid = card["id"]
        item = artwork[cid]
        path = reference / item["file"]
        require(path.is_file() and digest(path) == item["sha256"], f"Artwork mismatch {cid}")
        target = f"plate-{cid}.svg"
        shutil.copyfile(path, assets_dir / target)
        article = BeautifulSoup((reference / f"{cid}.html").read_text(encoding="utf-8"), "html.parser")
        graphics[cid] = (f"assets/{target}", article.select_one("article > figure > img")["alt"], card["visual"])

    for item in topics:
        cid = item.get("figure")
        if cid is not None and cid not in graphics:
            # A common field lesson can reuse an approved teaching illustration
            # even when its source card is outside this edition's membership.
            target = f"plate-{cid}.svg"
            source = K / "reader/visuals" / f"{cid}.svg"
            approved_art = next(row for row in read_json(K / "reader/asset-manifest.json") if row["page"] == cid)
            require(digest(source) == approved_art["sha256"], f"Auxiliary artwork mismatch {cid}")
            shutil.copyfile(source, assets_dir / target)
            html = BeautifulSoup((K / "reader" / f"{cid}.html").read_text(encoding="utf-8"), "html.parser")
            art = html.select_one("article > figure")
            graphics[cid] = (f"assets/{target}", art.img["alt"], art.figcaption.get_text(" ", strip=True))

    soup = BeautifulSoup((PILOT / "index.html").read_text(encoding="utf-8"), "html.parser")
    pilot_articles = {article["id"]: article for article in soup.select("main > article")}
    require(set(FIELD_ORDER) == set(pilot_articles) | set(lessons), "Field order and source coverage mismatch")
    number = {key: i for i, key in enumerate((*FIELD_ORDER, *(card["id"] for card in cards)), 2)}
    sheet_titles = {key: item["title"] for key, item in lessons.items()}
    sheet_titles.update({key: article.h2.get_text() for key, article in pilot_articles.items()})
    sheet_titles.update({card["id"]: guidance.get(card["id"], {}).get("title", card["title"])
                         for card in cards})
    by_zone = {zone: [card for card in cards if card["zone"] == zone] for zone in ZONES}
    by_zone = {zone: zone_cards for zone, zone_cards in by_zone.items() if zone_cards}
    index, cover = guide_index(name, kind, FIELD_ORDER, by_zone, number, sheet_titles)
    write(reader / "index.html", index)
    task_states = read_json(K / "audit/w2c/W2C_COMPLETION.json")["tasks"]
    technical_holds = {
        key: {"state": task["state"], "reviewer": task["reviewer"], "dependencies": task["dependencies"]}
        for key, task in task_states.items() if key in ids and task["state"] in HOLD_MESSAGES
    }
    articles = {}
    for key in FIELD_ORDER:
        if key in pilot_articles:
            article = pilot_articles[key]
            vehicle_link = article.find(string=lambda s: s and "See page 10." in s)
            if vehicle_link:
                vehicle_link.replace_with(vehicle_link.replace("See page 10.", f'See page {number["fresh-air"]}.'))
            article.footer.replace_with(BeautifulSoup(
                folio(number[key], name, '<a href="../references.html#field-sources">Lesson sources</a>'),
                "html.parser"))
            articles[key] = str(article)
        else:
            articles[key] = render_lesson(lessons[key], number[key], name, graphics)
    for card in cards:
        key = card["id"]
        articles[key] = render_card(card, guidance.get(key, {}), number[key], name, graphics,
                                    technical_holds.get(key, {}), ids, number)

    keys = list(articles)
    for i, (key, article) in enumerate(articles.items()):
        nav = '<a href="index.html">Contents</a>'
        if i:
            nav += f'<a href="{keys[i-1]}.html">Previous</a>'
        if i + 1 < len(keys):
            nav += f'<a href="{keys[i+1]}.html">Next</a>'
        write(reader / f"{key}.html",
              document(sheet_titles[key], masthead(name, nav) + '<main>' + article + '</main>'))

    field_sources = []
    for key in FIELD_ORDER:
        if key in lessons:
            field_sources.append(lessons[key])
        else:
            field_sources.append(dict(id=key, title=sheet_titles[key],
                                      refs=[], sources=PILOT_TOPICS[key][1:]))
    references(output, name, field_sources, sources)
    for filename in ("claims.tsv", "sources.tsv", "assessments.tsv", "photo-requirements.tsv"):
        shutil.copyfile(K / "evidence" / filename, records / filename)
    shutil.copyfile(K / "audit/w2c/W2C_COMPLETION.json", records / "W2C_COMPLETION.json")
    inventory = (PILOT / "ASSET_INVENTORY.md").read_text(encoding="utf-8")
    write(records / "ASSET_INVENTORY.md", inventory.replace("(assets/", "(../reader/assets/"))
    write(records / "technical-holds.json", json.dumps(technical_holds, ensure_ascii=False, indent=2))

    filename = f"survival-field-guide-{kind}.pdf"
    print_input = reader / ".master-print.html"
    staging = output / (filename + ".tmp")
    try:
        body = '<main>' + cover + "".join(unwrap_print_links(a) for a in articles.values()) + '</main>'
        body = re.sub(r'href="([a-zA-Z0-9-]+)\.html"', r'href="#\1"', body)
        write(print_input, document(f"Survival Field Guide | {name}", body))
        titles = [name] + [sheet_titles[key] for key in keys]
        result = print_document(browser, print_input, staging, titles, exact_bookmarks=True, install_bookmarks=True)
        staging.replace(output / filename)
    finally:
        print_input.unlink(missing_ok=True)
        staging.unlink(missing_ok=True)
    receipt = {
        "edition": name, "publication": "HOLD", "field_sheets": len(FIELD_ORDER),
        "seasonal_allocated_sheets": len(cards), "held_technical_sheets": len(technical_holds),
        "PDF": result | {"sha256": digest(output / filename)}, "folios": number,
        "inputs": {str(path.relative_to(ROOT)): digest(path) for path in
                   [PILOT / "index.html", PILOT / "reader.css", MASTER / "lessons.json", MASTER / "card-guidance.json",
                    MASTER / "sources.json", MASTER / "reader.css", ROOT / "editions" / kind / "manifest.json"]},
    }
    write(output / "MASTER-RECEIPT.json", json.dumps(receipt, ensure_ascii=False, indent=2))
    print(json.dumps({key: value for key, value in receipt.items() if key != "folios"}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--edition", choices=tuple(EDITION_NAMES), action="append", default=[])
    args = parser.parse_args()
    require(args.pilot or args.edition, "Select --pilot or an --edition")
    require(not args.edition or args.output is not None, "Masters require --output")
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chrome)
        try:
            if args.pilot:
                build_pilot(browser)
            for kind in args.edition:
                build_edition(browser, args.output.resolve(), kind)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
