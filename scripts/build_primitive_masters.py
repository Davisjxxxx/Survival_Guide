#!/usr/bin/env python3
"""Compose the two offline field masters from the corrected pilot and verified seasonal libraries."""
import argparse
import base64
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

from master_field_edit import (APPROVED_TYPES, CARD_VIEW, archive_images, clean_plate, illustrated_sequence,
                               print_label, reference_only, source_pointer)
from build_foundations import ROOT, ZONES, inline_emphasis, require

PILOT = ROOT / "pilot"
MASTER = ROOT / "master"
EDITION_NAMES = {"three-season": "Three-Season", "winter": "Winter"}
FIELD_ORDER = (
    "first-actions", "shelter", "bedding", "rain", "fiber-ties", "wood-working",
    "fire", "friction-fire", "fire-plow", "tend", "water", "raw-water", "boil", "snow-water",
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
    sequence = illustrated_sequence(lesson, header, advice, folio, sheet, number, name)
    if sequence:
        return sequence
    if "photo" in lesson:
        filename, alt, caption = lesson["photo"]
        plate = figure(f"assets/{filename}", alt, caption)
    else:
        view = graphics.get(lesson["figure"])
        plate = figure(*view) if view else ""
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


def render_card(card, override, number, name, graphics, folios, titles):
    cid, zone = card["id"], card["zone"]

    def rich(value):
        markup = inline_emphasis(print_label(value))
        return re.sub(r'\bZ\d{2}-[PR]\d{2,3}\b',
                      lambda m: source_pointer(m[0], folios, titles), markup)

    view = graphics.get(cid)
    if cid in ("Z10-P50", "Z12-P30"):
        view = ("assets/cooling-training.jpg", "A team applies cold water during a heat casualty exercise.",
                "Training photograph. Wet the skin and keep the airway clear. U.S. Marine Corps, Kasey Peacock.")
    if cid == "Z04-P39":
        view = ("assets/bleach-liter.svg", "A one-liter dose for each water condition with the minimum contact time.",
                "Measure both the water and the correct bleach. Use this illustration only for the product and conditions described below.")
    if cid == "Z10-P03":
        view = ("assets/direct-pressure-training.jpg", "A hand applies steady pressure to a simulated arm wound.",
                "Training photograph. Press directly over the wound and hold. U.S. Air Force, Tambri Cason.")
    if cid in CARD_VIEW:
        pic, caption = CARD_VIEW[cid]
        view = (f'assets/{pic}', caption, "Illustration. " + caption)
    if view and cid not in CARD_VIEW:
        src, alt, cap = view
        cap = re.sub(r'\bZ\d{2}-[PR]\d{2,3}\b', lambda m: f"the topic on p. {folios[m[0]]}" if m[0] in folios else "the reference entry", cap)
        view = (src, alt, cap.replace("an editorial record", "a checklist"))
    image = figure(*view) if view and not override.get("hold") else ""
    rows = override.get("action", [row["text"] for row in card["action"]])
    if "action_order" in override:
        rows = [rows[i] for i in override["action_order"]]
    steps = "".join(f'<li>{rich(action)}</li>' for action in rows)
    if zone == "Z10" and re.search(r"\b(?:911|EMS)\b", " ".join(rows)) and not re.search(
            r"signal|no phone|no service|relay|send (?:someone|a |for)|without.*contact", " ".join(rows), re.I):
        steps += "<li>If the call fails, shout for assistance or send a companion by a known safe route. Continue the immediate care above while help is being sought.</li>"
    checks = []
    if not override.get("hold"):
        if card.get("failure"):
            checks.append(("Recognize failure", override.get("failure", card["failure"]["text"])))
        checks.append(("Check the result", override.get("verify", card["verify"]["text"])))
    checks.append(("Stop or change course", override.get("stop", card["stop"]["text"])))
    end = "".join(f'<p class="conditions"><strong>{label}</strong> · {rich(body)}</p>' for label, body in checks)
    route = CARD_ROUTES[cid][0] if cid in CARD_ROUTES else None
    if not route:
        groups = {
            "friction-fire": "Z03-P10 Z03-P12 Z03-P21 Z03-P22 Z03-P23 Z03-P24 Z03-P25 Z03-P27 Z03-P37 Z08-P45",
            "fiber-ties": "Z08-P36 Z08-P44 Z09-P10 Z09-P11 Z09-P12 Z09-P13 Z09-P14 Z09-P15 Z09-P16",
            "wood-working": "Z08-P33 Z09-P01 Z09-P04 Z09-P22 Z09-P23 Z09-P24 Z09-P29",
            "raw-water": "Z04-P22 Z04-P23 Z04-P24 Z04-P25 Z09-P40",
            "boil": "Z04-P05 Z04-P06 Z04-P33 Z04-P34 Z04-P42",
            "water-barriers": "Z12-P13 Z12-P15 Z12-P17 Z12-P19 Z12-P22 Z11-P12",
            "shelter": "Z02-P02 Z02-P04 Z02-P32 Z02-P38 Z02-P39 Z02-P40 Z02-P41",
            "cold-care": "Z10-P43 Z12-P05 Z12-P23", "heat-care": "Z12-P30",
        }
        route = next((key for key, members in groups.items() if cid in members.split()), None)
    related = (f'<p class="related"><a href="{route}.html">{escape(titles[route])} · p. {folios[route]}</a></p>'
               if route else "")
    equipment = "" if override.get("hold") else (
        '<p class="conditions"><strong>Materials and prerequisites</strong> · '
        + rich(override.get("equipment", card["equipment"])) + '</p>')
    return sheet(cid, "detail " + ("illustrated-card" if image else "text-card"), (
        header(ZONES[zone], titles[cid], print_label(override.get("objective", card["objective"])), cid)
        + '<p class="conditions"><strong>When it applies</strong> · ' + rich(override.get("applies", card["applies"])) + '</p>'
        + equipment + image + f'<ol class="procedure" aria-label="Procedure">{steps}</ol>' + end + related
        + folio(number, name, f'<a href="../reference-library/reader/{cid}.html#evidence">Sources and notes</a>')
    ))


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
        + '<p class="status">Field illustrations show procedures and material relationships. A documentary photograph is credited in its caption. Region-specific examples use Minnesota and the Upper Midwest.</p>'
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
        '<ul><li><a href="records/safety-sources.html">Safety guidance and illustration sources</a></li><li><a href="records/allocation.tsv">Original manuscript and seasonal folio crosswalk</a></li>'
        '<li><a href="records/field-art.md">Illustration origins and limits</a></li>'
        '<li><a href="records/MISSING_ARTIFACT_REGISTER.csv">Historical source gaps</a></li></ul>'
        '<h3>Updates to emergency communications</h3><p>'
        '<a href="' + escape(sources["911"][1]) + '">' + escape(sources["911"][0]) + '</a></p>'
        '<h3>How to use the archive</h3><p>The original taxonomic profiles, atlas navigation and production records are available for comparison. '
        'The bird, dried-stalk and resin plates do not establish species identity or ignition performance. Never use an archival plate to decide what to eat. '
        'The allocation table records the location of each original topic. The archived topics are listed by name in the seasonal evidence directory.</p>'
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
        # Read Chrome's tagged PDF in bounded chunks. A complete illustrated master
        # can exceed the driver's single-message limit when encoded as base64.
        session = page.context.new_cdp_session(page)
        stream = session.send("Page.printToPDF", {
            "printBackground": True, "preferCSSPageSize": True,
            "generateTaggedPDF": True, "generateDocumentOutline": True,
            "transferMode": "ReturnAsStream",
        })["stream"]
        try:
            with path.open("wb") as destination:
                while True:
                    chunk = session.send("IO.read", {"handle": stream, "size": 1024 * 1024})
                    payload = chunk["data"]
                    destination.write(base64.b64decode(payload) if chunk.get("base64Encoded") else payload.encode())
                    if chunk["eof"]:
                        break
        finally:
            session.send("IO.close", {"handle": stream})
            session.detach()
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


def compact_topic(markup):
    markup = markup.replace('class="sheet detail text-card"', 'class="detail compact-topic"', 1)
    return re.sub(r'<footer class="folio">.*?</footer>', '', markup, flags=re.S)


def print_groups(browser, reader, cards, markup):
    """Pair consecutive text topics only when both fit at the actual print width."""
    probe = reader / ".measure.html"
    candidates = "".join(compact_topic(markup[c["id"]]) for c in cards if "detail text-card" in markup[c["id"]])
    page = browser.new_page(offline=True)
    try:
        write(probe, document("Measure print topics", '<main style="width:7.54in">' + candidates + '</main>'))
        page.goto(probe.as_uri())
        page.emulate_media(media="print")
        heights = page.evaluate("""async () => {
            await document.fonts.ready;
            return Object.fromEntries([...document.querySelectorAll('.compact-topic')]
                .map(e => [e.id, e.getBoundingClientRect().height]));
        }""")
    finally:
        page.close()
        probe.unlink(missing_ok=True)
    groups = [(key,) for key in FIELD_ORDER]
    pos = 0
    while pos < len(cards):
        current = cards[pos]["id"]
        group = (current,)
        if pos + 1 < len(cards):
            other = cards[pos+1]["id"]
            if (current[:3] == other[:3] and current in heights and other in heights
                    and heights[current] + heights[other] <= 875):
                group = (current, other)
        groups.append(group)
        pos += len(group)
    return groups


def build_edition(browser, base, kind, *, corrected=False):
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
    shutil.copytree(MASTER / "assets", assets_dir, dirs_exist_ok=True)
    archive_images(ROOT, assets_dir)
    for path in assets_dir.glob("*.svg"):
        clean_plate(path)
    topics = read_json(MASTER / "lessons.json")
    guidance = read_json(MASTER / "card-guidance.json")
    lessons = {topic["id"]: topic for topic in topics}
    sources = read_json(MASTER / "sources.json")
    cards = read_json(reference / "page-manifest.json")
    approved = read_json(ROOT / "editions" / kind / "manifest.json")
    ids = {card["id"] for card in cards}
    require(ids == set(approved["page_ids"]) and len(cards) == approved["expected_page_count"],
            f"{name}: membership differs from seasonal manifest")
    all_cards = cards
    seasonal = None
    if corrected:
        require(kind == "three-season", "The visual remediation is specific to Three-Season")
        import three_season_visuals as seasonal
    extra = seasonal.additional() if seasonal else {}
    cards = [card for card in all_cards if not reference_only(card) or card["id"] in extra]
    states = read_json(K / "audit/w2c/W2C_COMPLETION.json")["tasks"]
    artwork = {item["page"]: item for item in read_json(reference / "asset-manifest.json")}
    graphics = {}
    for card in cards:
        cid = card["id"]
        item = artwork[cid]
        path = reference / item["file"]
        require(path.is_file() and digest(path) == item["sha256"], f"Artwork mismatch {cid}")
        if item["diagram_type"] not in APPROVED_TYPES or states.get(cid, {}).get("state") in HOLD_MESSAGES:
            graphics[cid] = None
            continue
        target = f"plate-{cid}.svg"
        shutil.copyfile(path, assets_dir / target)
        clean_plate(assets_dir / target)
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
            if approved_art["diagram_type"] not in APPROVED_TYPES:
                graphics[cid] = None
                continue
            shutil.copyfile(source, assets_dir / target)
            clean_plate(assets_dir / target)
            html = BeautifulSoup((K / "reader" / f"{cid}.html").read_text(encoding="utf-8"), "html.parser")
            art = html.select_one("article > figure")
            graphics[cid] = (f"assets/{target}", art.img["alt"], art.figcaption.get_text(" ", strip=True))

    soup = BeautifulSoup((PILOT / "index.html").read_text(encoding="utf-8"), "html.parser")
    pilot_articles = {article["id"]: article for article in soup.select("main > article")}
    require(set(FIELD_ORDER) == set(pilot_articles) | set(lessons), "Field order and source coverage mismatch")
    number = {key: i for i, key in enumerate((*FIELD_ORDER, *(card["id"] for card in cards)), 2)}
    sheet_titles = {key: item["title"] for key, item in lessons.items()}
    sheet_titles.update({key: article.h2.get_text() for key, article in pilot_articles.items()})
    sheet_titles.update({card["id"]: print_label(guidance.get(card["id"], {}).get("title", card["title"]))
                         for card in read_json(K / "reader/page-manifest.json")})
    if seasonal:
        sheet_titles.update({key: entry[0] for key, entry in seasonal.SAFE_STORAGE.items()})
    by_zone = {zone: [card for card in cards if card["zone"] == zone] for zone in ZONES}
    by_zone = {zone: zone_cards for zone, zone_cards in by_zone.items() if zone_cards}
    proof_cards = {c["id"]: render_card(c, guidance.get(c["id"], {}), number[c["id"]], name, graphics, number, sheet_titles)
                   for c in cards}
    if seasonal:
        groups = []
        for key in (*FIELD_ORDER, *(card["id"] for card in cards)):
            groups.append((key,))
            if key in extra:
                groups.append((key + "-views",))
    else:
        groups = print_groups(browser, reader, cards, proof_cards)
    number = {key: i for i, group in enumerate(groups, 2) for key in group}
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
            articles[key] = print_label(str(article))
        else:
            articles[key] = render_lesson(lessons[key], number[key], name, graphics)
    for card in cards:
        key = card["id"]
        articles[key] = render_card(card, guidance.get(key, {}), number[key], name, graphics, number, sheet_titles)

    if seasonal:
        seasonal.apply_three_season_visuals(articles, reader)
        seasonal.insert_view_sheets(articles, sheet_titles, number, name, extra, folio)
        seasonal.add_reader_routes(articles, number, sheet_titles)
        articles = {group[0]: articles[group[0]] for group in groups}

    # Print the full technical directory, split into readable, linked folio lists.
    index_keys = []
    for zone, members in by_zone.items():
        for start in range(0, len(members), 22):
            group = members[start:start+22]
            key = f"directory-{zone}-{start // 22 + 1}"
            number[key] = len(groups) + 2
            groups.append((key,))
            title = f"{ZONES[zone]} · topics {start+1}–{start+len(group)}"
            sheet_titles[key] = title
            items = "".join(f'<li><a href="{c["id"]}.html">{escape(sheet_titles[c["id"]])}</a><span>{number[c["id"]]}</span></li>' for c in group)
            articles[key] = sheet(key, "directory", header("Subject directory", title, "", key) + '<ol class="directory-list">' + items + "</ol>" + folio(number[key], name))
            if start == 0:
                old = f'href="#{members[0]["id"]}">{escape(ZONES[zone])}</a> <span>{number[members[0]["id"]]}</span>'
                new = f'href="#{key}">{escape(ZONES[zone])}</a> <span>{number[key]}</span>'
                require(old in cover, f"Missing printed directory anchor for {zone}")
                cover = cover.replace(old, new)
            index_keys.append(key)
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
    if seasonal:
        seasonal.write_visual_references(output)
    for filename in ("claims.tsv", "sources.tsv", "assessments.tsv", "photo-requirements.tsv"):
        shutil.copyfile(K / "evidence" / filename, records / filename)
    shutil.copyfile(K / "audit/w2c/W2C_COMPLETION.json", records / "W2C_COMPLETION.json")
    inventory = (PILOT / "ASSET_INVENTORY.md").read_text(encoding="utf-8")
    write(records / "ASSET_INVENTORY.md", inventory.replace("(assets/", "(../reader/assets/"))
    write(records / "technical-holds.json", json.dumps(technical_holds, ensure_ascii=False, indent=2))

    write(records / "safety-sources.html", document("Safety source notes", masthead(name, '<a href="../references.html">References</a>') +
          '<main><section class="sheet"><h2>Safety source notes</h2><dl>'
          + "".join(f'<dt>{escape(label)}</dt><dd><a href="{escape(url)}">{escape(url)}</a></dd>' for label, url in sources.values())
          + '<dt>Direct pressure training photograph</dt><dd><a href="https://www.dvidshub.net/image/10086270/307th-oss-tccc-training">U.S. Air Force original and credit</a></dd>'
          + '<dt>Utility cord connections</dt><dd><a href="https://prod-cms.scouts.org.uk/media/2732/a-knotty-challenge-what-knot.pdf">Scout Association illustrated knot guide</a></dd>'
          + '</dl></section></main>', ("../reader/pilot.css","../reader/master.css")))
    write(records / "allocation.tsv", "source_page\toriginal_title\treader_folio\tdisposition\torigin\n" +
          "\n".join("\t".join((c["id"], c["title"], str(number.get(c["id"], "")),
                              "field guide" if c["id"] in number else "separate reference library",
                              c.get("origin", ""))) for c in all_cards))
    shutil.copyfile(ROOT / "project/recovery/MISSING_ARTIFACT_REGISTER.csv", records / "MISSING_ARTIFACT_REGISTER.csv")
    shutil.copyfile(MASTER / "field-art.md", records / "field-art.md")
    filename = f"survival-field-guide-{kind}.pdf"
    print_input = reader / ".master-print.html"
    staging = output / (filename + ".tmp")
    try:
        printed = []
        for group in groups:
            if len(group) == 1:
                printed.append(unwrap_print_links(articles[group[0]]))
            else:
                pair = "".join(compact_topic(articles[key]) for key in group)
                printed.append('<section class="sheet paired">' + pair + folio(number[group[0]], name) + '</section>')
        body = '<main>' + cover + "".join(printed) + '</main>' 
        body = re.sub(r'href="([a-zA-Z0-9-]+)\.html"', r'href="#\1"', body)
        write(print_input, document(f"Survival Field Guide | {name}", body))
        titles = [name] + [sheet_titles[group[0]] for group in groups]
        result = print_document(browser, print_input, staging, titles, exact_bookmarks=True, install_bookmarks=True)
        with pymupdf.open(staging) as pdf:
            outline = [[1, name, 1]]
            for group in groups:
                for position, key in enumerate(group):
                    outline.append([1 if position == 0 else 2, sheet_titles[key], number[key]])
            pdf.set_toc(outline)
            if seasonal:
                seasonal.finish_pdf(pdf, output)
            pdf.saveIncr()
            require([row[:3] for row in pdf.get_toc()] == outline, "Incomplete topic bookmarks")
        result["topic_bookmarks"] = len(outline)
        staging.replace(output / filename)
    finally:
        print_input.unlink(missing_ok=True)
        staging.unlink(missing_ok=True)
    receipt = {
        "edition": name, "publication": "HOLD", "field_sheets": len(FIELD_ORDER),
        "seasonal_allocated_sheets": len(all_cards), "reference_only": len(all_cards)-len(cards), "paired_text_sheets": sum(len(g) == 2 for g in groups), "directory_sheets": len(index_keys), "operational_topics": len(cards), "held_technical_sheets": len(technical_holds),
        "PDF": result | {"sha256": digest(output / filename)}, "folios": number,
        "inputs": {str(path.relative_to(ROOT)): digest(path) for path in
                   [PILOT / "index.html", PILOT / "reader.css", MASTER / "lessons.json", MASTER / "card-guidance.json",
                    MASTER / "sources.json", MASTER / "reader.css", MASTER / "field-art.md", *sorted((MASTER / "assets").iterdir()), ROOT / "scripts/master_field_edit.py", ROOT / "scripts/build_primitive_masters.py", ROOT / "editions" / kind / "manifest.json"]},
    }
    if seasonal:
        receipt["visual_inputs"] = {str(p.relative_to(ROOT)): digest(p) for p in [ROOT / "scripts/three_season_visuals.py", *sorted(seasonal.SOURCE.glob("*.json"))]}
    write(output / "MASTER-RECEIPT.json", json.dumps(receipt, ensure_ascii=False, indent=2))
    print(json.dumps({key: value for key, value in receipt.items() if key != "folios"}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--pilot", action="store_true")
    parser.add_argument("--corrected", action="store_true", help="Apply the Three-Season visual and instructional edit")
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
                build_edition(browser, args.output.resolve(), kind, corrected=args.corrected)
        finally:
            browser.close()


if __name__ == "__main__":
    main()
