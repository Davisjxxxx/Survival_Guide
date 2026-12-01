"""Garden planning and storage plates for W2C-B24."""

from pathlib import Path
import argparse
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def start(n, title, desc):
    return Plate("Z14-P" + n, title, desc + " Conceptual, not to scale.")


def season():
    p = start(
        "02",
        "Fit crop maturity to the local growing season",
        "Two planting-to-harvest spans share a calendar. One fits before the local average first frost and the other crosses it. Average frost dates describe a planning window, not a forecast.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Tender crop • compare maturity time with the local season",
    )
    p.text(155, 111, "After spring frost").text(593, 111, "Average fall frost")
    p.add(
        '<path d="M193 126V285M657 126V285" fill="none" stroke="#6f7163" stroke-dasharray="5 4" stroke-width="2"/>'
    )
    p.arrow("M196 169H545")
    p.arrow("M196 248H765", "reverse")
    p.text(228, 156, "Shorter variety • harvest within window")
    p.text(228, 234, "Longer variety • risk of frost before harvest")
    p.band(
        "Check whether packet days start at sowing or transplanting. Allow for local conditions."
    )
    return p


def rotation():
    p = start(
        "13",
        "Map the plant family in each bed",
        "Two plans show the same beds in consecutive years. A bed that held tomatoes receives beans. Peppers and potatoes belong to the tomato family, so they do not provide a family rotation.",
    )
    for x, title, crops in [
        (25, "Earlier bed map", ("Tomatoes", "Beans")),
        (460, "Following season", ("Beans", "Check bed history")),
    ]:
        p.panel(x, 48, 414, 274, "neutral", title)
        for i, crop in enumerate(crops):
            y = 101 + i * 101
            p.add(
                f'<rect x="{x+22}" y="{y}" width="368" height="76" rx="9" fill="#d9c3a4" stroke="#786147" stroke-width="3"/>'
            )
            for j in range(6):
                cx = x + 44 + j * 19
                p.add(
                    f'<ellipse cx="{cx}" cy="{y+26}" rx="6" ry="9" fill="#597957"/><ellipse cx="{cx}" cy="{y+49}" rx="6" ry="9" fill="#597957"/>'
                )
            p.text(x + 168, y + 43, crop)
    p.band(
        "Keep a multiyear map. Switching from tomatoes to peppers in the same bed keeps the family."
    )
    return p


def squash(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})" stroke="#6b623a" stroke-width="2"><ellipse cx="0" cy="0" rx="32" ry="20" fill="#d1a65c"/><ellipse cx="0" cy="0" rx="15" ry="20" fill="none"/><path d="M0 -18l5 -12" stroke-width="5"/></g>'
    )


def shelf(p, x, y, w):
    p.add(
        f'<path d="M{x} {y}h{w}v8H{x}zM{x+5} {y+8}v22M{x+w-6} {y+8}v22" fill="#b79b74" stroke="#756146" stroke-width="3"/>'
    )


def capacity():
    p = start(
        "14",
        "Match planting volume to storage space",
        "A meal basket holds fresh greens. A ventilated shelf holds spaced winter squash, with only one empty place left. Match the planting plan to household use and crop-specific storage.",
    )
    p.panel(25, 48, 355, 274, "neutral", "Fresh meals").panel(
        397, 48, 478, 274, "neutral", "Storage capacity"
    )
    for x in (120, 161, 205, 244):
        p.add(
            f'<path d="M{x} 209q-31 -40 -18 -71q31 9 25 65q7 -55 34 -60q0 34 -34 66Z" fill="#8ba87a" stroke="#496e48" stroke-width="2"/>'
        )
    p.add(
        '<path d="M69 191H312L290 255H93Z" fill="#d6bc90" stroke="#756146" stroke-width="3"/>'
        '<path d="M99 191Q190 64 284 191" fill="none" stroke="#756146" stroke-width="5"/>'
    )
    shelf(p, 421, 217, 429)
    for x in (481, 576, 670):
        squash(p, x, 196)
    p.add(
        '<ellipse cx="772" cy="198" rx="33" ry="18" fill="none" stroke="#685a42" stroke-dasharray="5 4"/>'
    )
    p.text(53, 294, "What will you eat fresh?").text(
        427, 294, "How much sound produce can you store?"
    )
    p.band(
        "Plan storage for each crop. Grow foods the household uses and keep pantry reserves."
    )
    return p


def seed():
    p = start(
        "18",
        "Store dry seed with its identity",
        "Dry beans from a known open-pollinated variety go into a labeled paper packet inside a closed jar. Seed saved from an F1 hybrid can grow plants with different traits.",
    )
    p.panel(
        25, 48, 850, 274, "neutral", "Save seed from healthy plants of a known variety"
    )
    p.add(
        '<path d="M67 211Q139 126 227 127Q192 190 67 211Z" fill="#d8bc88" stroke="#756146" stroke-width="3"/>'
    )
    for x, y in [(110, 185), (140, 170), (170, 154)]:
        p.add(
            f'<ellipse cx="{x}" cy="{y}" rx="11" ry="7" fill="#945c3f" transform="rotate(-23 {x} {y})"/>'
        )
    p.arrow("M242 190H335")
    p.add(
        '<rect x="361" y="118" width="160" height="138" rx="3" fill="#efdfbd" stroke="#796547" stroke-width="2"/>'
        '<path d="M362 119l79 45 79 -45" fill="none" stroke="#796547"/>'
    )
    p.lines(382, 198, ["Bean variety", "Harvest year"])
    p.arrow("M547 190H630")
    p.add(
        '<rect x="666" y="117" width="137" height="23" rx="3" fill="#94a3a3" stroke="#425c59" stroke-width="3"/>'
        '<rect x="656" y="142" width="157" height="127" rx="18" fill="#e1edec" stroke="#425c59" stroke-width="3"/>'
        '<path d="M684 161h99v84h-99zM684 161l49 29 50 -29" fill="#e8d6b3" stroke="#796547" stroke-width="2"/>'
    )
    p.text(79, 291, "Dry pods").text(354, 291, "Identify each lot").text(
        647, 291, "Cool, dry storage"
    )
    p.band(
        "Dry seeds thoroughly before sealing. Keep moldy or damaged seed out of the lot."
    )
    return p


def inspect_bin():
    p = start(
        "33",
        "Inspect stored produce and remove decay",
        "An open slatted crate makes individual roots visible. One damaged root is lifted out while the remaining sound roots stay separate. Inspect lower layers as well as the top.",
    )
    p.panel(
        25,
        48,
        850,
        274,
        "neutral",
        "Inspect each layer • keep only sound produce in storage",
    )
    p.add(
        '<path d="M72 166L121 129H470L433 166Z" fill="#cbb18a" stroke="#786347" stroke-width="3"/>'
    )
    for x in (130, 214, 298, 365):
        p.add(
            f'<ellipse cx="{x}" cy="164" rx="34" ry="19" fill="#c7a576" stroke="#7b6245" stroke-width="2"/>'
        )
    p.add(
        '<path d="M73 175H432V252H73Z" fill="#a08259" stroke="#675337" stroke-width="3"/>'
    )
    for y in (181, 206, 231):
        p.add(f'<rect x="80" y="{y}" width="344" height="12" fill="#d6be97"/>')
    p.arrow("M417 154Q478 99 564 133")
    p.add(
        '<ellipse cx="624" cy="146" rx="41" ry="23" fill="#c6a378" stroke="#7b6245" stroke-width="3"/>'
        '<path d="M622 132q18 -5 24 10l-11 13 -16 -6Z" fill="#655745"/>'
    )
    p.lines(520, 215, ["Separate damaged produce.", "Check nearby items for decay."])
    p.band(
        "Preserve only sound surplus with a tested method. Clean and dry soiled bins before reuse."
    )
    return p


def calendar():
    p = start(
        "79",
        "Link harvest planning to pantry rotation",
        "A garden notebook records planting and harvest decisions. On the pantry shelf older dated containers are accessible at the front, with newer stock behind. Use records of what was eaten to plan the next crop.",
    )
    p.panel(25, 48, 403, 274, "neutral", "Garden notebook").panel(
        441, 48, 434, 274, "ok", "Pantry shelf • side view"
    )
    p.add(
        '<path d="M62 103H383V264H62Z" fill="#fffbee" stroke="#74684f" stroke-width="3"/>'
    )
    p.lines(
        81,
        138,
        [
            "Spring • plan beds",
            "Summer • record harvests",
            "Fall • store sound surplus",
            "Winter • check what remains",
        ],
        pitch=33,
    )
    shelf(p, 462, 234, 382)
    for x, label in ((478, "Older"), (601, "Newer"), (721, "Newer")):
        p.add(
            f'<rect x="{x}" y="132" width="82" height="101" rx="8" fill="#d5ded6" stroke="#516755" stroke-width="2"/><rect x="{x-1}" y="124" width="84" height="15" rx="3" fill="#9aada1" stroke="#516755" stroke-width="2"/>'
        )
        p.text(x + 10, 192, label)
    p.text(472, 288, "Front • use first").text(731, 288, "Back")
    p.band(
        "Share sound surplus or use a tested freezing method when processing capacity is full."
    )
    return p


PLATES = [season, rotation, capacity, seed, inspect_bin, calendar]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    for fn in PLATES:
        p = fn()
        target = OUT / (p.page_id + ".svg")
        if args.check and target.read_text() != p.svg():
            raise SystemExit(str(target))
        if args.write:
            target.write_text(p.svg())
