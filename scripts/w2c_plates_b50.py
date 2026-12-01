"""Outdoor tool inspection, protective storage and footwear components."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#58675b", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def pivot(p, x, y, r=6):
    p.add(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#d7d4c0" stroke="#5d6763" stroke-width="2"/>'
    )


def folded(p, x, y):
    path(p, f"M{x} {y}q6 -17 27 -17l94 5q21 4 12 22l-89 9 -37 -1Z", "#a6b5a3")
    path(p, f"M{x+15} {y-7}q45 -2 99 0", "none", "#74837a", 4)
    pivot(p, x + 17, y, 5)


def guarded(p, x, y):
    path(p, f"M{x} {y}q-4 -10 7 -15l60 0 7 8 -5 14h-63Z", "#a68d76")
    path(p, f"M{x+64} {y-20}l101 3 17 9 -9 25 -105 5Z", "#8ea593")
    path(p, f"M{x+81} {y-18}v33", "none", "#677d6d", 6)
    pivot(p, x + 81, y - 2, 3)


def task():
    p = Plate(
        "Z09-P01",
        "Match a trail task to the intended tool",
        "Examples pair a recessed screw with a matching driver tip and loose earth with a small trowel. The driver has a handle and shaft; the trowel has a broad soil-moving blade. The objects show different intended contacts without any cutting or striking technique. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 279, "neutral", "Fastener • matching driver").panel(
        451, 50, 425, 279, "neutral", "Loose earth • trowel"
    )
    path(p, "M62 161q-8 -9 2 -21l91 -7 20 12 -15 19Z", "#ad9279")
    path(p, "M168 143l106 0 15 6 -15 4H168Z", "#b8c3ba")
    pivot(p, 345, 151, 31)
    path(p, "M324 151h42", "none", "#5a665e", 6)
    path(p, "M518 238l18 -46 53 -41 34 -8 -11 44 -53 39Z", "#a9b8a8")
    path(p, "M605 162l47 -35 10 12 -46 35Z", "#989e8b")
    path(p, "M642 129l57 -40q9 -2 16 9l-55 44Z", "#b69a7c")
    path(p, "M671 253q25 -27 53 -20 26 -29 63 20Z", "#c6b594")
    p.text(59, 291, "Match the tip to the recess.", "tiny")
    p.text(478, 291, "Use the tool intended for the material.", "tiny")
    return p.band("Stop if the task, tool or required training is uncertain.")


def damaged():
    p = Plate(
        "Z09-P02",
        "Identify unsafe handle and striking-face damage",
        "A hammer handle has a lengthwise split below the head. A separate enlarged impact tool has a flared, mushroomed striking face. A third sketch identifies a folding tool pivot where an unreliable lock requires withdrawal. No device is operated during inspection. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Split handle"),
        (310, "Flared striking face"),
        (596, "Unreliable lock"),
    ):
        p.panel(x, 50, 278, 278, "neutral", t)
    path(p, "M146 245l-6 -102h25l7 102Z", "#ad987a")
    path(p, "M93 121l96 -4 33 14 -22 18 -52 -8 -55 5Z", "#9eada5")
    path(p, "M151 158l7 19 -6 12 9 31", "none", "#634f40", 2)
    path(
        p,
        "M414 245v-69q-21 -1 -23 -16 15 -16 50 -12 27 -3 44 10 -1 14 -25 18v69Z",
        "#adb9ae",
    )
    folded(p, 641, 196)
    p.lead((765, 129), (659, 181))
    p.text(690, 117, "Pivot and lock", "tiny")
    p.text(53, 286, "Remove from use.", "tiny")
    p.text(335, 286, "Inspect without striking.", "tiny")
    p.text(619, 286, "Quarantine if it fails to latch.", "tiny")
    return p.band(
        "Keep defective tools out of service. Tape does not restore a cracked handle."
    )


def formats():
    p = Plate(
        "Z09-P05",
        "Identify three tool assemblies before storage",
        "A fixed blade is shown inside its fitted sheath. A closed folder has a visible single pivot within the handle. A pliers-based multi-tool has opposing jaws and two folding handles. The three static views distinguish storage and moving joints without prescribing a cutting operation. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Fixed • sheathed"),
        (310, "Folding • closed"),
        (596, "Pliers-based tool"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    guarded(p, 61, 186)
    folded(p, 375, 186)
    path(
        p,
        "M696 161l18 -34 10 -23 7 8 -4 44 9 0 4 -42 11 -7 1 44 -12 21 -15 12Z",
        "#acb7ac",
    )
    path(p, "M714 160l14 12 -42 77 -16 -8Z M734 164l12 -4 30 80 -16 8Z", "#93a599")
    pivot(p, 729, 167, 6)
    p.text(42, 281, "Check cover and retention.", "tiny")
    p.text(330, 281, "Check the model’s lock.", "tiny")
    p.text(615, 281, "Identify jaws and pivots.", "tiny")
    return p.band("Use each implement only for the work its manufacturer specifies.")


def saws():
    p = Plate(
        "Z09-P06",
        "Distinguish saw frame, folding joint and guarded hatchet",
        "A bow saw has a frame joining the ends of a narrow blade, a folded pruning saw has a pivot and an enclosed blade, and a hatchet head is protected by a fitted guard. Static views show what to inspect and cover before transport. No working stroke or capacity is depicted. Conceptual, not to scale.",
    )
    for x, t in ((24, "Bow saw"), (310, "Folding saw"), (596, "Guarded hatchet")):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(p, "M53 210l35 -72q6 -16 24 -16h96q20 1 28 23l29 65", "none", "#879c8d", 9)
    path(p, "M53 208h212v8H53Z", "#bec6ba")
    folded(p, 374, 188)
    path(p, "M707 247l-8 -107 22 0 10 107Z", "#b09976")
    path(p, "M663 134l49 -11 43 5 33 -2v39l-42 -6 -32 1 -51 -4Z", "#9ba99b")
    path(p, "M754 126l37 -6 2 50 -42 -6Z", "#8b9c84")
    p.text(46, 283, "Frame holds the blade.", "tiny")
    p.text(332, 283, "Blade closes into handle.", "tiny")
    p.text(611, 283, "Protect the edge for travel.", "tiny")
    return p.band(
        "Use model instructions and trained supervision. Stop around unstable or loaded timber."
    )


def sideforce():
    p = Plate(
        "Z09-P08",
        "Recognize damaged tools after unintended side loading",
        "An unused thin metal tool is viewed edge-on. A second example has a visible bend beside a dashed straight reference. The views show damage only, with no fulcrum, leverage position or demonstration of prying. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "Edge-on profile").panel(
        452, 50, 424, 278, "bad", "Bent profile • remove from use"
    )
    for x in (54, 482):
        path(p, f"M{x} 166h106q14 7 4 28H{x}Z", "#ad997c")
    path(p, "M161 175h228l-5 7H161Z", "#b8c3b6")
    path(p, "M590 175h55q85 -1 138 -37l12 -3q-60 48 -150 47h-55Z", "#b2bbb0")
    p.add(
        '<path d="M649 180h166" fill="none" stroke="#708379" stroke-width="2" stroke-dasharray="6 5"/>'
    )
    p.text(62, 271, "Straight reference profile", "tiny")
    p.text(482, 271, "Reference line shows the deviation.", "tiny")
    return p.band(
        "A deformed or bound tool is a reason to stop. Do not load it again to test its strength."
    )


def storage():
    p = Plate(
        "Z09-P09",
        "Check a fitted protective cover before carrying a tool",
        "A sheath encloses the entire fixed blade, while a keeper strap runs across the handle near the sheath mouth. A plan view separates a designated visible tool-storage spot from a walking path. No sharp edge lies exposed in the path. Conceptual, not to scale.",
    )
    p.panel(24, 50, 414, 278, "neutral", "Protected tool • side view").panel(
        452, 50, 424, 278, "neutral", "Camp • plan view"
    )
    guarded(p, 102, 183)
    path(p, "M155 169v29l12 1v-31Z", "#637f6f")
    p.text(57, 269, "Keeper around handle", "tiny")
    p.lead((152, 249), (160, 204))
    path(p, "M483 223q97 -38 173 -24t186 -18", "none", "#c2ad8b", 25)
    path(p, "M578 115h132v49H578Z", "#bac6aa")
    p.text(643, 146, "Tool spot", "tiny", "middle")
    p.text(601, 263, "Walking path", "tiny")
    return p.band(
        "Secure the cover before moving. Stop and account for any missing sharp tool."
    )


def footwear():
    p = Plate(
        "Z09-P37",
        "Distinguish a failed outsole bond from a broken lace",
        "The side of a boot shows the outsole peeling down from the toe of the upper. A separate view shows a broken lace at two eyelets on an otherwise intact upper. The different failure locations call for different equipment decisions; no tape wrap or restored traction is shown. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "Opening at the sole bond").panel(
        451, 50, 425, 278, "neutral", "Broken lace • upper detail"
    )
    path(p, "M67 205l5 -74 80 2 10 32 62 19 88 12 46 16 -15 13 -260 -5Z", "#ad987c")
    path(p, "M70 215l172 7q63 16 111 25l-8 13q-72 -13 -117 -24H73Z", "#738579")
    p.text(263, 142, "Open bond", "tiny")
    p.lead((319, 150), (311, 225))
    path(p, "M493 129l101 4 45 107H500Z M680 132l133 -7v117H649Z", "#b4a188")
    for x, y in ((573, 152), (597, 202), (706, 150), (683, 202)):
        pivot(p, x, y, 7)
    path(p, "M573 152l28 12 -6 3 M615 174l9 -1 59 29 M706 150l-109 52", "none", "#596f65", 5)
    p.text(493, 283, "Inspect lace, eyelets and fit.", "tiny")
    return p.band(
        "A temporary repair carries no traction guarantee. Stop if safe walking is uncertain."
    )


def care():
    p = Plate(
        "Z09-P47",
        "Find trapped residue and moisture at moving joints",
        "An enlarged section of saw teeth shows a deposit between two adjacent teeth. A separate closed folding tool has droplets near the hinge and is shown beside a clean drying cloth. No fingers are placed near the teeth or closing path. Use the cleaning method specified for the product. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Residue between teeth • enlarged").panel(
        452, 50, 424, 278, "neutral", "Pivot and dry storage"
    )
    path(
        p,
        "M62 143h339v33l-34 46 -26 -43 -35 43 -24 -43 -36 44 -24 -44 -35 44 -25 -44 -36 43 -23 -43 -41 34Z",
        "#b8c2b5",
    )
    path(p, "M196 212l24 -29 16 27 -14 -4Z", "#ac895c")
    folded(p, 484, 172)
    for x, y in ((498, 140), (532, 145)):
        path(p, f"M{x} {y}q-9 13 0 14 10 -1 0 -14Z", "#aac7d0")
    path(p, "M659 182l117 -33 49 61 -121 37Z", "#d3c4a6")
    path(p, "M676 187l96 -26m-86 40 94 -25", "none", "#ad9e84", 2)
    p.text(53, 282, "Clear with an approved method.", "tiny")
    p.text(482, 282, "Dry before storing the tool.", "tiny")
    return p.band(
        "Follow model-specific care instructions. Remove damaged joints or blades from use."
    )


def edges():
    p = Plate(
        "Z09-P49",
        "Look for permanent edge and blade deformation",
        "Enlarged static sections distinguish a rounded edge, a missing chip along an edge viewed from the side and a bowed saw plate compared with an unbent reference line. Shapes show damage, without assigning a bevel angle or requiring a test cut. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Rounded • section"),
        (310, "Chip • side view"),
        (596, "Warp • top view"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(p, "M61 133l152 43q18 8 0 17L61 225Z", "#adb9ab")
    path(p, "M338 141h212v69h-73q-9 -24 -20 -22 -13 2 -16 22H338Z", "#b3bdb1")
    p.add(
        '<path d="M625 214h215" fill="none" stroke="#758478" stroke-width="2" stroke-dasharray="7 5"/>'
    )
    path(p, "M625 211q109 -67 210 -1l-2 7q-106 -58 -208 1Z", "#b6bfb2")
    p.text(49, 283, "Blunt apex", "tiny")
    p.text(331, 283, "Missing edge material", "tiny")
    p.text(614, 283, "Curvature along plate", "tiny")
    return p.band(
        "Stop using damaged tools. Do not touch an edge or force a cut to confirm a defect."
    )


def fasteners():
    p = Plate(
        "Z09-P50",
        "Identify failed fasteners and pivot components",
        "Three enlarged parts show a driver recess with rounded walls, a hinge pin backed out from two aligned leaves, and a lock with debris in its engagement recess. The examples do not require moving or force-testing a sharp tool. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Rounded recess"),
        (310, "Displaced pin"),
        (596, "Obstructed recess"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    pivot(p, 162, 186, 54)
    path(
        p,
        "M142 162q14 -14 31 -5 22 2 23 24 3 20 -13 29 -14 15 -32 4 -22 -5 -20 -25 -3 -17 11 -27Z",
        "#8f998f",
    )
    path(p, "M352 165h158v26H352Z M352 198h158v25H352Z", "#afb9aa")
    path(p, "M411 119h24v72h-24Z", "#8c9e94")
    path(p, "M404 114h38v10h-38Z", "#a8b7aa")
    path(p, "M626 151h63v31h51v-31h87v67H626Z", "#b1bcab")
    path(p, "M698 177l9 -15 11 10 10 -13 6 21Z", "#9c8262")
    p.text(44, 281, "Check tool and fastener.", "tiny")
    p.text(332, 281, "Pin no longer spans joint.", "tiny")
    p.text(614, 281, "Lock cannot seat fully.", "tiny")
    return p.band(
        "Stop and isolate a tool with an unreliable lock, loose joint or damaged fastener."
    )


PLATES = (
    task,
    damaged,
    formats,
    saws,
    sideforce,
    storage,
    footwear,
    care,
    edges,
    fasteners,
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
