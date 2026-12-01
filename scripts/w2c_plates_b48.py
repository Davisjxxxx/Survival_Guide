"""Shelter materials, attachment points and campsite hazard recognition."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, ground, flame

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def shape(p, d, fill, edge="#53695b", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def attachment():
    p = Plate(
        "Z02-P36",
        "Identify the intended guy attachment",
        "An enlarged rainfly corner shows a sewn reinforcement patch, a webbing loop emerging from it and a cord attached at the loop. The neighboring single panel has no attachment. A separate plan shows the tent entrance and the clear approach between the side guylines. The model manual determines the actual points and tension. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Fly attachment • detail").panel(
        452, 50, 424, 278, "neutral", "Tent approach • plan"
    )
    shape(p, "M53 134h202l81 45 -80 54H53Z", "#c2cdb4")
    shape(p, "M193 142l62 0 77 37 -78 46h-60l49 -47Z", "#97ac98")
    p.add(
        '<path d="M200 147l51 0 71 32 -70 40h-49" fill="none" stroke="#516957" stroke-dasharray="4 4"/>'
    )
    shape(p, "M314 170q49 1 45 12 -6 12 -47 7", "none", "#526f60", 7)
    shape(p, "M352 185q5 -15 10 -7l-3 8 49 18", "none", "#956545", 4)
    p.text(56, 271, "Reinforced stitching", "tiny")
    p.lead((178, 252), (217, 213))
    p.text(279, 108, "Sewn loop", "tiny")
    p.lead((335, 116), (343, 166))
    shape(p, "M569 135h172v101H569Z", "#c6cbb7")
    shape(
        p,
        "M569 135l-54 -30m226 30 56 -30m-56 131 57 41m-229 -41 -54 41",
        "none",
        "#986d50",
        3,
    )
    shape(p, "M617 236l38 -37 39 37", "#f2efdf")
    p.arrow("M655 302V249", "ink", 3)
    p.text(675, 299, "Entry path", "tiny")
    return p.band(
        "Follow the model instructions. Keep lines out of the exit and foot traffic."
    )


def fabric():
    p = Plate(
        "Z02-P37",
        "Distinguish a woven fly from sheet film",
        "A magnified cutaway separates the surface coating and crossing yarns of a woven shelter fabric. A second window shows a continuous sheet with a tear that opens at its edge. These are material constructions only. Neither a tear strength nor wet stretch can be read from the picture. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "Coated woven fabric").panel(
        451, 50, 425, 278, "neutral", "Continuous sheet film"
    )
    for y in range(154, 221, 17):
        shape(p, f"M70 {y}h292", "none", "#af9574", 9)
    for i in range(13):
        x = 76 + 22 * i
        shape(p, f"M{x} 146v81", "none", "#8da595", 8)
        for j in range(i % 2, 4, 2):
            y = 154 + j * 17
            shape(p, f"M{x-6} {y}h12", "none", "#af9574", 9)
    shape(p, "M65 142h306l-23 -18H88Z", "#a5bdc1")
    p.text(59, 269, "Coating above interlaced yarns", "tiny")
    shape(p, "M494 134l282 -11 40 93 -68 7 -51 -38 31 41 -189 13Z", "#c2cdbe")
    p.text(569, 269, "Open tear at the edge", "tiny")
    p.lead((680, 251), (699, 201))
    return p.band(
        "Check the coating and product instructions. Keep flames and sparks away from shelter fabric."
    )


def windbreak():
    p = Plate(
        "Z02-P38",
        "Evaluate cover from wind and overhead exposure separately",
        "In the first side view wind approaches an existing low rise with a dry pad on level ground beyond it and an open way out. A separate view shows a dead branch above an otherwise clear campsite. No lee distance, site clearance or weather rating is implied. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Existing terrain • side view").panel(
        451, 50, 425, 278, "bad", "Overhead branch • avoid"
    )
    shape(p, "M49 237q43 -75 91 -71 61 1 91 72h180v29H49Z", "#b9ad8c")
    p.arrow("M58 148q52 -22 98 -14", "air", 3)
    shape(p, "M244 231h87l7 7h-99Z", "#829c8c")
    p.arrow("M337 222h62", "ink", 3)
    p.text(68, 302, "Wind at left • open exit at right", "tiny")
    shape(
        p,
        "M504 249l19 -130 19 3 -9 46 65 -26 58 10 38 -21 -28 34 -67 -5 -70 34 -6 55Z",
        "#978771",
    )
    shape(p, "M697 135l28 -35 -6 24 30 -11 -18 15Z", "#988571")
    p.add(ground(482, 249, 361, 19))
    p.text(578, 299, "Reject the site below dead limbs.", "tiny")
    return p.band(
        "Recheck the slope, drainage and trees. Leave if conditions worsen or the exit is threatened."
    )


def debris():
    p = Plate(
        "Z02-P39",
        "Recognize added weight over an unrated shelter space",
        "A weathered overhead branch and wet debris span an empty space. Downward arrows represent gravity on the accumulated material. A split is visible in the wood. The drawing omits supports and joints and gives no estimate of capacity or safe occupancy. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Overhead material • partial section")
    shape(
        p,
        "M97 185q186 -29 333 -8 155 27 348 12l-5 22q-187 16 -343 -11 -152 -21 -331 9Z",
        "#a18b70",
    )
    shape(
        p,
        "M223 168q37 -15 59 -9 55 -25 104 -8 38 -12 88 15 62 -1 118 19l-72 -2 -126 -19 -131 0Z",
        "#a8b2a1",
    )
    for x, y in ((289, 145), (383, 138), (467, 149)):
        p.arrow(f"M{x} 93V{y}", "load", 3)
    shape(p, "M582 191l26 12 24 -7 19 7", "none", "#594c43", 3)
    p.text(67, 111, "Weight", "tiny")
    p.text(629, 269, "Split wood", "tiny")
    p.lead((660, 248), (616, 207))
    p.text(259, 273, "Keep the space below empty.", "small")
    return p.band(
        "Unknown capacity or signs of movement are reasons to stay out. Select another refuge."
    )


def spark():
    p = Plate(
        "Z02-P40",
        "Keep ignition sources away from the shelter",
        "An open-sided windbreak covers an insulated ground pad. In a separate detail, a moving spark reaches the surface of a fabric swatch and a small hole interrupts the fabric. The two drawings have independent scales and show no campfire-to-shelter setback. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Windbreak • open approach").panel(
        451, 50, 425, 278, "bad", "Spark reaching fabric • detail"
    )
    shape(p, "M64 231l156 -109 153 38 -136 108Z", "#a6baa8")
    shape(p, "M220 122v112m153 -74v109", "none", "#846f58", 5)
    shape(p, "M219 266l62 -36 104 8 -62 38Z", "#d1b783")
    p.text(63, 301, "Dry pad • no flame at the shelter", "tiny")
    shape(p, "M621 141l157 -23 55 110 -168 20Z", "#acbba3")
    shape(p, "M673 190l11 -12 8 9 13 3 -13 10 -13 -3Z", "#f9eee6", "#795b46", 2)
    p.arrow("M498 201q67 -57 164 -17", "air", 3)
    for x, y in ((568, 176), (603, 170), (649, 177)):
        shape(p, f"M{x} {y}l5 -7 3 7 -5 4Z", "#b5844f", "#795b46", 1)
    p.text(487, 297, "An ember can damage a fly.", "tiny")
    return p.band(
        "No universal fire clearance follows from this diagram. Choose the no-fire plan when in doubt."
    )


def pullout():
    p = Plate(
        "Z02-P46",
        "Recognize loss of a tent anchor",
        "Two sections show the same fly attachment and stake. A straight guy joins the seated stake in the first. In the second the stake has moved toward the fly, leaving disturbed soil and a slack, curved line. The sections show a possible failure, not a method of storm repair. Conceptual, not to scale.",
    )
    for x, t in ((24, "Seated stake"), (451, "After movement • slack guy")):
        p.panel(x, 50, 413, 278, "neutral", t)
        p.add(ground(x + 20, 244, 372, 36))
        shape(p, f"M{x+28} 224l66 -79 25 16 -33 63Z", "#acbaa1")
        shape(p, f"M{x+109} 157q19 -4 17 4t-19 5", "none", "#687e6c", 4)
    shape(p, "M146 162l201 77", "none", "#956745", 3)
    shape(p, "M344 235l15 41", "none", "#696e66", 6)
    shape(p, "M573 163q74 97 155 48", "none", "#956745", 3)
    shape(p, "M726 207l19 43", "none", "#696e66", 6)
    shape(p, "M763 245l7 17 8 -17", "#8a755d")
    p.arrow("M764 229l-20 -16", "ink", 2)
    p.text(58, 301, "Line reaches the seated anchor.", "tiny")
    p.text(482, 301, "Disturbed soil at the former seat.", "tiny")
    return p.band(
        "During a high wind warning, seek a sturdy building. A tent provides no falling-tree protection."
    )


PLATES = (attachment, fabric, windbreak, debris, spark, pullout)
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
