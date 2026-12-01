"""Outdoor fire-kit recognition and supervised-site safety boundaries."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, bucket, ground

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#59675d", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def lighter(p, x, y):
    path(p, f"M{x} {y}v-72h45v72q-17 9 -45 0Z", "#abb89d")
    path(p, f"M{x} {y-72}v-19l25 -5 19 15v9Z", "#a7b0a7")
    p.add(
        f'<circle cx="{x+13}" cy="{y-97}" r="8" fill="#859182" stroke="#526358" stroke-width="2"/>'
    )


def unlitmatch(p, x, y):
    path(p, f"M{x} {y}l82 -21", "none", "#a48c65", 6)
    path(p, f"M{x+65} {y-17}l18 -5", "none", "#8e6450", 9)


def rod(p, x, y):
    path(p, f"M{x} {y}l77 -29", "none", "#808d83", 8)
    path(p, f"M{x-7} {y-7}l20 -7 8 15 -20 10Z", "#a38e6f")


def ring(p, x, y, rx=100):
    p.add(
        f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="27" fill="#bcb39b" stroke="#8a806c" stroke-width="3"/><ellipse cx="{x}" cy="{y-4}" rx="{rx-16}" ry="17" fill="#968d78" stroke="#7f7767" stroke-width="2"/>'
    )


def sizes():
    p = Plate(
        "Z03-P17",
        "Distinguish tinder, kindling and larger fuel",
        "Three unlit loose samples show a curled shaving, small dry twigs and a larger piece of deadwood with an end-grain face. Their different shapes distinguish fuel classes in the campfire guide. Relative size is schematic. No cut, ignition action or guaranteed material is shown. Conceptual, not to scale.",
    )
    for x, t in ((24, "Thin shaving"), (310, "Small twigs"), (596, "Larger deadwood")):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(
        p,
        "M62 218q58 -17 56 -52 -2 -37 40 -35 48 4 26 34 -17 15 -38 3 18 5 22 -6 9 -18 -13 -19 -26 0 -24 24 3 49 -62 65Z",
        "#d1b488",
    )
    for x, y, d in (
        (341, 212, "l144 -48 35 2"),
        (363, 233, "l111 -43 29 -29"),
        (350, 195, "l96 -22 46 -21"),
    ):
        path(p, f"M{x} {y}" + d, "none", "#a68c65", 6)
    path(p, "M635 208l112 -54 68 7 -9 45 -112 41Z", "#b39974")
    path(p, "M635 208l59 9v30l-56 -11Z", "#d1b78e")
    p.text(45, 289, "Unlit reference samples only", "tiny")
    return p.band(
        "Use only permitted materials and sites. Arrange a no-fire plan before depending on fire."
    )


def implements():
    p = Plate(
        "Z03-P21",
        "Identify three outdoor ignition tools in their unlit state",
        "A flint-wheel pocket lighter has a fuel body, a match has a coated head and a separate striker surface, and a ferrocerium rod has a separate scraper. The three object views distinguish components without giving a performance ranking or assuming reliable ignition in wet or cold weather. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Pocket lighter"),
        (310, "Safety match"),
        (596, "Ferrocerium rod"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    lighter(p, 124, 235)
    unlitmatch(p, 349, 199)
    path(p, "M447 177l69 -10 4 24 -69 11Z", "#aa8e73")
    rod(p, 640, 201)
    path(p, "M757 210l51 -18 -3 13 -50 18Z", "#9fa99e")
    p.text(46, 282, "Fuel body and wheel", "tiny")
    p.text(331, 282, "Head and matching striker", "tiny")
    p.text(615, 282, "Rod and separate scraper", "tiny")
    return p.band(
        "Follow the exact product warnings. Conditions and kit contents do not guarantee a usable fire."
    )


def coldlighter():
    p = Plate(
        "Z03-P22",
        "Separate a lighter’s fuel reservoir from its ignition wheel",
        "A simplified section shows liquid below a vapor space within the lighter body and a separate spark wheel above the valve. A second enlarged wheel is shown beside a water droplet. The two locations are different possible failure points. No heating, venting or disassembly is depicted. Conceptual, not to scale.",
    )
    p.panel(24, 50, 417, 278, "neutral", "Fuel reservoir • closed").panel(
        452, 50, 424, 278, "neutral", "Wheel • external detail"
    )
    path(p, "M91 251V140h105v111Z", "#dce1d4")
    path(p, "M94 191q29 -6 55 0t44 -2v59H94Z", "#b6ccc6")
    path(p, "M128 138v-18h31v18Z", "#839486")
    p.add(
        '<circle cx="119" cy="111" r="12" fill="#7a897d" stroke="#54675b" stroke-width="2"/>'
    )
    p.text(227, 164, "Vapor space", "tiny")
    p.lead((220, 167), (190, 174))
    p.text(227, 229, "Liquid fuel", "tiny")
    p.lead((216, 222), (188, 215))
    p.add(
        '<circle cx="588" cy="181" r="47" fill="#96a59b" stroke="#657768" stroke-width="4"/><circle cx="588" cy="181" r="13" fill="#c6d1c3" stroke="#697b6c" stroke-width="2"/>'
    )
    path(p, "M702 145q-32 41 -14 56 21 17 35 -2 10 -15 -21 -54Z", "#accbd0")
    p.text(475, 286, "Wet or damaged device • set aside", "tiny")
    return p.band(
        "Never heat, puncture or modify a lighter to make it work. Use dry insulation and the backup plan."
    )


def matches():
    p = Plate(
        "Z03-P23",
        "Keep a match and its specified striker protected",
        "A closed dry match container is shown beside one unlit match and its compatible striker strip. A separate detail shows a wet striker isolated from the dry supplies. The illustration specifies neither a strike angle nor an ignition guarantee. Conceptual, not to scale.",
    )
    p.panel(24, 50, 414, 278, "neutral", "Dry kit").panel(
        451, 50, 425, 278, "neutral", "Wet striker • set aside"
    )
    path(p, "M66 223v-74q39 -9 78 0v74q-38 10 -78 0Z", "#b3bd9f")
    path(p, "M61 142h88v18H61Z", "#8f9d83")
    unlitmatch(p, 201, 195)
    path(p, "M223 217l111 -13 3 21 -113 11Z", "#ad9175")
    path(p, "M509 207l223 -40 7 35 -224 39Z", "#b79c7c")
    for x, y in ((566, 150), (672, 135), (758, 163)):
        path(p, f"M{x} {y}q-11 17 -3 21 9 5 13 -4Z", "#a9c6cd", "#789398", 1.5)
    p.text(50, 283, "Protect the matched components.", "tiny")
    p.text(478, 283, "Follow the product drying instructions.", "tiny")
    return p.band(
        "Keep matches away from children and heat. Use the no-fire plan if equipment or site is unsuitable."
    )


def metals():
    p = Plate(
        "Z03-P25",
        "Distinguish traditional flint and steel from a manufactured alloy rod",
        "The traditional reference shows a flint fragment beside a curved steel striker. In a separate panel, a handled ferrocerium rod is paired with its scraper. Labels identify the metal component associated with sparks in each system. Neither pair is being struck. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Historical flint and steel").panel(
        451, 50, 425, 278, "neutral", "Modern ferrocerium rod"
    )
    path(p, "M62 211l25 -61 61 8 22 18 -52 51Z", "#a9b3a6")
    path(
        p, "M227 203q-41 -54 4 -71l67 -4q27 0 25 23 -3 15 -21 10", "none", "#75877c", 10
    )
    rod(p, 537, 212)
    path(p, "M691 204l93 -44 8 15 -100 48Z", "#abb5a8")
    p.text(63, 280, "Stone and separate steel", "tiny")
    p.text(472, 280, "Alloy rod and separate scraper", "tiny")
    return p.band(
        "Use historical objects for interpretation. Field permission and fire safety still govern."
    )


def cloth():
    p = Plate(
        "Z03-P26",
        "Interpret char cloth in the historical flint-and-steel kit",
        "An enlarged unlit charred fabric scrap shows a weave. A second view contrasts an isolated glowing spot on a historical specimen with the absence of an open flame. It illustrates the ember described by the park, with no preparation, transfer, airflow or ignition sequence. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Charred cloth • enlarged").panel(
        451, 50, 425, 278, "neutral", "Historical ember • detail"
    )
    for x in (59, 497):
        path(p, f"M{x} 147l257 -13 36 87 -260 25Z", "#717a6e")
        for i in range(7):
            path(p, f"M{x+18+i*33} 152l22 70", "none", "#919a89", 2)
        for i in range(4):
            path(p, f"M{x+19+i*5} {163+i*18}l232 -16", "none", "#98a08d", 2)
    path(p, "M626 185l17 -12 13 4 2 13 -17 7Z", "#c99967", "#b58355", 2)
    p.text(675, 113, "Ember", "tiny")
    p.lead((688,123),(654,169),(645,179))
    p.text(516, 281, "A glowing spot can persist in cloth.", "tiny")
    return p.band(
        "Treat glowing material as live. Follow the site’s extinguishment rules and leave it cold."
    )


def smoky():
    p = Plate(
        "Z03-P36",
        "Distinguish damp fuel and smoke from a dependable heat source",
        "A branch section shows wet bark and water drops. A separate drawing shows a small smoky, smoldering piece beside extinguishing water. Smoke is an observation rather than proof of fuel moisture, a sustainable fire or safe air. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Damp material • example").panel(
        451, 50, 425, 278, "neutral", "Smoldering material • example"
    )
    path(p, "M65 207l181 -57 70 24 -181 65Z", "#a28d70")
    path(p, "M65 207l70 32v15l-70 -30Z", "#c4aa84")
    for x, y in ((121, 183), (195, 146), (288, 139)):
        path(p, f"M{x} {y}q-14 18 -2 23 11 1 9 -9Z", "#a8c4ca", "#7d9ba0", 1.5)
    path(p, "M497 224l87 -24 61 13 -74 28Z", "#848172")
    path(p, "M568 194q-22 -18 0 -34t0 -36 M588 199q33 -24 12 -44", "none", "#9da6a2", 4)
    p.add(bucket(727, 175, 69, 63, "#afc8cb"))
    p.text(51, 289, "Appearance alone is inconclusive.", "tiny")
    p.text(475, 289, "Keep extinguishing water available.", "tiny")
    return p.band(
        "Stop if smoke or weather threatens the group. Extinguish fully and switch to the no-fire plan."
    )


def practice():
    p = Plate(
        "Z03-P44",
        "Review a controlled training site before any ignition equipment is opened",
        "A site sketch shows an empty designated ring, extinguishing water and a stirring tool near the supervisor, and a clear exit. Equipment is staged without an active fire. Distances are schematic; permission and current conditions must be checked for the actual site. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Pre-practice site check • site layout")
    ring(p, 240, 200)
    p.add(bucket(451, 152, 72, 69, "#b1c8cb"))
    path(p, "M543 211l39 -67", "none", "#998469", 5)
    p.add(
        '<circle cx="654" cy="186" r="16" fill="#97b0a0" stroke="#647c6b" stroke-width="3"/>'
    )
    p.text(592, 153, "Supervisor", "tiny")
    p.arrow("M681 189h134", "ink", 3)
    p.text(718, 235, "Clear exit", "tiny")
    p.text(126, 273, "Existing permitted ring", "tiny")
    p.text(445, 273, "Water and tool", "tiny")
    return p.band(
        "Cancel practice if permission, supervision, extinguishing water or conditions are unsuitable."
    )


def evidence():
    p = Plate(
        "Z03-P45",
        "Read a teaching drawing separately from a field-test record",
        "A historic-style drawing shows an unlit flint fragment and steel. A separate blank record has fields for setting, observer and outcome, all unrecorded. A sketch explains an object relationship but cannot supply missing field observations or validate a survival procedure. Conceptual, not to scale.",
    )
    p.panel(24, 50, 414, 278, "neutral", "Reference drawing").panel(
        451, 50, 425, 278, "neutral", "Field record • empty example"
    )
    path(p, "M62 125h333v131H62Z", "#ebe1c8")
    path(p, "M89 220l23 -61 61 17 -17 37Z", "#a4b19e")
    path(p, "M223 207q-27 -44 20 -52l73 -8q22 3 13 24", "none", "#809085", 7)
    path(p, "M487 108h345v177H487Z", "#eee9d6")
    for i, t in enumerate(("Setting", "Observer", "Outcome")):
        p.text(514, 145 + 48 * i, t, "small")
        path(p, f"M627 {146+48*i}h177", "none", "#9a9884", 1.5)
    return p.band(
        "No field outcome is asserted. Plan protection from cold even if fire cannot be used."
    )


PLATES = (
    sizes,
    implements,
    coldlighter,
    matches,
    metals,
    cloth,
    smoky,
    practice,
    evidence,
)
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
