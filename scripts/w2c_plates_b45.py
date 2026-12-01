"""Separate safe water supply, collection hazards and model-specific freeze limits."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, person
from w2c_plates_b37 import sealed
from w2c_plates_b38 import whistle

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def reserve():
    p = Plate(
        "Z04-P21",
        "Plan a carried reserve independently of an uncertain refill",
        "Two sealed containers represent carried potable water and a note calls for recording capacity and reserve. On a separate route sketch a seasonal creek crosses the intended route beyond a known checkpoint. The creek label calls for verification. The drawing gives no prescribed field drinking volume. Conceptual, not to scale.",
    )
    p.panel(24, 50, 390, 275, "neutral", "Carried supply").panel(
        430, 50, 446, 275, "neutral", "Route plan • example"
    )
    sealed(p, 68, 126, 108)
    sealed(p, 170, 161, 72)
    p.text(58, 276, "Record capacity and delay reserve.", "tiny")
    p.add(
        '<path d="M729 109q-34 47 0 74t-12 104" fill="none" stroke="#8ab2bd" stroke-width="9"/><path d="M470 241l98 -43 57 12 86 -47 94 11" fill="none" stroke="#7b705b" stroke-width="4" stroke-dasharray="8 5"/><circle cx="566" cy="198" r="7" fill="#e8eee3" stroke="#587460" stroke-width="3"/>'
    )
    p.text(450, 280, "Known checkpoint", "tiny")
    p.lead((551, 260), (566, 210))
    p.text(458, 127, "Seasonal water • verify first", "tiny")
    p.lead((656, 131), (702, 154))
    return p.band(
        "Keep the return reserve. A mapped stream alone cannot establish a potable refill."
    )


def snow():
    p = Plate(
        "Z04-P28",
        "Compare the mass of ice in equal volumes of loose snow and solid ice",
        "Two identical sampling volumes are shown as cutaways. Many air gaps separate loose snow grains in the first; an intact block nearly fills the second. The example compares water yield for this material, without specifying fuel use, purity or an approved ice-access route. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Equal sample volumes • pore spaces enlarged")
    for x in (113, 538):
        p.add(
            f'<rect x="{x}" y="121" width="218" height="122" fill="#f2f1e4" stroke="#6c817b" stroke-width="3"/>'
        )
    for j in range(4):
        for i in range(7):
            x = 129 + i * 30 + (j % 2) * 5
            y = 137 + j * 29
            p.add(
                f'<path d="M{x-9} {y}l5 -8 10 1 4 7 -5 9 -10 -1Z" fill="#d3e5e6" stroke="#91a9a7" stroke-width="1.5"/>'
            )
    p.add(
        '<path d="M542 125h210v114H542Z" fill="#a9cbd0" stroke="#7a9fa4"/><path d="M559 202l47 -58m68 73 52 -67" fill="none" stroke="#c2dedf" stroke-width="3"/>'
    )
    p.text(218, 282, "Loose dry snow with air gaps", "small", "middle")
    p.text(655, 282, "Dense ice block", "small", "middle")
    return p.band(
        "Use a safe land-based source. Treat meltwater and reject suspected chemical contamination."
    )


def freeze():
    p = Plate(
        "Z04-P30",
        "Take a used filter out of service after suspected freezing",
        "An intact-looking squeeze filter is shown next to a separate service tag recording prior use, suspected freezing and replacement. A sealed water container represents an independent safe supply. External appearance cannot reveal whether the filter was damaged inside. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "Used Sawyer squeeze filter • suspected freeze"
    )
    p.add(
        '<path d="M83 179h45v-13h35v-8h166v9h29v12h30v30h-30v12h-29v8H163v-8h-35v-12H83Z" fill="#a7b5ac" stroke="#566d63" stroke-width="3"/>'
    )
    for x in (89, 95, 101, 107, 113, 361, 368, 375, 382):
        p.add(f'<path d="M{x} 181v26" stroke="#708077" stroke-width="2"/>')
    p.add(
        '<path d="M425 141l21 -20h186v132H425Z" fill="#e2d3af" stroke="#8d8066" stroke-width="2"/><circle cx="443" cy="139" r="4" fill="#f7f5e9"/>'
    )
    p.lines(
        451, 166, ["Previously used", "Freeze suspected", "Replace filter"], "tiny", 30
    )
    sealed(p, 709, 136, 102)
    p.text(172, 273, "Exterior can look sound", "tiny", "middle")
    p.text(747, 277, "Safe supply", "tiny", "middle")
    return p.band(
        "Follow the exact model instructions. Do not use flow or appearance to clear a suspect filter."
    )


def banks():
    p = Plate(
        "Z04-P31",
        "Recognize an unsupported bank edge before approaching water",
        "A section through a stream shows a projecting bank lip and a recess eroded beneath it. Water occupies the recess. A person remains on inland ground, away from the overhang. No safe setback, standing place on the lip or collection reach is specified. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Stream bank • section through an undercut")
    p.add(
        '<path d="M55 190h455l-7 20 -93 17 -21 39 66 23H55Z" fill="#c8b28b" stroke="#8d775b" stroke-width="3"/><path d="M409 236q41 -9 77 0t79 0 73 0 74 0 121 0v54H457l-63 -25Z" fill="#a6c6cb" stroke="#759ea7" stroke-width="2"/>',
        person(147, 190, 64),
    )
    p.text(589, 149, "Projecting lip", "small")
    p.lead((579, 149), (539, 163), (504, 188))
    p.text(595, 200, "Eroded recess", "small")
    p.lead((583, 197), (535, 214), (448, 226))
    return p.band(
        "Abandon unsafe access. A second person or a container on a cord cannot make a weak edge sound."
    )


def shore():
    p = Plate(
        "Z06-P02",
        "Remain ashore when lake ice and access are uncertain",
        "A shore cross-section shows an observer standing on solid land, with open water below an uneven sheet of lake ice. Snow partly covers the ice surface and conceals changes in thickness. No hole, test route or approved thickness is marked. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Winter shore • no ice access in this example")
    p.add(
        '<path d="M58 197h210l80 41 58 39H58Z" fill="#c0ad8b" stroke="#887a61" stroke-width="3"/><path d="M298 212h530v74H394l-46 -48Z" fill="#9cbfc7"/><path d="M378 191q64 -4 133 -2t145 -2 169 -3v30q-76 19 -135 9t-135 6 -177 -13Z" fill="#d4e7e6" stroke="#819f9e" stroke-width="2"/><path d="M414 188q21 -18 47 -8t59 -4 73 4 57 -2 73 -6l6 13Z" fill="#eff2e7" stroke="#a8b4a8" stroke-width="2"/>',
        person(163, 197, 67),
    )
    p.text(86, 279, "Stable land", "tiny")
    p.text(636, 147, "Variable lake ice", "small")
    p.lead((635, 153), (609, 189))
    return p.band(
        "Stay ashore and protect warmth. Do not attempt an improvised ice hole."
    )


def water_weather():
    p = Plate(
        "Z06-P20",
        "Separate cold-water flotation from lightning shelter",
        "A life jacket has two front panels, a neck opening and two fastened straps. A separate shoreline view shows a substantial enclosed building set inland. Wearing flotation addresses immersion; it does not shelter an angler from lightning. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 407, 275, "neutral", "Afloat • wear properly fitted flotation"
    ).panel(450, 50, 426, 275, "neutral", "Thunder • seek enclosed shelter")
    p.add(
        '<path d="M133 141l41 -26q36 61 72 0l43 27 20 53 -22 19 -1 54h-157l-5 -58 -23 -19Z" fill="#d3b58c" stroke="#7f7159" stroke-width="3"/><path d="M211 159v109" stroke="#746653" stroke-width="3"/>'
    )
    for y in (209, 237):
        p.add(
            f'<path d="M129 {y}h160" stroke="#566760" stroke-width="8"/><rect x="202" y="{y-7}" width="19" height="14" rx="2" fill="#9ca99d" stroke="#44554d" stroke-width="2"/>'
        )
    p.add(
        '<path d="M478 254h365" stroke="#968362" stroke-width="5"/><path d="M478 258q31 -14 56 0t41 4l-8 17h-89Z" fill="#9bbfc7"/><path d="M653 174l74 -48 75 48v77H653Z" fill="#d9cfb2" stroke="#847a65" stroke-width="3"/><path d="M640 179l87 -62 87 62" fill="none" stroke="#776c56" stroke-width="7"/><path d="M710 251v-48h29v48" fill="#9d9175" stroke="#73694f"/>'
    )
    return p.band(
        "Leave exposed water early. A beach, open pavilion or tree provides no lightning shelter."
    )


def priorities():
    p = Plate(
        "Z06-P01",
        "Keep emergency supplies and signaling on stable land",
        "A folded insulating layer, a sealed water container and a whistle are on the land side of a shore plan. A rod lies unused beside the supplies. No route onto the water is shown and no fish harvest is assumed. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Shore refuge • equipment available now")
    p.add(
        '<path d="M49 102h609q42 51 4 88t7 105H49Z" fill="#e3ddc4"/><path d="M659 102h188v193H669q-45 -68 -7 -105t-3 -88Z" fill="#c0d6d9"/><path d="M78 193l38 -38 126 8 -34 39Z M78 196l126 11 37 -40v18l-37 39 -126 -13Z" fill="#adb5a2" stroke="#6b7b61" stroke-width="2"/>'
    )
    sealed(p, 293, 141, 87)
    whistle(p, 416, 171)
    p.add(
        '<path d="M83 247l461 0" fill="none" stroke="#736b58" stroke-width="7"/><path d="M82 247h82" stroke="#666453" stroke-width="14"/>'
    )
    p.text(84, 278, "Rod put away", "tiny")
    p.text(699, 204, "Water", "small")
    return p.band(
        "If warmth, safe water, a safe position or signaling is at risk, set fishing aside."
    )


def freeboard():
    p = Plate(
        "Z06-P36",
        "Compare freeboard on the same hull with different loads",
        "Two cutaway side views show the same small-boat hull on level water. The more heavily loaded hull sits lower so the vertical distance from the waterline to the gunwale is smaller. No load mass, rated capacity or approved sea state is given. Conceptual, not to scale.",
    )
    for x, title, sink in [
        (24, "Same hull • lighter load", 0),
        (457, "Same hull • heavier load", 30),
    ]:
        p.panel(x, 50, 418, 275, "neutral", title)
        p.add(
            f'<rect x="{x+20}" y="220" width="375" height="61" fill="#bed5d9"/><path d="M{x+55} {164+sink}h286l-40 79h-209Z" fill="#a7b1a6" stroke="#63736a" stroke-width="3"/><path d="M{x+55} {164+sink}h286" stroke="#54695c" stroke-width="6"/>'
        )
        for off in [130] if not sink else [106, 164, 222]:
            p.add(
                f'<rect x="{x+off}" y="{173+sink}" width="49" height="21" fill="#c4b58f" stroke="#8d7c5e" stroke-width="2"/>'
            )
        p.add(
            f'<path d="M{x+25} 220h365" stroke="#56818d" stroke-width="3"/><path d="M{x+357} {164+sink}v{56-sink}m-7 0h14m-14 {-56+sink}h14" fill="none" stroke="#425c53" stroke-width="2"/>'
        )
    return p.band(
        "Check the actual capacity limits, weather and flotation before launching. Stay ashore if uncertain."
    )


PLATES = (reserve, snow, freeze, banks, shore, water_weather, priorities, freeboard)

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
