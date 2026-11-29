"""Shelter decisions shown as plans, sections and side views of real equipment."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, person, cross
from w2c_plates_b35 import lamp

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def tent(p, x, y, w, h):
    p.add(
        f'<g transform="translate({x} {y}) scale({w/120} {h/80})"><path d="M0 80Q16 13 64 1q41 10 56 79Z" fill="#abb99c" stroke="#4d6a56" stroke-width="3"/><path d="M57 80q1 -52 9 -65 24 27 28 65Z" fill="#e9e5c9" stroke="#566d57" stroke-width="2"/><path d="M13 76Q22 31 51 17" fill="none" stroke="#788d75" stroke-width="2"/></g>'
    )


def building(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M0 45 73 0l75 45Z" fill="#a98b69" stroke="#625744" stroke-width="3"/><path d="M10 46h128v74H10Z" fill="#d1c5a7" stroke="#6e6852" stroke-width="3"/><rect x="68" y="69" width="26" height="50" fill="#8b9985" stroke="#596459"/><rect x="25" y="60" width="26" height="26" fill="#d7e6df" stroke="#617268"/></g>'
    )


def car(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M0 44l19 -12 27 -30h57l25 29 24 9 3 23H0Z" fill="#9daea4" stroke="#40564c" stroke-width="3"/><path d="M34 32 51 9h22v23Zm47 0V9h18l19 23Z" fill="#dae7df" stroke="#536c61"/><circle cx="30" cy="62" r="12" fill="#4c584f"/><circle cx="124" cy="62" r="12" fill="#4c584f"/></g>'
    )


def class_limits():
    p = Plate(
        "Z02-P13",
        "Match the shelter to conditions and the people using it",
        "An open tarp and a tent show the difference between overhead cover and an enclosed sleep space. A plan of the tent includes two sleeping positions and a clear door opening. The footprint is an example only. Neither shape certifies storm performance or accessibility. Conceptual, not to scale.",
    )
    p.panel(24, 50, 419, 275, "neutral", "Overhead cover and enclosure").panel(
        453, 50, 422, 275, "neutral", "Check the actual usable space"
    )
    p.add(
        '<path d="M50 179l74 -43 69 37 -75 -10Z" fill="#b6b497" stroke="#646e58" stroke-width="3"/><path d="M55 178v52m134 -57v57" fill="none" stroke="#78664b" stroke-width="3"/>'
    )
    tent(p, 239, 143, 163, 90)
    p.text(61, 277, "Open tarp").text(257, 277, "Tent")
    p.add(
        '<path d="M644 256h-97l-35 -36v-66l28 -35h232l31 35v70l-33 32h-70" fill="#d9e1ce" stroke="#647863" stroke-width="3"/>'
    )
    for x in [548, 614]:
        p.add(
            f'<rect x="{x}" y="138" width="44" height="95" rx="15" fill="#c1b997" stroke="#807958"/><ellipse cx="{x+22}" cy="155" rx="12" ry="7" fill="#e2d8b5"/>'
        )
    p.text(697, 198, "Clear").text(697, 223, "aisle").text(618, 295, "Door opening")
    p.band(
        "If the forecast or group needs exceed the shelter’s limits, change the plan."
    )
    return p


def refuge():
    p = Plate(
        "Z02-P20",
        "Choose lightning refuge by enclosure",
        "A substantial building and a fully enclosed, metal-topped car with closed windows are examples of lightning refuge. A fabric tent has a rejection mark. The comparison concerns lightning only; other hazards require different choices. Conceptual, not to scale.",
    )
    for x, title in [
        (24, "Substantial building"),
        (315, "Enclosed metal top"),
        (606, "Fabric tent"),
    ]:
        p.panel(x, 50, 270, 275, "neutral", title)
    building(p, 83, 111)
    car(p, 368, 153)
    tent(p, 646, 140, 170, 95)
    p.add(cross(830, 224, 15))
    p.text(42, 282, "Go indoors.").text(332, 282, "Close the windows.").text(
        623, 282, "No lightning refuge."
    )
    p.band("At thunder, seek proper shelter immediately using a safe route.")
    return p


def rooms():
    p = Plate(
        "Z02-P21",
        "Different hazards call for different indoor rooms",
        "A lowest-floor plan marks a small interior room away from exterior windows for a tornado. A separate room section shows a closed exterior window and portable air cleaner for wildfire smoke. The smoke-room exit stays usable. Chemical-release orders are incident-specific. Conceptual, not to scale.",
    )
    p.panel(24, 50, 411, 275, "neutral", "Tornado • lowest safe floor").panel(
        447, 50, 429, 275, "neutral", "Wildfire smoke • cleaner-air room"
    )
    p.add(
        '<rect x="68" y="108" width="312" height="142" fill="#e3e0ce" stroke="#676957" stroke-width="5"/><path d="M147 110v139m117 -139v139M70 157h77m117 40h113" stroke="#8b8c78" stroke-width="3" fill="none"/><path d="M190 217h-41v-63h114v63h-43" fill="#a9bea6" stroke="#5e755e" stroke-width="3"/><path d="M83 108h40m168 142h55" stroke="#8cb1b9" stroke-width="6"/>'
    )
    p.text(207, 191, "Interior", "tiny", "middle")
    p.add(
        '<path d="M478 253V113h357v140h-190m-63 0H478" fill="none" stroke="#727562" stroke-width="4"/><rect x="497" y="130" width="76" height="75" fill="#d3e2de" stroke="#69857c" stroke-width="3"/><path d="M535 130v74" stroke="#69857c" stroke-width="3"/><rect x="712" y="161" width="75" height="80" rx="5" fill="#c7d1c2" stroke="#638171" stroke-width="3"/><path d="M723 181h53m-53 9h53m-53 9h53m-53 9h53" stroke="#719282" stroke-width="3"/>'
    )
    p.text(43, 290, "Stay away from windows.").text(
        461, 290, "Keep cool and keep the exit accessible."
    )
    p.band(
        "Follow the instructions for the actual hazard. Leave if the room becomes unsafe."
    )
    return p


def wet_layers():
    p = Plate(
        "Z02-P29",
        "Separate damp outerwear from dry sleeping layers",
        "A shelter plan shows wet boots and a rain shell in a gear area apart from dry clothes and a sleeping bag. A clear passage leads to the door. This arrangement reduces transfer of moisture onto the bedding. It is not an insulation or warmth rating. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "Overhead view • separate wet and dry equipment"
    )
    p.add(
        '<path d="M409 255H89V117h683v138H511" fill="#eceddb" stroke="#697c64" stroke-width="4"/><path d="M354 120v130" stroke="#8b9a86" stroke-width="2" stroke-dasharray="6 5"/><path d="M117 177l16 -30 30 3 15 33 -17 8 -8 -15v46h-35v-45l-6 8 -12 -9Z" fill="#90aaa5" stroke="#4c6c65" stroke-width="2"/>'
    )
    for x in [222, 266]:
        p.add(
            f'<path d="M{x} 164h20v28l15 6v12h-36Z" fill="#9a8970" stroke="#675b4d" stroke-width="2"/>'
        )
    p.add(
        '<rect x="563" y="143" width="166" height="72" rx="27" fill="#b5bea0" stroke="#677a66" stroke-width="3"/><ellipse cx="699" cy="179" rx="17" ry="22" fill="#e0dec2" stroke="#87927c"/>'
    )
    p.text(107, 286, "Wet gear").text(401, 286, "Clear exit").text(
        567, 286, "Dry sleep system"
    )
    p.band("Change into dry layers in shelter. Seek help if the person cannot warm up.")
    return p


def shade():
    p = Plate(
        "Z02-P30",
        "Read the shadow and the open sides of a shade tarp",
        "Parallel sunlight arrows meet an elevated opaque tarp. A darker patch on the ground is shifted away from the sun. Horizontal arrows show possible air movement through the open sides. A tarp supplies shade but cannot guarantee cooling or storm protection. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Side view • illustrative light and airflow")
    p.add(
        '<path d="M63 277h778" stroke="#a19370" stroke-width="4"/><path d="M423 269h318l-5 8H420Z" fill="#9d9f86"/><path d="M300 152l283 -15 40 14 -291 21Z" fill="#bdba97" stroke="#716f58" stroke-width="3"/><path d="M314 160v111m288 -119v117" stroke="#806e51" stroke-width="4"/>'
    )
    for x in [348, 425, 503]:
        y = 152 - (x - 300) * 15 / 283
        p.arrow(f"M{x-45} {y-45:.2f}l45 45", "ink", 2.5)
    p.arrow("M258 211h158", "air", 3).arrow("M473 211h151", "air", 3)
    p.text(65, 119, "Sunlight").text(663, 209, "Airflow").text(653, 254, "Shade")
    p.band("Reduce heat exposure and exertion. Follow heat-illness emergency guidance.")
    return p


def runoff():
    p = Plate(
        "Z02-P48",
        "Trace runoff from an exposed groundsheet edge",
        "A side cutaway shows a tent floor above a footprint that projects beyond the fly drip line. Rain falling onto the exposed lip can run between the sheet and the tent floor. The water path is one possible cause of a wet floor, not a leak diagnosis. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Groundsheet projecting beyond the fly • detail enlarged",
    )
    p.add(
        '<path d="M70 265l748 -9" stroke="#ae9872" stroke-width="12"/><path d="M191 240l486 8" stroke="#688a7b" stroke-width="7"/><path d="M344 228l315 7 15 -48" fill="none" stroke="#6d705a" stroke-width="6"/><path d="M258 177l162 -73 178 69" fill="none" stroke="#78927e" stroke-width="5"/>'
    )
    p.arrow("M254 185l-5 45", "flow", 3).arrow("M252 239l156 3", "flow", 3)
    p.text(60, 137, "Fly edge").lead((130, 138), (173, 144), (258, 177))
    p.text(692, 215, "Floor", "tiny").lead((685, 214), (671, 213))
    p.text(80, 301, "Exposed sheet").lead((200, 288), (209, 248))
    p.text(488, 301, "Water can run under the floor.", "tiny")
    p.band("Move away from rising water. Do not delay to save equipment.")
    return p


def exit_gear():
    p = Plate(
        "Z02-P53",
        "Stage footwear and a light beside the clear exit",
        "A plan view shows two beds, an unobstructed central passage, a break in the tent perimeter for the door, and footwear and a light on one side. A directional arrow passes through the actual opening. Gear stays outside the exit path. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "View from above • keep the actual door accessible"
    )
    p.add(
        '<path d="M360 249H147l-40 -29V112h534l43 32v78l-40 27H447" fill="#e6e6cf" stroke="#6b7960" stroke-width="4"/>'
    )
    for x in [147, 502]:
        p.add(
            f'<rect x="{x}" y="132" width="130" height="75" rx="23" fill="#c1bfa2" stroke="#84856c" stroke-width="2"/><ellipse cx="{x+25}" cy="167" rx="13" ry="21" fill="#e3ddbf"/>'
        )
    for x in [546, 576]:
        p.add(
            f'<ellipse cx="{x}" cy="227" rx="10" ry="16" fill="#9c886c" stroke="#675e4a"/>'
        )
    p.add('<g transform="translate(605 222) scale(.38)">')
    lamp(p, 0, 0, False)
    p.add("</g>")
    p.arrow("M403 154v127", "ink", 4)
    p.text(468, 296, "Door").text(706, 180, "Light and").text(
        706, 205, "footwear"
    ).lead((704, 215), (653, 223))
    p.band("Correct a blocked or jammed exit before anyone sleeps inside.")
    return p


def emergency():
    p = Plate(
        "Z02-P54",
        "Select a refuge that addresses the specific hazard",
        "Two side sections illustrate different emergency changes of position. For flooding, high ground is separated from a rising stream. For a tornado, a person is already inside the lowest interior room of a sturdy building. No route through floodwater or generic refuge is shown. Conceptual, not to scale.",
    )
    p.panel(24, 50, 418, 275, "neutral", "Flooding • higher ground").panel(
        451, 50, 425, 275, "neutral", "Tornado • sturdy building"
    )
    p.add(
        '<path d="M48 229h125l101 -70h143v88H48Z" fill="#ccb998" stroke="#8a785d" stroke-width="2"/><path d="M49 210q55 -9 111 0l34 4 -21 15H49Z" fill="#a6c7cf" stroke="#6f9fa9" stroke-width="2"/>',
        person(325, 157, 57),
    )
    p.add(
        '<path d="M490 146l164 -51 175 51M509 146h305v99H509Z" fill="#d9cfb0" stroke="#786e59" stroke-width="3"/><path d="M601 245v-69h116v69" fill="#b7c8ad" stroke="#75856a" stroke-width="3"/><rect x="778" y="158" width="30" height="26" fill="#c2dbe0" stroke="#768b88"/>',
        person(668, 239, 50),
    )
    p.text(43, 282, "Keep away from flooded routes.").text(
        469, 282, "Use a small room away from windows."
    )
    p.band("Leave equipment behind when delay would expose people to danger.")
    return p


def leaving():
    p = Plate(
        "Z02-P55",
        "Keep the group on a confirmed route to refuge",
        "A schematic map shows a campsite and a refuge on the same side of a river. A continuous checked route between them stays on land. A separate flooded crossing is crossed out. The site and route are invented; this figure cannot establish that a real evacuation route is clear. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Example map • verify current conditions before moving",
    )
    p.add(
        '<path d="M65 197q159 44 289 3t260 3 216 8" fill="none" stroke="#a2c4cc" stroke-width="27"/><path d="M362 263l90 -145" stroke="#99866a" stroke-width="7" stroke-dasharray="8 5"/>'
    )
    p.add(cross(412, 192, 15))
    tent(p, 112, 105, 73, 46)
    p.add('<g transform="translate(663 100) scale(.55)">')
    building(p, 0, 0)
    p.add("</g>")
    p.arrow("M201 147Q274 111 363 133T516 134 652 144", "ink", 3)
    p.text(115, 179, "Camp").text(432, 266, "Flooded crossing • avoid", "tiny").text(
        677, 185, "Refuge"
    )
    p.band(
        "Account for everyone. If trapped, seek assistance and report your location."
    )
    return p


PLATES = (
    class_limits,
    refuge,
    rooms,
    wet_layers,
    shade,
    runoff,
    exit_gear,
    emergency,
    leaving,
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
