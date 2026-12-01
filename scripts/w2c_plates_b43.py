"""Gear-specific diagnostic views for shelter, patch and pack components."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def sleeve(p, x, y, length):
    p.add(
        f'<rect x="{x}" y="{y}" width="{length}" height="31" rx="6" fill="#b4c4c3" stroke="#475f66" stroke-width="3"/><ellipse cx="{x+5}" cy="{y+15}" rx="5" ry="14" fill="#647675" stroke="#485d60"/>'
    )


def zipper(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M0 0h89l46 -24m-135 38h89l46 24" fill="none" stroke="#827f72" stroke-width="9"/>'
    )
    for i in range(11):
        p.add(f'<path d="M{i*8} 0v7m4 0v7" stroke="#373e3b" stroke-width="3"/>')
    p.add(
        '<path d="M77 -7 106 -14 102 22 77 20Z" fill="#98a9aa" stroke="#425156" stroke-width="3"/><path d="M88 12l-13 26 6 4 13 -27Z" fill="#cad0cc" stroke="#516468" stroke-width="2"/></g>'
    )


def kit():
    p = Plate(
        "Z09-P34",
        "Match actual field repair supplies to the equipment carried",
        "An open repair pouch contains a folded patch packet, a hollow pole sleeve and a loose spare lace. The facing inventory records the associated coating, pole model and footwear. The pouch does not make defective equipment serviceable. Conceptual, not to scale.",
    )
    p.panel(24, 50, 500, 275, "neutral", "Repair pouch • example contents")
    p.add(
        '<rect x="54" y="105" width="438" height="174" rx="30" fill="#c1c9b3" stroke="#677563" stroke-width="4"/><path d="M67 136h412" stroke="#5e7160" stroke-width="6" stroke-dasharray="4 3"/><path d="M85 159h88v79H85Z" fill="#efe4c7" stroke="#958c73"/><path d="M89 168h80" stroke="#928b77"/>'
    )
    p.text(129, 205, "Patch", "tiny", "middle")
    sleeve(p, 195, 182, 120)
    p.add(
        '<path d="M334 235q-16 -73 24 -64t-2 44q-20 -11 -6 -36t35 -10q35 23 48 54" stroke="#786b54" stroke-width="5" fill="none"/>'
    )
    p.panel(542, 50, 334, 275, "neutral", "Check the match")
    p.lines(
        566,
        133,
        ["Patch to fabric coating", "Sleeve to tent model", "Lace to footwear"],
        "small",
        56,
    )
    return p.band("Replace defective essential gear before departure.")


def patch():
    p = Plate(
        "Z09-P35",
        "Cover a small tear in compatible silicone-treated fabric",
        "Two plan views show a small zigzag tear in clean, dry fabric and the same defect under a rounded translucent patch. The outline extends past both ends and sides of the tear. This product example applies at room temperature. Conceptual, not to scale.",
    )
    for x, title in [(24, "Silicone-treated panel"), (458, "Matching silnylon patch")]:
        p.panel(x, 50, 418, 275, "neutral", title)
        p.add(
            f'<path d="M{x+41} 125h336v145H{x+41}Z" fill="#b9c7ad" stroke="#7f9079"/>'
        )
        for off in range(52, 374, 22):
            p.add(f'<path d="M{x+off} 126v142" stroke="#a9b99f"/>')
        for y in range(137, 265, 18):
            p.add(f'<path d="M{x+42} {y}h334" stroke="#a3b69c"/>')
        p.add(
            f'<path d="M{x+141} 200l39 -8 12 13 39 -15 18 9 29 -12" fill="none" stroke="#514c44" stroke-width="4"/>'
        )
        if x == 458:
            p.add(
                f'<rect x="{x+98}" y="151" width="222" height="92" rx="21" fill="#e9e2c3" fill-opacity=".68" stroke="#6e7163" stroke-width="3"/>'
            )
    return p.band(
        "A split load-bearing tie-out or large failing panel calls for safer shelter."
    )


def buckle():
    p = Plate(
        "Z09-P36",
        "Identify a two-pin replacement for a compatible fixed-loop buckle",
        "One fixed webbing loop folds around the removable cross-pin of the socket half. The other buckle half is shown separated with its own cross-pin at the strap end and two flexible side prongs facing the socket. Webbing width is the dimension to match. The example does not apply to a torn strap or fractured frame. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "Two-pin, non-adjustable buckle • separated halves"
    )
    p.add(
        '<path d="M82 170h145q26 0 26 26t-26 26H82Z" fill="#baaf8d" stroke="#716c54" stroke-width="3"/><path d="M90 182h116m-116 28h116" stroke="#8e8467" stroke-width="3" stroke-dasharray="4 4"/><path d="M226 154h74v-9h99v98h-99v-9h-74v-13h62v-54h-62Z" fill="#6d827b" stroke="#3b534a" stroke-width="3"/><path d="M230 158v72" stroke="#485960" stroke-width="10"/><path d="M230 158v72" stroke="#b6c3bd" stroke-width="5"/><path d="M389 153v81" stroke="#3a4945" stroke-width="8"/>'
    )
    p.add(
        '<path d="M492 161l-45 -5 -17 14 50 2 42 17v12l-42 14 -50 2 17 13 45 -6 48 -10v15h36v-77h-36v19Z" fill="#80938a" stroke="#40564d" stroke-width="3"/><path d="M574 159h54m-54 63h54" stroke="#526a60" stroke-width="12"/><path d="M624 157v69" stroke="#8a9b96" stroke-width="9"/>'
    )
    p.text(85, 285, "Fixed webbing loop", "tiny")
    p.text(295, 285, "Socket", "tiny")
    p.text(488, 285, "Prongs", "tiny")
    p.text(654, 200, "Second pin", "tiny")
    p.lead((646, 195), (628, 195))
    return p.band(
        "A replacement buckle cannot restore a broken frame or torn load-bearing webbing."
    )


def mat():
    p = Plate(
        "Z09-P38",
        "Distinguish a mat puncture check from a dry-bag damage check",
        "A submerged section of an inflated sleeping mat releases a rising column of bubbles at one point. A separate view shows a deflated mat lying smooth beneath a small repair patch. A dry bag beside it is labeled for a separate inspection. Conceptual, not to scale.",
    )
    p.panel(24, 50, 413, 275, "neutral", "Inflated mat • localize escaping air")
    p.add(
        '<path d="M55 164q28 -8 55 0t55 0t55 0t55 0t55 0t55 0v109H55Z" fill="#bfd7da"/><rect x="78" y="224" width="302" height="32" rx="14" fill="#c9b891" stroke="#706e58" stroke-width="3"/>'
    )
    for x, y, rad in [
        (205, 220, 3),
        (202, 210, 4),
        (207, 197, 5),
        (204, 180, 6),
        (209, 164, 7),
    ]:
        p.add(
            f'<circle cx="{x}" cy="{y}" r="{rad}" fill="#e5f1ec" stroke="#56848a" stroke-width="2"/>'
        )
    p.panel(453, 50, 423, 275, "neutral", "Deflate, clean and dry before patching")
    p.add(
        '<rect x="483" y="131" width="180" height="114" rx="8" fill="#c7b58d" stroke="#8a7e67" stroke-width="3"/><rect x="541" y="163" width="57" height="39" rx="8" fill="#e6dbba" stroke="#716c5f" stroke-width="2"/><path d="M714 151h109l6 85q-56 23 -121 0Z" fill="#a4bbad" stroke="#526c62" stroke-width="3"/><path d="M713 146h110v14H713Z" fill="#647970"/>'
    )
    p.text(575, 279, "Mat patch", "tiny", "middle")
    p.text(771, 279, "Dry bag: inspect separately", "tiny", "middle")
    return p.band(
        "If the repair fails, use dependable backup insulation and dry storage or shorten the trip."
    )


def inspection():
    p = Plate(
        "Z02-P34",
        "Inspect shelter components before packing",
        "A tent pole joint is drawn separated so its narrower ferrule and shock cord are visible. A zipper slider and its open tracks appear alongside a separate fly panel with lifting seam tape. These are inspection locations before pitching the actual shelter at home. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "Pre-trip inspection • three component details"
    )
    p.add(
        '<path d="M66 173h88v36H66Z" fill="#9aada8" stroke="#4f655e" stroke-width="2"/><path d="M154 180h48v21h-48Z" fill="#c0cac5" stroke="#697d72" stroke-width="2"/><path d="M202 191q20 20 49 0" fill="none" stroke="#5b645e" stroke-width="3"/><path d="M249 173h54v36h-54Z" fill="#9aada8" stroke="#4f655e" stroke-width="2"/>'
    )
    zipper(p, 361, 186)
    p.add(
        '<path d="M573 128h258v120H573Z" fill="#b7c4ab" stroke="#839378"/><path d="M582 221l241 -72" stroke="#758b6f" stroke-width="3" stroke-dasharray="4 3"/><path d="M581 209l150 -45q22 -32 57 -29l16 12q-30 -1 -64 39l-152 46Z" fill="#d6d0b8" stroke="#8c8d72" stroke-width="2"/>'
    )
    p.text(178, 282, "Pole ferrule and cord", "tiny", "middle")
    p.text(431, 282, "Slider and teeth", "tiny", "middle")
    p.text(703, 282, "Lifting seam tape", "tiny", "middle")
    return p.band(
        "Resolve failed waterproofing, pole joints or door closures before a wet or cold trip."
    )


def broken():
    p = Plate(
        "Z02-P47",
        "Locate the break beneath a temporary manufacturer pole sleeve",
        "The upper drawing shows a fractured pole segment; both pieces remain aligned. The lower drawing shows a cutaway of a sleeve spanning the fracture, secured by two bands of tape. The damaged pole remains inside. A cracked hub or blocked exit needs a separate decision. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "MSR manual example • longitudinal view")
    for y in (140, 232):
        p.add(
            f'<path d="M132 {y}h276l13 8 -12 6 12 6H132Z M431 {y}h313v20H437l-12 -6 10 -6Z" fill="#9cafa6" stroke="#50675a" stroke-width="2"/>'
        )
    p.add(
        '<rect x="314" y="215" width="236" height="53" rx="4" fill="#d7dfcf" fill-opacity=".5" stroke="#627a69" stroke-width="3"/><path d="M323 217h18v49h-18Z M523 217h18v49h-18Z" fill="#797971"/>'
    )
    p.text(479, 119, "Fracture", "tiny")
    p.lead((471, 117), (430, 142))
    p.text(439, 297, "Sleeve spans the break", "tiny", "middle")
    return p.band(
        "Temporary pole repair. Leave an unreliable shelter for safer refuge."
    )


PLATES = (kit, patch, buckle, mat, inspection, broken)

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
