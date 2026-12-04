"""Apply the shared Neon correction to a hash-verified corrected field delivery."""

import argparse
from copy import copy
import csv
import json
from pathlib import Path
import re
import shutil
import subprocess

from bs4 import BeautifulSoup
import pymupdf
from playwright.sync_api import sync_playwright

from build_primitive_masters import document, masthead, print_document
from package_corrected_three_season import archive, digest, manifest, members


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "master/neon"
BASELINES = {
    "three-season": "4c78d4535bbb1a727eb00d2c44b3eaeb1f5cf34af1877704e4686b51c294552a",
    "winter": "7884d20dc2573976df718d272789769ea692ade7c7e4683bed8ae5b258f93e62",
}
RETIRED = set("""
cold-warm.jpg dvids-6708236.jpg dvids-9622794.jpg dvids-8109022.jpg ice-breakup-0.jpg
runoff-site.jpg training-5054953.jpg training-9025733.jpg lashing.jpg field-retting.jpg
tent-pegs.jpg action-food-dehydrator.jpg dvids-390716.jpg dvids-9888247.jpg eyewash.jpg
field-hand-washing.jpg dvids-6288278.jpg action-fog.jpg action-personal-flotation-device.jpg
detail-mosquito-net.jpg dvids-6276915.jpg dvids-9479603.jpg rockfall-sign.jpg field-sinkhole.jpg
dvids-10090538.jpg broken-handle.jpg broken-tent-pole.jpg dvids-8411496.jpg dvids-4772329.jpg
dvids-10024603.jpg weather-radio.jpg co-detector.jpg dvids-10088167.jpg detail-food-bank.jpg
locker-latch.jpg moose-pair.jpg cooling-training.jpg dvids-7112616.jpg field-coiling-pottery.jpg
field-row-cover.jpg visible-tailpipe.jpg snow-buried-car.jpg pressure-cooker.jpg
""".split())
TARGETED_RETIRE = {
    "Z10-P17-views": {"direct-pressure-training.jpg"},
    "Z04-P33-views": {"water-boil.jpg"},
    "Z07-P03": {"signal-whistle.jpg"},
    "Z07-P03-views": {"signal-whistle.jpg"},
    "Z11-P14": {"fm-295.jpg", "baseplate.jpg"},
    "Z11-P13": {"fm-292.jpg"},
    "Z11-P13-views": {"fm-292.jpg"},
    "sanitation": {"blunt-bevel.jpg"},
    "first-actions": {"bed-material.jpg"},
    "Z02-P53": {"headlamp-battery.jpg"},
}
VEHICLE = ("winter", "exhaust", "fresh-air")
INLINE_FIGURES = {
    "first-actions": ("neon-first-actions.jpg", "Stop before a hazard, check everyone, lay a contrasting ground signal, and keep the group where it can see the signal."),
    "rain": ("neon-leanto.jpg", "Firm high ground, low sloped rafters, overlapping bark and a finished roof that sheds water downslope."),
    "sanitation": ("neon-sanitation.jpg", "Move well uphill and away from water. Dig into soil, cover the hole after use, and wash hands with poured water away from the source."),
    "cold-care": ("neon-horizontal.jpg", "Prepare a thick insulated bed, support the body horizontally, change wet layers and wrap on the bed with the face clear."),
    "Z10-P42": ("neon-horizontal.jpg", "Severe cold care sequence. Keep the patient supported and horizontal, with insulation below and around them and the face clear."),
    "Z10-P17": ("neon-groin-pressure.jpg", "Both hands press a clean cloth over a simulated wound at the groin crease."),
    "snow-water": ("neon-snow-melt.jpg", "Choose clean snow from safe land, prime an outdoor pot with liquid, add snow in batches, and boil after the snow melts."),
}
DIRECT_PARITY = {
    "fiber-ties", "Z04-P14", "Z08-P03", "Z09-P18", "Z09-P25", "Z10-P08", "Z10-P09", "Z10-P10", "Z10-P32",
    "Z14-P49", "Z14-P50", "Z14-P52", "Z14-P54", "Z14-P58", "Z14-P59",
}
VIEW_LINK = re.compile(r"^([\w-]+)\.html(?:#.*)?$")
MANUAL = re.compile(r"USDA-Complete-Guide-to-Home-Canning-Guide-(\d)\.pdf$")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def parse(text):
    return BeautifulSoup(text, "html.parser")


def add_fragment(target, html):
    target.append(parse(html))


def field_figure(filename, description, *, compact=False):
    from html import escape
    desc = escape(description)
    detail = " compact-plate" if compact else ""
    return (f'<figure class="neon-plate{detail}"><img src="assets/{escape(filename)}" alt="{desc}">'
            f'<figcaption>{desc}</figcaption></figure>')


def attach_figure(article, item):
    for figure in list(article.select("figure")):
        caption = figure.find("figcaption")
        if caption and caption.h3:
            # Opening spreads put operational text in the image frames.
            if figure.img:
                parent = figure.img.parent
                if parent.name == "a":
                    parent.decompose()
                else:
                    figure.img.decompose()
            figure["class"] = ["panel", "neon-panel-text"]
        else:
            figure.decompose()
    title = article.header
    title.insert_after(parse(field_figure(*item)).figure)
    article["class"] += ["neon-illustrated"]


def render_lesson(key, item):
    from html import escape
    steps = "".join(f"<li>{escape(step)}</li>" for step in item["steps"])
    procedure = f'<ol class="procedure">{steps}</ol>' if steps else ""
    figures = field_figure(*item["image"]) if "image" in item else ""
    if "detail" in item:
        figures += field_figure(*item["detail"], compact=True)
    return parse(
        f'<article id="{key}" class="sheet neon-lesson">'
        f'<header><p class="kicker">{escape(item["topic"])}</p><h2>{escape(item["title"])}</h2></header>'
        f'{figures}{procedure}'
        f'<aside class="advice danger"><h3>Stop or change course</h3><p>{escape(item["stop"])}</p></aside>'
        '<footer class="folio"><span></span><span></span></footer></article>'
    ).article


def field_photo_page(key, title, photos, winter, label):
    page = render_lesson(key, {
        "title": title, "topic": "Documented field photographs", "steps": [],
        "stop": ("Check the recorded seasons. Growing-season examples cannot identify a dormant plant. Snow, broken stems "
                 "and missing leaves can hide essential characters. Leave uncertain plants in place."
                 if winter else "Compare the whole plant, attachment, leaves and reproductive structures "
                 "with a regional key. A matching feature or photograph cannot establish edibility."),
    })
    page["class"].append("documentary-folio")
    gallery = parse('<div class="documentary-gallery"></div>').div
    for record in photos:
        rights = "CC0" if "/zero/" in record["license"] else "CC BY " + record["license"].rstrip("/").split("/")[-1]
        season = record["date"][:10]
        caption = (f'{record["taxon"]}. {record["caption"]} '
                   f'{record["region"]}, {season}. {record["creator"]} ({rights}).')
        gallery.append(parse(field_figure(record["asset"], caption)).figure)
    page.header.insert_after(gallery)
    page.footer.span.string = label
    return page


def remove_image(img):
    parent = img.parent
    figure = img.find_parent("figure")
    if figure is not None and not figure.select_one("figcaption h3"):
        figure.decompose()
    else:
        if figure:
            for link in list(figure.select("figcaption a.figure-credit")):
                link.decompose()
        if parent.name == "a":
            parent.decompose()
        else:
            img.decompose()


def replace_image(img, item):
    filename, description = item
    img["src"] = "assets/" + filename
    img["alt"] = description
    if img.parent.name == "a":
        img.parent["href"] = "assets/" + filename
    caption = img.find_parent("figure")
    if caption and caption.figcaption:
        target = caption.figcaption.p or caption.figcaption
        target.clear()
        target.append(description)
        medium = caption.select_one(".visual-medium")
        if medium and filename in {"water-simmer.jpg", "water-stream.jpg", "winter-clear.jpg",
                                   "winter-blocked.jpg", "cold-warm.jpg"}:
            medium.string = "Staged instructional illustration"
        for link in list(caption.select("figcaption a.figure-credit")):
            if link["href"].startswith("assets/"):
                link["href"] = "assets/" + filename
            else:
                link.decompose()


def update_article(key, article, edited, available):
    if key in edited["steps"]:
        proc = article.select_one("ol.procedure")
        if proc:
            proc.clear()
            for text in edited["steps"][key]:
                step = parse("<li></li>").li
                step.string = text
                proc.append(step)
    elif key in edited["first_actions"]:
        first = article.select_one("ol.procedure > li")
        if first:
            first.string = edited["first_actions"][key]
    rules = edited["replace_figures"].get(key, {})
    for img in list(article.select("img")):
        name = Path(img["src"]).name
        if name in rules and rules[name][0] in available:
            replace_image(img, rules[name])
        elif name in TARGETED_RETIRE.get(key, ()):
            remove_image(img)
        elif name in RETIRED:
            if name == "cold-warm.jpg" and key == "fresh-air":
                continue
            remove_image(img)
        elif name in edited["retire_per_asset"] and key not in edited["retire_per_asset"][name]:
            remove_image(img)
        elif name == "portable-generator.jpg" and key != "Z13-P06":
            remove_image(img)

    inline = edited.get("inline_figures", {}).get(key) or INLINE_FIGURES.get(key)
    if inline and inline[0] in available:
        attach_figure(article, inline)
        if key in edited.get("secondary_figures", {}):
            primary = article.select_one(".neon-plate")
            extra = edited["secondary_figures"][key]
            if extra[0] not in available:
                raise ValueError(f"Missing supporting illustration {extra[0]}")
            primary.insert_after(parse(field_figure(*extra, compact=True)).figure)
    if count := edited.get("danger_frames", {}).get(key):
        figure = article.select_one(".neon-plate, .figure-plate")
        if figure:
            symbols = '<span>×</span>' * count
            add_fragment(figure, f'<div class="neon-caution-frames" aria-hidden="true">{symbols}</div>')
    for target in edited.get("drop_related", {}).get(key, []):
        for link in article.select(f'.related a[href="{target}.html"]'):
            link.decompose()
    if key == "Z10-P08":
        article.header.h2.string = "Start CPR for an unresponsive adult who is not breathing normally"
    if key == "Z10-P50":
        article.header.h2.string = "Cool a person immediately when heat stroke is suspected"
    if key == "Z14-P46" and not article.select_one('img[src$="usda-19.jpg"]'):
        attach_figure(article, ("usda-19.jpg", "USDA pressure canner with a rack and upright jars. A small pressure cooker is unsafe for low-acid canning."))
    if key == "Z14-P46":
        picture = article.select_one('figure:has(img[src$="usda-19.jpg"])')
        if picture:
            comparison = parse('<div class="canning-comparison"></div>').div
            picture.replace_with(comparison)
            picture.figcaption.string = "USDA pressure canner with a rack and upright jars. Use only with a complete, tested process."
            comparison.append(picture)
            rejected = parse(field_figure("pressure-cooker.jpg",
                "Reject this small pressure cooker for low-acid canning. FischX and Wikinaut, CC BY-SA 3.0.")).figure
            rejected["class"] += ["rejected-canner"]
            add_fragment(rejected, '<span class="rejection-mark" aria-hidden="true">×</span>')
            comparison.append(rejected)
    if key in {"Z10-P42", "cold-care"}:
        article.header.h2.string = "Keep a very cold casualty horizontal" if key.startswith("Z") else "Protect a cold casualty from further heat loss"
    if key.startswith(("Z13-", "Z15-")) and not key.endswith("-views"):
        header = article.header
        chapter = header.select_one(".kicker")
        if chapter:
            original = chapter.get_text(" ", strip=True)
            title = header.h2.get_text(" ", strip=True)
            if re.search(r"generator|breaker|electric|pressure tank|pump|utility|septic|battery|alarm|radio|canister|propane", title, re.I):
                label = "Equipped survival and preparedness"
            elif re.search(r"prepare|stock|plan|drill|training|kit|readiness", title, re.I):
                label = "Pre-collapse preparedness"
            elif key.startswith("Z13-"):
                label = "Salvaged infrastructure and outages"
            else:
                label = "Household preparedness and emergency response"
            chapter.string = f"{original} · {label}"
    for selector, text in edited.get("copy", {}).get(key, {}).items():
        element = article.select_one(selector)
        if element:
            element.string = text
    for element in article.select("p.conditions:has(> strong)"):
        label = element.strong.get_text(" ", strip=True)
        replacement = edited.get("conditions", {}).get(key, {}).get(label)
        if replacement:
            heading = element.strong.extract()
            element.clear()
            element.append(heading)
            element.append(" · " + replacement)
    if key == "boil":
        for item in article.select(".advice p"):
            if "bare-hand substitute" in item.get_text():
                item.string = "Use a known heat-safe vessel and stable outdoor heat. Indirect stone heating is a held method. Choose a known-safe supply or another validated treatment when you cannot sustain a rolling boil."
    if key == "first-actions":
        for item in article.find_all(string=re.compile(r"^Where permitted, lay")):
            item.replace_with(str(item).replace("Where permitted, lay", "Lay"))
    if key == "sanitation":
        paragraphs = article.select("ol.procedure > li")
        if paragraphs:
            paragraphs[0].clear()
            paragraphs[0].string = "Separate waste from water, food, camp and drainage paths. Use diggable organic soil at least 200 ft from water, trails and camp where burial is suitable and allowed. Use pack-out for frozen, saturated, shallow or flood-prone ground and wherever required."
            if len(paragraphs) >= 3:
                paragraphs[2].clear()
                paragraphs[2].string = "Cover the hole with the original soil. Keep the tool, dirty hands and supplies away from food and water work. Pack out wipes and other hygiene products."
    return article


def is_canning(key):
    return bool(re.match(r"Z14-P(?:4[5-9]|5[0-9]|6[0-2]|7[0-2])$", key))


def link_for(target, label):
    link = parse(f'<a href="{target}.html"></a>').a
    link.string = label
    return link


def baseline_articles(path, receipt):
    return {
        key: parse((path / "reader" / f"{key}.html").read_text(encoding="utf-8")).article
        for key in receipt["folios"]
    }


def file_name(kind):
    return f"survival-field-guide-{kind}.pdf"


def verify_baseline(baseline, kind):
    if digest(baseline / file_name(kind)) != BASELINES[kind]:
        raise ValueError(f"{kind} PDF is not the verified corrected baseline")
    entries = (baseline / "SHA256SUMS.txt").read_text().splitlines()
    for line in entries:
        expected, name = line.split(None, 1)
        path = baseline / name.strip().removeprefix("*")
        if digest(path) != expected:
            raise ValueError(f"Baseline manifest mismatch: {kind}/{name}")


def append_related(article, target, label):
    existing = article.select_one(f'a[href="{target}.html"]')
    if existing:
        if label.startswith(("Illustrated step · ", "Illustrated steps · ")):
            existing.string = label
        return
    p = parse('<p class="related neon-route"></p>').p
    p.append(link_for(target, label))
    article.footer.insert_before(p)


def apply_cross_reference_review(article, review, available_articles, numbers):
    if not review:
        return
    retained = {}
    for target, verdict, _ in review["checkpoint_target_review"]:
        retained[target] = verdict
        if target.endswith("-views"):
            retained.setdefault(target.removesuffix("-views"), verdict)
    for paragraph in list(article.select(".related")):
        for link in list(paragraph.select("a[href]")):
            match = VIEW_LINK.match(link["href"])
            if not match:
                continue
            if link.get_text(" ", strip=True).startswith("Illustrated steps · "):
                continue
            verdict = retained.get(match[1])
            if verdict in {"misleading or irrelevant", "superseded"}:
                link.decompose()
            elif verdict in {"background-only", "text-only context"}:
                old = link.get_text(" ", strip=True)
                if not old.startswith("Background"):
                    link.string = f"Background · {old}"
        if not paragraph.select("a[href]"):
            paragraph.decompose()
    action = review.get("supported_action")
    if action:
        target, summary = action
        if target == article["id"] or target not in numbers:
            return
        if not available_articles[target].select("img"):
            return
        href = target + ".html"
        label = f"Illustrated action · {summary} · p. {numbers[target]}"
        existing = article.select_one(f'.related a[href="{href}"]')
        if existing:
            existing.string = label
        else:
            append_related(article, target, label)


def select_views(kind, articles, other):
    if kind != "winter":
        return {}
    notes = read_json(DATA / "winter-views.json")
    views = {}
    for key, original in other.items():
        parent = key.removesuffix("-views")
        if not key.endswith("-views") or parent not in articles:
            continue
        images = original.select("img")
        documentary = key.startswith("Z05-") and any(
            "-field-" in img["src"] or "-live-" in img["src"] or "-inat" in img["src"] for img in images
        )
        if not images or not (parent in DIRECT_PARITY or parent in notes or documentary):
            continue
        view = copy(original)
        note = notes.get(parent)
        if documentary:
            note = ("Use the season and visible characters recorded with each specimen. A growing-season "
                    "image cannot establish the identity of a dormant plant or authorize eating it.")
        if note:
            paragraph = parse('<p class="winter-context"></p>').p
            paragraph.string = note
            view.footer.insert_before(paragraph)
        views[key] = view
    return views


def indexed_section(title, keys, articles, *, use_id=None):
    from html import escape
    heading = f'<h3 id="{use_id}">{escape(title)}</h3>' if use_id else f'<h3>{escape(title)}</h3>'
    entries = "".join(f'<li><a href="{key}.html">{escape(articles[key].h2.get_text(" ", strip=True))}</a><span></span></li>'
                      for key in keys)
    return parse(f'{heading}<ol class="contents">{entries}</ol>')


def relocate(order, entries, after):
    n = order.index(after) + 1 if after in order else len(order)
    order[n:n] = entries


def write_reader(reader, cover, articles, order, label):
    for index, key in enumerate(order):
        nav = '<a href="index.html">Contents</a>'
        if index:
            nav += f'<a href="{order[index - 1]}.html">Previous</a>'
        if index + 1 < len(order):
            nav += f'<a href="{order[index + 1]}.html">Next</a>'
        markup = document(articles[key].h2.get_text(" ", strip=True),
                          masthead(label, nav) + f"<main>{articles[key]}</main>",
                          ("pilot.css", "master.css", "neon.css"))
        (reader / f"{key}.html").write_text(markup, encoding="utf-8")
    markup = document(label, masthead(label, '<a href="../references.html">References</a>')
                      + f"<main>{cover}</main>", ("pilot.css", "master.css", "neon.css"))
    (reader / "index.html").write_text(markup, encoding="utf-8")


def correct_links(container, numbers, dropped, *, covers=False):
    for link in list(container.select("a[href]")):
        match = VIEW_LINK.match(link["href"])
        if not match:
            continue
        key = match[1]
        if key in dropped and key.removesuffix("-views") in numbers:
            key = key.removesuffix("-views")
            current = container.get("id")
            if current == key:
                link.decompose()
                continue
            link["href"] = key + ".html"
        if key not in numbers:
            continue
        old = link.get_text(" ", strip=True)
        if covers or link.find_parent("li") and link.find_parent("li").find("span"):
            row = link.find_parent("li")
            count = row.find("span") if row else None
            if count:
                count.string = str(numbers[key])
            continue
        if "Illustrated detail" in old or (old == "Field images" and key.endswith("-views")):
            new = f"Field images · p. {numbers[key]}"
        elif re.search(r"p\.\s*\d+", old):
            new = re.sub(r"p\.\s*\d+", f"p. {numbers[key]}", old)
        else:
            continue
        link.string = new


def print_article(article, numbers):
    result = copy(article)
    for link in list(result.select("a[href]")):
        href = link["href"]
        match = VIEW_LINK.match(href)
        if match and match[1] in numbers:
            link["href"] = "#" + match[1]
        elif MANUAL.search(href):
            for sibling in list(link.previous_siblings)[:1]:
                if str(sibling).strip() == "·":
                    sibling.extract()
            link.decompose()
        elif link.parent.name == "footer" or "figure-credit" in link.get("class", []):
            link.decompose()
        elif href.startswith(("assets/", "../", "http")):
            link.unwrap()
    return str(result)


def update_references(output, lessons, sources):
    page = output / "references.html"
    soup = parse(page.read_text(encoding="utf-8"))
    section = soup.select_one("main > section")
    add_fragment(section, '<h3>Consolidated correction sources</h3><dl id="neon-sources"></dl>')
    dl = section.select_one("#neon-sources")
    for key, row in lessons.items():
        dt = parse(f'<dt><a href="reader/{key}.html"></a></dt>').dt
        dt.a.string = row["title"]
        dl.append(dt)
        dd = parse("<dd></dd>").dd
        for ref in row["sources"]:
            label, url = sources[ref]
            a = parse("<a></a>").a
            a["href"] = url
            a.string = label
            if dd.contents:
                dd.append(" · ")
            dd.append(a)
        if row.get("hold"):
            dd.append(f' · Specialist review remains open ({row["hold"]}).')
        dl.append(dd)
    add_fragment(section, '<ul><li><a href="records/neon-image-origins.md">Correction illustration origins</a></li><li><a href="records/NEON_CORRECTION_REGISTER_CLOSURE.csv">Current correction decisions and edition folios</a></li><li><a href="reference-library/manuals/NIOSH-2010-133-Respirator.pdf">NIOSH disposable respirator photo instructions</a></li>'
                 '<li><a href="records/procedure-plate-origins.json">Procedural illustration sources and visual limitations</a></li>'
                 '<li><a href="records/documented-field-photos.json">Documentary photographs, observation records and licenses</a></li>'
                 '<li><a href="records/primitive-module-dispositions.csv">Primitive technique evidence and holds</a></li>'
                 '<li><a href="records/NEON_CORRECTION_REGISTER.csv">Neon correction register</a></li><li><a href="records/cross-reference-review.json">Illustrated reference review</a></li>'
                 '<li><a href="reference-library/manuals/USDA-Complete-Guide-to-Home-Canning-Guide-1.pdf">USDA guide 1 PDF</a></li>'
                 '<li><a href="reader/assets/nws-windchill-chart.pdf">National Weather Service wind chill chart (offline PDF)</a></li>'
                 '<li><a href="https://www.weather.gov/safety/winter-ground-blizzard">National Weather Service ground blizzard guidance</a></li>'
                 '<li><a href="https://www.dnr.state.mn.us/safety/ice/ice-formations-conditions.html">Minnesota DNR ice formations and conditions</a></li></ul>')
    page.write_text(str(soup), encoding="utf-8")


def write_coverage_record(record, articles, order, folios):
    """Keep depicted actions distinct from references and unverified competence."""
    with (record / "technique-coverage.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["technique", "folio", "direct_art", "illustrated_actions_and_pages",
                         "coverage_basis", "instructional_acceptance"])
        for key in order:
            article = articles[key]
            images = [Path(im["src"]).name for im in article.select("img")]
            actions = [link.get_text(" ", strip=True) for link in article.select(".related a[href]")
                       if link.get_text(" ", strip=True).startswith("Illustrated")]
            if images:
                basis = "direct artwork"
            elif actions:
                basis = "only the named linked action is represented"
            else:
                basis = "no illustrated action credited"
            writer.writerow([key, folios[key], " | ".join(images), " | ".join(actions),
                             basis, "independent verification pending"])


def run(browser, kind, baseline, other, output):
    verify_baseline(baseline, kind)
    shutil.copytree(baseline, output)
    reader = output / "reader"
    assets = reader / "assets"
    record = output / "records"
    receipt = read_json(baseline / "MASTER-RECEIPT.json")
    (output / "MASTER-RECEIPT.json").replace(record / "BASELINE-MASTER-RECEIPT.json")
    (output / "START-HERE.txt").write_text(
        "Survival Field Guide - consolidated Neon correction review candidate\n\n"
        "Open reader/index.html for the offline field guide or references.html for sources and records.\n"
        "The edition PDF is in this folder. SHA256SUMS.txt verifies the extracted files.\n"
        "Production is partial. Independent instructional acceptance and publication remain on hold.\n",
        encoding="utf-8",
    )
    original = baseline_articles(baseline, receipt)
    articles = {key: copy(article) for key, article in original.items()}
    other_articles = baseline_articles(other, read_json(other / "MASTER-RECEIPT.json")) if kind == "winter" else {}
    ported = select_views(kind, articles, other_articles)
    articles.update(ported)
    winter_parent_figures = read_json(DATA / "winter-figures.json") if kind == "winter" else {}
    for key, item in winter_parent_figures.items():
        if key not in articles:
            raise ValueError(f"Unallocated Winter topic {key}")
        name = item[0]
        origin = other / "reader/assets" / name
        if name not in {path.name for path in (DATA / "assets").iterdir()} and origin.is_file():
            target = assets / name
            if not target.exists():
                shutil.copyfile(origin, target)
    shutil.copytree(DATA / "assets", assets, dirs_exist_ok=True)
    for name in ("water-simmer.jpg", "water-stream.jpg", "winter-clear.jpg", "winter-blocked.jpg", "cold-warm.jpg"):
        shutil.copyfile(ROOT / "pilot/assets" / name, assets / name)
    shared = baseline if kind == "three-season" else other
    for name in {"usda-17.jpg", "usda-19.jpg", "fm-292.jpg", "fm-295.jpg",
                 "pressure-cooker.jpg", "Z05-P117-galerina-marginata-field-gbif6579424581.jpg"} | {
                     Path(img["src"]).name for article in ported.values() for img in article.select("img")}:
        if (shared / "reader/assets" / name).is_file():
            if not (assets / name).exists():
                shutil.copyfile(shared / "reader/assets" / name, assets / name)
    shutil.copytree(shared / "reference-library/manuals", output / "reference-library/manuals", dirs_exist_ok=True)
    shutil.copytree(DATA / "reference-docs", output / "reference-library/manuals", dirs_exist_ok=True)
    for name in ("NEON_CORRECTION_REGISTER.csv", "neon-image-origins.md", "cross-reference-review.json",
                 "primitive-module-dispositions.csv", "procedure-plate-origins.json", "documented-field-photos.json",
                 "shared-action-details.json", "plate-visual-checks.csv", "NEON_CORRECTION_REGISTER_CLOSURE.csv"):
        shutil.copyfile(DATA / name, record / name)
    # Keep documentary photo credits when bringing selected Three-Season plates into Winter.
    if kind == "winter":
        for filename in ("visual-credits.html", "visual-credits.json"):
            shutil.copyfile(shared / "records" / filename, record / f"three-season-{filename}")
        for name, article in ported.items():
            for link in article.select('a[href*="../records/visual-credits.html"]'):
                link["href"] = link["href"].replace("visual-credits.html", "three-season-visual-credits.html")

    lessons = read_json(DATA / "lessons.json")
    edited = read_json(DATA / "editorial.json")
    reviewed_routes = read_json(DATA / "cross-reference-review.json")
    available = {path.name for path in assets.iterdir()}
    label = receipt["edition"]
    dropped = set()
    for key, article in articles.items():
        update_article(key, article, edited, available)
        if key in winter_parent_figures:
            name, description = winter_parent_figures[key]
            if name not in available:
                raise ValueError(f"Missing Winter figure {name}")
            attach_figure(article, (name, description))
    for key, article in articles.items():
        if not key.endswith("-views"):
            continue
        parent = key.removesuffix("-views")
        parent_figures = {digest(assets / Path(img["src"]).name) for img in articles[parent].select("img")}
        for img in list(article.select("img")):
            if digest(assets / Path(img["src"]).name) in parent_figures:
                remove_image(img)
        if not article.select("img") and (not article.select(".view-steps li") or parent in TARGETED_RETIRE):
            dropped.add(key)
        elif parent in articles:
            append_related(articles[parent], key, "Field images")
    order = [key for key in original if key not in dropped]
    for key in ported:
        if key not in dropped:
            relocate(order, [key], key.removesuffix("-views"))
    for key, row in lessons.items():
        articles[key] = render_lesson(key, row)
        relocate(order, [key], row["after"])
    documentary = read_json(DATA / "documented-field-photos.json")
    galleries = {}
    winter_galleries = []
    for parent, photos in documentary.items():
        dormant = [item for item in photos if item.get("winter")]
        if kind == "winter" and parent not in order and not dormant and parent != "Z05-P123":
            continue
        key = parent + "-field"
        origin = articles.get(parent) or other_articles.get(parent)
        if origin is None:
            raise ValueError(f"Missing botanical profile {parent}")
        title = origin.h2.get_text(" ", strip=True)
        selected = photos
        if kind == "winter":
            selected = photos if parent == "Z05-P123" else dormant + [item for item in photos if not item.get("winter")][:2]
        if any(item["asset"] not in available for item in selected):
            raise ValueError(f"Missing documentary photograph for {parent}")
        articles[key] = field_photo_page(key, title, selected, kind == "winter", label)
        if parent in order:
            after = parent + "-views" if parent + "-views" in order else parent
            relocate(order, [key], after)
            galleries[parent] = key
        else:
            relocate(order, [key], winter_galleries[-1] if winter_galleries else "Z05-P12")
            winter_galleries.append(key)
    if winter_galleries:
        key = "winter-plant-photos"
        index = render_lesson(key, {"title": "Dormant plants and growing-season comparisons",
            "topic": "Winter field observations", "steps": [],
            "stop": "Leave an uncertain plant in place. Bark, a pod or a persistent seed head alone cannot establish a safe food."})
        for slug in winter_galleries:
            append_related(index, slug, articles[slug].h2.get_text(" ", strip=True))
        articles[key] = index
        relocate(order, [key], "Z05-P12")
        galleries["Z05-P12"] = key
    illustrated_steps = {}
    for parent, plate in read_json(DATA / "procedure-plates.json").items():
        if parent not in order:
            continue
        key = parent + ("-sequence" if parent + "-views" in order else "-views")
        if key in order:
            raise ValueError(f"Duplicate instructional folio {key}")
        if plate["image"][0] not in available:
            raise ValueError(f"Missing procedural plate for {parent}")
        detail = render_lesson(key, plate)
        detail["class"].append("sequence-folio")
        detail.footer.find("span").string = label
        winter_note = plate.get("winter")
        if kind == "winter" and winter_note:
            note = parse('<p class="winter-context"></p>').p
            note.string = winter_note
            detail.footer.insert_before(note)
        articles[key] = detail
        dropped.discard(key)
        relocate(order, [key], parent)
        illustrated_steps[parent] = key
    if kind == "three-season":
        order = [key for key in order if key not in VEHICLE]
        at = next((i for i, key in enumerate(order) if key.startswith("directory-")), len(order))
        order[at:at] = VEHICLE
        for key in VEHICLE:
            kicker = articles[key].select_one(".kicker")
            if kicker:
                kicker.string = "Autumn and cold-weather preparation"
    directory = order.index(next(key for key in order if key.startswith("directory-")))
    remainder = [key for key in order[directory:] if not key.startswith("directory-")]
    order = order[:directory] + remainder + [key for key in order[directory:] if key.startswith("directory-")]
    numbers = {key: idx for idx, key in enumerate(order, 2)}
    for parent, key in galleries.items():
        append_related(articles[parent], key, f'Documented field photographs · p. {numbers[key]}')
    if winter_galleries:
        for link in articles["winter-plant-photos"].select(".related a"):
            target = link["href"].removesuffix(".html")
            link.string = f'{link.get_text(" ", strip=True)} · p. {numbers[target]}'
    for parent, key in illustrated_steps.items():
        append_related(articles[parent], key, f'Illustrated steps · p. {numbers[key]}')
        append_related(articles[key], parent, f'Procedure · p. {numbers[parent]}')
    cover = parse((baseline / "reader/index.html").read_text(encoding="utf-8")).article
    field = cover.select_one("ol.contents")
    for li in list(field.select("li")):
        if kind == "three-season" and li.a["href"].removesuffix(".html") in VEHICLE:
            li.decompose()
    if kind == "three-season":
        add = indexed_section("Autumn and cold-weather preparation supplement", VEHICLE, articles, use_id="fall-supplement")
        field.insert_after(add)
    # Keep supplemental links off the crowded print title page.
    nav_section = indexed_section("Natural methods and new references", [key for key in order if key in lessons], articles)
    for tag in nav_section.find_all(recursive=False):
        tag["class"] = tag.get("class", []) + ["screen-only"]
    field.insert_after(nav_section)
    correct_links(cover, numbers, dropped, covers=True)
    shared_actions = read_json(DATA / "shared-action-details.json")
    for key in order:
        article = articles[key]
        if not key.endswith("-views"):
            if key.startswith(("Z13-", "Z15-")) and re.search(
                r"blackout|outage|power loss|fridge|freezer|generator|well pump|no power",
                article.h2.get_text(" ", strip=True), re.I
            ):
                append_related(article, "utilities-without-power", f'Zero-power actions · p. {numbers["utilities-without-power"]}')
            for target in edited["related"].get(key, []):
                if target not in numbers:
                    continue
                append_related(article, target, f'{articles[target].h2.get_text(" ", strip=True)} · p. {numbers[target]}')
            if is_canning(key):
                append_related(article, "canning-print-reference", f'Canning process reference · p. {numbers["canning-print-reference"]}')
        if not article.select("img") and not key.endswith("-views"):
            for group in article.select(".supplemental-route"):
                valid_direct = article.select_one(f'a[href="{key}-views.html"]')
                if group.get_text(strip=True) and not valid_direct:
                    group.insert(0, "See also · ")
        if key in lessons and lessons[key]["topic"].startswith("Natural water"):
            append_related(article, "boil", f'Follow with microbial treatment · p. {numbers["boil"]}')
        apply_cross_reference_review(article, reviewed_routes.get(key), articles, numbers)
        route = shared_actions.get(key)
        if route:
            target = illustrated_steps.get(route["target"], route["target"])
            if target in numbers and articles[target].select("img"):
                append_related(article, target, f'Illustrated step · {route["action"]} · p. {numbers[target]}')
        correct_links(article, numbers, dropped)
        footer = article.footer
        page_span = footer.find_all("span", recursive=False)[-1]
        page_span.string = str(numbers[key])
        if key in ported:
            footer.find("span", recursive=False).string = label
        if key == "exhaust":
            for cue in article.find_all(string=re.compile(r"See page \d+\.")):
                cue.replace_with(re.sub(r"See page \d+\.", f'See page {numbers["fresh-air"]}.', str(cue)))
    for key in dropped:
        # Working links in the operational reader were updated above. Retain
        # the historical baseline bytes in the separately verified delivery.
        (reader / f"{key}.html").unlink(missing_ok=True)
    shutil.copyfile(DATA / "neon.css", reader / "neon.css")
    write_reader(reader, cover, articles, order, label)
    write_coverage_record(record, articles, order, numbers)
    visible_assets = {Path(img["src"]).name for article in articles.values()
                      for img in article.select("img") if article.get("id") not in dropped}
    for name in (RETIRED | set(edited["retire_per_asset"])) - visible_assets:
        (assets / name).unlink(missing_ok=True)
    update_references(output, lessons, read_json(DATA / "sources.json"))

    pdf_path = output / file_name(kind)
    staging = reader / ".neon-print.html"
    out = output / "new.pdf"
    chunks = [print_article(cover, numbers)] + [print_article(articles[key], numbers) for key in order]
    for n, key in enumerate(order, 1):
        if not key.startswith("directory-"):
            continue
        # The baseline directory links are already updated using the same folio map.
        assert f'id="{key}"' in chunks[n]
    staging.write_text(document(label, "<main>" + "".join(chunks) + "</main>",
                                ("pilot.css", "master.css", "neon.css")), encoding="utf-8")
    titles = [label] + [articles[key].h2.get_text(" ", strip=True) for key in order]
    verified = print_document(browser, staging, out, titles, exact_bookmarks=True, install_bookmarks=True)
    with pymupdf.open(out) as pdf:
        for filename in ("visual-credits.html", "three-season-visual-credits.html", "neon-image-origins.md"):
            if (record / filename).is_file():
                pdf.embfile_add(filename, (record / filename).read_bytes(), filename=filename)
        pdf.saveIncr()
    out.replace(pdf_path)
    staging.unlink()
    changed = [key for key in order if key not in original or
               str(articles[key]).replace(str(articles[key].footer), "") !=
               str(original[key]).replace(str(original[key].footer), "")]
    latest_receipt = {
        "edition": kind, "source_commit": subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "status": "PARTIAL — independent acceptance pending", "publication": "HOLD",
        "baseline_pdf_sha256": BASELINES[kind], "pdf_sha256": digest(pdf_path),
        "pdf_validation": verified, "before_folios": receipt["folios"], "folios": numbers,
        "changed": changed, "dropped_views": sorted(dropped), "ported_views": sorted(set(ported) - dropped),
        "technical_holds_sha256": digest(record / "technical-holds.json"),
        "inputs": {str(path.relative_to(ROOT)): digest(path) for path in (
            *sorted(DATA.rglob("*")), Path(__file__), ROOT / "scripts/build_primitive_masters.py",
            ROOT / "scripts/package_corrected_three_season.py",
        ) if path.is_file()},
    }
    write_json(output / "NEON-RECEIPT.json", latest_receipt)
    manifest(output)
    print(f"{label}: {verified['pages']} pages, {len(changed)} changed topics", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--three-season", type=Path, required=True)
    parser.add_argument("--winter", type=Path, required=True)
    parser.add_argument("--edition", choices=tuple(BASELINES), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    kind = args.edition
    args.output.mkdir(parents=True, exist_ok=True)
    baseline = args.three_season if kind == "three-season" else args.winter
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"))
        run(browser, kind, baseline, args.three_season, args.output / kind)
    archive(args.output / f"{kind}-neon-offline.zip", members(args.output / kind, f"{kind}/"))


if __name__ == "__main__":
    main()
