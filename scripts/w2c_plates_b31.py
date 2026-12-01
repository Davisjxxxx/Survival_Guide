"""Seasonal preparedness views and household supply separation."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def seasons():
    p = Plate(
        "Z15-P04",
        "Use the season to plan and current warnings to act",
        "Four small scenes show a rising river, summer lightning, an autumn supply check and a winter snowdrift. They illustrate recurring planning needs in the Upper Midwest. Hazard seasons overlap and local warnings govern the response. Conceptual, not to scale.",
    )
    for x, title in [(25, "Spring"), (241, "Summer"), (457, "Autumn"), (673, "Winter")]:
        p.panel(x, 48, 201, 278, "neutral", title)
    p.add(
        '<path d="M40 208l36 -58 34 28 28 -5 66 41v32H40Z" fill="#bbac8b" stroke="#817458" stroke-width="2"/>'
        '<path d="M42 211q27 -7 54 -2q24 4 48 0t60 1v35H42Z" fill="#a6cbd3" stroke="#658b93" stroke-width="2"/>'
        '<path d="M121 214v-65m-5 5h10m-10 14h10m-10 14h10m-10 14h10" stroke="#546d67" stroke-width="3"/>'
        '<path d="M268 165q-13 -20 9 -31q-3 -33 26 -32q22 -18 43 7q31 -7 41 18q27 3 22 26q-3 13 -20 13Z" fill="#9eaeaf" stroke="#606f71" stroke-width="2"/>'
        '<path d="M333 167l-22 39h15l-9 29 34 -48h-16l12 -20Z" fill="#d7b357" stroke="#897842" stroke-width="2"/>'
        '<path d="M475 215h144v28H475Z" fill="#c5b08d" stroke="#826f55"/>'
        '<rect x="498" y="140" width="94" height="75" rx="8" fill="#a6b899" stroke="#68795c" stroke-width="3"/>'
        '<path d="M520 140v-17q0 -7 10 -7h25q10 0 10 7v17m-66 21h92" fill="none" stroke="#657957" stroke-width="3"/>'
        '<path d="M690 229q27 -38 62 -26t56 -15q23 -16 47 -9v62H690Z" fill="#d6e3e2" stroke="#869c9c" stroke-width="2"/>'
        '<path d="M695 138h54q22 0 20 -12m-62 30h91q24 0 23 -13m-105 28h33" fill="none" stroke="#8ba7ac" stroke-width="3"/>'
    )
    for x, label in [
        (42, "River flooding"),
        (259, "Severe storms"),
        (471, "Refresh supplies"),
        (691, "Snow and wind"),
    ]:
        p.text(x, 284, label)
    p.band(
        "Follow local warnings year-round. Hazards can occur outside their usual season."
    )
    return p


def furnace():
    p = Plate(
        "Z13-P61",
        "Arrange seasonal heating inspections",
        "Two separate equipment views show a masonry chimney above a roof and a closed furnace cabinet. A service card records the appointment. These are inspection subjects for qualified professionals; no disassembly or installation is depicted. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Before the heating season • schedule qualified service",
    )
    p.add(
        '<path d="M58 245l96 -80 113 80" fill="#c4b295" stroke="#75664e" stroke-width="4"/>'
        '<path d="M192 191v-75h44v110Z" fill="#b89278" stroke="#7d6453" stroke-width="2"/>'
        '<path d="M186 116h56v-11h-56Z" fill="#a09c8e" stroke="#746f62" stroke-width="2"/>'
        '<path d="M193 140h42m-42 23h42m-42 23h42m-24 -69v23m12 1v22m-15 0v22" fill="none" stroke="#8d735f" stroke-width="2"/>'
        '<rect x="352" y="108" width="128" height="142" rx="3" fill="#bfccc4" stroke="#67766d" stroke-width="3"/>'
        '<path d="M360 174h112m-99 -45h85m-85 9h85m-85 9h85" stroke="#7e8e82" stroke-width="3"/>'
        '<circle cx="453" cy="199" r="4" fill="#647b6b"/>'
        '<rect x="574" y="117" width="240" height="128" rx="4" fill="#f3efdd" stroke="#807e66" stroke-width="2"/>'
        '<path d="M589 189h206m-206 34h206" stroke="#a6a48d" stroke-width="2"/>'
    )
    p.text(587, 144, "Service appointment").text(590, 179, "Date").text(
        590, 215, "Provider"
    )
    p.text(126, 281, "Chimney").text(348, 281, "Furnace cabinet")
    p.band(
        "Keep faulty equipment out of service. Refer suspected damage to the appropriate qualified trade."
    )
    return p


def well():
    p = Plate(
        "Z13-P62",
        "Inspect the well from outside and arrange water testing",
        "The well casing extends above the ground with a cap seated on top. A separate sample container and laboratory form represent instructions from an accredited lab. Visual inspection cannot determine whether water is safe to drink. Conceptual, not to scale.",
    )
    p.panel(25, 48, 410, 278, "neutral", "Inspect from outside").panel(
        448, 48, 427, 278, "neutral", "Arrange a laboratory test"
    )
    p.add(
        '<path d="M45 218q70 -2 150 -12t218 12v62H45Z" fill="#c6b08b" stroke="#897456" stroke-width="2"/>'
        '<path d="M204 139h54v141h-54Z" fill="#b7c6c2" stroke="#647971" stroke-width="3"/>'
        '<path d="M192 143v-14q37 -12 78 0v14Z" fill="#828f88" stroke="#58675f" stroke-width="3"/>'
        '<rect x="494" y="151" width="72" height="87" rx="8" fill="#d4e1dc" stroke="#729080" stroke-width="2"/>'
        '<rect x="488" y="138" width="82" height="17" rx="2" fill="#9cb2a1" stroke="#667e70" stroke-width="2"/>'
        '<rect x="506" y="178" width="49" height="35" fill="#f5f1dc"/>'
        '<rect x="616" y="113" width="206" height="141" fill="#efefdf" stroke="#858a73" stroke-width="2"/>'
        '<path d="M629 163h177m-177 39h177m-177 27h177" stroke="#a0a58d" stroke-width="2"/>'
    )
    p.text(52, 114, "Cap").lead((96, 117), (190, 133)).text(51, 183, "Casing").lead(
        (124, 179), (202, 175)
    )
    p.text(629, 146, "Lab instructions").text(631, 190, "Sample ID").text(
        473, 287, "Lab container"
    ).text(632, 287, "Lab directions")
    p.band(
        "Flooded well? Use another safe supply. Contact local health officials or a well contractor."
    )
    return p


def hygiene():
    p = Plate(
        "Z15-P59",
        "Keep drinking water away from wash water",
        "A capped narrow-mouth drinking-water jug sits on a clean shelf. A separate wash station holds a basin and soap. A closed waste container is clear of the drinking-water area. Labels and separate placement reduce accidental mixing. Conceptual, not to scale.",
    )
    p.panel(25, 48, 391, 277, "ok", "Drinking-water storage").panel(
        429, 48, 446, 277, "neutral", "Wash and waste area"
    )
    p.add(
        '<rect x="53" y="230" width="333" height="12" fill="#c1b496" stroke="#8a7b60"/>'
        '<path d="M117 230v-96l15 -17h38v-15h52v15h23l23 23v90Z" fill="#b8d3d4" stroke="#607f80" stroke-width="3"/>'
        '<rect x="169" y="96" width="55" height="14" fill="#75969a" stroke="#4e6e71" stroke-width="2"/>'
        '<rect x="129" y="155" width="125" height="50" fill="#f0f1df" stroke="#839489"/>'
        '<path d="M461 176h169l-21 53H484Z" fill="#c0cfcb" stroke="#657e75" stroke-width="3"/>'
        '<ellipse cx="546" cy="176" rx="85" ry="12" fill="#d6deda" stroke="#657e75" stroke-width="2"/>'
        '<rect x="642" y="163" width="34" height="64" rx="4" fill="#c9c39c" stroke="#79765b" stroke-width="2"/>'
        '<path d="M659 163v-17h17" fill="none" stroke="#76745f" stroke-width="4"/>'
        '<path d="M721 159h108l-12 88h-86Z" fill="#9aa99d" stroke="#607168" stroke-width="3"/>'
        '<path d="M713 157h123l-5 -10H719Z" fill="#889a8e" stroke="#607168" stroke-width="2"/>'
    )
    p.text(135, 185, "Drinking water", "tiny").text(
        70, 277, "Store capped and dated."
    ).text(478, 276, "Basin + soap").text(710, 277, "Lidded waste")
    p.band(
        "Wash hands with soap and safe water after handling waste and before handling food."
    )
    return p


def diet():
    p = Plate(
        "Z14-P74",
        "Separate emergency foods by household need",
        "Three separate storage areas hold sealed ready-to-feed infant formula, food with its original ingredient label, and a closed pet-food bag. Household labels help prevent mix-ups. They do not replace checking ingredients or the individual care plan. Conceptual, not to scale.",
    )
    for x, t in [
        (25, "Infant feeding"),
        (312, "Individual diet"),
        (599, "Pet supplies"),
    ]:
        p.panel(x, 48, 276, 278, "neutral", t)
    p.add(
        '<path d="M101 227v-68l14 -17v-19h51v19l16 17v68Z" fill="#e4dab8" stroke="#837a5b" stroke-width="3"/>'
        '<rect x="112" y="107" width="57" height="19" rx="3" fill="#94a99a" stroke="#627869" stroke-width="2"/>'
        '<rect x="108" y="166" width="68" height="38" fill="#f6f2df"/>'
        '<path d="M365 224v-95l15 -16h118l15 15v96Z" fill="#c4c19c" stroke="#787859" stroke-width="3"/>'
        '<path d="M366 129h146" stroke="#797a60" stroke-width="3"/>'
        '<rect x="378" y="151" width="121" height="49" fill="#f5f3df"/>'
        '<path d="M664 225l10 -103h119l13 103Z" fill="#ceb591" stroke="#826951" stroke-width="3"/>'
        '<path d="M674 131h120m-121 3l9 5h98" fill="none" stroke="#937a5d" stroke-width="2"/>'
    )
    p.text(120, 190, "RTF", "tiny").text(387, 180, "Ingredients", "tiny").text(
        691, 186, "Pet food"
    ).lines(58, 271, ["Ready-to-feed formula", "needs no mixing water."], "tiny").lines(
        333, 271, ["Verify the ingredient label", "for the intended person."], "tiny"
    ).lines(622, 271, ["Keep animal supplies", "separate and labeled."], "tiny")
    p.band(
        "Plan resupply early. Follow the individual care plan for a prescribed diet or formula."
    )
    return p


PLATES = [seasons, furnace, well, hygiene, diet]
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
        if args.write:
            target.write_text(p.svg())
