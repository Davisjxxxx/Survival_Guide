"""Garden cross sections and bed states for W2C-B23. All dimensions conceptual."""

from pathlib import Path
import argparse

from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def ground(p, x, y, w, h=64):
    p.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d7bf94"/>')
    p.lead((x, y), (x + w, y))


def shoot(p, x, y, size=1):
    p.add(
        f'<g transform="translate({x} {y}) scale({size})">'
        '<path d="M0 0Q2 -28 -2 -56M0 -13Q-7 -25 -22 -33M0 -31L22 -48" fill="none" stroke="#42694b" stroke-width="4"/>'
        '<path d="M-2 -21Q-30 -17 -43 -48Q-13 -49 -2 -21ZM1 -31Q8 -62 38 -63Q35 -40 1 -31Z" fill="#90ad77" stroke="#42694b" stroke-width="2"/>'
        "</g>"
    )


def base(num, title, description):
    return Plate("Z14-P" + num, title, description + " Conceptual, not to scale.")


def soil():
    p = base(
        "07",
        "Measure soil before choosing a crop",
        "A soil thermometer has its probe in the bed and its dial above ground. Peas and spinach can be sown in cool soil. Tender tomato transplants wait until after frost danger.",
    )
    p.panel(
        25,
        49,
        850,
        275,
        "neutral",
        "Use the temperature of the bed and the needs of the crop",
    )
    ground(p, 46, 210, 354, 88)
    p.add(
        '<path d="M184 152H192V253L188 268L184 253Z" fill="#9aaeb4" stroke="#365749" stroke-width="2"/>'
        '<circle cx="188" cy="134" r="32" fill="#fff" stroke="#365749" stroke-width="4"/>'
        '<path d="M166 132Q185 97 211 131M188 134L176 119" fill="none" stroke="#385f62" stroke-width="3"/>'
    )
    p.text(246, 263, "Soil probe").lead((238, 256), (195, 252))
    p.lines(
        434, 120, ["Direct sow in cool soil", "Peas and spinach: 40–50°F."], pitch=29
    )
    p.lines(
        434,
        212,
        [
            "Tender transplants",
            "Wait for frost danger to pass.",
            "Check crop-specific soil guidance.",
        ],
        pitch=28,
    )
    p.band(
        "If wet soil sticks to the shovel or holds a tight ball, wait for it to drain."
    )
    return p


def succession():
    p = base(
        "08",
        "Use one bed for two harvests",
        "The same bed is shown twice. Harvested spring radishes free space for a later leafy crop. Check its days to maturity against local frost timing and cold tolerance.",
    )
    p.panel(26, 48, 389, 275, "ok", "First planting • radishes")
    p.panel(482, 48, 392, 275, "ok", "Later planting • leafy greens")
    for x in (75, 193, 311):
        ground(p, x - 24, 200, 76, 70)
        p.add(
            f'<circle cx="{x+12}" cy="215" r="18" fill="#c8887f" stroke="#704b3d" stroke-width="2"/>'
        )
        p.lead((x + 12, 233), (x + 8, 246), (x + 13, 253))
        shoot(p, x + 12, 199, 0.62)
    ground(p, 504, 200, 348, 70)
    for x in (565, 677, 788):
        shoot(p, x, 200, 0.85)
    p.arrow("M423 199H468")
    p.text(53, 298, "Harvest and clear old debris.").text(
        508, 298, "Allow time for the next crop."
    )
    p.band(
        "Use local first-frost timing, variety maturity and frost tolerance together."
    )
    return p


def roots():
    p = base(
        "10",
        "Give direct-seeded roots room",
        "In section, small seeds lie beneath a shallow covering. Mature carrots occupy wider intervals. Use packet depth and final spacing for the variety.",
    )
    p.panel(25, 48, 380, 275, "neutral", "Sow at packet depth")
    p.panel(420, 48, 454, 275, "ok", "Thin to the variety’s final spacing")
    ground(p, 50, 170, 330, 103)
    for x in (102, 152, 195, 238, 282, 322):
        p.add(f'<ellipse cx="{x}" cy="181" rx="6" ry="3" fill="#513a27"/>')
    p.text(68, 224, "Seed row").lead((145, 216), (153, 187))
    ground(p, 444, 170, 404, 103)
    for x in (507, 645, 783):
        shoot(p, x, 170, 0.62)
        p.add(
            f'<path d="M{x-12} 171q12 -6 24 0q-2 35 -14 82q-8 -37 -10 -82Z" fill="#dc9459" stroke="#865632" stroke-width="2"/>'
        )
    p.text(54, 298, "Moisten gently during emergence.").text(
        448, 298, "Leave room for roots to expand."
    )
    p.band("If soil crusts, restore gentle surface moisture before deciding to reseed.")
    return p


def mulch():
    p = base(
        "12",
        "Keep mulch clear of the stem",
        "Straw covers the soil on either side of an established plant. Exposed soil rings the stem. The straw intercepts raindrops before they strike bare soil.",
    )
    p.panel(
        25,
        49,
        850,
        274,
        "neutral",
        "Cross section • mulch intercepts rain at the soil surface",
    )
    ground(p, 55, 223, 791, 58)
    shoot(p, 452, 223, 1.65)
    for x, w in ((63, 335), (509, 328)):
        p.add(f'<rect x="{x}" y="202" width="{w}" height="21" fill="#d4bb75"/>')
        for offset in range(4, w - 20, 23):
            p.lead((x + offset, 218), (x + offset + 16, 207))
    for x in (121, 185, 249):
        p.arrow(f"M{x} 127l15 62", "air", 2.5)
    p.text(72, 103, "Rain").text(331, 303, "Leave the stem clear.")
    p.text(636, 167, "Clean straw").lead((677, 177), (692, 199))
    p.band("Use clean mulch after soil warms. Avoid herbicide-treated clippings.")
    return p


def cover():
    p = base(
        "16",
        "Support and anchor frost cloth",
        "A hoop holds frost cloth above the leaves. Both edges meet the soil and are anchored. Protection varies with the fabric and weather.",
    )
    p.panel(
        25,
        49,
        850,
        274,
        "neutral",
        "End view • covered row during a forecast light frost",
    )
    ground(p, 52, 249, 796, 47)
    p.add(
        '<path d="M135 248Q410 -35 695 248" fill="#e5ede4" stroke="#527780" stroke-width="7"/>'
        '<path d="M144 248Q410 -24 686 248" fill="none" stroke="#686554" stroke-width="3"/>'
    )
    for x in (291, 410, 536):
        shoot(p, x, 249, 0.92)
    for x in (132, 696):
        p.add(
            f'<path d="M{x-23} 249l9 -16 22 -3 18 19Z" fill="#858479" stroke="#4f5147" stroke-width="2"/>'
        )
    p.text(63, 141, "Anchored edge").lead((130, 151), (132, 227))
    p.text(642, 122, "Fabric on hoop").lead((632, 120), (563, 145))
    p.band(
        "Vent or uncover as the day warms. Harvest ahead of a freeze beyond the cover’s protection."
    )
    return p


def frame():
    p = base(
        "17",
        "Vent a cold frame in sunshine",
        "Side section of an unheated box shows a hinged transparent lid propped open above the front wall. Air can exchange through the opening. Monitor temperature inside.",
    )
    p.panel(
        25,
        49,
        850,
        274,
        "neutral",
        "Side section • open the hinged lid to release excess heat",
    )
    ground(p, 52, 254, 795, 44)
    p.add(
        '<path d="M150 254V162H160V250H545V208H555V254Z" fill="#a5835b" stroke="#624f3e" stroke-width="3"/>'
        '<path d="M155 160l380 -69 2 7 -379 70Z" fill="#cae5e8" stroke="#496772" stroke-width="3"/>'
        '<circle cx="156" cy="163" r="6" fill="#374f4c"/>'
        '<path d="M551 208L516 102" stroke="#805e43" stroke-width="6"/>'
    )
    for x in (226, 318, 412):
        shoot(p, x, 251, 0.8)
    p.arrow("M427 199Q482 140 602 142", "air")
    p.text(630, 145, "Open vent").text(642, 215, "Prop").lead((631, 208), (551, 190))
    p.text(66, 128, "Hinge").lead((111, 132), (151, 156))
    p.band(
        "Check inside temperature and soil moisture. Sunshine can overheat a closed frame."
    )
    return p


PLATES = [soil, succession, roots, mulch, cover, frame]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    for draw in PLATES:
        plate = draw()
        target = OUT / (plate.page_id + ".svg")
        if args.check and target.read_text() != plate.svg():
            raise SystemExit("Builder mismatch: " + str(target))
        if args.write:
            target.write_text(plate.svg())
