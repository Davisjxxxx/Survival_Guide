"""Sleeping insulation, shelter shapes and bounded force diagrams."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, ground

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#58695e", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def loft():
    p = Plate(
        "Z02-P27",
        "Keep sleeping-bag insulation dry and free to loft",
        "Two equal-width cross sections of an insulated bag chamber have the same top and bottom shell boundaries but different spacing. A lofted section has depth between its faces; compression reduces that spacing. A tent-wall detail shows an air gap between damp wall and the foot box. Thickness is schematic and no temperature rating is implied. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Lofted chamber"),
        (310, "Compressed chamber"),
        (596, "Foot box at tent wall"),
    ):
        p.panel(x, 50, 276, 278, "neutral", t)
    for x, top in ((51, 149), (339, 203)):
        path(p, f"M{x} 220V{top}q100 -18 214 0v{220-top}q-107 10 -214 0Z", "#c9d3b7")
        for i in range(5):
            h = 220 - top
            path(
                p,
                f"M{x+16+40*i} {top+2}q-11 {h//3} 4 {h//2}t1 {h//2-4}",
                "none",
                "#95a486",
                2,
            )
    path(p, "M817 116l-30 142", "none", "#799987", 6)
    path(p, "M620 223q10 -46 55 -43t77 28l-4 23Z", "#afbc9e")
    p.text(62, 281, "Space between shell faces", "tiny")
    p.text(333, 281, "Reduced layer depth", "tiny")
    p.text(617, 281, "Keep clear of damp fabric.", "tiny")
    return p.band(
        "Keep sleep gear dry and follow the bag’s care instructions. No temperature limit is shown."
    )


def bivvy():
    p = Plate(
        "Z02-P28",
        "Separate weather cover, dry insulation and ground pad",
        "A side view shows a person’s uncovered head beside an open-ended reflective cover. Dry insulation surrounds the body below the cover, and a distinct pad separates it from the ground. The cover, insulation and pad have different roles. The diagram does not rate warmth or prescribe an opening size. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Sleep system • layers shown in section")
    p.add(ground(55, 249, 789, 19))
    path(p, "M85 224h552v22H85Z", "#a78e69")
    p.add(
        '<ellipse cx="153" cy="197" rx="32" ry="26" fill="#b69e8b" stroke="#766b5d" stroke-width="2"/>'
    )
    path(
        p, "M192 207q22 -38 85 -41 62 -4 145 8t125 1q43 0 65 34l-10 13H190Z", "#a9bca0"
    )
    path(
        p,
        "M197 181q44 -33 114 -26l143 17q85 -2 106 -5 46 3 63 42l-6 13",
        "none",
        "#808e95",
        6,
    )
    p.text(65, 126, "Face stays clear", "tiny")
    p.lead((146, 133), (153, 163))
    for x, y, t, px, py in (
        (651, 127, "Outer cover", 573, 167),
        (651, 172, "Dry insulation", 547, 194),
        (651, 220, "Ground pad", 589, 234),
    ):
        p.text(x, y, t, "small")
        p.lead((644, y - 3), (px, py))
    return p.band(
        "Follow the specific cover’s directions. Check for dampness and worsening cold exposure."
    )


def frames():
    p = Plate(
        "Z02-P31",
        "Compare dome, tunnel and trekking-pole support layouts",
        "Three isolated sketches show intersecting arches of a dome, a tunnel with spaced arches that do not cross, and a trekking-pole-supported mesh shelter with straight end supports. Each is a teaching example. The frame shape gives no storm or snow rating and never replaces model-specific anchoring instructions. Conceptual, not to scale.",
    )
    for x, t in ((24, "Dome"), (310, "Tunnel"), (596, "Trekking-pole support")):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(p, "M55 225q42 -158 141 -101 52 29 73 99l-85 18Z", "#c4d2b9")
    path(p, "M55 225q79 -202 213 -2 M97 215q72 -209 105 25", "none", "#54786d", 4)
    path(p, "M342 227Q354 151 377 142l80 -28Q493 102 542 221l-80 28Z", "#b7c8ac")
    for x, y in ((342, 227), (382, 213), (422, 199)):
        path(p, f"M{x} {y}q29 -183 120 22", "none", "#657e70", 3)
    path(p, "M342 227Q371 44 462 249Z", "#c2cfb6", "#657e70", 3)
    path(p, "M619 234l48 -93 112 6 62 89 -113 11Z", "#d0d4bd")
    path(p, "M667 141v92 M779 147v86", "none", "#846f53", 4)
    path(p, "M667 141l-53 97m165 -91 62 89", "none", "#947b5e", 2)
    p.text(47, 289, "Crossing arches", "tiny")
    p.text(334, 289, "Spaced arches", "tiny")
    p.text(619, 289, "Straight supports and lines", "tiny")
    return p.band(
        "Anchor as directed for the actual model, including a freestanding tent. Geometry gives no rating."
    )


def loadpath():
    p = Plate(
        "Z02-P33",
        "Trace the direction of weight and guy pull on a shelter",
        "A roof section shows downward arrows for weight above the support, an oblique arrow for wind pressure on the windward face, and an upright pole below. A separate enlarged guy connection shows a straight tensioned line from a fly attachment to a stake. The arrow shows the guy pulling on the fly toward the stake. Size and force magnitude are unspecified. Conceptual, not to scale.",
    )
    p.panel(24, 50, 409, 278, "neutral", "Weight • on roof and supports").panel(
        448, 50, 428, 278, "neutral", "Guy force • on the fly"
    )
    path(p, "M58 226l158 -77 164 74", "none", "#809d8b", 7)
    path(p, "M216 150v102", "none", "#927d62", 8)
    p.add(ground(55, 252, 341, 15))
    p.arrow("M72 147l29 53", "air", 3)
    p.text(53, 126, "Wind", "tiny")
    for x, y in ((139, 179), (216, 142), (293, 179)):
        p.arrow(f"M{x} {y-44}v38", "load", 3)
    path(p, "M473 220l77 -97 21 16 -31 81Z", "#afc2aa")
    path(p, "M556 141q20 -5 20 2 -1 8 -20 6", "none", "#708979", 4)
    path(p, "M573 145L798 246", "none", "#9a7858", 3)
    p.add(ground(470, 249, 380, 16))
    path(p, "M795 242l14 20", "none", "#667b70", 6)
    p.arrow("M590 152l72 32", "load", 3)
    p.text(617, 119, "Pull along the guy", "tiny")
    p.text(62, 298, "Gravity acts downward.", "tiny")
    return p.band(
        "No anchor capacity or complete frame rating is shown. Leave a damaged or shifting structure."
    )


def hammock():
    p = Plate(
        "Z02-P44",
        "Distinguish hammock suspension from an underquilt",
        "An unoccupied hammock is shown between two schematic supports. Its two end connections carry the bed; a lofted underquilt sits against the underside on its own attachments. A detail distinguishes the broad webbing surface from a narrow cord. The image establishes no tree strength, suspension rating or approved site. Conceptual, not to scale.",
    )
    p.panel(24, 50, 530, 278, "neutral", "Unoccupied bed • separate layers").panel(
        567, 50, 309, 278, "neutral", "Contact with bark • detail"
    )
    for x in (68, 488):
        path(p, f"M{x} 113l4 144h23l-2 -144Z", "#a6997b")
    path(p, "M90 137l53 28m293 3 56 -31", "none", "#6e7966", 5)
    path(p, "M143 165q134 67 293 3 -158 129 -293 -3Z", "#a6b7a3")
    path(p, "M153 179q135 105 273 2 -122 132 -273 -2Z", "#ccb790")
    p.text(146, 283, "Underquilt below bed", "tiny")
    p.lead((285, 262), (294, 233))
    path(p, "M670 111l-4 143h60l8 -144Z", "#b3a48b")
    path(p, "M644 155q49 12 113 2v18q-59 12 -114 -3Z", "#869b8b")
    p.text(595, 292, "Use approved webbing and sites.", "tiny")
    return p.band(
        "Inspect all gear, supports and overhead hazards. Use ground shelter if suitability is uncertain."
    )


def snowroof():
    p = Plate(
        "Z02-P45",
        "Recognize accumulating roof load and deformation",
        "Two sections show an unoccupied tent profile before and after snow accumulates. A dashed contour retains the earlier roof shape; the visible roof sags beneath a snow layer. Downward arrows show added weight. The drawing gives no safe snow depth, duration or pole capacity. Conceptual, not to scale.",
    )
    for x, t in ((24, "Initial roof profile"), (451, "Accumulation and sag")):
        p.panel(x, 50, 415, 278, "neutral", t)
    path(p, "M58 249q164 -236 340 0Z", "#bdcdb5")
    path(p, "M484 249q46 -81 92 -90 38 8 81 20 62 -42 167 70Z", "#b5c5ad")
    path(
        p,
        "M485 246q52 -110 92 -119 42 -3 80 10 78 -29 162 105 -95 -99 -162 -63 -42 -12 -81 -20 -45 7 -91 87Z",
        "#e9edf0",
        "#899da0",
        2,
    )
    p.add(
        '<path d="M484 249q164 -236 340 0" fill="none" stroke="#627c73" stroke-width="2.5" stroke-dasharray="6 5"/>'
    )
    for x in (606, 657, 704):
        p.arrow(f"M{x} 91v32", "load", 3)
    p.text(61, 292, "Before accumulation", "tiny")
    p.text(477, 292, "Dashed line shows the earlier profile.", "tiny")
    return p.band(
        "If the roof deforms or safe exit is threatened, leave for substantial shelter while the route is open."
    )


PLATES = (loft, bivvy, frames, loadpath, hammock, snowroof)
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
