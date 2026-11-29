"""Exposure planning and equipment limits in four field settings."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def supplies():
    p = Plate(
        "Z12-P12",
        "Keep water and snacks accessible in cold weather",
        "An open pack shows a capped drinking bottle inside an insulating sleeve and a snack packet in the outside pocket. A separate dry layer sits under the pack flap. These are examples of accessible supplies on a winter trip. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Pack cutaway • retain access while wearing winter clothing",
    )
    p.add(
        '<path d="M222 265l6 -131q2 -31 32 -35h222q26 8 27 39l4 124q-4 29 -48 31H268q-42 1 -46 -28Z" fill="#b3c4ae" stroke="#536e5a" stroke-width="4"/>'
        '<path d="M229 139q39 13 79 3h189" fill="none" stroke="#637d63" stroke-width="3"/>'
        '<path d="M264 181l22 -18 77 12 13 29 -21 21 -89 -13Z" fill="#ceb382" stroke="#7c694d" stroke-width="2"/><path d="M273 183l65 12 20 -14m-24 18l-3 18" fill="none" stroke="#937f5e" stroke-width="2"/>'
        '<path d="M411 250v-94q1 -13 13 -18v-14h33v14q11 6 12 18v94Z" fill="#accdd7" stroke="#4b6970" stroke-width="2"/>'
        '<rect x="423" y="115" width="35" height="13" rx="3" fill="#6a8b91" stroke="#4b6970"/>'
        '<path d="M403 174q34 10 74 0v81q-36 13 -74 0Z" fill="#93ab9c" stroke="#546f5d" stroke-width="2"/>'
        '<path d="M273 270l-6 -48 74 -6 8 47Z" fill="#e4c589" stroke="#856b48" stroke-width="2"/>'
        '<path d="M230 240q53 18 131 -2l-3 42 -99 2Z" fill="#86a591" stroke="#526f5b" stroke-width="2"/>'
    )
    p.text(61, 178, "Dry layer").lead((148, 175), (271, 187))
    p.lines(581, 137, ["Capped water bottle", "and insulating sleeve"]).lead(
        (569, 151), (469, 167)
    )
    p.lines(49, 235, ["Snack packet", "in outer pocket"]).lead((185, 239), (275, 232))
    p.band(
        "If someone is confused or cannot swallow safely, seek emergency help; do not give food or drink."
    )
    return p


def ice():
    p = Plate(
        "Z12-P25",
        "Leave equipment on uncertain ice",
        "A cross section shows firm land on the left, a water gap at the shoreline and ice floating over the lake on the right. A small sled lies beyond the gap. The route arrow points inland; the drawing gives no bearing capacity or safe crossing. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Shoreline section • equipment loss is a reason to stop",
    )
    p.add(
        '<path d="M58 211q118 -18 235 -11q71 1 120 51l58 39H58Z" fill="#bfaa82" stroke="#79684b" stroke-width="2"/>'
        '<path d="M360 215h475v75H471l-59 -38Z" fill="#9ebfca" stroke="#6f9aa6" stroke-width="2"/>'
        '<path d="M455 206l58 2 36 -2 65 0 69 -2 152 1v19l-104 2 -89 -2 -83 1 -77 -2 -36 1Z" fill="#e4f0ee" stroke="#7e9da4" stroke-width="2"/>'
        '<path d="M615 204h92q15 0 25 -12" fill="none" stroke="#655943" stroke-width="4"/>'
        '<path d="M637 193v11m54 -11v11" stroke="#655943" stroke-width="4"/>'
        '<path d="M630 194l-4 -19h68l9 19Z" fill="#c3a777" stroke="#796448" stroke-width="2"/>'
    )
    p.arrow("M288 182Q218 159 128 178", "ink", 4)
    p.text(81, 143, "Stay on land.").text(399, 121, "Open water at shore").lead(
        (482, 128), (416, 215)
    )
    p.text(642, 147, "Abandon gear.").lead((698, 153), (680, 174))
    p.text(105, 274, "Firm ground").text(650, 266, "Lake water")
    p.band(
        "Appearance cannot establish strength. Stay ashore when ice conditions are uncertain."
    )
    return p


def wetland():
    p = Plate(
        "Z12-P52",
        "Layer bite protection and check after exposure",
        "A head net drapes over a brim and overlaps the shirt collar. A long sleeve covers the arm. A closed repellent container and a mirror represent label-directed repellent use and post-trip tick checks. The net is an insect barrier, not protective equipment against every exposure. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Field clothing and inspection • use repellent according to its label",
    )
    p.add(
        '<defs><pattern id="net" width="8" height="8" patternUnits="userSpaceOnUse"><path d="M0 0l8 8m0 -8l-8 8" stroke="#628377" stroke-width=".8" fill="none"/></pattern></defs>'
        '<path d="M120 273l16 -61 40 -27 60 1 40 30 21 57h-46l-12 -39v42h-67v-41l-12 38Z" fill="#95aba1" stroke="#566c61" stroke-width="3"/>'
        '<ellipse cx="206" cy="153" rx="28" ry="34" fill="#d4b799" stroke="#7a6856" stroke-width="2"/>'
        '<path d="M143 127q33 -9 38 -29h51l12 23 27 9q-45 11 -128 -3Z" fill="#c9b48b" stroke="#78684e" stroke-width="2"/>'
        '<path d="M149 130l-6 63q48 19 125 3l-4 -64Z" fill="url(#net)" stroke="#627c70" stroke-width="2"/>'
        '<rect x="475" y="150" width="58" height="92" rx="8" fill="#c9c79d" stroke="#6b704f" stroke-width="2"/>'
        '<rect x="487" y="128" width="32" height="23" rx="3" fill="#8d9b74" stroke="#6b704f" stroke-width="2"/>'
        '<path d="M484 172h40v47h-40Z" fill="#f0edd8"/><path d="M490 184h27m-27 9h20" stroke="#828464" stroke-width="2"/>'
        '<ellipse cx="715" cy="160" rx="40" ry="49" fill="#bcd4d6" stroke="#677c7a" stroke-width="5"/>'
        '<path d="M711 210l-7 41q0 10 12 8l7 -48Z" fill="#a8b7ac" stroke="#657c70" stroke-width="2"/>'
    )
    p.text(59, 298, "Net overlaps the collar.").text(452, 279, "Repellent").text(
        655, 287, "Check for ticks."
    )
    p.band(
        "Carry potable water. Seek medical help for fever or rash after a tick bite or for severe reactions."
    )
    return p


def equipment():
    p = Plate(
        "Z12-P70",
        "Prepare for temperature-limited electronics",
        "A phone in direct sun shows a temperature warning, while a second phone in cold conditions shows a low battery. Alongside them a folded topographic map and compass provide a navigation backup independent of phone power. Device behavior varies by model. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Examples of phone limitations and an independent navigation backup",
    )
    for x, hot in [(96, True), (315, False)]:
        p.add(
            f'<rect x="{x}" y="110" width="94" height="130" rx="12" fill="#667d75" stroke="#455952" stroke-width="3"/>'
            f'<rect x="{x+7}" y="119" width="80" height="109" rx="4" fill="#e4ece2"/>'
        )
        if hot:
            p.add(
                '<path d="M134 177v-31q3 -9 11 0v31a13 13 0 1 1 -11 0Z" fill="#cea485" stroke="#84634b" stroke-width="2"/>'
                '<circle cx="92" cy="102" r="12" fill="#debf70" stroke="#a3894d"/><path d="M90 81v-7m-18 16l-7 -4m9 20l-8 2" stroke="#a3894d" stroke-width="2"/>'
            )
        else:
            p.add(
                '<rect x="339" y="156" width="42" height="22" fill="none" stroke="#53665a" stroke-width="3"/><path d="M382 163h5v9h-5Z" fill="#53665a"/><path d="M344 160h6v14h-6Z" fill="#ba9074"/>'
            )
    p.add(
        '<path d="M523 147l72 -21 60 19 54 -15v95l-51 15 -62 -19 -73 22Z" fill="#dfdeb9" stroke="#758065" stroke-width="2"/>'
        '<path d="M595 126v95m60 -76v94m-131 -63q42 5 70 -19t63 10t51 -4m-184 37q42 5 70 -19t63 10t51 -4" fill="none" stroke="#98a27d" stroke-width="2"/>'
        '<circle cx="773" cy="188" r="36" fill="#dce6db" stroke="#647d6c" stroke-width="4"/><path d="M760 211l9 -29 17 -17 -9 29Z" fill="#aa8b74" stroke="#6a6f5d" stroke-width="2"/>'
    )
    p.text(56, 282, "Heat warning").text(278, 282, "Cold • shorter runtime").text(
        535, 282, "Paper map and compass"
    )
    p.band(
        "Check your equipment instructions. Carry a backup you know how to use in expected conditions."
    )
    return p


PLATES = [supplies, ice, wetland, equipment]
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
