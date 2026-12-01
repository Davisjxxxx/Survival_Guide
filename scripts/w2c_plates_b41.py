"""Geological sections and comparisons of physical properties and uncertainty."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def deposits():
    p = Plate(
        "Z08-P10",
        "Compare a mixed ice deposit with water-sorted beds",
        "A cutaway of till contains large and small clasts together in a fine matrix. In the adjacent outwash cutaway, gravel and sand occur in separate beds. The examples describe deposition, not the exact origin of any single stone. Conceptual, not to scale.",
    )
    for x, t in [
        (24, "Till • deposited directly by ice"),
        (451, "Outwash • deposited by meltwater"),
    ]:
        p.panel(x, 50, 425, 275, "neutral", t)
        p.add(
            f'<rect x="{x+24}" y="107" width="377" height="135" fill="#c6af8b" stroke="#87765d" stroke-width="2"/>'
        )
    for x, y, rx, ry in [
        (82, 150, 20, 12),
        (164, 197, 37, 23),
        (328, 148, 28, 21),
        (377, 203, 15, 9),
        (255, 174, 12, 7),
        (99, 210, 6, 4),
        (206, 133, 7, 4),
        (292, 217, 6, 3),
        (137, 138, 4, 3),
        (333, 202, 4, 3),
        (74, 189, 3, 2),
        (234, 219, 4, 3),
        (302, 126, 3, 2),
        (373, 129, 4, 3),
    ]:
        p.add(
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#938774" stroke="#716857"/>'
        )
    for y, height, fill in [
        (108, 39, "#dbc797"),
        (148, 43, "#b8ae95"),
        (192, 49, "#d0b998"),
    ]:
        p.add(
            f'<rect x="476" y="{y}" width="375" height="{height}" fill="{fill}" stroke="#92846d"/>'
        )
    for i in range(15):
        x = 491 + i * 24
        p.add(f'<ellipse cx="{x}" cy="{166+(i%3)*3}" rx="9" ry="5" fill="#897f6a"/>')
        for y in [123, 135, 209, 224]:
            p.add(f'<circle cx="{x+(i%3)*3}" cy="{y+(i%3)}" r="1.8" fill="#998967"/>')
    p.text(43, 281, "Mixed sizes in the same matrix.").text(
        469, 281, "Sand and gravel beds can alternate."
    )
    p.band(
        "Observe from stable ground. Stay clear of overhanging cuts and sliding banks."
    )
    return p


def rind():
    p = Plate(
        "Z08-P14",
        "Distinguish a weathered surface from its interior",
        "A rounded cobble has a mottled exterior. A drawn section of the same example reveals a thin differently colored outer rind around a darker core. Layer thickness is enlarged. Color is an observation, not a mineral or chemical identification. Conceptual, not to scale.",
    )
    p.panel(24, 50, 410, 275, "neutral", "Outer surface").panel(
        447, 50, 428, 275, "neutral", "Schematic section"
    )
    outline = "M0 49Q8 12 53 5T150 9q48 17 55 60t-37 61q-75 22 -129 -5T0 49Z"
    for x in [108, 526]:
        p.add(
            f'<g transform="translate({x} 107)"><path d="{outline}" fill="#b69471" stroke="#7e6c57" stroke-width="3"/>'
        )
        if x == 108:
            for a, b in [
                (32, 62),
                (46, 37),
                (74, 83),
                (141, 98),
                (159, 63),
                (108, 50),
                (67, 109),
            ]:
                p.add(
                    f'<path d="M{a} {b}q8 -7 16 0" fill="none" stroke="#91795e" stroke-width="4"/>'
                )
        else:
            p.add(
                f'<path d="{outline}" transform="translate(12 10) scale(.87 .84)" fill="#777e79" stroke="#635f53" stroke-width="2"/>'
            )
        p.add("</g>")
    p.text(47, 284, "Record what is visible.").text(
        473, 284, "Different surface and core."
    )
    p.band("If diagnostic features are obscured, record the material as unidentified.")
    return p


def mohs():
    p = Plate(
        "Z08-P18",
        "Compare calcite and quartz on the Mohs reference scale",
        "An ordinal Mohs scale locates calcite at rank three and quartz at rank seven. Numbered position shows scratch-hardness order; the spaces do not represent equal differences in hardness. A separate rhombohedral calcite cleavage fragment is illustrative and cannot identify a field rock. Conceptual, not to scale.",
    )
    p.panel(24, 50, 501, 275, "neutral", "Mohs reference ranks • ordinal").panel(
        536, 50, 340, 275, "neutral", "Cleavage example • calcite"
    )
    p.add('<path d="M59 188h428" stroke="#6a786c" stroke-width="3"/>')
    for n in range(1, 11):
        x = 60 + (n - 1) * 47
        p.add(f'<path d="M{x} 181v15" stroke="#576c60" stroke-width="2"/>')
        p.text(x, 223, str(n), "tiny", "middle")
        if n in [3, 7]:
            p.add(f'<circle cx="{x}" cy="188" r="7" fill="#4f705e"/>')
            p.text(x, 154, "Calcite" if n == 3 else "Quartz", "small", "middle")
    p.add(
        '<path d="M602 165l96 -38 90 20 -94 40Z" fill="#dad5b3" stroke="#7f8068" stroke-width="2"/><path d="M602 165l92 22 27 64 -93 -21Z" fill="#c2c7a8" stroke="#7f8068" stroke-width="2"/><path d="M694 187l94 -40 25 64 -92 40Z" fill="#a9b39b" stroke="#7f8068" stroke-width="2"/>'
    )
    p.text(42, 284, "The scale orders scratch resistance.").text(
        554, 284, "Schematic cleavage faces."
    )
    p.band(
        "Do not infer heat resistance, cookware suitability or field identity from hardness."
    )
    return p


def toughness():
    p = Plate(
        "Z08-P24",
        "Distinguish a surface scratch from a fracture through the specimen",
        "In one section a shallow groove interrupts only the surface and stops above the bottom. In another a branched fracture runs through the depth and separates two pieces. These are different damage modes. No applied force, hardness value or structural capacity is inferred. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 275, "neutral", "Scratch • a surface groove").panel(
        453, 50, 423, 275, "neutral", "Fracture • separated pieces"
    )
    p.add(
        '<path d="M63 150h111l12 17 13 -17h190v82H63Z" fill="#c4b79f" stroke="#7e7769" stroke-width="3"/><path d="M495 151h127l-22 21 15 17 -36 45h-84Z" fill="#bac4b9" stroke="#727b70" stroke-width="3"/><path d="M638 151h169v83H595l36 -45 -15 -17Z" fill="#bac4b9" stroke="#727b70" stroke-width="3"/><path d="M632 189l32 5 14 21" fill="none" stroke="#73796c" stroke-width="2"/>'
    )
    p.text(43, 283, "Hardness concerns scratching.").text(
        472, 283, "Toughness concerns resistance to breakage.", "tiny"
    )
    p.band(
        "Neither observation gives a safe load. Do not pry or hammer with an unverified rock."
    )
    return p


def soil():
    p = Plate(
        "Z08-P27",
        "Recognize why a source area requires soil testing",
        "A plan view marks an older painted wall and its adjacent soil, a road edge and a separate area of unknown soil quality. Paint-chip and road symbols indicate places to investigate, not measured contamination. No part of the map is cleared by color, distance or lack of visible debris. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Site history and observation • no measured concentrations",
    )
    p.add(
        '<rect x="63" y="108" width="238" height="116" fill="#d4c5aa" stroke="#866e54" stroke-width="3"/><path d="M62 228h240" stroke="#9e896f" stroke-width="6"/><path d="M394 274l234 -174 46 62 -224 137Z" fill="#9a9d95" stroke="#70766c" stroke-width="2"/><path d="M420 280l229 -156" stroke="#dfdcc8" stroke-width="3" stroke-dasharray="13 8"/>'
    )
    for x, y in [(87, 241), (124, 236), (173, 244), (211, 237), (246, 245)]:
        p.add(f'<path d="M{x} {y}l7 -4 3 6 -8 2Z" fill="#b79579"/>')
    p.text(86, 168, "Older painted wall").text(77, 282, "Adjacent soil").text(
        681, 175, "Unsampled"
    ).text(681, 199, "ground").text(681, 233, "Status unknown", "tiny")
    p.band(
        "Use appropriate testing and local health guidance. Appearance cannot rule out lead."
    )
    return p


def ice_joint():
    p = Plate(
        "Z08-P48",
        "Follow water and ice within a natural rock joint",
        "Two enlarged sections show the same example joint. Water occupies part of the opening. In the later section ice is shown between the faces with opposing arrows toward the rock, illustrating one possible weathering process. The drawing predicts neither failure time nor safe approach. Conceptual, not to scale.",
    )
    for x, ice in [(24, False), (452, True)]:
        p.panel(
            x,
            50,
            420,
            275,
            "neutral",
            "Ice in the joint" if ice else "Water in an existing joint",
        )
        gap = 15 if ice else 6
        p.add(
            f'<path d="M{x+32} 135h140l19 34 -8 33 18 34H{x+32}Z" fill="#b8ac97" stroke="#786e5c" stroke-width="2"/><path d="M{x+172+gap} 135h211v101H{x+201+gap}l-18 -34 8 -33Z" fill="#b8ac97" stroke="#786e5c" stroke-width="2"/>'
        )
        p.add(
            f'<path d="M{x+187} 160h{gap}l4 9 -8 33 18 34h-{gap}l-18 -34 8 -33Z" fill="{("#c0e1e4" if ice else "#749fad")}" stroke="#729ba5"/>'
        )
        if ice:
            p.arrow(f"M{x+182} 194h-35", "ink", 2.5)
            p.arrow(f"M{x+211} 194h34", "ink", 2.5)
    p.text(41, 280, "Water enters a crack.").text(
        471, 280, "Ice can press against the rock faces."
    )
    p.band("Rockfall can occur without warning. Observe from outside the fall area.")
    return p


PLATES = (deposits, rind, mohs, toughness, soil, ice_joint)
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
