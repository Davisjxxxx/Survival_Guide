"""Navigation and equipment availability in exposed environments."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def phone():
    p = Plate(
        "Z12-P35",
        "Keep a navigation backup outside the phone",
        "A sunlit windshield admits light to a phone on the dashboard. Heat may dim or disable its display. A folded paper map remains readable without a battery or signal. Temperature response varies by device. Conceptual, not to scale.",
    )
    p.panel(25, 48, 459, 277, "neutral", "Dashboard exposure").panel(
        497, 48, 378, 277, "ok", "Map available without power"
    )
    p.add(
        '<path d="M68 234H446L435 253H67Z" fill="#8c9d99" stroke="#465850" stroke-width="3"/>'
        '<path d="M93 234L237 92H421" fill="none" stroke="#80a7b2" stroke-width="7"/>'
        '<circle cx="80" cy="113" r="21" fill="#edc971" stroke="#9b753d" stroke-width="2"/>'
        '<path d="M233 232l110 -20 12 10 -109 12Z" fill="#344b48" stroke="#283d32" stroke-width="2"/>'
    )
    for x in (112, 144):
        p.arrow(f"M{x} 133l115 74", "air", 3)
    p.text(247, 180, "Phone").lead((282, 186), (287, 218))
    p.add(
        '<path d="M538 147l80 -22 89 23 119 -26v116l-119 27 -89 -22 -80 23Z" fill="#eee2b6" stroke="#6c6c4c" stroke-width="3"/>'
        '<path d="M618 125v118M707 148v117" stroke="#9d956b" stroke-width="2"/>'
        '<path d="M551 186l62 -22 55 31 46 -18 86 16" fill="none" stroke="#538799" stroke-width="5"/>'
        '<path d="M554 229l73 -50 40 44 56 -15 82 -54" fill="none" stroke="#915c44" stroke-width="3"/>'
    )
    p.text(65, 295, "Move hot devices out of direct sun.").text(
        539, 295, "Carry a map of the route."
    )
    p.band("If the vehicle overheats or a tire is damaged, pull over safely and stop.")
    return p


def tide():
    p = Plate(
        "Z12-P55",
        "A rising tide can cut off the return route",
        "Two plan views show a cliff-lined point from above. At lower water a beach strip extends around the foot of the point. Higher water covers that strip, separating the beaches. The cliff remains in the same position. Conceptual, not to scale.",
    )
    for x, high in ((25, False), (460, True)):
        p.panel(
            x,
            48,
            414,
            277,
            "neutral",
            "Higher water • route cut off" if high else "Lower water • exposed beach",
        )
        p.add(
            f'<g transform="translate({x+17} 97)">'
            '<rect width="380" height="169" fill="#bcdce0"/>'
            '<path d="M0 0H380V94Q314 70 269 86Q231 100 216 125Q197 156 164 146Q131 135 118 99Q98 75 52 83L0 90Z" fill="#decc9c"/>'
            '<path d="M0 0H380V63Q312 42 257 68Q218 85 203 111Q183 142 163 115Q151 94 140 77Q110 50 47 57L0 63Z" fill="#a2ad92" stroke="#536a56" stroke-width="3"/>'
        )
        if high:
            p.add(
                '<path d="M86 171V80Q117 61 140 80Q154 97 164 115Q184 143 203 111Q218 85 257 68Q278 61 301 70V171Z" fill="#bcdce0"/>'
            )
        else:
            p.add(
                '<path d="M45 69Q108 47 144 105Q175 167 211 121Q250 64 331 70" fill="none" stroke="#61503b" stroke-dasharray="6 5" stroke-width="3"/>'
            )
        p.add("</g>")
        p.text(
            x + 22,
            302,
            "Check tide, time, swell and route."
            if not high
            else "Water reaches the foot of the cliff.",
        )
    p.band(
        "Turn back while the return is clear. Avoid entering rising surf or attempting a cliff climb."
    )
    return p


def fog():
    p = Plate(
        "Z12-P68",
        "Keep small craft out of traffic lanes in fog",
        "A plan view separates a shipping lane and large ship from a small kayak near the launch. Fog obscures the water between them. Check the chart and marine forecast before departure; avoid a crossing when visibility is poor. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Plan view • visibility and vessel maneuvering room",
    )
    p.add(
        '<rect x="48" y="97" width="804" height="171" fill="#c8e3e4"/>'
        '<path d="M48 97H181Q145 135 182 169Q212 209 161 268H48Z" fill="#c6c9a0" stroke="#78816c" stroke-width="2"/>'
        '<path d="M551 97V268M811 97V268" stroke="#637b80" stroke-width="3" stroke-dasharray="7 5"/>'
        '<path d="M635 228V156Q656 123 678 109Q702 125 721 156V228Z" fill="#738b8c" stroke="#3e5659" stroke-width="3"/>'
        '<rect x="646" y="175" width="65" height="38" fill="#f2f0dc" stroke="#4c645e" stroke-width="2"/>'
        '<path d="M220 194Q248 156 275 194Q248 229 220 194Z" fill="#d4b476" stroke="#705d3d" stroke-width="3"/>'
        '<ellipse cx="247" cy="193" rx="8" ry="6" fill="#615742"/>'
    )
    for y in (140, 166, 191, 213):
        p.add(
            f'<path d="M332 {y}q34 -8 65 0t62 0t45 0" fill="none" stroke="#849da1" stroke-width="5" stroke-linecap="round"/>'
        )
    p.text(57, 295, "Shore").text(195, 295, "Kayak").text(359, 295, "Fog bank").text(
        594, 295, "Shipping lane"
    )
    p.band(
        "Postpone the crossing in poor visibility. If disoriented, hold only in a safe place clear of traffic."
    )
    return p


def worn():
    p = Plate(
        "Z12-P69",
        "Keep a signal with the paddler",
        "A whistle clips to a fastened life jacket. A roll-top dry bag and closed drinking-water jug are stowed with the boat. If paddler and boat separate, only the worn whistle stays with the paddler. Conceptual, not to scale.",
    )
    p.panel(25, 48, 408, 277, "ok", "On the paddler").panel(
        446, 48, 430, 277, "neutral", "Stowed with the boat"
    )
    p.add(
        '<path d="M108 118l39 -18q5 39 37 46q33 -7 39 -46l38 18q-16 37 7 66v72H103v-72q24 -29 5 -66Z" fill="#dfa773" stroke="#725539" stroke-width="3"/>'
        '<path d="M184 146v109M104 202h161M104 229h162" fill="none" stroke="#45554e" stroke-width="6"/>'
        '<rect x="175" y="195" width="20" height="13" fill="#e6ece5" stroke="#40524a" stroke-width="2"/>'
        '<path d="M222 154q20 -12 11 11l-9 4" fill="none" stroke="#485b53" stroke-width="3"/>'
        '<path d="M219 162l12 2 -5 25 -13 -2Z" fill="#f2da65" stroke="#675c33" stroke-width="2"/>'
    )
    p.text(282, 168, "Whistle").lead((272, 172), (231, 180))
    p.add(
        '<path d="M506 157q7 -14 20 -15h82q15 0 20 16l10 84q-39 21 -137 5Z" fill="#acc9bf" stroke="#4c6c60" stroke-width="3"/>'
        '<path d="M521 147v-14h90v14M531 134q34 -40 69 0" fill="none" stroke="#495e55" stroke-width="6"/>'
        '<path d="M699 246v-83q0 -13 17 -18l21 -17h30l23 21v97Z" fill="#bad9e2" stroke="#496671" stroke-width="3"/>'
        '<rect x="735" y="116" width="36" height="15" fill="#7d9ca4" stroke="#496671" stroke-width="2"/>'
    )
    p.text(100, 297, "Fastened life jacket").text(512, 297, "Dry bag").text(
        667, 297, "Drinking water"
    )
    p.band(
        "Secure loose gear and check closures before launch. A signal in the hull can drift out of reach."
    )
    return p


PLATES = [phone, tide, fog, worn]
if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    for fn in PLATES:
        plate = fn()
        target = OUT / (plate.page_id + ".svg")
        if args.check and target.read_text() != plate.svg():
            raise SystemExit(str(target))
        if args.write:
            target.write_text(plate.svg())
