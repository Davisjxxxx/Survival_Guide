"""Unloaded cord structures and visible damage examples, with selection limits."""

from argparse import ArgumentParser
from math import sin, pi
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def braid(p, x, y, length, diameter=26):
    p.add(
        f'<rect x="{x}" y="{y}" width="{length}" height="{diameter}" rx="3" fill="#c2bd9f" stroke="#756e54" stroke-width="2"/>'
    )
    pitch = 18
    for i in range(0, length - pitch, pitch):
        a = x + i
        p.add(
            f'<path d="M{a} {y+2}l{pitch} {diameter-4}m-{pitch} 0l{pitch} -{diameter-4}" fill="none" stroke="#8b8468" stroke-width="2"/>'
        )


def fiber(p, x, y, length, loose=False):
    for i in range(10):
        pts = []
        for j in range(41):
            f = j / 40
            yy = (
                y
                + 1.2 * i
                + 3 * sin(4 * pi * f + i / 3)
                + (i - 4.5) * f * f * (4 if loose else 0.5)
            )
            pts.append(f"{x+length*f:.1f},{yy:.1f}")
        p.add(
            f'<polyline points="{" ".join(pts)}" fill="none" stroke="{("#8c7855","#a8916b","#7e785d")[i%3]}" stroke-width="2"/>'
        )


def record(p, x, y, fields, w=270):
    p.add(
        f'<path d="M{x} {y}h{w}v119H{x}Z" fill="#ede5ce" stroke="#938872" stroke-width="2"/>'
    )
    for i, t in enumerate(fields):
        p.text(x + 15, y + 25 + i * 32, t, "tiny")
        p.add(f'<path d="M{x+13} {y+32+i*32}h{w-27}" stroke="#b4aa8d"/>')


def selection():
    p = Plate(
        "Z09-P10",
        "Read product construction and fiber information separately",
        "A braided cord sample and a loose natural-fiber bundle are shown beside a product record. Its table compares nylon and polyester fibers, denser than fresh water, with less dense polypropylene fibers. These sample textures cannot identify an unknown fiber or assign its strength. Conceptual, not to scale.",
    )
    p.panel(24, 50, 410, 275, "neutral", "Unloaded samples").panel(
        451, 50, 425, 275, "neutral", "Fiber density • fresh water reference"
    )
    braid(p, 69, 145, 285)
    fiber(p, 69, 226, 285, True)
    p.text(64, 129, "Braided cord", "tiny")
    p.text(64, 281, "Loose plant fibers", "tiny")
    record(
        p,
        477,
        120,
        [
            "Nylon  ·  greater than water",
            "Polyester  ·  greater than water",
            "Polypropylene  ·  less than water",
        ],
        375,
    )
    return p.band(
        "Use the product record. Surface appearance alone cannot identify a polymer or its rating."
    )


def salvage():
    p = Plate(
        "Z09-P11",
        "Inspect unknown cord without proof-loading it",
        "An unloaded length of unknown twine narrows where outer fibers are visibly severed. Loose ends protrude at the damaged section. Its history and material are unknown. No hand pull or test load is shown. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "Unknown cord • visible local loss of material"
    )
    fiber(p, 85, 184, 271)
    fiber(p, 464, 184, 307)
    p.add(
        '<path d="M343 188q62 4 130 0m-129 4q63 3 131 -1m-124 -5 26 -14 20 -1m-44 17 29 -23 13 -1m62 23 -29 21 -16 1m45 -18 -25 10 -19 3" stroke="#85714d" stroke-width="3" fill="none"/>'
    )
    p.text(338, 133, "Cut and missing fibers", "small")
    p.lead((426, 141), (405, 174))
    p.text(83, 274, "Set aside without loading.", "small")
    return p.band(
        "An unknown history or visible damage cannot be cleared by pulling on the cord."
    )


def edge():
    p = Plate(
        "Z09-P13",
        "Recognize concentrated contact at a sharp corner",
        "A cutaway compares a cord turning across a sharp right-angle corner with a cord following a broad rounded surface. The first contact is concentrated near the corner; the second follows a longer arc. Neither example gives a permitted bend radius or safe load. Conceptual, not to scale.",
    )
    p.panel(24, 50, 412, 275, "neutral", "Sharp edge").panel(
        451, 50, 425, 275, "neutral", "Broad curve"
    )
    for x, rounded in [(24, False), (451, True)]:
        outline = (
            f"M{x+72} 170h123a82 82 0 0 1 82 82v27H{x+72}Z"
            if rounded
            else f"M{x+72} 170h205v109H{x+72}Z"
        )
        rope = (
            f"M{x+67} 163.5h128a88.5 88.5 0 0 1 88.5 88.5v30"
            if rounded
            else f"M{x+67} 163.5h210a6.5 6.5 0 0 1 6.5 6.5v112"
        )
        p.add(
            f'<path d="{outline}" fill="#c7bca6" stroke="#8d816b" stroke-width="3"/><path d="{rope}" stroke="#687d70" stroke-width="13" fill="none"/><path d="{rope}" stroke="#b0ba99" stroke-width="3" stroke-dasharray="6 6" fill="none"/>'
        )
    return p.band(
        "Avoid abrasive edges. No universal strength reduction or approved bend radius is shown."
    )


def segregate():
    p = Plate(
        "Z09-P21",
        "Keep utility cord separate from personal protective equipment",
        "One bin contains a short camp cord marked utility only. A separate closed equipment case has fields for inventory ID and inspection record. Nothing connects the two containers; no human-support system is assembled. Conceptual, not to scale.",
    )
    p.panel(24, 50, 410, 275, "neutral", "Camp cord").panel(
        451, 50, 425, 275, "neutral", "Controlled equipment inventory"
    )
    p.add(
        '<path d="M80 175h300l-19 85H99Z" fill="#b4bfae" stroke="#6c7c68" stroke-width="3"/><path d="M112 173q-4 -68 64 -34t74 2 74 27" stroke="#887b5d" stroke-width="7" fill="none"/>'
    )
    p.text(223, 228, "Utility only", "small", "middle")
    p.add(
        '<rect x="508" y="136" width="306" height="122" rx="10" fill="#b5c2ba" stroke="#6c8077" stroke-width="3"/><path d="M619 136v-15h76v15m-182 29h297" fill="none" stroke="#64796e" stroke-width="5"/>'
    )
    p.lines(537, 200, ["Inventory ID", "Inspection record"], "tiny", 28)
    return p.band(
        "Never use improvised cord to support a person. Seek qualified help from safe ground."
    )


def rating():
    p = Plate(
        "Z09-P45",
        "A force sketch and a manufacturer load record answer different questions",
        "A sample block and downward weight arrow illustrate a force direction without a magnitude. A separate example of an unfilled sling identification record lists manufacturer, construction and rated hitch conditions. Blank fields cannot authorize a lift. Conceptual, not to scale.",
    )
    p.panel(24, 50, 404, 275, "neutral", "Illustrative force direction").panel(
        449, 50, 427, 275, "neutral", "Example identification fields"
    )
    p.add(
        '<path d="M147 149l43 -24h97l-42 24Z M147 149h98v69h-98Z M245 149l42 -24v67l-42 26Z" fill="#c4b599" stroke="#84765f" stroke-width="2"/>'
    )
    p.arrow("M199 183V263", "load", 4)
    p.text(64, 296, "Weight acts downward.", "tiny")
    record(
        p,
        492,
        120,
        [
            "Manufacturer and product",
            "Material and construction",
            "Hitch and rated load",
        ],
    )
    return p.band(
        "A force arrow provides no capacity. Leave consequential lifting to qualified personnel."
    )


def sheath():
    p = Plate(
        "Z09-P51",
        "Recognize damage in an unloaded core-and-sheath rope",
        "A cutaway shows the outer braided cover interrupted across a section of rope. Parallel inner yarns are visible at the breach. A second sample has a localized fused patch. Two views at the same knot exit show a shorter exposed tail later. This is an observation of movement, with no safe minimum length or return-to-service test. Conceptual, not to scale.",
    )
    p.panel(24, 50, 270, 275, "neutral", "Sheath breach")
    p.panel(305, 50, 270, 275, "neutral", "Localized heat damage")
    p.panel(587, 50, 288, 275, "neutral", "Tail at the same exit")
    braid(p, 43, 174, 75)
    braid(p, 192, 174, 80)
    for i in range(5):
        p.add(
            f'<path d="M118 {179+i*4}q37 -3 74 0" fill="none" stroke="#8d8266" stroke-width="2"/>'
        )
    p.text(157, 264, "Exposed core yarns", "tiny", "middle")
    p.lead((157, 242), (157, 204))
    braid(p, 327, 174, 228)
    p.add(
        '<path d="M399 174q30 -5 55 3l23 21 -72 3Z" fill="#747c66" stroke="#5b6553" stroke-width="2"/><path d="M409 181l40 11" stroke="#bfc4a8" stroke-width="3"/>'
    )
    p.text(442, 264, "Fused fibers", "tiny", "middle")
    for y, length, label in [(151, 129, "Earlier"), (242, 70, "Later")]:
        p.text(612, y - 14, label, "tiny")
        p.add(
            f'<path d="M630 {y}l20 -8 15 5 -7 20 -19 4 -16 -9Z" fill="#abb59d" stroke="#67765f" stroke-width="2"/>'
        )
        p.add(f'<path d="M660 {y+7}h{length}" stroke="#7a876f" stroke-width="8"/>')
    p.text(707, 294, "Shorter exposed tail", "tiny", "middle")
    return p.band(
        "Remove suspect cord from service. Do not inspect by hand while it is under tension."
    )


def storage():
    p = Plate(
        "Z08-P38",
        "Inspect stored plant twine for deterioration",
        "A loosely looped sample is separated from a magnified view of a deteriorated strand. Frayed ends and a locally thinned profile show observable defects. The drawing supplies no timeline, microbial diagnosis or estimate of remaining strength. Conceptual, not to scale.",
    )
    p.panel(24, 50, 394, 275, "neutral", "Stored natural twine").panel(
        435, 50, 441, 275, "neutral", "Enlarged damaged area"
    )
    for i in range(4):
        p.add(
            f'<ellipse cx="{210+i*5}" cy="{192+i*7}" rx="103" ry="42" fill="none" stroke="#92825c" stroke-width="4"/>'
        )
    p.add(
        '<path d="M273 239q29 21 65 15" stroke="#92825c" stroke-width="4" fill="none"/>'
    )
    fiber(p, 473, 183, 156, True)
    fiber(p, 649, 182, 166)
    p.add(
        '<path d="M617 189l42 4m-29 -16 24 11m-27 19 23 -9" fill="none" stroke="#877652" stroke-width="3"/>'
    )
    p.text(488, 274, "Broken strands and uneven thickness", "tiny")
    return p.band(
        "Set deteriorated material aside. Surface dryness does not show how much strength remains."
    )


def bast():
    p = Plate(
        "Z08-P44",
        "Keep a plant-fiber teaching sample unloaded",
        "A magnified fan of plant fibers lies next to a short irregular twine sample. An attached specimen tag records known source, collection permission and educational use. No anchorage, hanging object or load test is shown. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Lawfully obtained teaching material")
    fiber(p, 76, 156, 308, True)
    fiber(p, 76, 235, 305)
    p.add(
        '<path d="M380 240q41 9 58 -38t49 -20" fill="none" stroke="#796a50" stroke-width="2"/>'
    )
    record(
        p,
        485,
        122,
        ["Known source", "Collection permission", "Unloaded teaching sample"],
        312,
    )
    return p.band(
        "Handmade twine has no verified load rating. Keep it out of suspension, towing and rescue."
    )


PLATES = (selection, salvage, edge, segregate, rating, sheath, storage, bast)

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for draw in PLATES:
        plate = draw()
        dest = OUT / (plate.page_id + ".svg")
        if args.write:
            dest.write_text(plate.svg())
        if args.check and dest.read_text() != plate.svg():
            raise SystemExit(str(dest))
