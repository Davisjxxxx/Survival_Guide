"""Constructed wood cross sections and longitudinal views for the material atlas."""

from argparse import ArgumentParser
from math import cos, radians, sin
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def disc(p, x, y, r, color="#dac399"):
    p.add(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="#755a3e" stroke-width="3"/>'
    )
    for frac in (0.18, 0.36, 0.54, 0.72, 0.89):
        p.add(
            f'<circle cx="{x}" cy="{y}" r="{r*frac:.1f}" fill="none" stroke="#a0845f" stroke-width="1.7"/>'
        )


def anatomy():
    p = Plate(
        "Z08-P34",
        "Compare two examples of end-grain anatomy",
        "An enlarged schematic of oak end grain shows large earlywood vessels in arcs along growth rings. A second enlarged window shows small closely packed conifer tracheids in rows. These are example tissues, not a field species key. Wood hardness and burning behavior cannot be predicted from the hardwood or softwood name alone. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 272, "neutral", "Hardwood example • oak").panel(
        452, 50, 424, 272, "neutral", "Softwood example • conifer"
    )
    p.add(
        '<rect x="65" y="104" width="330" height="139" fill="#d8c09b" stroke="#7f6346"/>'
    )
    for base in [120, 177]:
        p.add(
            f'<path d="M66 {base+12}Q230 {base-28} 394 {base+17}" fill="none" stroke="#9a7752" stroke-width="3"/>'
        )
        for i in range(9):
            x = 84 + 36 * i
            y = base + 12 + int(0.0009 * (x - 222) ** 2)
            p.add(f'<ellipse cx="{x}" cy="{y}" rx="8" ry="10" fill="#795f49"/>')
    for j in range(6):
        for i in range(14):
            x = 496 + i * 23
            y = 103 + j * 23
            p.add(
                f'<rect x="{x}" y="{y}" width="23" height="23" rx="3" fill="{("#cdb58e" if i%7<4 else "#b39773")}" stroke="#8f7657"/><rect x="{x+4}" y="{y+4}" width="15" height="15" rx="2" fill="#efe1be"/>'
            )
    p.text(43, 285, "Large vessel openings in earlywood.").text(
        470, 285, "Tracheids shown in cross section."
    )
    p.band("Anatomy alone gives no fuel approval. Follow site and firewood rules.")
    return p


def decay():
    p = Plate(
        "Z08-P35",
        "Recognize evidence of possible tree decay from a distance",
        "A standing snag has a broken top and dead branch. A separate schematic trunk section shows an example internal decay pocket. The section is illustrative. The shape and extent of internal decay cannot be read from the outside. Keep away from hazardous trees and hanging branches. Conceptual, not to scale.",
    )
    p.panel(24, 50, 413, 272, "neutral", "Outside • stand clear").panel(
        449, 50, 427, 272, "neutral", "Inside • illustrative section"
    )
    p.add(
        '<path d="M110 284l28 -16 16 -151 16 6 8 -20 8 15 13 -7 -6 62 47 -26 18 -35 5 4 -14 38 -55 36 -7 80 31 14Z" fill="#9b876b" stroke="#66553e" stroke-width="3"/>'
    )
    p.text(222, 235, "Dead branch").lead((229, 215), (225, 193), (237, 159))
    disc(p, 565, 193, 78)
    p.add(
        '<path d="M524 180q2 -40 30 -29l18 -10 13 19q30 14 14 33l-5 26 -24 -7q-24 22 -37 -3Z" fill="#7d6c57" stroke="#554c3e" stroke-width="2"/>'
    )
    p.lines(667, 172, ["Possible decay", "beneath the", "outer wood."])
    p.band(
        "Move clear of dead trees and hanging limbs. A clean surface cannot establish strength."
    )
    return p


def bark():
    p = Plate(
        "Z08-P36",
        "Locate the cambium between inner bark and wood",
        "A transverse stem section shows a dark outer bark, inner bark containing phloem, a thin vascular cambium between bark and wood, and pale sapwood. Leader endpoints identify each layer in anatomical order. Layer widths are enlarged. Leave the bark on living trees. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        272,
        "neutral",
        "Transverse stem section • layer widths exaggerated",
    )
    x, y = 276, 199
    for r, c in [
        (108, "#77644d"),
        (92, "#c4a578"),
        (77, "#587865"),
        (71, "#e8d3ab"),
        (39, "#b3916a"),
    ]:
        p.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#75664f"/>')
    for r, deg, ty, label in [
        (101, -53, 117, "Outer bark"),
        (85, -26, 157, "Inner bark • phloem"),
        (74, 9, 211, "Vascular cambium"),
        (57, 46, 259, "Sapwood"),
    ]:
        a = radians(deg)
        px = x + r * cos(a)
        py = y + r * sin(a)
        p.lead((px, py), (418, ty - 5), (491, ty - 5)).add(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="3" fill="#314c40"/>'
        ).text(508, ty, label)
    p.band(
        "Leave live bark intact. Check collecting permission even for fallen material."
    )
    return p


def checking():
    p = Plate(
        "Z08-P39",
        "Recognize a drying check at the end of a wooden piece",
        "The left end-grain section identifies a radius from the pith outward and a tangent along a growth ring. The right section shows a drying check opening at the perimeter and narrowing inward across several rings. The wedge is enlarged for visibility. A crack does not establish moisture content. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 272, "neutral", "End grain • two directions").panel(
        452, 50, 424, 272, "neutral", "End check • schematic"
    )
    disc(p, 154, 199, 86)
    p.arrow("M154 199h70", "ink", 3)
    p.arrow("M154 122h59", "flow", 3)
    p.text(261, 131, "Tangential").text(261, 205, "Radial")
    disc(p, 605, 197, 87)
    p.add(
        '<path d="M686 166L635 186 690 177" fill="#f7f7ef" stroke="#755a3e" stroke-width="2"/>'
    )
    p.lead((668, 176), (712, 143), (734, 143)).text(743, 149, "Check")
    p.band("Withdraw a handle with a widening crack or loose tool head from use.")
    return p


def grain():
    p = Plate(
        "Z08-P40",
        "Follow grain direction to the edge of a wood specimen",
        "Two side views of wood have the same outer size. Lengthwise grain stays within the first piece. The second shows runout where oblique grain intersects a long edge, and local grain distortion around a knot. Neither piece has a rated capacity. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 272, "neutral", "Side views • the outer profile is the same")
    for y in (106, 211):
        p.add(
            f'<rect x="67" y="{y}" width="493" height="63" rx="3" fill="#dfc59c" stroke="#755a3e" stroke-width="3"/>'
        )
    for i in range(4):
        y = 117 + 14 * i
        p.add(
            f'<path d="M70 {y}q126 -5 239 0t248 -1" fill="none" stroke="#9b7952" stroke-width="2"/>'
        )
    p.add(
        '<path d="M70 255l125 -43m-90 61 179 -60m-84 60q129 -49 161 -43t61 -17m-140 60q62 -25 75 -22t35 -3q50 -25 76 -35m-48 60 122 -59" fill="none" stroke="#94724c" stroke-width="2"/><ellipse cx="374" cy="240" rx="19" ry="8" transform="rotate(-11 374 240)" fill="#8c6c4c" stroke="#6c523b"/>'
    )
    p.text(595, 147, "Lengthwise grain").lines(
        595, 233, ["Runout and knot", "distort the grain."]
    )
    p.band("Reject damaged pieces. Visible grain alone cannot establish load capacity.")
    return p


def grade():
    p = Plate(
        "Z08-P52",
        "Separate the observation of timber from assignment of a grade",
        "A log end shows visible growth rings and a check. Beside it, an editorial record lists the items to verify for a graded lumber product: product, grade, agency and applicable design information. The record contains no certification mark or load value and assigns no rating to the log. Conceptual, not to scale.",
    )
    p.panel(24, 50, 402, 272, "neutral", "Log • visible features").panel(
        438, 50, 438, 272, "neutral", "Graded product • verify documentation"
    )
    disc(p, 208, 186, 73)
    p.add(
        '<path d="M139 162l47 22 -49 -11" fill="#f7f7ef" stroke="#805e40" stroke-width="2"/>'
    )
    p.text(52, 288, "Rings and a check can be seen.")
    p.add(
        '<rect x="468" y="94" width="375" height="190" fill="#fdf9eb" stroke="#87917c" stroke-width="2"/>'
    )
    for i, s in enumerate(
        [
            "Product and species group",
            "Assigned grade",
            "Grading agency",
            "Applicable design information",
        ]
    ):
        y = 128 + 40 * i
        p.text(488, y, s, "tiny")
        p.add(f'<path d="M487 {y+8}h320" stroke="#b4b7a7"/>')
    p.band("Do not assign a load rating to wild wood or rely on it for life safety.")
    return p


PLATES = (anatomy, decay, bark, checking, grain, grade)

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
