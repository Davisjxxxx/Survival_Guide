"""Water treatment, cookware and outdoor stove exclusion boundaries."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, ground

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#52685a", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def canister(p, x, y):
    path(p, f"M{x} {y}v-27q2 -18 24 -20v-6h20v6q24 3 25 20v27Z", "#b6baa5")
    path(p, f"M{x+3} {y-8}h63", "none", "#899788", 2)


def accelerants():
    p = Plate(
        "Z03-P20",
        "Keep flammable liquids and pressurized cans out of a campfire",
        "An unopened fuel bottle and an aerosol can are pictured in a storage area. Across a separate panel an empty fire ring contains no containers or refuse. No fire, vapor path, pouring action or distance is shown. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "Containers • keep out of fire").panel(
        451, 50, 425, 278, "neutral", "Permitted fire ring • empty"
    )
    path(p, "M81 239v-86q2 -15 27 -20v-14h31v14q28 8 29 22v84Z", "#b8a48a")
    path(p, "M107 119v-9h34v9Z", "#78867a")
    path(p, "M237 241v-89q0 -12 19 -14v-12h14v12q22 5 22 14v89Z", "#afbdad")
    p.text(77, 280, "Fuel bottle", "tiny")
    p.text(223, 280, "Aerosol can", "tiny")
    p.add(
        '<ellipse cx="669" cy="210" rx="144" ry="40" fill="#c1baa2" stroke="#7a7868" stroke-width="4"/><ellipse cx="669" cy="205" rx="113" ry="25" fill="#a09780" stroke="#7a7868" stroke-width="2"/>'
    )
    p.text(510, 285, "Never burn cans, liquids or rubbish.", "tiny")
    return p.band(
        "If fuel spills or fire permission is uncertain, move away from danger and use the no-fire plan."
    )


def fuels():
    p = Plate(
        "Z03-P28",
        "Recognize different stove and fuel systems",
        "A threaded gas canister, a separate liquid-fuel bottle with pump and an unlit solid-fuel tablet in its holder are shown separately. These represent different appliance families. The fuel containers and components are not interchangeable; no operating temperature or altitude is assigned. Conceptual, not to scale.",
    )
    for x, t in (
        (24, "Gas canister"),
        (310, "Liquid-fuel system"),
        (596, "Solid-fuel holder"),
    ):
        p.panel(x, 50, 277, 278, "neutral", t)
    canister(p, 116, 228)
    path(p, "M144 171v-15h14v15Z", "#8f9c89")
    path(p, "M379 236v-77q3 -14 24 -20v-14h29v14q21 4 23 20v77Z", "#ba9b83")
    path(p, "M403 125v-12h29v12Z M415 113V99h7v14Z M405 97h31v5h-31Z", "#809284")
    path(p, "M644 193l37 11h94l43 -15 -12 38 -147 2Z", "#a4b5a5")
    path(p, "M689 194l19 -12 44 2 16 11 -16 12 -43 0Z", "#d6c9a4")
    p.text(45, 289, "Check the cartridge model.", "tiny")
    p.text(331, 289, "Bottle and pump example", "tiny")
    p.text(617, 289, "Check appliance and rules.", "tiny")
    return p.band(
        "Confirm the exact fuel, product limits and current local order. Use outdoors only."
    )


def snow():
    p = Plate(
        "Z03-P35",
        "Recognize what winter snow can hide at a campfire site",
        "A snow cross section covers an existing fire ring shown in section beneath the surface. A second view shows an uneven melt depression above soil and buried organic litter. Neither snow nor a depression establishes a lawful, stable fire site. No ignition or platform construction is shown. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 278, "neutral", "Buried ring • section").panel(
        451, 50, 425, 278, "neutral", "Uneven melt • section"
    )
    for x in (49, 476):
        p.add(ground(x, 230, 371, 38))
    path(p, "M50 153q66 -8 154 -2t214 -1v80H50Z", "#e6edef", "#95a6a9", 2)
    path(p, "M111 231v-38h13v38Z M339 231v-38h13v38Z", "#9ca598")
    path(
        p,
        "M477 157q76 -12 123 28t101 -9q53 -29 145 -23v77H477Z",
        "#e7edf0",
        "#94a7a9",
        2,
    )
    path(p, "M543 227l27 -6 31 4m102 -2 24 -6 24 5", "none", "#947b59", 3)
    p.text(65, 296, "Snow can conceal the required ring.", "tiny")
    p.text(476, 296, "Melt exposes an irregular surface.", "tiny")
    return p.band(
        "If a permitted site cannot be identified or kept safe, choose the no-fire plan."
    )


def leak():
    p = Plate(
        "Z03-P38",
        "Withdraw a leaking or malfunctioning stove",
        "A cold stove and cartridge are shown as separate parts. A close view shows a seal with a missing segment beside an intact reference seal. A damaged seal or suspected leak is a reason to keep the appliance out of service. There is no flame test, ignition sequence or jet repair. Conceptual, not to scale.",
    )
    p.panel(24, 50, 412, 278, "neutral", "Unlit components").panel(
        450, 50, 426, 278, "bad", "Seal inspection • enlarged"
    )
    canister(p, 69, 239)
    path(p, "M224 199l44 -14 43 13 -19 9h-49Z", "#afb7a6")
    path(p, "M251 206v23h25v-23Z", "#96a79b")
    path(p, "M227 198l-20 -36 M269 185l4 -37 M306 197l26 -32", "none", "#788b7c", 5)
    p.add(
        '<circle cx="563" cy="183" r="37" fill="none" stroke="#6b7d70" stroke-width="12"/><path d="M763 153A37 37 0 1 0 778 172" fill="none" stroke="#747f6d" stroke-width="12"/>'
    )
    p.text(526, 258, "Intact", "tiny")
    p.text(701, 258, "Damaged", "tiny")
    return p.band(
        "If you suspect a leak, do not light or use the stove. Withdraw and follow the product warning."
    )


def flush():
    p = Plate(
        "Z04-P38",
        "Read the direction of backwashing on a compatible cartridge",
        "A simplified Sawyer Squeeze cartridge is shown twice with the feed side at left and the drinking outlet at right. Normal flow goes left to right. In the maintenance view a clean-water syringe at the outlet drives water in the reverse direction. Appearance or restored flow cannot verify filter integrity. Conceptual, not to scale.",
    )
    for x, t in ((24, "Normal flow"), (451, "Model-specific backwash")):
        p.panel(x, 50, 414, 278, "neutral", t)
        path(
            p,
            f"M{x+51} 172h33l18 -19h112l19 18h31v28h-31l-18 20H{x+103}l-19 -19h-33Z",
            "#b0c6b8",
        )
        for j in range(5):
            path(p, f"M{x+105} {169+j*8}h103", "none", "#8aab98", 2)
    p.arrow("M78 247h206", "flow", 3)
    p.arrow("M712 247H507", "reverse", 3)
    path(p, "M716 179h27v-8h63v27h-63v-7h-27Z", "#d4e2dd")
    path(p, "M806 184h30m0 -10v21", "none", "#7d958b", 4)
    p.text(63, 287, "Feed side → drinking outlet", "tiny")
    p.text(483, 287, "Clean water enters the outlet.", "tiny")
    return p.band(
        "Follow the exact filter instructions. Replace a wetted Sawyer filter if freezing is suspected."
    )


def cookpot():
    p = Plate(
        "Z04-P47",
        "Check that a permitted pot sits securely on the stove supports",
        "An open cooking pot rests on two visible stove support tips in side view. A top-view inset shows three support contact points within the circular pot base. A sealed bottle is shown separately as an excluded vessel. No stove is lit and no universal pot dimension is supplied. Conceptual, not to scale.",
    )
    p.panel(24, 50, 445, 278, "neutral", "Cooking pot • support contact").panel(
        482, 50, 394, 278, "bad", "Excluded container"
    )
    path(p, "M62 125h191l-8 61H72Z", "#bec9c0")
    path(p, "M253 140h49v10h-50Z", "#a7b4aa")
    path(p, "M89 188l28 23h67l40 -23m-80 24v30h22v-30", "none", "#708477", 6)
    p.add(
        '<circle cx="367" cy="197" r="51" fill="#dedfcd" stroke="#748678" stroke-width="3"/>'
    )
    for x, y in ((367, 165), (339, 215), (395, 215)):
        p.add(f'<circle cx="{x}" cy="{y}" r="5" fill="#4e6456"/>')
    path(p, "M615 238v-85q3 -14 25 -22v-16h44v16q27 8 28 24v83Z", "#b8c1b2")
    path(p, "M637 113h51v15h-51Z", "#899984")
    p.text(526, 282, "Sealed bottle • do not heat", "tiny")
    p.text(60, 284, "Check the actual pot and supports.", "tiny")
    return p.band(
        "Use compatible cookware on a stable outdoor stove. Keep enclosed spaces free of combustion."
    )


def tube():
    p = Plate(
        "Z04-P48",
        "Locate exposed parts of a winter hydration system",
        "A reservoir sits inside a pack outline. A delivery tube passes through an insulating sleeve but its mouthpiece remains exposed. Beside it is a closed backup bottle. The diagram distinguishes parts that can freeze without specifying a temperature, carry orientation or guaranteed time. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Reservoir, insulated tube and backup bottle")
    path(p, "M73 248q-6 -112 20 -135 67 -30 127 4 28 40 15 131Z", "#b0b99e")
    path(p, "M103 218v-75q49 -17 94 0v74q-48 14 -94 1Z", "#aac8ce")
    path(p, "M174 222q50 9 61 -44t96 -39q55 6 72 52", "none", "#779cac", 9)
    path(p, "M233 180q11 -56 93 -43 37 3 54 28", "none", "#8b9280", 16)
    path(p, "M394 178l23 30 14 -9 -22 -32Z", "#9fae9f")
    path(p, "M641 241v-81q2 -13 22 -23v-18h54v17q23 9 26 25v80Z", "#c1cdbc")
    path(p, "M660 115h61v15h-61Z", "#85968a")
    p.text(63, 286, "Reservoir inside pack", "tiny")
    p.text(314, 261, "Exposed mouthpiece", "tiny")
    p.lead((399, 241), (411, 212))
    p.text(610, 288, "Independent backup", "tiny")
    return p.band(
        "Insulation delays heat loss. Check that water can be dispensed and keep leaks away from bedding."
    )


def failures():
    p = Plate(
        "Z04-P52",
        "Recognize three incomplete water-treatment states",
        "Three independent examples show a cracked filter housing, an unreadable reagent label, and a UV unit with an incomplete cycle at a water container. These are reasons to isolate the batch. Neither flow, odor nor a lit display by itself proves successful treatment. Conceptual, not to scale.",
    )
    for x, t in ((24, "Filter housing"), (310, "Reagent label"), (596, "UV cycle")):
        p.panel(x, 50, 277, 278, "neutral", t)
    path(p, "M77 151h155v70H77Z M64 172h13v27H64Z M232 172h18v26h-18Z", "#b1c6b7")
    path(p, "M167 152l-9 20 17 12 -12 21", "none", "#845f4c", 3)
    path(p, "M390 237v-63q3 -15 20 -20v-24h54v24q22 7 22 24v59Z", "#b9c3ad")
    path(p, "M389 179h97v36h-97Z", "#e4d8bc")
    path(p, "M405 193l13 2m14 -1 8 2m15 -1 14 1", "none", "#b4a990", 3)
    path(p, "M665 185l5 55h103l7 -55", "none", "#819b95", 4)
    path(p, "M669 207h106v31H671Z", "#bad3d5", "#9fbdbd", 1)
    path(p, "M699 127h44v59h-44Z", "#a0afa1")
    path(p, "M711 185v39h19v-39Z", "#cad7c9")
    p.text(721, 164, "×", "small", "middle")
    p.text(45, 285, "Crack or suspected freeze", "tiny")
    p.text(332, 285, "Instructions unreadable", "tiny")
    p.text(614, 285, "Completion unconfirmed", "tiny")
    return p.band(
        "Hold the batch. If toxic chemicals are suspected, use an independent safe supply."
    )


PLATES = (accelerants, fuels, snow, leak, flush, cookpot, tube, failures)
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
