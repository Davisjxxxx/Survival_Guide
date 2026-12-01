"""Editable transport-staging illustrations for W2C-B22."""

from argparse import ArgumentParser
from pathlib import Path

from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def carrier(x, y, scale=1):
    return (
        f'<g transform="translate({x} {y}) scale({scale})" stroke="#28473d" stroke-width="3">'
        '<path d="M8 65L22 22Q24 17 36 17H126L148 31L155 62V103L135 113H12Z" fill="#e0cf9c"/>'
        '<path d="M54 17V8Q54 3 60 3H87Q93 3 93 8V17" fill="none"/>'
        '<path d="M12 65H119L154 56M117 26L118 109" fill="none"/>'
        '<path d="M127 38L143 42L146 91L126 99Z" fill="#fff"/>'
        '<path d="M132 40V96M138 42L140 94M127 59L144 58M126 78L145 75" fill="none"/>'
        '<path d="M32 34V48M43 34V48M54 34V48M65 34V48M76 34V48" stroke-width="5"/></g>'
    )


def bag(x, y):
    return (
        f'<g transform="translate({x} {y})" stroke="#28473d" stroke-width="3">'
        '<rect x="0" y="12" width="92" height="66" rx="13" fill="#c2d7cb"/>'
        '<path d="M30 12Q31 -11 47 -9Q65 -9 64 12M5 36H87" fill="none"/>'
        '<rect x="18" y="48" width="55" height="17" rx="3" fill="#fff"/></g>'
    )


def household():
    p = Plate(
        "Z15-P07",
        "Plan an accessible departure",
        "A support contact card and a bag for device supplies sit beside a pet carrier. A clear doorway leads to prearranged accessible transport. Confirm the pickup and allow extra departure time. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Before an alert • agree who will help and how everyone will travel",
    )
    p.add(
        '<rect x="57" y="118" width="164" height="109" rx="6" fill="white" stroke="#486456" stroke-width="3"/>'
    )
    p.text(72, 149, "Support contact").text(72, 181, "Name", "tiny").text(
        72, 209, "Pickup", "tiny"
    )
    p.add(
        '<path d="M125 181H204M125 209H204" stroke="#496451"/>',
        bag(258, 140),
        carrier(402, 117, 0.94),
    )
    p.add(
        '<path d="M614 245V95H735V245M626 245V108H723V245" fill="none" stroke="#77694d" stroke-width="4"/>'
    )
    p.arrow("M643 202H826")
    p.text(58, 269, "Buddy + pickup").text(240, 269, "Charger / spares").text(
        405, 269, "Pet carrier"
    )
    p.text(604, 269, "Accessible transport")
    p.band("Leave early when access needs add time. Keep the exit clear.")
    return p


def wildfire():
    p = Plate(
        "Z15-P30",
        "Stage the vehicle for a wildfire departure",
        "Side view of a car facing away from the garage toward the street. The go-bag is in the rear cargo space. Follow the open official route and leave promptly if threatened or ordered. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Before departure • learn local alerts and identify alternate routes",
    )
    p.add(
        '<path d="M48 247V133L144 96L231 131V247Z" fill="#d5c9ab" stroke="#384a40" stroke-width="3"/>'
        '<path d="M74 247V155H204V247Z" fill="#fff" stroke="#384a40" stroke-width="3"/>'
        '<path d="M48 253H841" stroke="#6b756e" stroke-width="5"/>'
        '<path d="M296 220V176L314 138H462L529 176L601 186L613 213L607 229H297Z" fill="#b8d1ce" stroke="#243e34" stroke-width="4"/>'
        '<path d="M397 147H455L503 176H397Z" fill="white" stroke="#426254" stroke-width="2"/>'
        '<g transform="translate(324 148) scale(.47)">' + bag(0, 0) + "</g>"
    )
    for x in (349, 558):
        p.add(
            f'<circle cx="{x}" cy="228" r="23" fill="#33463c"/><circle cx="{x}" cy="228" r="10" fill="#e9ece4"/>'
        )
    p.arrow("M643 207H821")
    p.text(93, 288, "Garage").text(307, 288, "Go-bag aboard").text(
        642, 288, "Open official route"
    )
    p.band(
        "If ordered to go or threatened, leave promptly. Skip remaining property tasks."
    )
    return p


def pets():
    p = Plate(
        "Z15-P55",
        "Pack the pet kit and confirm the destination",
        "A ventilated carrier with a handle and barred door is paired with an ID collar, sealed records pouch and food and water. Confirm a destination that accepts the animal before leaving. Arrange early livestock transport separately. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "ok",
        "Before evacuation • confirm a destination that accepts your animals",
    )
    p.add(
        carrier(53, 114, 1.18),
        '<ellipse cx="335" cy="176" rx="49" ry="21" fill="none" stroke="#88573b" stroke-width="12"/>'
        '<circle cx="340" cy="203" r="12" fill="#f9d982" stroke="#524a39" stroke-width="2"/>'
        '<rect x="434" y="123" width="155" height="109" rx="5" fill="#e0ebee" stroke="#41636a" stroke-width="3"/>'
        '<path d="M444 135H578" stroke="#41636a" stroke-width="4"/>'
        '<path d="M460 148H556V222H460Z" fill="white" stroke="#41636a"/>'
        '<path d="M666 137H723L731 223H655Z" fill="#dfc69b" stroke="#65533c" stroke-width="3"/>'
        '<path d="M763 135V120H786V135L796 147V223H754V147Z" fill="#b7dbe6" stroke="#3d5961" stroke-width="3"/>',
    )
    p.text(472, 183, "Records", "tiny").text(65, 278, "Carrier").text(
        272, 278, "Collar + ID"
    )
    p.text(425, 278, "Vaccination copies").text(648, 278, "Food + water")
    p.band(
        "Arrange livestock transport early. Stay outside closed areas and seek official help."
    )
    return p


PLATES = [household, wildfire, pets]


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for draw in PLATES:
        plate = draw()
        target = OUT / (plate.page_id + ".svg")
        if args.check:
            if target.read_text() != plate.svg():
                raise SystemExit(f"Artwork differs from builder: {target}")
        elif args.write:
            target.write_text(plate.svg())
