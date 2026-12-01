"""Wave 2C batch W2C-B12: desert heat planning, sun and ground heat, and hydration.

Plates draw a summer day with the 10 a.m. to 4 p.m. hours kept for shade and a water budget
that turns back at half the supply; direct and reflected sun with hot sand, covered versus
bare skin and ventilated raised shade; and an hourly drinking scale in ounces with NIOSH's
schedule, the NPS quart an hour and the 48 oz ceiling. Checks: the shaded block spans 10:00
to 16:00 on the time bar; the water line reaches half the supply at the turnaround; the
drinking band is 8 oz x 3 to 4 per hour and the ceiling 6 cups (48 oz) per hour.
Sources: claims E40-E45 (NPS Saguaro, Death Valley and Great Sand Dunes pages; NIOSH
Publication 2017-126; CDC Sun Safety; NWS heat; read 2026-11-28). Run with --out, --write or --check.
"""
import argparse
from pathlib import Path

from w2c_svg import FLOW, INK, REVERSE, SOIL, SOIL_EDGE, Plate, check, cross, person

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'

# ---------------------------------------------------------------- Z12-P26 day and water budget
DAY = dict(x0=60, x1=840, h0=4, h1=22, y=110, h=18)
AVOID = (10, 16)
WINDOWS = [(5, 9), (17, 20)]
BUDGET = dict(quarts=4.0, rate=1.0, x0=80, x1=400, y0=306, y1=238)


def hx(hour):
    d = DAY
    return d['x0'] + (hour - d['h0']) * (d['x1'] - d['x0']) / (d['h1'] - d['h0'])


def carried(t):
    """Quarts still carried t hours after starting at BUDGET['rate'] quarts per hour."""
    return max(BUDGET['quarts'] - BUDGET['rate'] * t, 0.0)


def turnaround():
    return (BUDGET['quarts'] / 2) / BUDGET['rate']


def bx(t):
    b = BUDGET
    return b['x0'] + t * (b['x1'] - b['x0']) / (2 * turnaround())


def by(q):
    b = BUDGET
    return b['y0'] - q * (b['y0'] - b['y1']) / b['quarts']


def z12_p26():
    d = DAY
    p = Plate('Z12-P26', 'Plan desert travel around the heat and turn back at half your water',
              'Top: a summer day from 4 a.m. to 10 p.m. with 10 a.m. to 4 p.m. shaded as the hours to rest in shade, '
              'when heat and ultraviolet light peak; move early in the morning or near sunset, and in the hottest low '
              'deserts in summer, such as Death Valley, do not hike at all. Bottom left: a 4-quart budget drunk at about '
              '1 quart per hour of hiking, with the turnaround when half the supply is gone, 2 hours out. Bottom right: '
              'before leaving pavement, leave an itinerary with someone, keep extra water in the car, carry tire-changing '
              'gear and a paper map, and expect little or no cell signal. Conceptual, not to scale apart from the time bar '
              'and the water chart.', scale_note='NOT TO SCALE EXCEPT TIME BAR AND CHART')
    p.panel(24, 46, 852, 130, 'neutral', 'PLAN THE DAY AROUND THE HEAT')
    p.add(f'<rect x="{d["x0"]}" y="{d["y"]}" width="{d["x1"] - d["x0"]}" height="{d["h"]}" fill="#e9e3cf" stroke="{INK}" stroke-width="1.2"/>')
    p.add(f'<rect data-from="{AVOID[0]}" data-to="{AVOID[1]}" x="{hx(AVOID[0]):.2f}" y="{d["y"]}" width="{hx(AVOID[1]) - hx(AVOID[0]):.2f}" '
          f'height="{d["h"]}" fill="{REVERSE}"/>')
    for a, b in WINDOWS:
        p.add(f'<rect x="{hx(a):.2f}" y="{d["y"]}" width="{hx(b) - hx(a):.2f}" height="{d["h"]}" fill="{FLOW}" fill-opacity=".75"/>')
    for hour, label in ((4, '4 a.m.'), (6, '6'), (8, '8'), (10, '10'), (12, 'noon'), (14, '2 p.m.'), (16, '4'), (18, '6'), (20, '8'), (22, '10 p.m.')):
        p.add(f'<path d="M{hx(hour):.2f} {d["y"] + d["h"]}v5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(hx(hour), d['y'] + d['h'] + 20, label, 'tiny', anchor='middle')
    p.text((hx(5) + hx(9)) / 2, 100, 'move early', 'tiny ok', anchor='middle')
    p.text((hx(AVOID[0]) + hx(AVOID[1])) / 2, 100, 'rest in shade 10 a.m.-4 p.m.', 'tiny warn', anchor='middle')
    p.text((hx(17) + hx(20)) / 2, 100, 'or near sunset', 'tiny ok', anchor='middle')
    p.text(860, 168, 'Death Valley lowlands in summer: do not hike at all', 'tiny mute', anchor='end')
    b = BUDGET
    p.panel(24, 184, 422, 152, 'ok', 'WATER: TURN BACK AT HALF')
    p.add(f'<path d="M{b["x0"]} {b["y1"] - 4}V{b["y0"]}H{b["x1"] + 6}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    for q in (0, 2, 4):
        p.text(b['x0'] - 8, by(q) + 5, f'{q} qt', 'tiny', anchor='end')
    ta = turnaround()
    pts = [(t / 4, carried(t / 4)) for t in range(0, int(8 * ta) + 1)]
    p.add('<path d="M' + 'L'.join(f'{bx(t):.2f} {by(q):.2f}' for t, q in pts) + f'" fill="none" stroke="{FLOW}" stroke-width="3"/>')
    p.add(f'<circle data-turn-h="{ta:.3f}" data-turn-qt="{carried(ta):.3f}" cx="{bx(ta):.2f}" cy="{by(carried(ta)):.2f}" r="6" fill="{REVERSE}"/>')
    p.add(f'<path d="M{bx(ta):.2f} {by(carried(ta)) + 8:.2f}V{b["y0"]}" stroke="{REVERSE}" stroke-width="1.4" stroke-dasharray="4 4"/>')
    p.text(bx(ta) + 12, by(carried(ta)) - 10, 'turn back: half gone', 'tiny warn')
    p.text(b['x0'] + 10, b['y0'] + 22, f'0 h · {ta:.0f} h out · {2 * ta:.0f} h back, about 1 qt/hour', 'tiny')
    p.panel(454, 184, 422, 152, 'ok', 'BEFORE LEAVING PAVEMENT')
    p.lines(470, 236, ['✓ itinerary left with someone', '✓ extra water stays in the car', '✓ tire-changing gear, paper map',
                       '✓ little or no cell signal: plan for it', '✓ at least 1 gallon a day, more if active'], 'tiny ok')
    p.band('Dizziness, nausea or heavy fatigue ends forward travel: get out of the sun and drink.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P27 sun, ground and cover
def sun(x, y, r=13):
    rays = ''.join(f'<path d="M{x} {y}m{dx * (r + 4)} {dy * (r + 4)}l{dx * 7} {dy * 7}" stroke="#d9a441" stroke-width="2.4"/>'
                   for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#e8c547" stroke="#b98a2a" stroke-width="1.6"/>' + rays


def z12_p27():
    p = Plate('Z12-P27', 'Sun from above, heat and UV from the sand below: cover up and rest off the ground',
              'Left, crossed out: bare skin and sandals in desert sun, with ultraviolet light reflecting up off the sand; '
              'sunburn reduces the body\'s ability to shed heat, and sand surfaces can reach 150 degrees F on summer '
              'afternoons, enough to blister bare feet or the tops of sandaled feet. Middle: covered in loose, lightweight, '
              'light-colored, tightly woven long sleeves and pants, a hat with a brim all the way around, UV-blocking '
              'sunglasses, SPF 15 or higher sunscreen on exposed skin and closed-toe shoes; light colors reflect heat, '
              'while darker tight weaves block more UV. Right: rest in shade with open sides for airflow, raised off the '
              'hot sand. Conceptual, not to scale.')
    sand = SOIL
    p.panel(24, 46, 280, 290, 'bad', '✕ BARE SKIN, SANDALS')
    p.add(f'<rect x="25" y="286" width="278" height="44" fill="{sand}"/>')
    p.add(sun(270, 108))
    p.add(person(80, 286, 110, fill='#c99b7a'))
    p.add('<path d="M66 286h12M82 286h12" stroke="#8a7350" stroke-width="3"/>')
    for x0 in (244, 270):
        p.arrow(f'M{x0} 282L{x0 + 8} 240', 'reverse', 2, dash='4 4')
    p.lines(40, 100, ['sunburn reduces the body’s', 'ability to shed heat'], 'tiny')
    p.text(296, 228, 'UV off the sand', 'tiny warn', anchor='end')
    p.lines(108, 252, ['sandals: sand', 'blisters feet'], 'tiny warn')
    p.lines(40, 306, ['sand up to 150 °F', 'on summer afternoons'], 'tiny')
    p.panel(312, 46, 280, 290, 'ok', '✓ COVERED: LOOSE, LIGHT')
    p.add(f'<rect x="313" y="270" width="278" height="10" fill="{sand}"/>')
    p.add(person(350, 270, 110, fill='#cfc6a8'))
    p.add('<path d="M350 270m-14 0h28" stroke="#5a4a3a" stroke-width="5"/>')
    p.add('<ellipse cx="350" cy="170" rx="24" ry="5" fill="#b8a27a" stroke="#183a30" stroke-width="1.4"/>'
          '<rect x="343" y="174" width="14" height="5" rx="2" fill="#2f3b40"/>')
    p.add('<path d="M336 196l-10 52M364 196l10 52" stroke="#cfc6a8" stroke-width="8"/>')
    for (lx, ly), (tx, ty) in (((382, 107), (372, 168)), ((382, 141), (358, 176)), ((382, 191), (368, 210)),
                               ((382, 225), (376, 244)), ((382, 259), (362, 266))):
        p.lead((lx, ly), (tx, ty))
    p.lines(384, 112, ['brim all the way around'], 'tiny')
    p.lines(384, 146, ['UV-blocking sunglasses'], 'tiny')
    p.lines(384, 196, ['loose, light, tight weave'], 'tiny')
    p.lines(384, 230, ['SPF 15+ on bare skin'], 'tiny')
    p.lines(384, 264, ['closed-toe shoes'], 'tiny')
    p.lines(328, 304, ['light colors reflect heat;', 'darker weaves block more UV'], 'tiny mute')
    p.panel(600, 46, 276, 290, 'ok', '✓ SHADE OFF THE SAND')
    p.add(f'<rect x="601" y="286" width="274" height="44" fill="{sand}"/>')
    p.add('<path d="M628 286V150M848 286V136" stroke="#7c8c95" stroke-width="3"/>'
          '<path d="M620 152L856 136l0 10L620 162z" fill="#e8e2cc" stroke="#7c8c95" stroke-width="1.6"/>')
    p.add('<rect x="662" y="246" width="150" height="10" rx="3" fill="#8a7350"/><path d="M670 256v30M804 256v30" stroke="#8a7350" stroke-width="3"/>')
    p.add(person(676, 244, 120, pose='lie'))
    p.arrow('M612 206h40', 'flow', 2.4)
    p.arrow('M826 206h40', 'flow', 2.4)
    p.lines(616, 104, ['open sides let air through'], 'tiny')
    p.lines(680, 312, ['raised off hot sand'], 'tiny')
    p.band('Severe sunburn, dizziness, chills or nausea: get out of the sun and start cooling.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P28 hydration scale
SCALE = dict(x0=80, x1=760, oz_max=56, y=116, h=18)
CUP_OZ = 8
CUPS_PER_HOUR = (60 / 20, 60 / 15)
CEILING_OZ = 48
NPS_QT_OZ = 32


def ox(oz):
    s = SCALE
    return s['x0'] + oz * (s['x1'] - s['x0']) / s['oz_max']


def z12_p28():
    s = SCALE
    lo, hi = CUP_OZ * CUPS_PER_HOUR[0], CUP_OZ * CUPS_PER_HOUR[1]
    p = Plate('Z12-P28', 'Drink before thirst, a cup every 15 to 20 minutes, never over 48 oz an hour',
              'An hourly drinking scale in ounces from 0 to 56. NIOSH advises 1 cup (8 ounces) of water every 15 to 20 '
              'minutes in the heat, 24 to 32 ounces an hour, starting before thirst; the National Park Service at '
              'Saguaro advises about 1 quart (32 ounces) per hour of hiking on hot, dry days. Above 48 ounces (1.5 '
              'quarts) an hour is marked as danger, because too much water or other fluid can drop blood salt to an '
              'emergency. Below: carrying water without drinking it invites dehydration, a primary contributor to heat '
              'exhaustion; small drinks often work better than large ones rarely; meals and salty snacks replace salt, '
              'with balanced electrolyte drinks when sweating lasts hours and no salt tablets. Conceptual, not to scale '
              'apart from the ounce scale.', scale_note='NOT TO SCALE EXCEPT OUNCE SCALE')
    p.panel(24, 46, 852, 160, 'neutral', 'HOW MUCH TO DRINK IN THE HEAT')
    p.add(f'<rect x="{s["x0"]}" y="{s["y"]}" width="{s["x1"] - s["x0"]}" height="{s["h"]}" fill="#e9e3cf" stroke="{INK}" stroke-width="1.2"/>')
    p.add(f'<rect data-lo="{lo:.1f}" data-hi="{hi:.1f}" x="{ox(lo):.2f}" y="{s["y"]}" width="{ox(hi) - ox(lo):.2f}" height="{s["h"]}" fill="{FLOW}"/>')
    p.add(f'<rect data-ceiling="{CEILING_OZ}" x="{ox(CEILING_OZ):.2f}" y="{s["y"]}" width="{s["x1"] - ox(CEILING_OZ):.2f}" height="{s["h"]}" fill="{REVERSE}"/>')
    p.add(f'<path data-nps="{NPS_QT_OZ}" d="M{ox(NPS_QT_OZ):.2f} {s["y"] - 6}v{s["h"] + 12}" stroke="#d9a441" stroke-width="4"/>')
    for oz in range(0, s['oz_max'] + 1, 8):
        p.add(f'<path d="M{ox(oz):.2f} {s["y"] + s["h"]}v5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(ox(oz), s['y'] + s['h'] + 20, str(oz), 'tiny', anchor='middle')
    p.text(860, s['y'] + s['h'] + 20, 'oz per hour', 'tiny mute', anchor='end')
    p.text((ox(lo) + ox(hi)) / 2, 104, '1 cup every 15-20 min: 24-32 oz an hour (NIOSH)', 'tiny ok', anchor='middle')
    p.text(ox(CEILING_OZ) + 4, 104, 'never over 48 oz an hour', 'tiny warn')
    p.text(ox(NPS_QT_OZ), 178, 'NPS: about 1 quart (32 oz) an hour hiking', 'tiny', anchor='middle')
    p.text(860, 198, 'over 48 oz: too much fluid can drop blood salt to an emergency', 'tiny warn', anchor='end')
    p.panel(24, 214, 280, 122, 'bad', '✕ HOARDING WATER')
    p.lines(40, 262, ['water carried, not drunk:', 'dehydration is a primary', 'cause of heat exhaustion'], 'tiny')
    p.panel(312, 214, 280, 122, 'ok', '✓ BEFORE THIRST, OFTEN')
    p.lines(328, 262, ['by thirst you are already', 'behind; small drinks often', 'beat big ones rarely'], 'tiny')
    p.panel(600, 214, 276, 122, 'ok', '✓ SALT FROM FOOD')
    p.lines(616, 262, ['meals and salty snacks replace', 'salt; electrolyte drinks if', 'sweating for hours; no tablets'], 'tiny')
    p.band('Dizzy or sick: shade and drink; confusion: cool now, call 911 if signal; no fluids if vomiting.')
    return p.svg()


PLATES = {'Z12-P26': z12_p26, 'Z12-P27': z12_p27, 'Z12-P28': z12_p28}


def checks():
    from xml.etree import ElementTree
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    root = ElementTree.fromstring(z12_p26())
    block = [e for e in root.iter(ns + 'rect') if e.get('data-from')][0]
    x, w = float(block.get('x')), float(block.get('width'))
    turn = [e for e in root.iter(ns + 'circle') if e.get('data-turn-h')][0]
    block_ok = abs(x - hx(10)) < 0.01 and abs(x + w - hx(16)) < 0.01
    turn_ok = abs(float(turn.get('data-turn-qt')) - BUDGET['quarts'] / 2) < 0.01 and abs(float(turn.get('data-turn-h')) - 2.0) < 0.01
    out['Z12-P26'] = dict(block=(block.get('data-from'), block.get('data-to')), turn_h=float(turn.get('data-turn-h')),
                          turn_qt=float(turn.get('data-turn-qt')), accepted=block_ok and turn_ok)
    p27 = z12_p27()
    out['Z12-P27'] = dict(accepted='closed-toe shoes' in p27 and '150 °F' in p27 and 'brim all the way around' in p27)
    root = ElementTree.fromstring(z12_p28())
    band = [e for e in root.iter(ns + 'rect') if e.get('data-lo')][0]
    ceil = [e for e in root.iter(ns + 'rect') if e.get('data-ceiling')][0]
    lo, hi = float(band.get('data-lo')), float(band.get('data-hi'))
    out['Z12-P28'] = dict(band_oz=(lo, hi), ceiling_cups=CEILING_OZ / CUP_OZ,
                          accepted=(lo, hi) == (24.0, 32.0) and abs(float(ceil.get('x')) - ox(48)) < 0.01 and CEILING_OZ / CUP_OZ == 6
                          and NPS_QT_OZ == 32)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--only')
    args = parser.parse_args()
    for page, make in PLATES.items():
        if args.only and page != args.only:
            continue
        svg = make()
        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            (args.out / f'{page}.svg').write_text(svg, encoding='utf-8')
        if args.write:
            (OUT / f'{page}.svg').write_text(svg, encoding='utf-8')
        if args.check and (OUT / f'{page}.svg').read_text(encoding='utf-8') != svg:
            raise SystemExit(f'{page} differs from a fresh build')
    result = checks()
    if not all(v['accepted'] for v in result.values()):
        raise SystemExit(f'Plate check failed: {result}')
    print(f'{len(PLATES)} batch W2C-B12 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
