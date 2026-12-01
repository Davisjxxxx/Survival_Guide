"""Worked map geometry, weather observations and group navigation records."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, person

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#5b7062", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def circle(p, x, y, r, fill):
    p.add(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#385547" stroke-width="2"/>'
    )


def crossing():
    p = Plate(
        "Z11-P34",
        "Intersect a back bearing with a known trail",
        "The example map has north at the top. A straight sight line from a known trail toward an identified landmark points northeast. Its reciprocal from the landmark points southwest across the same trail. A ring marks the candidate position, and an adjacent note names the independent terrain check. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Known trail and landmark • map view")
    path(p, "M70 270q56 -71 117 -58t111 5q75 -7 116 25t97 8", "none", "#947752", 7)
    p.arrow("M301 216l118 -59", "flow", 3)
    p.arrow("M511 111l-73 36", "reverse", 3)
    path(p, "M424 154l13 -7", "none", "#656f62", 2)
    path(p, "M291 221l-32 16", "none", "#656f62", 2)
    circle(p, 298, 218, 8, "#ffedb5")
    path(p, "M507 116l15 -26 15 26Z", "#a9b99c")
    p.text(556, 119, "Identified landmark", "small")
    p.text(543, 178, "Sight to landmark ↗", "tiny")
    p.text(543, 204, "Plot back along line ↙", "tiny")
    p.text(66, 300, "Known trail", "tiny")
    p.text(326, 288, "Candidate crossing", "tiny")
    p.lead((363, 268), (309, 231))
    p.arrow("M80 164v-47", "ink", 3)
    p.text(74, 106, "N", "tiny")
    return p.band(
        "A second terrain check is essential. Stop if the trail or landmark identity is uncertain."
    )


def pressure():
    p = Plate(
        "Z11-P39",
        "Distinguish a station trend from a change of elevation",
        "A time plot in the first panel shows three unnumbered pressure observations at one stationary site, decreasing in time. The second panel shows two instrument positions at different elevations along a slope. The two heights cannot isolate a weather trend. No rate or forecast threshold is supplied. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "One station • sample readings").panel(
        451, 50, 425, 278, "neutral", "Moving instrument • two heights"
    )
    path(p, "M92 121v120h291")
    path(p, "M129 149l108 27 108 29", "none", "#45798a", 3)
    for x, y in ((129, 149), (237, 176), (345, 205)):
        circle(p, x, y, 6, "#89acae")
    p.text(67, 111, "Pressure", "tiny")
    p.text(323, 270, "Time →", "tiny")
    path(p, "M485 254l75 -24 62 -53 82 -12 71 -36 61 -6v144H485Z", "#bec4a5")
    for x, y in ((557, 230), (776, 129)):
        path(p, f"M{x} {y}v-18")
        circle(p, x, y - 24, 8, "#e5d8ad")
    p.text(474, 299, "Compare readings at the same elevation.", "tiny")
    return p.band(
        "Use an official forecast and alerts. A pressure change alone cannot predict a storm."
    )


def forecast():
    p = Plate(
        "Z11-P42",
        "Read an alert with its area and valid time",
        "A sample map outline encloses a flood watch area. A smaller hatched example warning area is shown separately, with a clock beside the radar frame to denote observation time. These are distinct example products, not a forecast sequence or a real warning. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Flood products • example areas").panel(
        451, 50, 425, 278, "neutral", "Radar frame • check time"
    )
    path(p, "M59 143l107 -28 35 47 -16 64 -99 21 -23 -46Z", "#c1d4b8")
    path(p, "M252 176l62 -32 43 38 -7 41 -88 14Z", "#d9b490")
    for x, y, h in (
        (271, 172, 48),
        (289, 164, 62),
        (306, 157, 66),
        (323, 164, 52),
        (340, 180, 36),
    ):
        path(p, f"M{x} {y}v{h}", "none", "#8d7964", 2)
    p.text(79, 280, "Watch • prepare", "tiny")
    p.text(232, 280, "Warning • act", "tiny")
    path(p, "M482 125h224v117H482Z", "#d7dfcb")
    path(
        p, "M510 202q27 -45 59 -27 12 -34 49 -23l46 -9 -20 33 -40 8 -29 24Z", "#90b6a5"
    )
    circle(p, 774, 177, 39, "#f0ead4")
    path(p, "M774 147v30l23 10")
    p.text(479, 280, "Observation time can precede arrival.", "tiny")
    return p.band(
        "Follow the actual alert and local hazards. A radar image cannot clear a route."
    )


def waiting():
    p = Plate(
        "Z11-P55",
        "Share observation and supplies while waiting together",
        "A group stays together beside ground insulation and a pack. An open log pairs time with observations, supplies and communication attempts. The log records what happened without predicting a search window or a rescue arrival. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "Waiting together").panel(
        451, 50, 425, 278, "neutral", "Shared record"
    )
    path(p, "M58 247l58 -25 180 15 -50 23Z", "#bfa77e")
    for x, h in ((130, 78), (170, 85), (210, 72)):
        p.add(person(x, 232, h))
    path(p, "M298 227v-49q2 -18 24 -19 25 2 27 20v48Z", "#a4b4a2")
    path(p, "M305 188h37")
    path(p, "M482 116h345v158H482Z", "#f1ead6")
    for y, t in (
        (148, "Time and observation"),
        (193, "Supplies and warmth"),
        (238, "Message or signal attempted"),
    ):
        p.text(499, y, t, "small")
        path(p, f"M499 {y+11}h304", "none", "#a69e89", 1)
    p.text(58, 302, "Keep people and essentials together.", "tiny")
    return p.band(
        "If the site becomes dangerous, seek nearby protection. Use any available emergency channel."
    )


def devices():
    p = Plate(
        "Z11-P56",
        "Recognize three distinct distress communication paths",
        "A phone points toward a terrestrial tower. A two-way satellite messenger has separate outward and return arrows beside a satellite. A 406 MHz personal locator beacon has an outward distress arrow beside its deployed antenna. The groups represent different services; none promises delivery or response time. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Phone • cellular"),
        (310, "Satellite messenger"),
        (596, "406 MHz PLB"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(p, "M52 155h53v84H52Z", "#829796")
    path(p, "M59 164h39v58H59Z", "#d6e1d6")
    path(p, "M197 235l21 -94 25 94m-38 -28h30m-23 -28h15")
    p.arrow("M113 179l81 -23", "flow", 3)
    path(p, "M335 171h56v72h-56Z", "#b8a079")
    path(p, "M341 170v-25h9v25")
    path(p, "M343 183h39v30h-39Z", "#e2e7d8")
    path(p, "M500 126l16 -17 19 17 -17 18Z", "#98a69a")
    path(p, "M480 117l11 -12 13 10 -10 13Z M531 142l12 -13 13 11 -11 13Z", "#8da9b3")
    p.arrow("M400 178l75 -43", "flow", 3)
    p.arrow("M491 146l-81 47", "ink", 3)
    path(p, "M629 184l52 -4 8 59 -55 5Z", "#cdb47f")
    path(p, "M645 182l-8 -61 5 -2 10 63Z", "#88a39d")
    p.arrow("M667 164l131 -50", "flow", 3)
    p.text(44, 284, "Tower coverage required", "tiny")
    p.text(327, 284, "Check service and sky view", "tiny")
    p.text(612, 284, "Distress alert • register beacon", "tiny")
    return p.band(
        "Check the exact model and service before travel. A return-link indication is not a conversation."
    )


def light():
    p = Plate(
        "Z11-P62",
        "Read the SOS flashlight signal",
        "A headlamp has a strap and forward-facing lens. To its right, three short, three long and three short horizontal marks show the relative duration of the flashes in the SOS signal described by the National Park Service. Left to right is time. The drawing specifies no range or guaranteed recognition. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Flashlight SOS • relative duration")
    path(p, "M63 190q3 -71 108 -51l33 14 -4 30 -43 -17q-52 -13 -65 30Z", "#a0ae99")
    path(p, "M158 172l61 -15 21 41 -60 20Z", "#899c96")
    path(p, "M214 158l14 -4 23 41 -15 6Z", "#e4d5a8")
    for x, w in (
        (316, 13),
        (343, 13),
        (370, 13),
        (410, 43),
        (465, 43),
        (520, 43),
        (592, 13),
        (619, 13),
        (646, 13),
    ):
        path(p, f"M{x} 174h{w}", "none", "#405f55", 9)
    p.text(314, 224, "Three short", "tiny")
    p.text(431, 224, "Three long", "tiny")
    p.text(584, 224, "Three short", "tiny")
    p.arrow("M313 255H752", "ink", 2)
    p.text(762, 261, "Time", "tiny")
    return p.band(
        "Keep light out of drivers’ and pilots’ eyes. Follow responder instructions if contact is established."
    )


def checklist():
    p = Plate(
        "Z11-P68",
        "Connect route checks to a trip plan and an observed hazard",
        "A folded trip plan shows an intended path and a copy retained by the trusted contact. In the second panel an observed stream crosses the route at the planned checkpoint, where the route mark stops at the near bank. The drawing provides no flood crossing or rescue timing. Conceptual, not to scale.",
    )
    p.panel(24, 50, 414, 278, "neutral", "Before departure").panel(
        451, 50, 425, 278, "neutral", "At the checkpoint"
    )
    path(p, "M50 157l53 -22 49 13 51 -16v102l-54 16 -49 -16 -50 19Z", "#d5d9bc")
    path(p, "M66 209q16 -40 42 -23t76 -16", "none", "#976c48", 3)
    path(p, "M249 128h134v123H249Z", "#efe4cb")
    p.lines(260, 154, ["Trip copy", "Route", "Return time", "Contact"], "tiny", 24)
    path(p, "M483 157q74 -18 163 10t181 -4v33q-94 23 -180 2t-164 -9Z", "#abcdd1")
    path(p, "M550 274q38 -42 93 -43l26 -18", "none", "#977655", 5)
    circle(p, 667, 213, 6, "#e0ba8d")
    p.text(500, 301, "Stop at hazard and reassess.", "tiny")
    return p.band(
        "A planned route does not clear changed conditions. Stay together and seek help if needed."
    )


def collar():
    p = Plate(
        "Z11-R03",
        "Read a map collar before using the sheet",
        "A specimen map margin places a bar scale and its unit beside an edition date and legend entry. On the right three labeled rays share an origin and distinguish grid, true and magnetic north. All rays and the specimen date are illustrative; the local dated declination must be checked separately. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 480, 278, "neutral", "Example sheet margin • teaching sample"
    ).panel(516, 50, 360, 278, "neutral", "North references • example")
    path(p, "M53 108h416v179H53Z", "#eee8d1")
    p.text(72, 137, "Edition 2000 • historical example", "tiny")
    path(p, "M72 158q28 9 56 0t55 0", "none", "#6b9fac", 3)
    p.text(201, 163, "Stream symbol", "tiny")
    p.text(72, 207, "Bar scale (km)", "tiny")
    path(p, "M73 222h96v10H73Z", "#65715f")
    path(p, "M169 222h96v10h-96Z", "#f7f2df")
    for x, t in ((73, "0"), (169, "1"), (265, "2")):
        p.text(x, 257, t, "tiny", "middle")
    for x, y, t in ((632, 147, "Grid"), (702, 117, "True"), (767, 152, "Magnetic")):
        p.arrow(f"M702 253L{x} {y}", "ink", 2)
        p.text(x, y - 11, t, "tiny", "middle")
    return p.band(
        "Read the actual map date, units and reference. Check local declination for the trip date."
    )


def bearing():
    p = Plate(
        "Z11-R06",
        "Orient a practice bearing between verified features",
        "A north-up map shows two marked landmarks on an eastward line. The compass baseplate edge follows that line from the start toward the target. The travel arrow points east while the housing meridians point to map north. The second panel shows the same forward sight toward a visible intermediate point, using a conceptual zero-declination example. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 474, 278, "neutral", "Map exercise • zero declination example"
    ).panel(510, 50, 366, 278, "neutral", "Sight along the travel direction")
    path(p, "M99 177h314v79H99Z", "#d8e1ce")
    circle(p, 193, 215, 34, "#eae8d2")
    for x in (180, 193, 206):
        path(p, f"M{x} 235v-39", "none", "#889e94", 2)
    p.arrow("M192 231v-33", "ink", 2)
    p.arrow("M260 212h110", "flow", 3)
    for x, t in ((98, "Start"), (414, "Target")):
        circle(p, x, 176, 5, "#ceaa7f")
        p.text(x, 164, t, "tiny", "middle")
    p.arrow("M56 174v-43", "ink", 2)
    p.text(50, 119, "N", "tiny")
    path(p, "M543 244q69 -21 127 -6t157 -2", "none", "#9a8d74", 3)
    p.add(person(561, 239, 53))
    path(p, "M713 236v-48l-15 24h11l-12 16h26l-10 -14h9Z", "#839c81")
    p.arrow("M581 204l109 1", "flow", 2)
    p.text(573, 286, "Visible intermediate point", "tiny")
    return p.band(
        "Use current local declination. Stop practice if the terrain and compass disagree."
    )


def roles():
    p = Plate(
        "Z11-R10",
        "Keep the full group together at a junction",
        "In plan, an incoming trail splits into two branches. Four group markers remain on the incoming trail, with lead and rear positions labeled. Neither outgoing branch has a traveler. A count sheet has four marks to match the four group markers. Role assignments are an example. Conceptual, not to scale.",
    )
    p.panel(24, 50, 530, 278, "neutral", "At a junction • example group").panel(
        567, 50, 309, 278, "neutral", "Group count"
    )
    path(
        p,
        "M60 223q91 -24 186 -21t119 -10l142 -65m-142 65 142 62",
        "none",
        "#ad9471",
        11,
    )
    for x, y in ((123, 211), (174, 204), (227, 203), (291, 201)):
        circle(p, x, y, 9, "#98b8ae")
    p.text(81, 273, "Rear", "tiny")
    p.lead((117, 258), (122, 225))
    p.text(269, 156, "Lead", "tiny")
    p.lead((289, 163), (291, 186))
    path(p, "M602 122h227v138H602Z", "#ede5cc")
    p.text(624, 160, "Four present", "small")
    for x in (644, 678, 712, 746):
        path(p, f"M{x} 186l-6 36", "none", "#657563", 4)
    return p.band(
        "Regroup before taking a branch. If contact is lost, stop and use the agreed emergency plan."
    )


PLATES = (
    crossing,
    pressure,
    forecast,
    waiting,
    devices,
    light,
    checklist,
    collar,
    bearing,
    roles,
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
