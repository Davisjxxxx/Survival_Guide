"""Trail position, personal pace calibration and compass inspection examples."""

from argparse import ArgumentParser
from pathlib import Path
from build_w2c_navigation import compass
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def compass_detail(p, x, y, k, ident):
    p.add(compass(x, y, 0, 0, 24, ident, k).replace("url(#a)", "url(#m-ink)"))


def moss():
    p = Plate(
        "Z11-P13",
        "A moss patch gives no compass bearing",
        "A tree trunk and a boulder carry irregular moss patches. The moisture-associated growth has no direction arrow. A separate compass shows a two-ended needle and a travel arrow fixed to the baseplate. Use a verified map and compass with identifiable terrain. Conceptual, not to scale.",
    )
    p.panel(24, 50, 410, 275, "neutral", "Moss on two surfaces").panel(
        451, 50, 425, 275, "neutral", "Check a directional reference"
    )
    p.add(
        '<path d="M112 112h69l-2 99 23 34H91l23 -38Z" fill="#a59572" stroke="#716b50" stroke-width="3"/><path d="M123 119l4 46 -5 26m32 -70 -6 42 8 41" fill="none" stroke="#81775b" stroke-width="3"/><path d="M104 223q10 -15 22 -8t27 -7q15 -9 30 10l10 17H99Z" fill="#6e835e"/><path d="M237 226l14 -39 52 -22 48 22 20 43Z" fill="#b0ad97" stroke="#7b7966" stroke-width="3"/><path d="M246 201l7 -13 47 -21 37 12q-18 5 -24 11t-28 3q-24 3 -39 8Z" fill="#778c65"/>'
    )
    p.text(225, 282, "Neither surface fixes north", "tiny", "middle")
    compass_detail(p, 562, 218, 1.36, "moss-compass")
    p.lines(635, 170, ["Orient the map.", "Compare known", "terrain features."])
    return p.band(
        "If a safe route cannot be verified, stay in a safe place and signal."
    )


def mismatch():
    p = Plate(
        "Z11-P19",
        "A mapped bridge can be absent on the ground",
        "A constructed plan shows a trail crossing a creek on a mapped bridge. A separate field view shows two disconnected bridge abutments and water in the gap. The example supplies no alternate crossing. Conceptual, not to scale.",
    )
    p.panel(24, 50, 410, 275, "neutral", "Map • recorded crossing").panel(
        451, 50, 425, 275, "neutral", "Field • crossing unavailable"
    )
    p.add(
        '<path d="M205 107q47 53 14 92t20 86" fill="none" stroke="#9dbdc4" stroke-width="38"/><path d="M61 208l119 -16 70 -9 137 -40" fill="none" stroke="#806c50" stroke-width="4" stroke-dasharray="8 6"/><path d="M181 187l77 -10m-77 21 77 -10" fill="none" stroke="#544f46" stroke-width="4"/><path d="M474 220h117l17 55H474Z M735 223h118v52H716Z" fill="#bcaf91" stroke="#877958" stroke-width="2"/><path d="M585 264q30 -12 63 -4t86 -3v31H585Z" fill="#9ebfc7"/><path d="M492 204h109v16H492Z M727 207h106v16H727Z" fill="#a1a095" stroke="#797a6a" stroke-width="2"/>'
    )
    p.text(664, 147, "Missing span", "small", "middle")
    p.lead((664, 155), (664, 200))
    return p.band(
        "Stay on known safe ground. Use a detour only when it can be verified independently."
    )


def aim():
    p = Plate(
        "Z11-P25",
        "Aim to one identifiable side on a bounded practice trail",
        "On a fictional practice map a diagonal arrow leads from the start to a confirmed meeting point left of the target on a continuous trail. A second arrow goes right along that trail toward the target. This geometry depends on confirming both the trail and the arrival side. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Bounded orienteering exercise • plan view")
    p.add(
        '<path d="M96 169h686" fill="none" stroke="#bfb295" stroke-width="18"/><path d="M96 169h686" stroke="#81785f" stroke-width="2" stroke-dasharray="6 7"/>'
    )
    p.arrow("M146 264L356 175", "flow", 4, ident="approach")
    p.arrow("M382 168H600", "ink", 4, ident="along-trail")
    for x, y in [(143, 265), (368, 169), (621, 169)]:
        p.add(
            f'<circle cx="{x}" cy="{y}" r="7" fill="#faf9e9" stroke="#496456" stroke-width="3"/>'
        )
    p.text(74, 295, "Start", "tiny")
    p.text(295, 137, "Confirmed arrival", "small")
    p.text(597, 137, "Target", "small")
    p.text(552, 235, "Verify the side before turning.", "tiny")
    return p.band(
        "Stop if you cannot confirm the feature or arrival side. Choose safe bounded practice terrain."
    )


def gear():
    p = Plate(
        "Z11-P28",
        "Inspect a liquid-filled baseplate compass",
        "A top view shows the travel arrow, rotating bezel, free needle and liquid-filled housing. The colored end of the needle is tilted relative to the baseplate arrow in this arbitrary instrument position. Needle balance and response must be checked on the actual model. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Instrument parts • arbitrary orientation")
    compass_detail(p, 372, 228, 1.48, "inspection-compass")
    p.text(67, 139, "Travel arrow", "small")
    p.lead((179, 136), (271, 136), (367, 127))
    p.text(65, 258, "Rotating bezel", "small")
    p.lead((190, 253), (272, 253), (336, 242))
    p.text(531, 154, "North-seeking needle tip", "small")
    p.lead((517, 150), (471, 150), (387, 198))
    p.text(534, 250, "Liquid-filled housing", "small")
    p.lead((519, 245), (466, 245), (410, 230))
    return p.band(
        "If damaged, sticking or inconsistent with a known reference, use another verified compass."
    )


def pacing():
    p = Plate(
        "Z11-P33",
        "Count repeated contacts of the same foot over a measured course",
        "Alternating sole prints lie between two course markers. Three left-foot prints have numbered ticks; intervening right-foot prints are unnumbered. The diagram shows a counting convention rather than a distance per step. Terrain changes require a new estimate. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Measured practice segment • one count per left-foot contact",
    )
    for x in (95, 801):
        p.add(
            f'<path d="M{x} 122v133" stroke="#6e786a" stroke-width="3" stroke-dasharray="8 4"/>'
        )
    for i in range(6):
        x = 159 + 114 * i
        y = 165 if i % 2 == 0 else 221
        p.add(
            f'<g transform="translate({x} {y})"><ellipse cx="-13" cy="0" rx="10" ry="9" fill="#7d7965"/><path d="M0 -10q29 -11 35 1t-31 14Z" fill="#637867"/></g>'
        )
        if i % 2 == 0:
            p.text(x, 131, str(i // 2 + 1), "tiny", "middle")
    p.text(62, 289, "Course start", "tiny")
    p.text(713, 289, "Course end", "tiny")
    return p.band(
        "When a checkpoint is missing, reassess from known ground. Pace and time are estimates."
    )


def featureless():
    p = Plate(
        "Z11-P44",
        "Keep to a confirmed trail when trees hide sightlines",
        "A constructed forest plan shows similar tree crowns on either side of a continuous marked trail. A visible trail marker and a stopping point are on the tread; no route through unverified ground is drawn. Neither vegetation nor a change in ground cover establishes position. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Flat forest • example trail corridor")
    for i in range(12):
        x = 66 + i * 65
        for y in (125 + (i % 3) * 6, 247 + (i % 2) * 8):
            p.add(
                f'<path d="M{x} {y+22}q-24 -2 -19 -17t16 -14q12 -22 24 -4 19 2 15 18t-36 17Z" fill="#b3c3a8" stroke="#828f75" stroke-width="2"/>'
            )
    p.add(
        '<path d="M65 211q133 -39 270 -11t246 -1 245 -12" fill="none" stroke="#b7a989" stroke-width="17"/><circle cx="481" cy="211" r="8" fill="#f7eee4" stroke="#81583d" stroke-width="3"/><path d="M408 159v32" stroke="#766953" stroke-width="5"/><rect x="392" y="153" width="33" height="18" fill="#e8ddba" stroke="#756f56"/><path d="M401 162h14" stroke="#5d6c53" stroke-width="3"/>'
    )
    p.text(558, 175, "Confirmed trail", "tiny")
    p.lead((553, 178), (521, 199))
    return p.band(
        "If the trail or a safe return becomes uncertain, stop and signal from a safe place."
    )


PLATES = (moss, mismatch, aim, gear, pacing, featureless)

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
