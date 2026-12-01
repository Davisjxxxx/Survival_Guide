"""Geological structures, material uncertainty and non-contact observation."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def texture():
    p = Plate(
        "Z08-P13",
        "Compare three metamorphic textures",
        "Three enlarged teaching windows show aligned fine cleavage traces, alternating mineral bands, and interlocking grains without a preferred alignment. They illustrate slate, gneiss and quartzite textures respectively and are not identifications of field samples. Conceptual, not to scale.",
    )
    for x, t in [
        (24, "Slate • cleavage"),
        (311, "Gneiss • bands"),
        (598, "Quartzite • grains"),
    ]:
        p.panel(x, 50, 278, 275, "neutral", t)
        p.add(
            f'<rect x="{x+22}" y="122" width="230" height="130" fill="#c9c3a9" stroke="#838472" stroke-width="2"/>'
        )
    for j in range(8):
        p.add(f'<path d="M48 {139+j*15}l227 -16" stroke="#727b72" stroke-width="3"/>')
    for j in range(5):
        p.add(
            f'<path d="M334 {140+j*23}q49 -19 105 -5t124 -2" stroke="#8b8872" stroke-width="10" fill="none"/>'
        )
    # Shared boundaries depict a non-foliated mosaic of recrystallized grains.
    for points in (
        "644.4,212.1 630.7,237.6 620.0,246.6 620.0,195.0 627.5,196.7",
        "850.0,144.8 850.0,184.6 813.6,183.9 796.3,166.0 803.2,152.7",
        "735.2,166.3 733.1,198.2 727.3,195.6 694.6,159.9 706.0,155.8 732.7,160.6",
        "701.7,200.4 727.3,195.6 733.1,198.2 737.1,202.2 700.1,227.3 692.1,226.3",
        "747.7,122.0 803.3,122.0 803.2,152.7 796.3,166.0 793.3,166.4 763.8,149.3 748.4,124.3",
        "651.4,122.0 680.8,122.0 678.2,153.8 663.8,156.3 623.6,141.2",
        "620.0,122.0 651.4,122.0 623.6,141.2 620.0,140.5",
        "737.1,202.2 733.1,198.2 735.2,166.3 754.8,161.3 748.2,207.7",
        "741.6,122.0 747.7,122.0 748.4,124.3 732.7,160.6 706.0,155.8",
        "665.8,252.0 646.2,252.0 642.4,246.0 657.1,231.9",
        "630.7,237.6 644.4,212.1 651.8,213.8 657.1,231.9 642.4,246.0",
        "646.2,252.0 620.0,252.0 620.0,246.6 630.7,237.6 642.4,246.0",
        "748.4,124.3 763.8,149.3 754.8,161.3 735.2,166.3 732.7,160.6",
        "799.6,252.0 740.7,252.0 752.7,213.1 800.1,229.7",
        "627.5,196.7 620.0,195.0 620.0,140.5 623.6,141.2 663.8,156.3",
        "680.8,122.0 741.6,122.0 706.0,155.8 694.6,159.9 681.1,156.9 678.2,153.8",
        "748.2,207.7 754.8,161.3 763.8,149.3 793.3,166.4 751.5,210.1",
        "694.6,159.9 727.3,195.6 701.7,200.4 678.4,191.7 681.1,156.9",
        "720.8,252.0 680.8,252.0 690.7,226.5 692.1,226.3 700.1,227.3",
        "796.3,166.0 813.6,183.9 804.9,226.2 800.1,229.7 752.7,213.1 751.5,210.1 793.3,166.4",
        "651.8,213.8 644.4,212.1 627.5,196.7 663.8,156.3 678.2,153.8 681.1,156.9 678.4,191.7 668.3,208.6",
        "850.0,212.8 850.0,252.0 846.5,252.0 818.0,227.1",
        "803.3,122.0 850.0,122.0 850.0,144.8 803.2,152.7",
        "701.7,200.4 692.1,226.3 690.7,226.5 668.3,208.6 678.4,191.7",
        "850.0,184.6 850.0,212.8 818.0,227.1 804.9,226.2 813.6,183.9",
        "680.8,252.0 665.8,252.0 657.1,231.9 651.8,213.8 668.3,208.6 690.7,226.5",
        "846.5,252.0 799.6,252.0 800.1,229.7 804.9,226.2 818.0,227.1",
        "740.7,252.0 720.8,252.0 700.1,227.3 737.1,202.2 748.2,207.7 751.5,210.1 752.7,213.1",
    ):
        p.add(
            f'<polygon points="{points}" fill="#ccc9b2" stroke="#909780" stroke-width="1.6"/>'
        )
    p.text(52, 280, "Fine, aligned planes", "tiny")
    p.text(335, 280, "Alternating light and dark", "tiny")
    p.text(619, 280, "Non-foliated example", "tiny")
    return p.band(
        "Observe from safe ground. Do not break, scratch or disturb suspect fibrous material."
    )


def mine():
    p = Plate(
        "Z08-P21",
        "Observe mineralized mine waste without contact",
        "A section shows runoff leaving a pile of mine waste and reaching a channel with a surface deposit. A directional arrow follows the downhill path. The deposit is a constructed example, and its appearance gives no metal identification, concentration or safe-water finding. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Mine-waste setting • possible pathway")
    p.add(
        '<path d="M62 233l64 -82 60 -23 77 32 103 63 135 24 150 9H62Z" fill="#ada78f" stroke="#837963" stroke-width="3"/><path d="M64 253l281 -25 146 20 122 6 84 -9 137 -5v46H65Z" fill="#c8b990" stroke="#98886b" stroke-width="2"/><path d="M407 240q85 14 126 19t140 -3l132 -8v18q-95 7 -163 10t-114 -5Z" fill="#a9c4c7" stroke="#839d9c"/><path d="M532 271q57 9 112 2l-9 6 -69 2Z" fill="#a17d58"/>'
    )
    p.arrow("M277 183Q335 222 411 237", "flow", 3)
    p.text(107, 110, "Mine waste", "tiny")
    p.text(532, 165, "Deposit in channel", "small")
    p.lead((608, 175), (608, 265))
    return p.band(
        "Do not sample, heat, grind or use suspect material or drainage for food or water."
    )


def grains():
    p = Plate(
        "Z08-P23",
        "Distinguish sandstone grain and cement from a manufactured abrasive",
        "A magnified sandstone window shows rounded grains separated by cement. Beside it is a flat manufactured abrasive block with an identifying product label. The natural rock has no assigned tool grit or performance rating. No abrasion is demonstrated. Conceptual, not to scale.",
    )
    p.panel(24, 50, 413, 275, "neutral", "Sandstone • grain and cement").panel(
        451, 50, 425, 275, "neutral", "Manufactured abrasive"
    )
    p.add(
        '<rect x="66" y="124" width="242" height="125" fill="#b2ab91" stroke="#8b8065" stroke-width="2"/>'
    )
    for j in range(4):
        for i in range(7):
            x = 84 + i * 32 + (j % 2) * 5
            y = 141 + j * 29
            p.add(
                f'<ellipse cx="{x}" cy="{y}" rx="{12+i%3}" ry="11" fill="#d9c6a2" stroke="#9d8966" stroke-width="2"/>'
            )
    p.text(72, 279, "Enlarged texture", "tiny")
    p.add(
        '<path d="M509 163l79 -33 224 13 -66 46Z" fill="#aeb5a4" stroke="#747e6d" stroke-width="2"/><path d="M509 163l237 26v44l-237 -30Z" fill="#9ca594" stroke="#747e6d" stroke-width="2"/><path d="M746 189l66 -46v47l-66 43Z" fill="#879581" stroke="#727d6d" stroke-width="2"/><rect x="537" y="180" width="94" height="18" fill="#e4dbc1"/>'
    )
    p.text(583, 194, "Product ID", "tiny", "middle")
    p.text(495, 277, "Use its own instructions.", "tiny")
    return p.band(
        "Avoid creating rock dust. Appearance alone cannot assign an abrasive grade."
    )


def clay():
    p = Plate(
        "Z08-P28",
        "Check food-contact and heating suitability separately",
        "An unverified clay bowl stands beside a labeled manufactured cooking vessel with a handle. The bowl has no documented food-contact or heat suitability; the second vessel requires instructions covering both the food use and heat source. Neither vessel is being heated. Conceptual, not to scale.",
    )
    p.panel(24, 50, 410, 275, "neutral", "Unknown clay vessel").panel(
        450, 50, 426, 275, "neutral", "Identified cooking vessel"
    )
    p.add(
        '<path d="M89 166q13 89 139 89 104 -8 129 -89Z" fill="#b89375" stroke="#81654e" stroke-width="3"/><ellipse cx="223" cy="166" rx="134" ry="22" fill="#c9a78b" stroke="#81654e" stroke-width="3"/><ellipse cx="223" cy="168" rx="112" ry="12" fill="#a28269"/>'
    )
    p.add(
        '<path d="M501 158h230v76q-83 30 -222 0Z" fill="#b9c5bf" stroke="#71827b" stroke-width="3"/><ellipse cx="616" cy="158" rx="116" ry="16" fill="#d2d9cf" stroke="#71827b" stroke-width="3"/><path d="M731 183l92 -13" stroke="#6c786c" stroke-width="12"/>'
    )
    p.text(62, 282, "Leave out of food and heat service.", "tiny")
    p.text(475, 282, "Check intended use and heat source.", "tiny")
    return p.band(
        "Surface appearance cannot establish that a clay vessel is safe for cooking or drinking water."
    )


def ash():
    p = Plate(
        "Z08-P30",
        "Separate fire residues from a rated water-treatment product",
        "Loose charcoal pieces and ash lie in a shallow tray. Across a gap a manufactured filter cartridge stands beside a label listing rated contaminants and replacement conditions. No arrow leads from the residue tray to drinking water. Conceptual, not to scale.",
    )
    p.panel(24, 50, 408, 275, "neutral", "Fire residue").panel(
        450, 50, 426, 275, "neutral", "Identified filter cartridge"
    )
    p.add(
        '<path d="M59 219h333l-18 35H78Z" fill="#bab5a4" stroke="#837e70" stroke-width="3"/><path d="M88 214l36 -33 38 11 19 26Z M167 216l15 -21 32 -10 24 30Z" fill="#686b60" stroke="#484c46" stroke-width="3"/><path d="M242 217q32 -24 51 -14 28 -27 72 14Z" fill="#aba99c" stroke="#8d8b80"/>'
    )
    p.add(
        '<path d="M488 142h60v12h12v78h-84v-78h12Z" fill="#adbcb2" stroke="#708479" stroke-width="3"/><path d="M605 129h234v129H605Z" fill="#e6ddc5" stroke="#9c917b" stroke-width="2"/>'
    )
    p.lines(
        622,
        159,
        ["Product model", "Contaminants listed", "Replacement conditions"],
        "tiny",
        35,
    )
    return p.band(
        "Use the rated treatment. Choose another supply if fuel or toxic chemicals are suspected."
    )


def void():
    p = Plate(
        "Z08-P32",
        "Recognize concealed loss of support under a bank or karst surface",
        "A section beneath a karst surface shows a cavity below overlying soil. A separate stream bank projects above an eroded recess at its edge. Both can conceal a lack of support from a surface observer. No failure time or safe setback can be inferred. Conceptual, not to scale.",
    )
    p.panel(24, 50, 412, 275, "neutral", "Karst • cavity under cover").panel(
        449, 50, 427, 275, "neutral", "Stream • eroded bank"
    )
    p.add(
        '<path d="M59 141h339v134H59Z" fill="#c1af92" stroke="#8a7b66" stroke-width="2"/><path d="M59 185q112 -8 170 1t169 -1v90H59Z" fill="#a3a493"/><path d="M149 229q4 -37 38 -39 34 -48 68 -15 11 18 29 23 31 15 22 40l-157 -1Z" fill="#f2f0df" stroke="#827e6b" stroke-width="3"/><path d="M482 148h239l-11 22 -80 19 -28 44 70 38H482Z" fill="#beab87" stroke="#86785f" stroke-width="3"/><path d="M628 204q60 -8 103 1t103 -2v70H671l-67 -40Z" fill="#add0d2" stroke="#83a5a8"/>'
    )
    p.text(62, 301, "Ground surface can hide a void.", "tiny")
    p.text(479, 301, "Grass or soil can overhang water.", "tiny")
    return p.band(
        "Stay away from uncertain edges or moving slopes. Follow closures and report new movement."
    )


def fracture():
    p = Plate(
        "Z08-P51",
        "Recognize an exposed sharp edge without making a new fracture",
        "A pre-existing angular glassy fragment has a curved fracture surface. A side view shows its thin projecting edge. The detached fragment is observed in place; the plate gives no impact point, striking direction or handling procedure. Conceptual, not to scale.",
    )
    p.panel(24, 50, 412, 275, "neutral", "Existing broken surface").panel(
        451, 50, 425, 275, "neutral", "Edge profile • enlarged"
    )
    p.add(
        '<path d="M87 234l54 -91 119 -29 104 74 -67 54Z" fill="#86968f" stroke="#53675e" stroke-width="3"/><path d="M113 218q39 -66 106 -69m-74 75q37 -52 89 -61m-42 60q27 -39 61 -44" fill="none" stroke="#b4c3b8" stroke-width="4"/><path d="M489 189q119 -36 186 -17l108 40 -118 8Z" fill="#96a398" stroke="#5d7063" stroke-width="3"/>'
    )
    p.text(630, 127, "Thin projecting edge", "small")
    p.lead((764, 137), (777, 199))
    return p.band(
        "Keep hands and bystanders clear. Do not strike or break a sample to identify it."
    )


PLATES = (texture, mine, grains, clay, ash, void, fracture)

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
