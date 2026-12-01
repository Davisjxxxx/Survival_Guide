"""Non-contact observation and trail stewardship plates for W2C-B27."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def plate(number, title, desc):
    return Plate("Z07-P" + number, title, desc + " Conceptual, not to scale.")


def observer(p, x, y, scale=1, viewing=False):
    arm = "M6 -43l15 6 4 -18" if viewing else "M6 -43l12 12 12 -7"
    p.add(
        f'<g transform="translate({x} {y}) scale({scale})" stroke="#425751" stroke-linecap="round">'
        '<circle cx="0" cy="-62" r="11" fill="#d4b496" stroke-width="2"/>'
        '<path d="M-8 -47q8 -7 16 0l4 31h-26Z" fill="#83a59c" stroke-width="2"/>'
        f'<path d="M-5 -16l-5 32M5 -16l10 32{arm}" fill="none" stroke-width="5"/>'
        "</g>"
    )


def scope():
    p = plate(
        "01",
        "Read the posted rules before entering",
        "At a trail entrance, a visitor checks a posted area notice with a map, boundary and management contact. The sign is an example. Local land managers and the state wildlife agency supply the applicable rules.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "At the entrance • identify the managed area and its rules",
    )
    p.add(
        '<path d="M114 207v81M442 207v81" stroke="#79634b" stroke-width="12"/>'
        '<rect x="84" y="97" width="389" height="144" rx="3" fill="#d6c4a0" stroke="#746048" stroke-width="5"/>'
        '<path d="M108 117h144v101H108Z" fill="#dee4c8" stroke="#777e61"/>'
        '<path d="M126 130l85 -3 24 35 -21 40 -75 -8Z" fill="none" stroke="#536446" stroke-width="3" stroke-dasharray="5 3"/>'
    )
    p.lines(270, 143, ["Area notice", "Access rules", "Manager contact"], pitch=30)
    observer(p, 544, 235, 1.35)
    p.lines(
        623,
        148,
        ["Check land status.", "Ask the agency", "if rules are unclear."],
        pitch=30,
    )
    p.band(
        "Observe and report from the trail. Leave wildlife and equipment undisturbed."
    )
    return p


def priorities():
    p = plate(
        "03",
        "Use the supplies that address the immediate need",
        "A shelter, capped drinking-water bottle and signal whistle illustrate three immediate resources. These support shelter, hydration and rescue signaling in a delay.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "If delayed outdoors • protect the group and signal for help",
    )
    p.add(
        '<path d="M65 232l76 -118h67l86 118Z" fill="#d4b481" stroke="#6c5941" stroke-width="3"/>'
        '<path d="M65 232l76 -118 65 118Z" fill="#b39063" stroke="#6c5941" stroke-width="3"/>'
        '<path d="M388 224v-73l12 -18v-14h40v14l13 18v73q-30 10 -65 0Z" fill="#bfdbe2" stroke="#486b73" stroke-width="3"/>'
        '<rect x="398" y="108" width="44" height="16" fill="#83a4ab" stroke="#486b73" stroke-width="2"/>'
        '<path d="M581 191l68 -28 27 10 -69 31Z" fill="#e1c966" stroke="#6d5b32" stroke-width="3"/>'
        '<path d="M607 204l69 -31v19l-58 33q-18 6 -26 -6l-11 -28Z" fill="#c2a94b" stroke="#6d5b32" stroke-width="3"/>'
        '<path d="M628 176l10 -4 10 4 -10 4Z" fill="#574e36"/>'
    )
    p.text(94, 282, "Weather protection").text(352, 282, "Drinking water").text(
        574, 282, "Signal whistle"
    )
    p.band(
        "Attend to immediate needs. Do not assume an emergency authorizes wildlife capture."
    )
    return p


def habitat():
    p = plate(
        "05",
        "Give burrows and nesting cover space",
        "A cross section shows a trail visitor above ground and a burrow extending beneath an earthen bank away from the path. An entrance alone cannot establish the animal or its legal status.",
    )
    p.panel(
        25, 48, 850, 277, "neutral", "Stay on the travel surface • leave habitat intact"
    )
    p.add(
        '<path d="M53 214h262q89 0 155 -32q125 -59 364 -28v140H53Z" fill="#cab18a" stroke="#735f44" stroke-width="3"/>'
        '<path d="M450 191q37 -6 72 22t94 13q36 -16 86 9q23 14 -12 24q-45 13 -88 -9q-59 11 -99 -20q-33 -23 -65 -30Z" fill="#89765c"/>'
        '<path d="M59 213h235" stroke="#937951" stroke-width="8"/>'
    )
    observer(p, 176, 195)
    p.text(94, 273, "Trail").text(597, 119, "Earthen bank")
    p.text(311, 144, "Entrance").lead((383, 148), (449, 187))
    p.band(
        "Avoid approaching or probing openings. Give wildlife more space if its behavior changes."
    )
    return p


def trail():
    p = plate(
        "19",
        "Keep people and pets clear of unfamiliar equipment",
        "Plan view shows a broad trail bending away from an off-trail object. A walker and a dog on a short leash remain together on the path. The object has no exposed operating detail.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Plan view • continue only where the route stays clear",
    )
    p.add(
        '<path d="M62 213Q255 232 382 165T819 136" fill="none" stroke="#cab997" stroke-width="60"/>'
        '<ellipse cx="255" cy="204" rx="10" ry="13" fill="#647d72"/>'
        '<path d="M265 204l26 -8" stroke="#495b53" stroke-width="3"/>'
        '<ellipse cx="301" cy="192" rx="13" ry="7" fill="#836b51"/><circle cx="314" cy="186" r="6" fill="#836b51"/>'
        '<rect x="532" y="239" width="34" height="16" rx="4" fill="#8d8b7c" stroke="#575a50" stroke-width="2"/>'
    )
    p.arrow("M333 183Q409 141 481 130", "flow", 3)
    p.text(97, 152, "Walker + leashed dog").lead((214, 158), (253, 189))
    p.text(594, 253, "Leave it untouched.").lead((587, 246), (569, 246))
    p.band(
        "Step back if the trail is obstructed. Report concerns without approaching to inspect."
    )
    return p


def litter():
    p = plate(
        "26",
        "Contain discarded fishing line",
        "A loose length of discarded line lies on the bank. A pouch contains it during transport. A labeled collection tube accepts the line specified by the local recycling program.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Loose litter only • contain it before leaving the site",
    )
    p.add(
        '<path d="M67 221q51 -52 94 -21t45 5q-2 -36 -49 -30t-44 29q10 25 62 3t68 -50" fill="none" stroke="#536e76" stroke-width="3"/>'
        '<path d="M354 149h129l14 91q-72 16 -152 0Z" fill="#c6d1ae" stroke="#5c6e54" stroke-width="3"/>'
        '<path d="M357 151l29 -19h77l18 19M362 169h113" fill="none" stroke="#5c6e54" stroke-width="3"/>'
        '<path d="M680 244v-68q0 -32 39 -32h25v33h-19q-10 0 -10 10v57Z" fill="#dbe3df" stroke="#586a63" stroke-width="3"/>'
        '<ellipse cx="744" cy="160" rx="7" ry="16" fill="#64736c"/>'
    )
    p.arrow("M257 196H324")
    p.arrow("M514 196H632")
    p.text(65, 280, "Discarded line").text(345, 280, "Carry it out").text(
        632, 280, "Line collection"
    )
    p.band(
        "Leave anchored or unidentified equipment alone. Follow the collection bin’s instructions."
    )
    return p


def optics():
    p = plate(
        "29",
        "Observe wildlife from the trail",
        "An observer remains on the trail as a shorebird stands in the wetland. The dashed sightline is a viewing direction. Binoculars allow a closer view without approaching the animal.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Use optics and leave the animal room for normal behavior",
    )
    p.add(
        '<path d="M55 245h296" stroke="#a48d66" stroke-width="12"/>'
        '<path d="M464 243q88 -8 168 -2t208 -2v46H464Z" fill="#bddbdf"/>'
    )
    observer(p, 171, 222, 1.1, viewing=True)
    p.add(
        '<path d="M179 158l29 -3 1 10 -28 3Z" fill="#4f6159"/>'
        '<path d="M207 161L678 190" fill="none" stroke="#616f67" stroke-dasharray="6 6" stroke-width="2"/>'
        '<path d="M712 210q-19 0 -28 -8q-7 -8 12 -15l15 -6q4 -19 17 -16q8 2 6 8l21 1 -23 4q-7 8 -6 19q-1 9 -14 13Z" fill="#7e8c85" stroke="#4f5953" stroke-width="2"/>'
        '<path d="M704 208l-2 31 -9 2M716 209l3 32 9 1" fill="none" stroke="#665a41" stroke-width="2"/>'
    )
    p.text(85, 289, "Stay on the trail.").text(384, 140, "View through binoculars")
    p.band(
        "Back away if the animal reacts. Keep food secured and avoid calling or feeding wildlife."
    )
    return p


PLATES = [scope, priorities, habitat, trail, litter, optics]
if __name__ == "__main__":
    ap = ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    for fn in PLATES:
        p = fn()
        target = OUT / (p.page_id + ".svg")
        if a.check and target.read_text() != p.svg():
            raise SystemExit(str(target))
        if a.write:
            target.write_text(p.svg())
