"""Wildlife observation, reporting, retreat routes and attractant storage."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate
from w2c_plates_b27 import observer

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def canine(p, x, y, scale=1):
    p.add(
        f'<g transform="translate({x} {y}) scale({scale})">'
        '<path d="M0 7l15 7 30 -2 13 -12 9 -11 4 13 10 5 11 3 -5 8 -17 1 -7 12 -4 25h-6l-2 -25 -24 -1 -12 25h-6l6 -27 -6 -8 -17 -7Z" fill="#ab9677" stroke="#695a47" stroke-width="2"/></g>'
    )


def bird(p, x, y, scale=1):
    p.add(
        f'<g transform="translate({x} {y}) scale({scale})">'
        '<path d="M-34 48l23 -40q3 -22 20 -26q13 -4 21 4l11 3q-2 9 -9 10l-2 -4 -6 5q4 31 -11 43l-33 13 15 -15Z" fill="#8b8e79" stroke="#575d50" stroke-width="2"/>'
        '<path d="M15 0q-16 4 -30 39q23 -1 33 -27" fill="#747d6b" stroke="#535d4d" stroke-width="2"/>'
        '<path d="M2 47v10l-8 3m15 -16v12l8 2" fill="none" stroke="#75654a" stroke-width="3"/></g>'
    )


def welfare():
    p = Plate(
        "Z07-P10",
        "Shared habitat makes unintended encounters possible",
        "At a trail crossing, a leashed dog stays with a visitor while a wild bird uses the ground beyond the path. The scene illustrates why public safety, animal welfare and selectivity need separate evidence. It gives no capture or construction detail. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "A shared landscape • an encounter does not determine species or intent",
    )
    p.add(
        '<path d="M50 237q168 12 295 -7q132 -23 296 -17t208 -11v75H50Z" fill="#c7cfad"/>'
        '<path d="M53 242q148 7 276 4q100 0 185 -20" fill="none" stroke="#b5a17b" stroke-width="12"/>'
    )
    observer(p, 152, 224)
    canine(p, 222, 208, 0.60)
    p.add(
        '<path d="M182 186q30 34 79 27" fill="none" stroke="#657063" stroke-width="2"/>'
    )
    bird(p, 670, 177, 0.69)
    p.lines(352, 114, ["Domestic animals and wildlife", "can use the same area."])
    p.text(68, 299, "Visitor and dog").text(605, 299, "Free-ranging bird")
    p.band(
        "Leave unfamiliar equipment alone. Do not construct or test improvised capture devices."
    )
    return p


def raptor():
    p = Plate(
        "Z07-P16",
        "Report a grounded or entangled raptor from a distance",
        "A bird stands apart from a trail marker. An example report card lists the nearest known marker, time and what was observed. A grounded bird alone does not establish injury. People and pets stay clear while a permitted rehabilitator or wildlife authority advises. Conceptual, not to scale.",
    )
    p.panel(25, 48, 455, 278, "neutral", "Observe without approaching").panel(
        492, 48, 383, 278, "neutral", "Report what you can verify"
    )
    p.add(
        '<path d="M53 245q142 -15 238 -1t160 0" fill="none" stroke="#a79c76" stroke-width="5"/>'
        '<path d="M110 243v-94" stroke="#8b7759" stroke-width="10"/><path d="M81 131h64v34H81Z" fill="#d1b991" stroke="#806d51" stroke-width="2"/>'
        '<rect x="523" y="108" width="318" height="153" rx="4" fill="#eeeeda" stroke="#7c836c" stroke-width="2"/>'
    )
    bird(p, 361, 183, 1)
    p.text(92, 154, "Trail", "tiny").lines(
        541,
        140,
        ["Nearest known marker", "Time observed", "Bird and visible condition"],
        pitch=43,
    )
    p.band(
        "Keep people and pets back. Record the location. Contact a permitted wildlife rehabilitator."
    )
    return p


def carcass():
    p = Plate(
        "Z07-P23",
        "Leave a suspected carcass area",
        "An overhead trail view shows three people together on their incoming path. The arrow leads back along that path, away from possible carrion off the trail. A group of birds may be a clue but cannot establish which animals are present. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Plan view • leave by the route you came in when it is safe",
    )
    p.add(
        '<path d="M65 253q148 -5 245 -38t203 -39q118 -5 294 -41" fill="none" stroke="#c3b493" stroke-width="44"/>'
    )
    for x, y in [(356, 201), (381, 194), (401, 199)]:
        p.add(
            f'<ellipse cx="{x}" cy="{y}" rx="9" ry="12" fill="#748b80" stroke="#556a60" stroke-width="2"/>'
        )
    p.arrow("M322 211Q238 240 121 247", "ink", 4)
    p.add(
        '<path d="M609 254q8 -19 26 -13q14 -13 24 -1l14 5 -2 8 -17 -1 -9 6 -30 1Z" fill="#a49982" stroke="#766e5b" stroke-width="2"/>'
    )
    p.text(114, 150, "Return together.").text(584, 290, "Possible carcass")
    p.band(
        "Avoid investigating or circling the site. Follow local wildlife advisories and closures."
    )
    return p


def bear():
    p = Plate(
        "Z06-P44",
        "Keep attractants out of the sleeping area",
        "A tent and a closed bear-resistant food locker occupy separate areas of camp. A food bag and a tied trash bag are grouped by the locker for storage. They do not belong inside the tent. Use the storage method required by the land manager. Conceptual, not to scale.",
    )
    p.panel(25, 48, 390, 278, "neutral", "Sleeping area").panel(
        429, 48, 446, 278, "neutral", "Designated storage"
    )
    p.add(
        '<path d="M62 239l90 -127h57l135 127Z" fill="#cbb48e" stroke="#78694e" stroke-width="3"/>'
        '<path d="M62 239l90 -127 76 127Z" fill="#af9b77" stroke="#78694e" stroke-width="3"/>'
        '<path d="M107 238l45 -75 43 75Z" fill="#756e56"/>'
        '<rect x="615" y="124" width="193" height="118" rx="4" fill="#97a698" stroke="#5c6f61" stroke-width="3"/>'
        '<rect x="627" y="136" width="167" height="94" fill="none" stroke="#637967" stroke-width="2"/><rect x="769" y="171" width="13" height="27" fill="#e0d9bc" stroke="#716e57" stroke-width="2"/>'
        '<path d="M460 236l8 -58h41l9 58Z" fill="#d6bd91" stroke="#847156" stroke-width="2"/>'
        '<path d="M539 236q-17 -15 2 -40l4 -12 -4 -9 18 1 -4 9 17 28q9 18 -6 22Z" fill="#a1a59a" stroke="#686f63" stroke-width="2"/>'
    )
    p.text(89, 280, "Tent • no food or trash").text(454, 280, "Attractants").text(
        638, 280, "Closed locker"
    )
    p.band(
        "Use locally approved storage. Give bears space and an unobstructed way to leave."
    )
    return p


def wolf():
    p = Plate(
        "Z06-P45",
        "Keep a dog close in wolf country",
        "A handler holds a leash connected to the dog beside the trail. Nearby, a closed food bin represents securing pet food between feedings. These measures reduce invitations for contact. Neither tracks nor a distant silhouette qualifies a species identification. Conceptual, not to scale.",
    )
    p.panel(25, 48, 445, 278, "neutral", "Keep the dog under control").panel(
        483, 48, 392, 278, "neutral", "Remove attractants"
    )
    p.add('<path d="M47 244h397" stroke="#baa780" stroke-width="8"/>')
    observer(p, 126, 225)
    canine(p, 239, 200, 0.78)
    p.add(
        '<path d="M155 190q44 40 136 16" fill="none" stroke="#4f6458" stroke-width="3"/>'
        '<path d="M561 162h207l-12 86H571Z" fill="#abb8a1" stroke="#64765e" stroke-width="3"/>'
        '<rect x="553" y="149" width="224" height="17" rx="3" fill="#899e87" stroke="#61745d" stroke-width="2"/>'
        '<rect x="597" y="182" width="124" height="41" fill="#eee8cf"/>'
    )
    p.text(610, 207, "Pet food").text(550, 280, "Store food after feeding.")
    p.band(
        "Keep dogs close and away from wildlife. Follow current agency advice for wolf encounters."
    )
    return p


def moose_shape(p, x, y, scale):
    p.add(
        f'<g transform="translate({x} {y}) scale({scale})">'
        '<path d="M7 5q4 -10 24 -12q19 -1 33 -16q14 -9 25 -3l17 5 1 -15 6 10 9 -6 -2 13 13 7 3 15 -7 6 -22 -6 -10 1 -7 31 -2 29h-5l-2 -31 1 -17 -32 2 -11 24 -4 23h-6l3 -31 2 -17 -12 -5 -6 10 -3 -2 3 -15Z" fill="#968978" stroke="#635c50" stroke-width="2"/></g>'
    )


def moose():
    p = Plate(
        "Z06-P46",
        "Keep clear of a cow moose and her calf",
        "A cow moose and a calf stand together beyond a tree. A person on the other side moves farther away; the retreat arrow stays outside the space between the animals. The tree represents solid cover if an encounter escalates. No fixed safe distance is implied. Conceptual, not to scale.",
    )
    p.panel(
        25, 48, 850, 278, "neutral", "Leave the animals room and keep their path open"
    )
    p.add(
        '<path d="M53 247q170 -8 336 -3t447 -3" stroke="#ab9c7c" stroke-width="5" fill="none"/>'
        '<path transform="translate(0 48.2) scale(1 .8)" d="M374 241l7 -128 -27 -37 13 -3 24 21 14 -3 19 -20 11 6 -22 41 8 124Z" fill="#a89676" stroke="#78684e" stroke-width="3"/>'
    )
    observer(p, 238, 226)
    p.arrow("M213 217H110", "ink", 3)
    moose_shape(p, 592, 181, 1.02)
    moose_shape(p, 500, 209, 0.55)
    p.text(92, 284, "Move away.").text(330, 284, "Solid cover").text(
        558, 284, "Calf and cow"
    )
    p.band(
        "Never pass between a cow and calf. Increase distance if the animal changes its behavior."
    )
    return p


PLATES = [welfare, raptor, carcass, bear, wolf, moose]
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
