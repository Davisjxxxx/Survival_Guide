"""Garden materials, soil-level irrigation and drying-air paths."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def compost():
    p = Plate(
        "Z14-P05",
        "Keep the compost inputs known",
        "A slatted bin holds fallen leaves and plant trimmings. Beside it, a cutaway garden bed shows finished plant compost mixed into the upper soil. Fresh manure and pet waste are excluded from the illustrated compost stream. Conceptual, not to scale.",
    )
    p.panel(25, 48, 410, 278, "neutral", "Plant-compost bin").panel(
        449, 48, 426, 278, "neutral", "Edible garden bed"
    )
    p.add(
        '<path d="M75 240V145l33 -27 247 1 26 25v99Z" fill="#c6ae84" stroke="#75664d" stroke-width="3"/>'
        '<path d="M91 146q27 -22 63 -12q30 -34 61 -12q43 -33 79 -7q43 -9 68 30Z" fill="#93a075" stroke="#616c50" stroke-width="2"/>'
        '<path d="M116 137l-12 -25q24 -8 30 19m37 -4q1 -24 25 -24q4 19 -18 25m107 5q3 -24 32 -22q-3 18 -25 23" fill="#b99462" stroke="#7d6946" stroke-width="2"/>'
        '<path d="M76 155h304m-304 23h304m-304 23h304m-304 23h304" stroke="#85704f" stroke-width="8"/>'
        '<path d="M480 178q69 -10 132 1t119 -1t111 -2v82H480Z" fill="#b69d76" stroke="#7d6b51" stroke-width="2"/>'
        '<path d="M480 178q68 -9 134 0t119 -1t109 -1v28q-68 8 -127 -1t-109 0t-126 1Z" fill="#826e52"/>'
        '<path d="M656 181v-36q-25 -2 -42 -24q34 -6 43 17q8 -28 37 -25q-12 24 -32 30v38" fill="#82a078" stroke="#506f50" stroke-width="2"/>'
    )
    for x, y in [
        (506, 185),
        (528, 196),
        (551, 182),
        (583, 192),
        (617, 187),
        (680, 196),
        (701, 185),
        (739, 194),
        (778, 184),
        (810, 196),
    ]:
        p.add(f'<path d="M{x} {y}l6 2 -1 4 -6 -2Z" fill="#c1a778"/>')
    p.text(61, 284, "Leaves and clean plant trimmings").text(
        488, 284, "Finished compost in upper soil"
    )
    p.band(
        "Keep pet waste out. Set aside any crop exposed to suspected sewage or manure splash."
    )
    return p


def irrigation():
    p = Plate(
        "Z14-P11",
        "Deliver clean irrigation water at soil level",
        "A section through a leafy crop shows a soaker hose resting at its base. Water leaves the hose at the soil surface; a shaded region beneath shows where moisture spreads. Edible leaves remain above the discharge point. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Section • an edible garden bed watered with suitable clean water",
    )
    p.add(
        '<path d="M62 208H838v81H62Z" fill="#c6ad86" stroke="#836e50" stroke-width="2"/>'
        '<path d="M249 209q30 9 82 6q71 -3 122 4q-14 37 -76 45q-66 7 -99 -16Z" fill="#8aa4a0"/>'
        '<path d="M398 210q0 -24 -12 -44q-56 11 -97 -21q-13 -11 2 -15q56 -9 92 23q-37 -41 -27 -61q19 -9 43 30q2 -29 27 -35q21 21 -5 54q45 -36 84 -18q-3 33 -72 49l-26 38Z" fill="#87a67e" stroke="#54774e" stroke-width="3"/>'
        '<path d="M401 207q-7 30 2 58m0 -43l-23 18m18 -6l22 16m-17 3l-16 13" fill="none" stroke="#78664f" stroke-width="2"/>'
        '<path d="M82 202h247" fill="none" stroke="#486960" stroke-width="10" stroke-linecap="round"/>'
    )
    p.text(78, 127, "Soaker hose").lead((173, 132), (226, 194))
    p.text(554, 139, "Edible leaves").lead((545, 142), (486, 146))
    p.text(538, 256, "Moistened soil").lead((531, 251), (439, 243))
    for x in (270, 301, 324):
        p.arrow(f"M{x} 210v20", "flow", 2)
    p.band(
        "Keep barrel runoff off edible portions. Discard produce whose edible part touched floodwater."
    )
    return p


def herbs():
    p = Plate(
        "Z14-P69",
        "Provide moving air around herbs during drying",
        "On the left a wet outdoor tray has moisture on and around the leaves. On the right a cutaway of one horizontal-flow dehydrator shows a fan moving air between spaced trays of herbs arranged in single layers. Air paths vary by appliance. Conceptual, not to scale.",
    )
    p.panel(25, 48, 374, 278, "bad", "Outdoors • damp conditions").panel(
        412, 48, 464, 278, "neutral", "Indoors • one fan-and-tray layout"
    )
    p.add(
        '<path d="M64 204l43 -50h237l-18 51Z" fill="#d4c6a1" stroke="#847554" stroke-width="2"/>'
        '<path d="M67 204v41m256 -41v41" stroke="#85775b" stroke-width="6"/>'
        '<rect x="446" y="109" width="385" height="143" rx="8" fill="#d5ded8" stroke="#63746a" stroke-width="3"/>'
        '<rect x="461" y="122" width="353" height="116" fill="#f5f5e9" stroke="#8b968a"/>'
        '<circle cx="488" cy="180" r="18" fill="#b1bfba" stroke="#65796f" stroke-width="2"/>'
        '<path d="M486 178q-11 -16 -13 -4q4 9 13 7q-4 18 7 13q5 -8 -3 -14q15 -8 8 -14q-7 1 -12 12Z" fill="#72887d"/>'
    )
    for x, y in ((116, 184), (171, 171), (229, 188), (278, 167)):
        p.add(
            f'<path d="M{x} {y}q10 -19 33 -13q-5 16 -33 13Z" fill="#8da57a" stroke="#647b55"/>'
        )
        p.add(
            f'<ellipse cx="{x + 17}" cy="{y - 10}" rx="5" ry="3" fill="#bcdce7" stroke="#477681" stroke-width="1.5"/>'
        )
    for y in (168, 211):
        p.add(f'<path d="M535 {y}h253" stroke="#837959" stroke-width="4"/>')
        for x in (557, 604, 655, 713, 754):
            p.add(
                f'<path d="M{x} {y-3}q8 -16 26 -12q-6 12 -26 12Z" fill="#8fa77b" stroke="#607c53"/>'
            )
        p.arrow(f"M520 {y-23}h260", "air", 2)
    p.text(65, 283, "Dew can rewet the crop.").text(449, 283, "Fan").text(
        553, 283, "Air passes between trays."
    )
    p.band(
        "Use the tested drying method for the food. An herb layout gives no jerky processing instructions."
    )
    return p


PLATES = [compost, irrigation, herbs]
if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for draw in PLATES:
        p = draw()
        target = OUT / (p.page_id + ".svg")
        if args.check and p.svg() != target.read_text():
            raise SystemExit(str(target))
        if args.write:
            target.write_text(p.svg())
