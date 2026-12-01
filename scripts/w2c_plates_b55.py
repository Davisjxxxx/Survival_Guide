"""Workpiece support, guarding and limited-purpose camp hardware."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#57685b", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def separation():
    p = Plate(
        "Z09-P22",
        "Keep the projected carving path clear of people",
        "A top view shows a small piece of wood supported on a work surface. A clamp holds the left end, and a short arrow from the contact point shows the possible path of the edge beyond the wood. An outlined hand is behind the contact point, outside the extension. The diagram illustrates separation, not a grip or a powered cutting technique. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Work area • plan view")
    path(p, "M52 113h581v172H52Z", "#ddd4bb")
    path(p, "M190 195l324 -6 26 27 -349 15Z", "#b49b75")
    path(p, "M243 165h26v70h-26Z", "#83988c")
    path(p, "M229 158h55v14h-55Z", "#a3b3a4")
    path(
        p,
        "M134 251q-20 -7 -15 -28l7 -15 17 -11 14 -23q7 -7 12 2l-6 20 15 -20q10 -8 13 2l-8 19 12 -15q9 -6 12 4l-10 25 2 15 -18 22Z",
        "#c9af98",
    )
    path(p, "M359 163l55 6 42 32 -37 -12 -61 -13Z", "#b3bfb2")
    path(p, "M352 157l54 7 -6 15 -53 -8Z", "#a58b70")
    p.arrow("M459 202l135 27", "ink", 3)
    p.text(647, 148, "Clear the path", "small")
    p.lines(647, 183, ["beyond the", "contact point."], "tiny")
    p.text(61, 309, "Support and clamp position depend on the workpiece.", "tiny")
    return p.band(
        "Stop if the work can shift, anyone enters the path, or hands become cold or fatigued."
    )


def hardware():
    p = Plate(
        "Z09-P23",
        "Compare an unladen peg, loose toggle and a purpose-made pot support",
        "A wooden tent peg has a rounded bevel at its head and a shallow side notch. A separate short wooden toggle crosses an empty loop in an unloaded teaching example. A third panel shows the handle of a cooking pot and a commercial hanger as separate parts to check for compatibility. No hot vessel, holding rating or release under load is shown. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Tent peg"),
        (310, "Toggle • unloaded"),
        (596, "Cooking hardware"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(p, "M129 120l11 -9 24 0 9 9v33l-12 7 12 6 -3 67 -20 24 -16 -27Z", "#b49c79")
    p.text(189, 156, "Notch", "tiny")
    p.lead((191, 165), (172, 163))
    path(
        p,
        "M371 244q-5 -33 -16 -61 -14 -42 38 -44 57 -1 42 48 -15 32 -26 55",
        "none",
        "#7d9e92",
        5,
    )
    path(p, "M348 188l94 -27 6 13 -96 31Z", "#b39a77")
    path(p, "M438 153q5 19 -3 35", "none", "#7d9e92", 5)
    path(p, "M728 115v29q1 12 -13 16 -13 0 -12 -10", "none", "#798e83", 5)
    path(p, "M653 224h143l-9 26H664Z", "#b1bdb2")
    path(p, "M664 224q55 -80 121 0", "none", "#859687", 4)
    p.text(620, 288, "Verify the actual load rating.", "tiny")
    return p.band(
        "Follow collection rules. Never rely on an untested wood fitting to support people or hot cookware."
    )


def split():
    p = Plate(
        "Z09-P27",
        "Read wood opening around a purpose-made splitting wedge",
        "A section through an unoccupied round shows a purpose-made wedge between two wood faces. A downward arrow represents the applied direction; horizontal arrows represent separation of the wood faces. A second drawing shows grain curving around a knot, an example where the straight split cannot be assumed. No knife or striking operation is shown. Conceptual, not to scale.",
    )
    p.panel(24, 50, 417, 278, "neutral", "Section • opening direction").panel(
        452, 50, 424, 278, "neutral", "Knot • variable grain"
    )
    path(p, "M62 178l107 -7 28 55 -7 32H62Z M229 169l156 9v79H203l-5 -30Z", "#bda581")
    path(p, "M168 149h64l-34 81Z", "#a0afa1")
    p.arrow("M200 91v49", "load", 3)
    p.arrow("M159 214h-55", "ink", 3)
    p.arrow("M242 214h61", "ink", 3)
    path(p, "M488 143h342v110H488Z", "#c1aa86")
    for i in (0, 1, 2, 3):
        path(
            p, f"M502 {157+i*22}q82 5 115 -9 32 -17 67 -3t128 11", "none", "#a18a67", 2
        )
    p.add(
        '<ellipse cx="650" cy="187" rx="26" ry="11" fill="#968560" stroke="#7b735d" stroke-width="2"/>'
    )
    p.text(53, 293, "Arrows at the sides show movement.", "tiny")
    p.text(478, 293, "Reject uncertain or stressed wood.", "tiny")
    return p.band(
        "Stop at binding or instability. Use prepared material when the task or tool is unsuitable."
    )


def impact():
    p = Plate(
        "Z09-P29",
        "Inspect a striking face and match the tool to its intended use",
        "Three static end profiles show an intact face, a mushroomed rim and a chipped face. A separate manufacturer marking panel represents the information needed to match the driver to its target. The examples show why a hardness category or the word steel alone cannot approve a pairing. No strike or fragment trajectory is demonstrated. Conceptual, not to scale.",
    )
    p.panel(24, 50, 537, 278, "neutral", "Impact-tool heads • side views").panel(
        575, 50, 301, 278, "neutral", "Verify the pairing"
    )
    path(p, "M74 231v-76h73v76Z", "#afbaad")
    path(
        p,
        "M239 231v-59q-17 0 -20 -15 16 -18 57 -14 34 -2 49 15 -3 13 -23 15v58Z",
        "#a5b2a7",
    )
    path(p, "M410 231v-76h45l10 15 14 -15h9v76Z", "#adb8ad")
    for x, t in ((71, "Intact"), (222, "Mushroomed"), (403, "Chipped")):
        p.text(x, 278, t, "tiny")
    path(p, "M599 130h251v130H599Z", "#e8dfc8")
    p.lines(
        616, 161, ["Driver model", "Intended target", "Eye protection"], "small", 33
    )
    return p.band(
        "Withdraw damaged tools. Check the specified driver and target before any impact work."
    )


def joint():
    p = Plate(
        "Z09-P30",
        "Distinguish a fitted wedge from an external temporary sleeve",
        "A head-eye section shows a fitted wedge in the slot of a sound wooden handle. Beside it, a temporary pole sleeve spans a break with pole material inside both ends. The examples have different load paths; a wrap does not restore a cracked impact handle or certify a structural repair. Conceptual, not to scale.",
    )
    p.panel(24, 50, 418, 278, "neutral", "Tool-head eye • section").panel(
        454, 50, 422, 278, "neutral", "Temporary pole sleeve • section"
    )
    path(p, "M57 157h100v69H57Z M260 157h130v69H260Z", "#99aa9e")
    path(p, "M151 135l43 0 14 56 13 -56h44l-12 91 -8 47h-77l-9 -49Z", "#b79e7b")
    path(p, "M192 132h33l-17 61Z", "#98815e")
    p.text(52, 110, "Wedge in sound handle", "tiny")
    path(
        p, "M480 192h152l14 10 -11 12H480Z M652 192h189v22H646l7 -11 -8 -6Z", "#a8b9ac"
    )
    path(p, "M574 184h169v7H574Z M574 215h169v8H574Z", "#819589")
    p.text(544, 140, "Sleeve spans both sides", "tiny")
    p.lead((657, 148), (657, 180))
    return p.band(
        "Remove a cracked impact handle from service. Follow the specific model’s replacement instructions."
    )


def fileguard():
    p = Plate(
        "Z09-P46",
        "Control file-tang and exposed-edge hazards before maintenance",
        "A cutaway shows a metal file tang seated inside its handle with a guard between grip and file. A second view shows an axe handle secured to a bench and the head projecting beyond the bench edge, as in the Forest Service setup. No sharpening stroke, bevel specification or sharpness test is depicted. Conceptual, not to scale.",
    )
    p.panel(24, 50, 417, 278, "neutral", "File handle • cutaway").panel(
        452, 50, 424, 278, "neutral", "Supported tool • side view"
    )
    path(p, "M60 197q-11 -15 1 -27l111 -2v35Z", "#b8a080")
    path(p, "M105 183l69 -7 8 -11h207v28H182l-10 -6Z", "#abb8aa")
    path(p, "M172 145h12v77h-12Z", "#839585")
    p.text(62, 252, "Tang seated", "tiny")
    p.lead((141, 237), (140, 197))
    p.text(210, 134, "Guard", "tiny")
    p.lead((222, 143), (187, 155))
    path(p, "M486 203h249v17H486Z M495 220h17v46h-17Z M712 220h16v46h-16Z", "#bea784")
    path(p, "M500 181l263 1 11 17 -274 3Z", "#ad9575")
    path(p, "M746 153l47 2 42 22 -2 38 -45 -11 -39 -8Z", "#a6b4a5")
    path(p, "M577 167h41v12h-27v44h29v13h-43Z", "#71877b")
    p.text(476, 298, "Secure the work before maintenance.", "tiny")
    return p.band(
        "Use model-specific care and competent supervision. Never test an edge against a finger."
    )


PLATES = (separation, hardware, split, impact, joint, fileguard)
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
