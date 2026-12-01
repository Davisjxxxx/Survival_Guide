"""Fire-weather orders, combustion exclusion, emergency exits and no-fire equipment."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, person, cross
from w2c_plates_b35 import lamp
from w2c_plates_b38 import whistle
from w2c_plates_b39 import car, tent

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def snow_exhaust():
    p = Plate(
        "Z02-P51",
        "Recognize a snowdrift at the vehicle exhaust outlet",
        "A parked car is shown from the side. An enlarged rear detail shows a tailpipe outlet buried in snow. The detail is a reason to leave the engine off. Carbon monoxide has no warning smell, and this drawing cannot verify the condition of an actual exhaust system. Conceptual, not to scale.",
    )
    p.panel(24, 50, 421, 275, "neutral", "Parked vehicle").panel(
        456, 50, 420, 275, "neutral", "Rear detail • snow at outlet"
    )
    p.add('<g transform="translate(76 130) scale(1.85)">')
    car(p, 0, 0)
    p.add("</g>")
    p.add(
        '<path d="M83 241h-19v8H49" stroke="#52625b" stroke-width="6" fill="none"/><circle cx="64" cy="243" r="20" stroke="#527981" fill="none" stroke-width="2"/>'
    )
    p.add(
        '<path d="M825 134H638v47h187" fill="#a8b7ab" stroke="#506452" stroke-width="3"/><path d="M761 188h-88v24h-77" fill="none" stroke="#576760" stroke-width="15"/><path d="M481 246v-39q29 -35 63 -1 31 -26 51 -17l35 42 43 15Z" fill="#e4f0ed" stroke="#8aa7a9" stroke-width="3"/>'
    )
    p.text(476, 287, "Drift covers the outlet.").text(
        43, 287, "Monitor changing snow conditions."
    )
    p.band("If CO exposure is suspected, get to fresh air and call emergency services.")
    return p


def alarm():
    p = Plate(
        "Z02-P52",
        "Leave the occupied space when a carbon monoxide alarm sounds",
        "A floor plan shows a person and a CO alarm indoors. An exit arrow passes through a gap in the exterior wall to an outdoor meeting point. A call for help is shown on the outdoor side. The drawing does not prescribe a detector mounting location. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "CO alarm or suspected exposure")
    p.add(
        '<path d="M501 169V112H79v158h422v-45" fill="#e7e7d7" stroke="#617362" stroke-width="5"/>',
        person(290, 229, 71),
    )
    p.add(
        '<rect x="111" y="139" width="82" height="41" rx="7" fill="#d4dfcd" stroke="#71826e" stroke-width="2"/>'
    )
    p.text(151, 168, "CO", "small", "middle")
    p.arrow("M329 198h285", "ink", 4)
    p.text(638, 160, "Fresh air").lines(638, 202, ["Call 911.", "Stay outside."])
    p.band(
        "Leave immediately and account for everyone. Do not go back inside to investigate."
    )
    return p


def orders():
    p = Plate(
        "Z03-P31",
        "Read the local order separately from the fire-weather warning",
        "Two paper notices are shown. The land manager’s restriction order has fields for the site, dates, prohibited equipment and exceptions. The weather warning describes critical fire-weather conditions. Neither illustration grants permission to light a fire. Conceptual, not to scale.",
    )
    for x, t, rows in [
        (
            24,
            "Land manager • restriction order",
            ["Unit or site", "Effective dates", "Prohibited uses", "Listed exceptions"],
        ),
        (
            451,
            "Weather service • warning",
            [
                "Affected area",
                "Valid period",
                "Critical fire weather",
                "Monitor updates",
            ],
        ),
    ]:
        p.panel(x, 50, 425, 275, "neutral", t)
        p.add(
            f'<path d="M{x+35} 104h310l33 26v160H{x+35}Z" fill="#faf7e9" stroke="#84917e" stroke-width="2"/><path d="M{x+345} 104v26h33" fill="#d7decb" stroke="#84917e"/>'
        )
        for i, label in enumerate(rows):
            y = 140 + i * 35
            p.text(x + 56, y, label)
            p.add(f'<path d="M{x+57} {y+7}h269" stroke="#b6b7a4"/>')
    p.band(
        "If site rules or conditions are uncertain, use a no-fire meal, light and warmth plan."
    )
    return p


def wood():
    p = Plate(
        "Z03-P32",
        "Check the firewood source and the actual campsite rule",
        "A bundle of split firewood has a purchase label identifying source and receipt. A separate metal campground ring is closed by a posted sign. An approved bundle cannot override a fire restriction or a closed ring. The sign is a constructed example. Conceptual, not to scale.",
    )
    p.panel(24, 50, 414, 275, "neutral", "Verify the bundle and its origin").panel(
        451, 50, 425, 275, "neutral", "Verify the site separately"
    )
    for x, y in [(69, 193), (129, 194), (189, 195), (100, 153), (159, 154)]:
        p.add(
            f'<path d="M{x} {y}l29 -28 49 3 17 21 -42 34 -37 -4Z" fill="#ba9970" stroke="#796448" stroke-width="2"/><path d="M{x} {y}l25 -6 26 36m-26 -36 42 -28" fill="none" stroke="#8e7656" stroke-width="2"/>'
        )
    p.add(
        '<rect x="247" y="160" width="163" height="75" rx="4" fill="#f9f4dd" stroke="#8d927e"/>'
    )
    p.text(257, 189, "Source label", "tiny").text(257, 215, "Keep receipt", "tiny")
    p.add(
        '<path d="M488 204q104 -35 193 0v32q-98 36 -193 0Z" fill="#969c90" stroke="#60695d" stroke-width="3"/><ellipse cx="584" cy="203" rx="96" ry="23" fill="#a99c86" stroke="#60695d" stroke-width="3"/><path d="M743 244V137" stroke="#817254" stroke-width="6"/><rect x="687" y="119" width="130" height="51" fill="#efe0c6" stroke="#9a8060"/>'
    )
    p.text(752, 151, "CLOSED", "small", "middle")
    p.band(
        "A closed ring or active fire restriction takes precedence. Keep unapproved wood out."
    )
    return p


def wildfire():
    p = Plate(
        "Z03-P39",
        "Leave gear behind when wildfire threatens the site",
        "An illustrative site map shows a tent, a spreading fire area and a closed road. A different road leads away to an open exit. The arrow follows that road and avoids the closed segment. Actual evacuation routes and instructions come from local authorities. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Illustrative road map • verify the actual evacuation direction",
    )
    p.add(
        '<path d="M122 246q145 -69 257 -63t267 -40l153 -28" fill="none" stroke="#bcaa86" stroke-width="15"/><path d="M384 183l70 -62 94 -10" fill="none" stroke="#bcaa86" stroke-width="12"/>'
    )
    p.add(
        '<path d="M424 106l11 17 21 -5 15 20 31 -5 21 12 46 -13 14 -29 -18 -14 -100 3Z" fill="#d2a490" stroke="#a36d54" stroke-width="2"/>'
    )
    tent(p, 290, 126, 71, 44)
    p.add(cross(434, 140, 16))
    p.arrow("M315 185q-73 11 -157 46", "ink", 4)
    p.text(71, 282, "Open exit").text(
        583, 204, "Closed road and fire area", "tiny"
    ).lead((603, 188), (564, 157), (530, 139))
    p.band(
        "Leave by a safe route and call 911 when safely able. Do not return for equipment."
    )
    return p


def tent_stove():
    p = Plate(
        "Z03-P41",
        "Keep a camping stove outside the tent and vestibule",
        "A side cutaway marks the sleeping enclosure and its attached vestibule. A crossed-out stove is in the vestibule. The open doorway does not make enclosed stove use safe. No wind arrow or device reading is presented as a way to clear the space of carbon monoxide. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Attached vestibule is part of the enclosure")
    p.add(
        '<path d="M79 252q41 -112 157 -143 130 31 180 143Z" fill="#c4cfb6" stroke="#65806c" stroke-width="4"/><path d="M264 123Q403 125 541 252H416q-40 -87 -152 -129Z" fill="#e4dfc5" stroke="#8a8b70" stroke-width="3"/><path d="M419 210h42l-9 19h-23Z" fill="#65766b" stroke="#49594f" stroke-width="2"/><rect x="423" y="233" width="35" height="14" rx="5" fill="#a6aa8d" stroke="#667362"/>'
    )
    p.add(cross(469, 205, 13))
    p.text(164, 236, "Sleep area").text(567, 159, "Vestibule").lead(
        (560, 169), (507, 174), (463, 189)
    )
    p.text(561, 230, "No stove inside.")
    p.band(
        "Use the camping stove only as directed outdoors. Suspected CO exposure requires fresh air."
    )
    return p


def warmth():
    p = Plate(
        "Z03-P42",
        "Reduce cold exposure without an open flame",
        "A side section shows a bundled person behind a windbreak with ground insulation beneath the feet. A detail view shows a dry spare layer and sealed ready-to-eat food. Wind arrows stop at the barrier; the drawing gives no temperature or duration rating. Conceptual, not to scale.",
    )
    p.panel(24, 50, 464, 275, "neutral", "Reduce wind and ground exposure").panel(
        501, 50, 374, 275, "neutral", "Dry clothing and no-cook food"
    )
    p.add(
        '<path d="M53 259h406" stroke="#a89777" stroke-width="5"/><path d="M185 255l21 -128 18 128Z" fill="#9caa91" stroke="#64785e" stroke-width="3"/><rect x="268" y="245" width="106" height="10" rx="3" fill="#c9ae79" stroke="#8b7551"/>',
        person(320, 244, 90),
    )
    for y in [158, 183, 208]:
        p.arrow(f"M72 {y}h99", "air", 3)
    p.add(
        '<path d="M534 181l27 -41 32 4 20 22 15 -24 32 -4 24 38 -25 24 -11 -17v52h-72v-51l-12 17Z" fill="#a5b7a1" stroke="#617363" stroke-width="3"/><rect x="720" y="154" width="103" height="88" rx="8" fill="#e3d6af" stroke="#8c7e5b" stroke-width="2"/>'
    )
    p.text(771, 190, "Ready", "tiny", "middle").text(
        771, 214, "to eat", "tiny", "middle"
    )
    p.band(
        "Seek emergency help if cold exposure causes confusion, slurred speech or severe drowsiness."
    )
    return p


def signals():
    p = Plate(
        "Z03-P43",
        "Compare visible and audible signals that require no flame",
        "Three concrete signaling items are shown: a battery light with its beam, a whistle with sound marks, and a contrast panel laid out on clear ground. Select a safe site and use available communications. No arrow implies a signal has reached a responder. Conceptual, not to scale.",
    )
    for x, t in [(24, "Battery light"), (315, "Whistle"), (606, "Contrast panel")]:
        p.panel(x, 50, 269, 275, "neutral", t)
    lamp(p, 76, 169)
    whistle(p, 370, 161)
    p.add(
        '<path d="M507 156q18 14 1 35m12 -42q27 20 1 50" fill="none" stroke="#78918d" stroke-width="3"/><path d="M635 227l83 -99 125 22 -87 96Z" fill="#d8a363" stroke="#887854" stroke-width="3"/><path d="M692 162l93 39m-105 20 108 -77" fill="none" stroke="#f6ebce" stroke-width="7"/>'
    )
    p.text(44, 281, "Check spare power.").text(334, 281, "Pause and listen.").text(
        624, 281, "Keep the location safe."
    )
    p.band(
        "Use safe non-combustion signals. An unacknowledged signal cannot confirm rescue."
    )
    return p


PLATES = (snow_exhaust, alarm, orders, wood, wildfire, tent_stove, warmth, signals)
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
