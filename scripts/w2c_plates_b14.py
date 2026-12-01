"""Wave 2C batch W2C-B14: sorting, curing, storage conditions, monitoring and ethylene in home storage.

Plates draw sorting sound produce from culls; the University of Minnesota Extension curing
steps (onions at room temperature 2 to 4 weeks, potatoes at 50 to 60 F for 14 days, no curing
for winter squash); the three long-term storage conditions on a temperature by humidity chart
with the short-term cool and moist spot; a cold room with ventilation, insulation, rodent
protection and a thermometer-hygrometer at crate height; and which stored crops make or are
harmed by ethylene, after USDA Agriculture Handbook 66. Checks: the storage boxes sit at their
UMN temperature ranges and humidities on the chart; the curing bars are proportional to days.
Sources: claims P39-P41 (UMN Extension, reviewed 2026; USDA ARS Handbook 66, 2016; read
2026-11-28). Run with --out, --write or --check.
"""
import argparse
from pathlib import Path

from w2c_svg import FLOW, INK, REVERSE, Plate, check, cross

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def crate(x, y, w=150, h=56, fill='#c9a46b'):
    slats = ''.join(f'<path d="M{x} {y + k * h / 4:.1f}h{w}" stroke="#8a6a3a" stroke-width="1.4"/>' for k in (1, 2, 3))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="#6b5230" stroke-width="2"/>' + slats


def produce(x, y, kind='potato', bad=False):
    fills = {'potato': '#b8915a', 'onion': '#c98a3a', 'squash': '#e0a040', 'carrot': '#e07a30'}
    out = f'<ellipse cx="{x}" cy="{y}" rx="13" ry="9" fill="{fills[kind]}" stroke="#5a4020" stroke-width="1.2"/>'
    if bad:
        out += f'<path d="M{x - 6} {y - 3}l9 6" stroke="#5a2a10" stroke-width="2.4"/><circle cx="{x + 5}" cy="{y + 1}" r="3" fill="#5a3a20"/>'
    return out


# ---------------------------------------------------------------- Z14-P23 sorting
def z14_p23():
    p = Plate('Z14-P23', 'Sort sound produce from nicked, bruised or rotting produce before storage',
              'Freshly harvested produce on a sorting table is divided into two crates. Sound, firm, unblemished produce '
              'goes into long-term storage, labelled with crop and date. Anything nicked, bruised, split, soft or '
              'showing rot goes into a use-first crate for cooking or preserving now, because rotting produce does not '
              'keep and can spread disease to other stored vegetables. Handle produce as little and as gently as '
              'possible: the less it is handled, the longer it lasts. Conceptual, not to scale.')
    p.panel(24, 46, 852, 290, 'neutral', 'SORT BEFORE ANYTHING IS STORED')
    p.add('<rect x="320" y="100" width="260" height="14" rx="3" fill="#8a7350"/><path d="M336 114v60M564 114v60" stroke="#8a7350" stroke-width="5"/>')
    for i, (k, b) in enumerate([('potato', False), ('onion', False), ('potato', True), ('squash', False), ('carrot', True), ('onion', False)]):
        p.add(produce(350 + i * 40, 90, k, b))
    p.arrow('M330 140L200 210', 'flow', 3)
    p.arrow('M570 140L700 210', 'reverse', 3)
    p.panel(60, 214, 330, 112, 'ok')
    p.add(crate(76, 246, 130))
    for i, k in enumerate(('potato', 'onion', 'squash', 'potato')):
        p.add(produce(96 + i * 30, 238, k))
    p.lines(224, 240, ['✓ STORE: sound,', 'firm, unblemished;', 'label crop and date'], 'tiny ok')
    p.panel(510, 214, 330, 112, 'bad')
    p.add(crate(526, 246, 130, fill='#d9b98a'))
    for i, k in enumerate(('potato', 'carrot', 'onion')):
        p.add(produce(550 + i * 38, 238, k, True))
    p.lines(672, 240, ['USE FIRST: nicked,', 'bruised, split, soft', 'or rotting; rot can', 'spread in storage'], 'tiny warn')
    p.text(450, 196, 'handle gently and as little as possible', 'tiny mute', anchor='middle')
    p.band('Cull any produce that turns soft, slimy, sour-smelling or moldy in storage.')
    return p.svg()


# ---------------------------------------------------------------- Z14-P24 curing
CURE = [('Onions', 'room temperature', 14, 28, 'then cold and dry'),
        ('Potatoes', '50-60 °F', 14, 14, 'then cold, moist and dark')]
DAYS = dict(x0=250, x1=790, max=28)


def dx(day):
    return DAYS['x0'] + day * (DAYS['x1'] - DAYS['x0']) / DAYS['max']


def z14_p24():
    p = Plate('Z14-P24', 'Cure onions and potatoes before storage; winter squash needs no curing',
              'Curing steps from the University of Minnesota Extension on a proportional scale of days. Onions, '
              'harvested when the necks are tight and the scales dry, cure at room temperature for 2 to 4 weeks, then '
              'store cold and dry. Potatoes cure at 50 to 60 degrees F for 14 days, then store cold, moist and dark. '
              'Winter squash, harvested when the shells are hard and before a frost, needs no curing, and the Table '
              'Queen variety should not be cured; it stores cool and dry. Conceptual, not to scale apart from the day '
              'scale.', scale_note='NOT TO SCALE EXCEPT DAY SCALE')
    p.panel(24, 46, 852, 290, 'neutral', 'CURING, IN DAYS (UMN EXTENSION)')
    p.add(f'<path d="M{DAYS["x0"]} 250H{DAYS["x1"]}" stroke="{INK}" stroke-width="1.6"/>')
    for day in (0, 7, 14, 21, 28):
        p.add(f'<path d="M{dx(day):.1f} 250v6" stroke="{INK}" stroke-width="1.4"/>')
        p.text(dx(day), 274, f'{day}', 'tiny', anchor='middle')
    p.text(860, 274, 'days', 'tiny mute', anchor='end')
    for i, (crop, temp, lo, hi, after) in enumerate(CURE):
        y = 96 + i * 66
        p.text(40, y + 18, crop, 'small')
        p.add(f'<rect data-crop="{crop}" data-lo="{lo}" data-hi="{hi}" x="{dx(0):.1f}" y="{y}" width="{dx(lo) - dx(0):.2f}" height="24" fill="{FLOW}"/>')
        if hi > lo:
            p.add(f'<rect x="{dx(lo):.1f}" y="{y}" width="{dx(hi) - dx(lo):.2f}" height="24" fill="{FLOW}" fill-opacity=".45"/>')
        p.text(40, y + 40, temp, 'tiny mute')
        span = f'{lo // 7}-{hi // 7} weeks' if hi > lo else f'{lo} days'
        p.text(dx(0), y + 44, f'{span}, {after}', 'tiny')
    p.text(40, 228, 'Winter squash', 'small')
    p.text(dx(0), 228, 'no curing needed; do not cure Table Queen; store cool and dry', 'tiny warn')
    p.lines(40, 306, ['onions: harvest when necks are tight and scales dry; potatoes for frying keep at 40-50 °F'], 'tiny mute')
    p.band('Mold or damp during curing: improve airflow and cull affected produce.')
    return p.svg()


# ---------------------------------------------------------------- Z14-P25 storage conditions
CHART = dict(x0=110, x1=840, t0=30, t1=65, y0=316, y1=78, rh0=50, rh1=100)
ZONES = [('Cold and moist', 32, 40, 95, '#5f8fa3', 'carrots, beets, cabbage, parsnips, turnips, potatoes'),
         ('Cold and dry', 32, 40, 65, '#9aa59c', 'onions; garlic (refrigerator)'),
         ('Cool and dry', 50, 60, 60, '#c98a3a', 'winter squash, pumpkins')]
SHORT = (55, 'short term: cucumbers, peppers, tomatoes at about 55 °F, moist')


def tx(t):
    c = CHART
    return c['x0'] + (t - c['t0']) * (c['x1'] - c['x0']) / (c['t1'] - c['t0'])


def ry(rh):
    c = CHART
    return c['y0'] - (rh - c['rh0']) * (c['y0'] - c['y1']) / (c['rh1'] - c['rh0'])


def z14_p25():
    p = Plate('Z14-P25', 'Three long-term storage conditions by temperature and humidity',
              'A chart of storage temperature (30 to 65 degrees F) against relative humidity (50 to 100 percent) with the '
              'three long-term conditions the University of Minnesota Extension gives: cold and moist, 32 to 40 F at 95 '
              'percent, for carrots, beets, cabbage, parsnips, turnips and potatoes; cold and dry, 32 to 40 F at 65 '
              'percent, for onions and garlic; and cool and dry, 50 to 60 F at 60 percent, for winter squash and pumpkins. '
              'Cucumbers, peppers and tomatoes need about 55 F with moisture and keep only briefly. 32 F is ideal for the '
              'cold conditions, and shelf life can shorten up to 25 percent for every 10 degrees warmer. Pumpkins are '
              'sensitive below 45 F, and potatoes for frying keep at 40 to 50 F. Conceptual, not to scale apart from the '
              'chart.', scale_note='NOT TO SCALE EXCEPT CHART')
    c = CHART
    p.add(f'<path d="M{c["x0"]} {c["y1"]}V{c["y0"]}H{c["x1"]}" fill="none" stroke="{INK}" stroke-width="1.6"/>')
    for t in (32, 40, 50, 60):
        p.add(f'<path d="M{tx(t):.1f} {c["y0"]}v5" stroke="{INK}" stroke-width="1.4"/><path d="M{tx(t):.1f} {c["y1"]}V{c["y0"]}" stroke="#e3d5cd" stroke-width="1"/>')
        p.text(tx(t), c['y0'] + 21, f'{t}', 'tiny', anchor='middle')
    p.text(860, c['y0'] + 21, '°F', 'tiny mute', anchor='end')
    for rh in (60, 80, 100):
        p.add(f'<path d="M{c["x0"] - 5} {ry(rh):.1f}h5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(c['x0'] - 9, ry(rh) + 5, f'{rh}%', 'tiny', anchor='end')
    p.text(34, 58, 'relative humidity', 'tiny mute')
    for name, lo, hi, rh, color, crops in ZONES:
        y = ry(rh)
        p.add(f'<rect data-zone="{name}" data-lo="{lo}" data-hi="{hi}" data-rh="{rh}" x="{tx(lo):.2f}" y="{y - 9:.2f}" '
              f'width="{tx(hi) - tx(lo):.2f}" height="18" rx="3" fill="{color}"/>')
    p.text(tx(32), ry(95) - 16, 'COLD AND MOIST 32-40 °F, 95%', 'tiny')
    p.lines(tx(40) + 12, ry(95) + 5, ['carrots, beets, cabbage, parsnips,', 'turnips, potatoes (dark)'], 'tiny')
    p.text(tx(32), ry(65) - 16, 'COLD AND DRY 32-40 °F, 65%', 'tiny')
    p.text(tx(32), ry(65) + 30, 'onions; garlic', 'tiny')
    p.text(tx(50), ry(60) - 16, 'COOL AND DRY 50-60 °F, 60%', 'tiny')
    p.text(tx(50), ry(60) + 30, 'winter squash, pumpkins', 'tiny')
    p.add(f'<circle data-short="{SHORT[0]}" cx="{tx(SHORT[0]):.2f}" cy="{ry(90):.2f}" r="7" fill="none" stroke="{REVERSE}" stroke-width="2.4" stroke-dasharray="3 3"/>')
    p.lines(tx(SHORT[0]) - 70, ry(90) + 28, ['short term only: cucumbers,', 'peppers, tomatoes, ~55 °F'], 'tiny warn')
    p.band('32 °F is ideal for cold storage; each 10 °F warmer can cut shelf life up to 25%.')
    return p.svg()


# ---------------------------------------------------------------- Z14-P26 cold room
def z14_p26():
    p = Plate('Z14-P26', 'Check storage conditions with a thermometer and hygrometer, not by guess',
              'A storage room cut away: a thermometer-hygrometer hangs at crate height so readings reflect the produce; '
              'vents let air through because stored vegetables still breathe and need oxygen; clean straw, hay or wood '
              'shavings (free of pesticides) insulate; and crates are protected from rodents. Basements are usually '
              'cool and dry and root cellars cold and moist; a home refrigerator is cold and dry, which suits onions and '
              'garlic, and perforated plastic bags give cold, moist conditions for a moderate time. Read and record '
              'temperature and humidity and move or preserve produce when they drift out of range. Conceptual, not to '
              'scale.')
    p.panel(24, 46, 560, 290, 'neutral', 'COLD ROOM, CUT AWAY')
    p.add('<path d="M44 120H564V320H44z" fill="#ece6d6" stroke="#6b5230" stroke-width="2"/>')
    p.add('<path d="M44 120L84 96H524L564 120" fill="#d9cfb8" stroke="#6b5230" stroke-width="2"/>')
    p.add(crate(90, 262, 130, 50) + crate(250, 262, 130, 50) + crate(410, 262, 130, 50))
    p.add('<rect x="250" y="222" width="22" height="36" rx="4" fill="#ffffff" stroke="#183a30" stroke-width="1.6"/>'
          '<path d="M261 228v22" stroke="#c4472f" stroke-width="3"/><path d="M261 212v10" stroke="#183a30" stroke-width="1.4"/>')
    p.add('<rect x="56" y="140" width="20" height="26" fill="#9cc3cf" stroke="#183a30" stroke-width="1.2"/>'
          '<rect x="532" y="140" width="20" height="26" fill="#9cc3cf" stroke="#183a30" stroke-width="1.2"/>')
    p.arrow('M20 153H54', 'flow', 2.6)
    p.arrow('M554 153H590', 'flow', 2.6)
    p.add(''.join(f'<path d="M{x} 318q6-10 12 0" fill="none" stroke="#c9a46b" stroke-width="2"/>' for x in range(96, 540, 22)))
    p.lines(282, 230, ['thermometer-hygrometer', 'at crate height'], 'tiny')
    p.lines(84, 150, ['vents: produce still breathes'], 'tiny')
    p.lines(70, 196, ['clean straw or wood shavings insulate; keep rodents out'], 'tiny')
    p.panel(592, 46, 284, 290, 'ok', 'WHERE CONDITIONS FIT')
    p.lines(608, 98, ['basement: usually cool and dry', 'root cellar: cold and moist', 'refrigerator (40 °F, 50-60%):',
                      'cold and dry; suits onions', 'and garlic', 'perforated bags in it: cold', 'and moist, for a moderate time'], 'tiny')
    p.lines(608, 290, ['record readings; move or', 'preserve when out of range'], 'tiny ok')
    p.band('Below freezing or well above the range: move or preserve the produce promptly.')
    return p.svg()


# ---------------------------------------------------------------- Z14-P27 ethylene
def z14_p27():
    p = Plate('Z14-P27', 'Keep apples and pears away from produce that ethylene harms',
              'Left: apples and pears give off ethylene as they ripen. Right, effects reported in USDA Agriculture '
              'Handbook 66: carrots exposed to ethylene turn bitter (isocoumarin); cabbage yellows, wilts and drops '
              'leaves; dark-green winter squash such as Hubbard can turn orange-yellow and lose stems; potatoes are not '
              'very sensitive, though high levels can start sprouting; and cucumbers should not be stored with apples or '
              'tomatoes. Onions have little ethylene sensitivity but should be kept from produce that absorbs odors. '
              'Store fruit in a separate space. Conceptual, not to scale.')
    p.panel(24, 46, 300, 290, 'bad', 'ETHYLENE SOURCES')
    for i in range(3):
        p.add(f'<circle cx="{90 + i * 46}" cy="150" r="18" fill="#c4472f" stroke="{INK}" stroke-width="1.4"/><path d="M{90 + i * 46} 132v-8" stroke="#5a4020" stroke-width="2"/>')
    for px in (112, 178):
        p.add(f'<path d="M{px} 196q-9 6-7 17q-12 7-11 20q2 14 18 14q16 0 18-14q1-13-11-20q2-11-7-17z" fill="#c9c06a" stroke="#183a30" stroke-width="1.4"/>'
              f'<path d="M{px} 196v-8" stroke="#5a4020" stroke-width="2"/>')
    for k in range(4):
        p.add(f'<path d="M{230 + k * 8} {140 + k * 18}q16-8 32 0t32 0" fill="none" stroke="#8b3825" stroke-width="1.8" stroke-dasharray="4 4"/>')
    p.lines(40, 102, ['apples, pears: ethylene', 'rises as they ripen'], 'tiny')
    p.lines(40, 290, ['store fruit in a separate', 'space from vegetables'], 'tiny warn')
    p.panel(332, 46, 544, 290, 'neutral', 'WHAT ETHYLENE DOES (USDA HANDBOOK 66)')
    rows = [('carrots', 'turn bitter (isocoumarin)'), ('cabbage', 'yellows, wilts, drops leaves'),
            ('dark-green squash', 'skin turns orange-yellow; stems drop'), ('potatoes', 'not very sensitive; high levels may sprout'),
            ('cucumbers', 'keep away from apples and tomatoes (UMN)'), ('onions', 'keep apart from odor-absorbing produce')]
    for i, (crop, effect) in enumerate(rows):
        y = 104 + i * 36
        p.add(cross(354, y - 5, 8) if crop not in ('potatoes', 'onions') else check(354, y - 5, 8, color='#7c8c95'))
        p.text(372, y, crop, 'tiny')
        p.text(520, y, effect, 'tiny')
    p.band('Bitter carrots or yellowing cabbage in storage: move fruit away and improve airflow.')
    return p.svg()


PLATES = {'Z14-P23': z14_p23, 'Z14-P24': z14_p24, 'Z14-P25': z14_p25, 'Z14-P26': z14_p26, 'Z14-P27': z14_p27}


def checks():
    from xml.etree import ElementTree
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    root = ElementTree.fromstring(z14_p24())
    bars = {e.get('data-crop'): e for e in root.iter(ns + 'rect') if e.get('data-crop')}
    bars_ok = all(abs(float(e.get('width')) - (dx(int(e.get('data-lo'))) - dx(0))) < 0.01 for e in bars.values())
    out['Z14-P24'] = dict(bars={k: (e.get('data-lo'), e.get('data-hi')) for k, e in bars.items()}, accepted=bars_ok and set(bars) == {'Onions', 'Potatoes'})
    root = ElementTree.fromstring(z14_p25())
    zones = [e for e in root.iter(ns + 'rect') if e.get('data-zone')]
    zone_ok = all(abs(float(e.get('x')) - tx(float(e.get('data-lo')))) < 0.01 and
                  abs(float(e.get('x')) + float(e.get('width')) - tx(float(e.get('data-hi')))) < 0.01 and
                  abs(float(e.get('y')) + 9 - ry(float(e.get('data-rh')))) < 0.01 for e in zones)
    got = sorted((e.get('data-zone'), e.get('data-lo'), e.get('data-hi'), e.get('data-rh')) for e in zones)
    want = sorted([('Cold and moist', '32', '40', '95'), ('Cold and dry', '32', '40', '65'), ('Cool and dry', '50', '60', '60')])
    out['Z14-P25'] = dict(zones=got, accepted=zone_ok and got == want)
    for page in ('Z14-P23', 'Z14-P26', 'Z14-P27'):
        svg = PLATES[page]()
        key = {'Z14-P23': 'USE FIRST', 'Z14-P26': 'crate height', 'Z14-P27': 'isocoumarin'}[page]
        out[page] = dict(accepted=key in svg)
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
    print(f'{len(PLATES)} batch W2C-B14 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
