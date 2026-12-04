"""Apply the eleven targeted residuals to the exact verified Neon editions."""

import argparse
import csv
from hashlib import sha256
from html import escape
from pathlib import Path
import re
import shutil
import subprocess

import pymupdf
from playwright.sync_api import sync_playwright

from build_neon_correction import (
    DATA, append_related, field_figure, file_name, parse, print_article, read_json,
    write_coverage_record, write_json,
)
from build_primitive_masters import document, print_document
from package_corrected_three_season import archive, digest, manifest, members

RESIDUAL = DATA / "residual"
BASELINES = {
    "three-season": (
        "bdb99f98b2a30f0d4c76c090349df1ff8b4029a0",
        "9f9ebbe88fb56a5d07874614633b331b2581d0da9fc36109efce5b209bd88345",
    ),
    "winter": (
        "e627e5337e8482f57a5457b3355a9896652682e9",
        "bdf87f1f887fe6ff67f4d705aaa24491bd3e1c212edaab39dada4e594885f643",
    ),
}
PROHIBITED = re.compile(
    r"where permitted|only where allowed|lawful outdoor site|required fire ring|as on p\. 6",
    re.I,
)
MEDIA = ".layout .visual-medium, .layout .figure-credit"
BOWSTRING = ("friction-fire", "Z03-P12", "Z03-P27")
CLEANUP = {
    "bedding": [
        ("Hand-gather only where permitted.", "Hand-gather loose dry fill."),
    ],
    "fire": [
        ("a lawful outdoor site", "a clear outdoor site"),
        ("Use the required fire ring or a lawful clear site.", "Choose stable, bare mineral ground outdoors."),
    ],
    "raw-water": [
        ("deadwood, where permitted", "deadwood"),
        ("use stones as braces", "support it with stones or a short forked stick"),
    ],
    "wood-working": [
        ("Gather small pieces by hand where permitted.", "Gather short loose pieces by hand."),
        (
            "A clean salvaged implement may work. Use a proper manufactured hand tool for cutting or lifting jobs that need it.",
            "Try a natural or sound salvaged tool on a small task it can handle. If the task needs a sharp edge, impact or lifting force beyond the tool’s capacity, change the task. Use a purpose-made hand tool if available and appropriate.",
        ),
    ],
    "Z02-P14": [
        (
            "Check unit camping rules and pitch on established sites, bare mineral soil, rock, gravel, dry grass or deep snow where permitted.",
            "Choose naturally drained high ground. Pitch on a durable established site, bare mineral soil, rock, gravel, dry grass or deep snow as conditions allow.",
        ),
    ],
    "Z03-P16": [
        (
            "Source modest wood fuel responsibly where permitted while respecting park bans and forest-pest rules.",
            "Gather a modest amount of loose dry fuel without damaging live trees or standing deadwood.",
        ),
        (
            "Check whether wood gathering is permitted in the specific park or wilderness unit; many state parks prohibit collecting any wood and require approved or certified firewood.",
            "Choose dry deadfall that lies loose on the ground. Leave suspended, sprung or rotten wood alone.",
        ),
        (
            "Where deadfall gathering is lawful, collect only dead and downed sticks already on the ground",
            "Collect only what the fire needs",
        ),
    ],
    "Z03-P43": [("Where permitted, use found", "Use found")],
    "Z08-P43": [("known, prepared wood stock for a practice drill where permitted", "known, prepared wood stock for a practice drill")],
    "Z09-P31": [
        ("catholes (where permitted)", "catholes in diggable suitable soil"),
    ],
    "Z13-P26": [
        (
            "allow outside shutoff only where permitted and safe",
            "limit outside shutoff to situations you can reach safely and handle under provider guidance",
        ),
    ],
}
LAND_USE = {
    "bedding": "Land use · Follow local collection rules.",
    "fiber-ties": "Land use · Follow local collection rules and leave living bark intact.",
    "wood-working": "Land use · Follow local collection rules.",
    "fire": "Land use · Follow fire restrictions and use designated rings when applicable.",
    "raw-water": "Land use · Follow local collection rules.",
    "Z02-P14": "Land use · Check unit camping rules and designated-site requirements.",
    "Z03-P16": "Land use · Check park rules. Wood collection may be barred and certified firewood may be required.",
    "Z03-P43": "Land use · For practice, follow local rules and restore moved materials.",
    "Z08-P43": "Land use · Follow local fire and plant collection rules.",
    "Z08-P44": "Land use · Follow local collection rules and leave living bark intact.",
    "Z09-P12": "Land use · Follow local collection rules and leave living bark intact.",
    "Z09-P31": "Land use · Pack waste out wherever required.",
}
FIRST = {
    "Z10-P10-views": "If the person is unresponsive but breathing normally, protect the airway and monitor breathing. If communications work, summon emergency help. Otherwise send or signal for help safely. Gasping is abnormal breathing.",
    "Z10-P26": "Stay back from energized equipment, floodwater and downed lines. Keep others clear and never touch a casualty who may still be energized. If communications work, summon emergency help. Approach only after qualified personnel or dispatch confirm it is safe.",
    "Z12-P22": "Stay on solid shore. Keep the person in sight and shout to reassure them. If communications work, have someone summon emergency help. Otherwise relay the location via a safe land route.",
    "Z15-P26": "If the vehicle is sinking, unbuckle, open a side window and get out immediately. Release children from restraints and help them out first. If communications work, summon emergency help once clear of the vehicle or if you are trapped and can safely call. Give the location, occupants and water conditions.",
}
ROUTES = {
    "Z03-P05": ("Z03-P40", "Illustrated action · Keep combustion outdoors and out of enclosed sleeping spaces"),
    "Z04-P16": ("Z04-P04-views", "Illustrated action · Reject chemically suspect water and choose a known-safe supply"),
    "Z04-P17": ("Z04-P16", "Illustrated comparison · Examine runoff before choosing a source"),
    "Z04-P29": ("Z04-P04-views", "Illustrated action · Turn away from blooms or chemical contamination"),
    "Z09-P07": ("Z09-P05", "Illustrated action · Control the knife and avoid lateral prying"),
    "Z09-P08": ("Z09-P05", "Illustrated action · Keep clear of the closing path and stop at blade deformation"),
    "Z04-P11": ("Z04-P04-views", "Reference · Choose a known-safe supply if the device cannot complete treatment"),
    "Z09-P50": ("Z09-P05", "Reference · General blade handling. See the model manual for lock and pivot service"),
    "Z13-P09": ("utilities-without-power", "Reference · Non-electric alternatives. See the equipment manual for load and surge ratings"),
    "Z13-P12": ("utilities-without-power", "Reference · Non-electric alternatives. See the equipment manual for input limits"),
}
PRESERVED_FILES = (
    "technical-holds.json", "BASELINE-MASTER-RECEIPT.json", "NEON_CORRECTION_REGISTER_CLOSURE.csv",
)
STEPS = ".procedure > li, .view-steps > li"
COPY = (
    ("such as permitted basswood inner bark", "such as loose basswood inner bark"),
    ("Collect loose material by hand only where allowed.", "Collect loose strands by hand."),
    ("from a positively identified permitted source", "from positively identified fallen material"),
)


def replace_text(article, old, new):
    matches = article.find_all(string=lambda value: value and old in value)
    if len(matches) != 1:
        raise ValueError(f"{article['id']}: expected one exact match for {old!r}, got {len(matches)}")
    matches[0].replace_with(str(matches[0]).replace(old, new))


def install_plate(article, asset, caption, height):
    key = article["id"]
    if key == "fire":
        panel = article.select_one(".layout figure:nth-of-type(3)")
        if not panel or panel.img:
            raise ValueError("The verified fire panel slot has changed")
        panel.figcaption.insert_before(parse(field_figure(asset, caption)).img)
        panel.select_one(".visual-medium").string = "Staged instructional illustration"
        return
    figure = parse(field_figure(asset, caption)).figure
    figure["class"].append("residual-plate")
    figure.img["style"] = f"--residual-height: {height}in"
    old = article.select_one(".neon-plate, .figure-plate, .specimens")
    if old:
        old.replace_with(figure)
    else:
        article.header.insert_after(figure)


def remove_illustrated_links(article):
    for link in list(article.select(".related a")):
        if link.get_text(" ", strip=True).startswith("Illustrated"):
            parent = link.parent
            link.decompose()
            if not parent.find("a"):
                parent.decompose()


def set_route(article, target, title, numbers):
    remove_illustrated_links(article)
    if target not in numbers:
        raise ValueError(f"Unallocated link from {article['id']} to {target}")
    existing = article.select_one(f'.related a[href="{target}.html"]')
    label = f"{title} · p. {numbers[target]}"
    if existing:
        existing.string = label
    else:
        append_related(article, target, label)


def apply(articles, numbers, assets, plate_rows):
    scope = {}

    def record(key, residual):
        scope.setdefault(key, set()).add(residual)

    for row in plate_rows:
        key = row["folio"]
        if key not in numbers:
            continue
        if row["residual"] == "RES-02" and key.endswith("-views") and articles[key].img:
            continue
        name = f"res-{row['asset']}.jpg"
        shutil.copyfile(RESIDUAL / "assets" / name, assets / name)
        install_plate(articles[key], name, row["caption"], row["height"])
        record(key, row["residual"])
        if row["residual"] == "RES-10" or key in ("Z03-P01", "Z04-P39"):
            remove_illustrated_links(articles[key])

    for key in ("rain", "friction-fire"):
        for tag in articles[key].select(MEDIA):
            tag.decompose()
        record(key, "RES-03" if key == "rain" else "RES-01")
    for key in BOWSTRING:
        node, = articles[key].find_all(string=re.compile(r"as on p\. 6"))
        before, after = str(node).split("as on p. 6")
        node.replace_with(parse(
            escape(before) + f'as on <a href="fiber-ties.html">p. {numbers["fiber-ties"]}</a>' + escape(after)
        ))
        record(key, "RES-01")
    for key, pairs in CLEANUP.items():
        for old, new in pairs:
            replace_text(articles[key], old, new)
        record(key, "RES-11")
    record("wood-working", "RES-06")
    for key in ("fiber-ties", "Z08-P44", "Z09-P12", "fiber-ties-views", "Z08-P44-views", "Z09-P12-views"):
        if key in numbers and (not key.endswith("-views") or "RES-02" in scope.get(key, ())):
            for old, new in COPY[2:] if key.endswith("-views") else COPY[:2]:
                replace_text(articles[key], old, new)
            record(key, "RES-11")
    for key, value in LAND_USE.items():
        note = parse('<p class="land-use-note"></p>').p
        note.string = value
        articles[key].footer.insert_before(note)
    for key, first_action in FIRST.items():
        articles[key].select_one(STEPS).string = first_action
        record(key, "RES-11")

    kit = articles["Z10-P75"]
    kits = kit.select('figure:has(img[src$="dvids-8536001.jpg"])')
    if len(kits) != 1:
        raise ValueError("The verified kit photograph placement has changed")
    kits[0].decompose()
    set_route(kit, "Z10-P75-views", "Illustrated steps · Sort, protect and store the field kit", numbers)
    record("Z10-P75", "RES-04")
    drying = articles["Z14-P66"]
    drying.select_one('figure:has(img[src$="drying-trays.jpg"])').decompose()
    set_route(drying, "Z14-P69", "Illustrated comparison · Screened outdoor rack and controlled equipped drying", numbers)
    record("Z14-P66", "RES-05")
    bite = articles["Z10-P59"]
    bite.select(STEPS)[0].string = (
        "Move safely away from the animal without following or handling it. Immediately wash the bite thoroughly"
        " with soap and copious potable water. Use a steady pour from a clean container when there is no tap."
    )
    bite.select(STEPS)[2].string = (
        "Arrange prompt medical evaluation for every skin-breaking mammal bite as soon as help is reachable."
        " Clinical assessment covers infection, tetanus and urgent rabies post-exposure prophylaxis."
        " Washing is immediate first aid and does not replace that assessment."
    )
    record("Z10-P59", "RES-04")

    stone = articles["tools-stone-flake"]
    append_related(stone, "Z08-P03", f"Chert and flake recognition · p. {numbers['Z08-P03']}")
    if "Z12-P14-views" in numbers:
        ice = articles["Z12-P14-views"]
        ice.select_one(".compact-plate img")["alt"] = (
            "Border ice attached to land can have a weak underside. Observe it from dry shore."
        )
    bleach = articles["Z04-P39"]
    bleach.select(STEPS)[2].string = (
        "Mix well. With the container closed, briefly invert it so the mixed solution wets the cap and threads."
        " Return upright and wait at least 30 minutes before use. Store covered and clean."
        " Chlorine is unreliable against some parasites, especially Cryptosporidium."
        " If concentration, volume or contact time is uncertain, seek another safe supply."
    )
    for key, (target, label) in ROUTES.items():
        if key in numbers:
            set_route(articles[key], target, label, numbers)
            record(key, "RES-09" if key.startswith(("Z03", "Z04-P1", "Z04-P29")) and key != "Z04-P11" else "RES-10")

    for key, article in articles.items():
        if PROHIBITED.search(article.get_text(" ", strip=True)):
            raise ValueError(f"Stale operational text remains on {key}")
        kicker = article.select_one(".kicker")
        if kicker and kicker.get_text(" ", strip=True).lower().startswith(("field views", "illustrated steps")) and not article.img:
            raise ValueError(f"Visual folio has no image: {key}")
    return {key: sorted(ids) for key, ids in scope.items()}


def run(browser, edition, baseline, output, target_only):
    commit, pdf_hash = BASELINES[edition]
    receipt = read_json(baseline / "NEON-RECEIPT.json")
    master = baseline / file_name(edition)
    if receipt["source_commit"] != commit or digest(master) != pdf_hash:
        raise ValueError(f"Incorrect verified baseline {edition}")
    numbers = receipt["folios"]
    order = sorted(numbers, key=numbers.get)
    output.mkdir()
    reader = output / "reader"
    shutil.copytree(baseline / "reader", reader)
    with (RESIDUAL / "plates.tsv").open() as stream:
        row_data = list(csv.DictReader(stream, delimiter="\t"))
    sources = {key: parse((reader / f"{key}.html").read_text()) for key in order}
    articles = {key: html.article for key, html in sources.items()}
    prior = {key: sha256(str(article).encode()).hexdigest() for key, article in articles.items()}
    scope = apply(articles, numbers, reader / "assets", row_data)
    changed = {key for key, article in articles.items() if sha256(str(article).encode()).hexdigest() != prior[key]}
    if changed != scope.keys():
        raise ValueError(f"Unaccounted editorial change: {changed.symmetric_difference(scope)}")
    for key in changed:
        (reader / f"{key}.html").write_text(str(sources[key]))
    for unused in ("dvids-8536001.jpg", "drying-trays.jpg"):
        if any(f"assets/{unused}" in str(article) for article in articles.values()):
            raise ValueError(f"Retired image is still referenced: {unused}")
        (reader / "assets" / unused).unlink()
    with (reader / "neon.css").open("a") as stream:
        stream.write("\n" + (RESIDUAL / "print.css").read_text())
    cover = parse((reader / "index.html").read_text()).article
    selected = [key for key in order if not target_only or key in changed]
    with pymupdf.open(master) as baseline_pdf:
        label = baseline_pdf.get_toc()[0][1]
    print_input = reader / ".residual-print.html"
    pdf_path = output / ("targeted-proof.pdf" if target_only else file_name(edition))
    chunks = [print_article(articles[key], numbers) for key in selected]
    titles = [articles[key].h2.get_text(" ", strip=True) for key in selected]
    if not target_only:
        chunks.insert(0, print_article(cover, numbers))
        titles.insert(0, label)
    print_input.write_text(document(label, "<main>" + "".join(chunks) + "</main>",
                                    ("pilot.css", "master.css", "neon.css")))
    validation = print_document(browser, print_input, pdf_path, titles, exact_bookmarks=True, install_bookmarks=True)
    print_input.unlink()
    details = {
        "edition": edition, "baseline_commit": commit, "baseline_pdf_sha256": pdf_hash,
        "source_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=DATA, text=True).strip(),
        "folios": numbers, "changed": scope, "pdf_validation": validation, "publication": "HOLD",
    }
    if target_only:
        details["targeted_proof"] = {key: i for i, key in enumerate(selected, 1)}
        write_json(output / "TARGETED-RECEIPT.json", details)
        return

    for directory in ("records", "reference-library"):
        shutil.copytree(baseline / directory, output / directory)
    for name in ("references.html", "START-HERE.txt"):
        shutil.copyfile(baseline / name, output / name)
    record = output / "records"
    for name in PRESERVED_FILES:
        if digest(record / name) != digest(baseline / "records" / name):
            raise ValueError(f"Preserved record changed: {name}")
    shutil.copyfile(baseline / "NEON-RECEIPT.json", record / "VERIFIED-NEON-RECEIPT.json")
    for name in (
        "NEON_CORRECTION_REGISTER_VERIFIED_20261204.csv", "RESIDUAL-REGISTER.csv",
        "image-origins.md", "generated-art.tsv", "plates.tsv",
    ):
        shutil.copyfile(RESIDUAL / name, record / name)
    references = output / "references.html"
    reference_doc = parse(references.read_text())
    reference_doc.select_one("main section").append(parse(
        '<h3>Neon targeted remediation</h3><p><a href="records/RESIDUAL-REGISTER.csv">Residual register</a>'
        ' · <a href="records/image-origins.md">New illustration sources and credits</a></p>'
    ))
    references.write_text(str(reference_doc))
    start = output / "START-HERE.txt"
    start.write_text(
        "Survival Field Guide — final targeted remediation candidate\n\n"
        "Open reader/index.html offline. The tagged print master is in this folder.\n"
        "See records/RESIDUAL-REGISTER.csv for the targeted checks and their limitations.\n"
        "Independent editorial acceptance, physical validation and publication remain on hold.\n"
    )
    write_coverage_record(record, articles, order, numbers)
    with pymupdf.open(pdf_path) as pdf:
        with pymupdf.open(master) as baseline_pdf:
            for filename in baseline_pdf.embfile_names():
                pdf.embfile_add(filename, baseline_pdf.embfile_get(filename), filename=filename)
        for filename in ("image-origins.md", "RESIDUAL-REGISTER.csv"):
            pdf.embfile_add(filename, (record / filename).read_bytes(), filename=filename)
        pdf.saveIncr()
    details["source_inputs"] = {
        str(path.relative_to(DATA.parents[1])): digest(path)
        for path in [Path(__file__), *sorted(RESIDUAL.rglob("*"))] if path.is_file()
    }
    details["pdf_sha256"] = digest(pdf_path)
    details["technical_holds_sha256"] = digest(record / "technical-holds.json")
    write_json(output / "NEON-RECEIPT.json", details)
    manifest(output)
    archive(output.parent / f"{edition}-offline.zip", members(output, f"{edition}/"))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--edition", choices=BASELINES, required=True)
    cli.add_argument("--baseline", type=Path, required=True)
    cli.add_argument("--output", type=Path, required=True)
    cli.add_argument("--target-only", action="store_true")
    args = cli.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"))
        run(browser, args.edition, args.baseline.resolve(), args.output.resolve(), args.target_only)


if __name__ == "__main__":
    main()
