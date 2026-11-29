"""Map scale, contour profiles, coordinate systems and position uncertainty."""

from argparse import ArgumentParser
from math import dist, isclose
import re
from xml.etree import ElementTree as ET
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def map_grid(p, x, y, w, h, cols, rows):
    for i in range(cols + 1):
        xx = x + w * i / cols
        p.add(f'<path d="M{xx} {y}v{h}" stroke="#adbba7" fill="none"/>')
    for i in range(rows + 1):
        yy = y + h * i / rows
        p.add(f'<path d="M{x} {yy}h{w}" stroke="#adbba7" fill="none"/>')


def scale():
    p = Plate(
        "Z11-P21",
        "Read distance from the scale bar on the same map",
        "Two illustrations of the same one-kilometre road segment compare nominal 1:24,000 and 1:50,000 map scales. The road and the one-kilometre graphic bar shrink together by the exact map-scale ratio. Read the graphic bar even when the page is resized. Illustrative graphic scale comparison; conceptual, not to scale.",
    )
    for x, denom in [(25, 24000), (448, 50000)]:
        p.panel(
            x,
            48,
            427 if x == 448 else 410,
            277,
            "neutral",
            "Nominal map scale 1:" + f"{denom:,}",
        )
        ox = x + 55
        length = 250 * 24000 / denom
        map_grid(p, x + 24, 104, 355, 95, 5, 3)
        p.add(
            f'<path id="road-{denom}" d="M{ox} 155h{length}" stroke="#857050" stroke-width="5"/>'
        )
        for xx in [ox, ox + length]:
            p.add(f'<circle cx="{xx}" cy="155" r="5" fill="#435e55"/>')
        p.add(
            f'<path id="scale-{denom}" d="M{ox} 246h{length}" stroke="#52645c" stroke-width="4"/><path d="M{ox} 239v15m{length} -15v15" fill="none" stroke="#52645c" stroke-width="2"/>'
        )
        p.text(ox, 278, "0").text(ox + length, 278, "1 km", anchor="middle")
    p.band(
        "Both bars represent the same ground distance. The printed page size can change."
    )
    return p


def contours():
    p = Plate(
        "Z11-P22",
        "Connect contour spacing to a slope profile",
        "A transect crosses five contours at equal ten-metre elevation intervals in a constructed example. The cross section uses the same horizontal positions. Where the contours are closer, the profile rises the same height across less ground. Vertical scale is exaggerated. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Constructed example • contour interval 10 m • same horizontal positions",
    )
    xs = [170, 318, 438, 518, 568]
    p.text(42, 153, "Map").text(42, 272, "Profile")
    p.add(
        '<path d="M151 155H632" stroke="#6c8279" stroke-dasharray="5 3" stroke-width="2"/>'
    )
    for i, x in enumerate(xs):
        y = 287 - 17 * i
        p.add(
            f'<path d="M{x-11} 117l11 38 10 32" fill="none" stroke="#967b52" stroke-width="{3 if i==0 else 2}"/>'
            f'<path d="M{x} 187v{y-187}" stroke="#b2b49a" stroke-dasharray="3 3"/>'
        )
        p.text(x, 109, str(100 + i * 10), cls="tiny", anchor="middle")
    pts = " ".join(f"{x},{287-i*17}" for i, x in enumerate(xs))
    p.add(f'<polyline points="{pts}" fill="none" stroke="#796641" stroke-width="4"/>')
    p.lines(639, 151, ["Close lines:", "steeper slope."])
    p.text(631, 266, "Equal elevation steps", "tiny")
    p.band(
        "Read the interval on the actual map. Line spacing alone cannot clear a route or a cliff edge."
    )
    return p


def coordinates():
    p = Plate(
        "Z11-P26",
        "Keep coordinate format and reference together",
        "Two different latitude and longitude notations describe the same example point. A separate UTM record has fields for zone, hemisphere, easting, northing and datum. The blank UTM record is not a conversion of the example. Conceptual, not to scale.",
    )
    p.panel(25, 48, 411, 277, "neutral", "One point • two angle formats").panel(
        450, 48, 425, 277, "neutral", "Separate UTM grid record"
    )
    p.text(51, 124, "Decimal degrees").text(51, 158, "45.25° N, 93.50° W")
    p.text(51, 214, "Degrees, minutes, seconds").text(
        51, 249, "45°15′00″ N, 93°30′00″ W"
    )
    p.add(
        '<rect x="475" y="101" width="371" height="175" rx="3" fill="#edf0df" stroke="#8a987f"/>'
    )
    p.lines(
        489,
        132,
        ["Zone and hemisphere", "Easting (m)", "Northing (m)", "Horizontal datum"],
        pitch=37,
    )
    p.add(
        '<path d="M698 136h133m-133 37h133m-133 37h133m-133 37h133" stroke="#9ca891" stroke-width="2"/>'
    )
    p.band(
        "Give the full display and its format. Add a verified landmark if coordinates are uncertain."
    )
    return p


def datum():
    p = Plate(
        "Z11-P27",
        "The landmark stays fixed when the reference grid changes",
        "Two panels show the same bridge and stream with the bridge in the same place in each. Offset schematic grids represent different reference datums. The offset is exaggerated and has no universal direction or magnitude. Conceptual, not to scale.",
    )
    for x, title, offset in [(25, "Reference A", 0), (448, "Reference B", 20)]:
        p.panel(x, 48, 410 if x == 25 else 427, 277, "neutral", title)
        for i in range(5):
            xx = x + 41 + 48 * i + offset
            p.add(f'<path d="M{xx} 101v144" stroke="#9db09b"/>')
        for i in range(3):
            yy = 114 + 45 * i + offset / 2
            p.add(f'<path d="M{x+25} {yy}h342" stroke="#9db09b"/>')
        p.add(
            f'<path d="M{x+40} 216q80 -60 134 -47t174 -40" fill="none" stroke="#89afbe" stroke-width="12"/>'
            f'<path d="M{x+157} 148l15 42m-7 -45l15 42" fill="none" stroke="#75654d" stroke-width="4"/>'
        )
        p.text(x + 36, 276, "Same bridge • different grid")
    p.band(
        "Match the map and receiver datum. Use a verified transformation when a conversion is needed."
    )
    return p


def update():
    p = Plate(
        "Z11-P36",
        "Check an old route against present conditions",
        "Two plan views show the same stream bend. On an earlier sheet a path crosses on a bridge. The second view shows a missing span and the route ending at the bank. A line on an old map does not establish present access. All features are illustrative. Conceptual, not to scale.",
    )
    for x, title, intact in [
        (25, "Earlier map", True),
        (448, "Condition observed later", False),
    ]:
        p.panel(x, 48, 410 if intact else 427, 277, "neutral", title)
        p.add(
            f'<path d="M{x+39} 176q77 -48 135 -18t97 17t85 -31" fill="none" stroke="#96b9c7" stroke-width="20"/>'
        )
        p.add(
            f'<path d="M{x+120} 244l52 -69" fill="none" stroke="#977d55" stroke-width="5" stroke-dasharray="7 4"/>'
        )
        if intact:
            p.add(
                f'<path d="M{x+170} 176l51 -63" fill="none" stroke="#977d55" stroke-width="5" stroke-dasharray="7 4"/>'
                f'<path d="M{x+162} 180l23 -32m-16 36l24 -32" stroke="#655b47" stroke-width="4"/>'
            )
        else:
            p.add(
                f'<path d="M{x+160} 181l6 -8m1 13l6 -8m12 -31l6 -8m0 12l6 -8" stroke="#70624b" stroke-width="4"/>'
            )
        p.text(x + 50, 279, "Mapped crossing" if intact else "Broken crossing • stop")
    p.band(
        "Check current closures and conditions. A familiar stream bend cannot confirm a bridge is usable."
    )
    return p


def gps():
    p = Plate(
        "Z11-P43",
        "Reflected satellite signals take a longer path",
        "A direct ray travels from a satellite to a receiver. A second ray reaches the same receiver after reflecting from a vertical wall. The dashed path is longer. Additional reflected or obstructed signals can degrade a position fix. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "One satellite and one receiver • illustrative signal paths",
    )
    # For the vertical wall at x=638, reflect the source in the wall; solve the straight line to the receiver.
    sx, sy, rx, ry, wall = 190, 116, 400, 265, 638
    mir = 2 * wall - sx
    bounce = ry + (sy - ry) * (wall - rx) / (mir - rx)
    p.add(
        f'<path id="wall" d="M{wall} 103h95v170h-95Z" fill="#c1b7a1" stroke="#827965" stroke-width="2"/>'
    )
    p.arrow(f"M{sx} {sy}L{rx} {ry}", "flow", 2, ident="direct")
    p.arrow(
        f"M{sx} {sy}L{wall} {bounce:.2f}L{rx} {ry}", "ink", 2, "7 5", ident="reflection"
    )
    p.add(
        '<rect x="160" y="92" width="33" height="24" fill="#b9bdac" stroke="#758070" stroke-width="2"/>'
        '<path d="M125 96h32v17h-32Zm71 0h32v17h-32Z" fill="#86a3b0" stroke="#617c89" stroke-width="2"/>'
        '<rect x="384" y="266" width="34" height="33" rx="4" fill="#849e94" stroke="#53695e" stroke-width="2"/>'
    )
    p.text(61, 156, "Satellite").text(213, 231, "Direct ray").text(
        422, 136, "Reflected path"
    ).text(653, 194, "Wall").text(434, 288, "Receiver")
    p.band(
        "Cross-check a questionable fix against the map and terrain. A screen dot can be displaced."
    )
    return p


def skyline():
    p = Plate(
        "Z11-P46",
        "A nearer shoulder can hide a higher summit",
        "An observer looks up a ridge. A dashed line from eye height toward the higher summit intersects the nearer shoulder, blocking the view. The terrain profile is a constructed example with exaggerated relief. Use map contours and route distance to check a skyline impression. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Terrain profile • intervening ground blocks the line of sight",
    )
    p.add(
        '<path d="M59 254h77l125 -44 116 -67 61 23 62 10 72 -26 109 -37 151 137v29H59Z" fill="#c5b28e" stroke="#837252" stroke-width="3"/>'
        '<path d="M128 233L681 113" fill="none" stroke="#455e57" stroke-width="2" stroke-dasharray="6 4"/>'
        '<circle cx="123" cy="232" r="5" fill="#657c72"/><path d="M122 237v10l-6 7m6 -7l7 7" fill="none" stroke="#657c72" stroke-width="3"/>'
    )
    p.text(55, 296, "Observer").text(237, 121, "Near shoulder").lead(
        (355, 126), (376, 143)
    )
    p.text(610, 93, "Higher summit").lead((684, 98), (681, 112))
    p.band(
        "Measure route distance and elevation change. The first visible crest may hide more terrain."
    )
    return p


def reporting():
    p = Plate(
        "Z11-P64",
        "Separate a verified location from an estimate",
        "A simple map shows a bridge marked as the last confirmed position. A dotted continuation ends in a question mark, not a new position fix. A report card keeps the time, landmark, coordinate format and datum together; uncertainty is communicated separately. Conceptual, not to scale.",
    )
    p.panel(25, 48, 423, 277, "neutral", "Last confirmed landmark").panel(
        460, 48, 415, 277, "neutral", "Location report"
    )
    map_grid(p, 54, 111, 357, 155, 6, 3)
    p.add(
        '<path d="M61 224q69 -51 141 -34t187 -37" fill="none" stroke="#94b9c7" stroke-width="12"/>'
        '<path d="M157 229l37 -77m-29 79l37 -77" stroke="#7b6b50" stroke-width="3"/>'
        '<circle cx="180" cy="191" r="7" fill="#446c5f"/>'
        '<path d="M185 185q35 -44 108 -43" fill="none" stroke="#7d775d" stroke-width="2" stroke-dasharray="4 4"/>'
    )
    p.text(302, 147, "?").text(
        68, 288, "Known bridge • later position uncertain", "tiny"
    )
    p.lines(
        485,
        124,
        [
            "Time confirmed",
            "Landmark or coordinates",
            "Coordinate format and datum",
            "What remains uncertain",
        ],
        pitch=42,
    )
    p.band(
        "Read back the location and correct errors. Give landmarks if a coordinate is unclear."
    )
    return p


PLATES = [scale, contours, coordinates, datum, update, gps, skyline, reporting]


def check_geometry(path):
    root = ET.parse(path).getroot()

    def coordinates(element_id):
        element = root.find(f".//*[@id='{element_id}']")
        return list(map(float, re.findall(r"-?\d+(?:\.\d+)?", element.attrib["d"])))

    if path.stem == "Z11-P21":
        for denominator in (24000, 50000):
            road = coordinates(f"road-{denominator}")[-1]
            bar = coordinates(f"scale-{denominator}")[-1]
            if road <= 0 or road != bar:
                raise ValueError(
                    "Road and graphic bar must span the same ground distance."
                )
        if not isclose(
            coordinates("scale-24000")[-1] / coordinates("scale-50000")[-1],
            50000 / 24000,
        ):
            raise ValueError(
                "Graphic bar lengths disagree with the nominal map scales."
            )
    if path.stem == "Z11-P43":
        sx, sy, rx, ry = coordinates("direct")
        ax, ay, bx, by, cx, cy = coordinates("reflection")
        if (sx, sy, rx, ry) != (ax, ay, cx, cy) or bx != coordinates("wall")[0]:
            raise ValueError(
                "Both rays must connect the same endpoints and touch the depicted reflector."
            )
        if not isclose((by - sy) / (bx - sx), (ry - by) / (bx - rx), abs_tol=0.0001):
            raise ValueError("Reflection must preserve the angle to the wall normal.")
        if dist((sx, sy), (bx, by)) + dist((bx, by), (rx, ry)) <= dist(
            (sx, sy), (rx, ry)
        ):
            raise ValueError("Reflected path must be longer than the direct signal.")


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
        if args.check:
            check_geometry(target)
        if args.write:
            target.write_text(p.svg())
