"""Wave 2C batch W2C-B09: cold, wind and winter-storm hazards.

Plates draw how wind speeds heat loss from exposed skin (and why objects cool only to air
temperature), the NWS wind chill computed from its published formula, sweat management by
work and rest phase, the stranded-vehicle exhaust hazard, and ice loading on trees and lines.
The wind chill curves are generated from the formula and checked point by point.
Sources: NWS wind chill, winter storm, ice storm and high-wind pages (claims E28-E31).
Run with --out DIR, --write or --check.
"""
import argparse
from pathlib import Path

from w2c_svg import AIR, FLOW, INK, REVERSE, WATER, WATER_EDGE, Plate, check, cross, person

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'
CHART = dict(x0=110, x1=500, vmin=5, vmax=40, y_hi=84, y_lo=286, wc_hi=5.0, wc_lo=-45.0)
TEMPS = (10, 0, -10)
SNOW = '#f4f7f8'
ICE = '#cfe6ef'


def wind_chill(t, v):
    """NWS wind chill (F) for air temperature t (F) and wind speed v (mph)."""
    return 35.74 + 0.6215 * t - 35.75 * v ** 0.16 + 0.4275 * t * v ** 0.16


def cx(v):
    c = CHART
    return c['x0'] + (v - c['vmin']) * (c['x1'] - c['x0']) / (c['vmax'] - c['vmin'])


def cy(wc):
    c = CHART
    return c['y_hi'] + (c['wc_hi'] - wc) * (c['y_lo'] - c['y_hi']) / (c['wc_hi'] - c['wc_lo'])


def face(x, y, covered=False):
    out = f'<circle cx="{x}" cy="{y}" r="34" fill="#d9b49a" stroke="{INK}" stroke-width="2"/><path d="M{x + 32} {y - 4}l12 8-12 6" fill="#d9b49a" stroke="{INK}" stroke-width="2"/>'
    if covered:
        out += (f'<path d="M{x - 36} {y - 6}q36-50 72 0v40q-36 20-72 0z" fill="#4c6a7a" stroke="{INK}" stroke-width="2"/>'
                f'<rect x="{x + 4}" y="{y - 18}" width="34" height="16" rx="7" fill="#9cc3cf" stroke="{INK}" stroke-width="2"/>')
    return out


# ---------------------------------------------------------------- Z12-P02
def z12_p02():
    p = Plate('Z12-P02', 'Wind speeds heat loss from exposed skin; objects cool only to air temperature',
              'Three views of the same face at an air temperature of minus 5 degrees F. Calm: exposed skin loses heat '
              'slowly. Wind: the same skin loses heat much faster; in the NWS example the wind chill is minus 31 degrees F, '
              'yet a water bottle or radiator cools only to minus 5 degrees F, never below the air temperature. Covered: '
              'hood, face mask and goggles cover the skin and companions check each other\'s faces for pale, waxy or numb '
              'patches. Conceptual, not to scale.')
    p.panel(24, 46, 270, 290, 'neutral', 'CALM, -5 °F AIR')
    p.panel(308, 46, 300, 290, 'bad', 'WIND, -5 °F AIR')
    p.panel(622, 46, 254, 290, 'ok', '✓ COVERED')
    p.add(face(120, 150))
    for k in range(2):
        p.arrow(f'M{170 + k * 4} {136 + k * 22}h26', 'air', 2.2)
    p.lines(40, 240, ['exposed skin loses', 'heat slowly'], 'tiny')
    p.add(face(390, 150))
    for k in range(4):
        p.arrow(f'M{440} {118 + k * 18}h{56 + k * 4}', 'reverse', 2.8)
    for k in range(3):
        p.add(f'<path d="M318 {104 + k * 34}q18-8 36 0" fill="none" stroke="{AIR}" stroke-width="2.4"/>')
    p.lines(324, 228, ['wind chill -31 °F:', 'skin loses heat faster'], 'tiny')
    p.add(f'<rect x="530" y="228" width="26" height="44" rx="6" fill="{ICE}" stroke="{INK}" stroke-width="1.8"/>'
          f'<rect x="536" y="220" width="14" height="9" fill="#5f8fa3"/>')
    p.lines(324, 290, ['a bottle cools only to', '-5 °F, never below'], 'tiny')
    p.add(face(700, 150, covered=True))
    p.lines(638, 228, ['hood, face mask, goggles;', 'buddies check faces for', 'pale, waxy, numb patches'], 'tiny')
    p.band('Numb, hard or waxy skin, or a wind-chill warning: get into warm, wind-blocked shelter now.')
    return p.svg()


# ---------------------------------------------------------------- Z15-P11
def z15_p11():
    c = CHART
    p = Plate('Z15-P11', 'Wind chill from the NWS formula and the 30-minute example',
              'Wind chill computed with the NWS formula, 35.74 + 0.6215T minus 35.75 times V to the 0.16 plus 0.4275T '
              'times V to the 0.16, for air temperatures of 10, 0 and minus 10 degrees F and wind speeds from 5 to 40 '
              'mph. The NWS example is marked: air at 0 F with a 15 mph wind gives a wind chill of minus 19 F, at which '
              'exposed skin can freeze in 30 minutes. Wind chill assumes no sun; bright sun can raise it by 10 to 18 F. '
              'Right: during extreme cold, every patch of skin is covered and outdoor time is limited to brief essential '
              'tasks. Conceptual, not to scale apart from the wind chill curves.', scale_note='NOT TO SCALE EXCEPT CURVES')
    p.panel(24, 46, 580, 290, 'neutral', 'WIND CHILL (NWS FORMULA)')
    p.panel(618, 46, 258, 290, 'ok', '✓ EXTREME COLD')
    p.add(f'<path d="M{c["x0"]} {c["y_hi"]}V{c["y_lo"]}H{c["x1"]}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    for v in range(5, 41, 5):
        p.add(f'<path d="M{cx(v):.1f} {c["y_lo"]}v5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(cx(v), c['y_lo'] + 18, str(v), 'tiny', anchor='middle')
    p.text((c['x0'] + c['x1']) / 2, c['y_lo'] + 40, 'wind speed, mph', 'tiny', anchor='middle')
    for wc in range(0, -50, -10):
        p.add(f'<path d="M{c["x0"] - 5} {cy(wc):.1f}H{c["x1"]}" stroke="#d5dbd3" stroke-width="1"/>')
        p.text(c['x0'] - 9, cy(wc) + 5, f'{wc}', 'tiny', anchor='end')
    p.text(44, 100, '°F', 'tiny')
    for t, shade in zip(TEMPS, ('#7ea08d', FLOW, '#183a30')):
        pts = [(v, wind_chill(t, v)) for v in range(5, 41, 5)]
        d = 'M' + 'L'.join(f'{cx(v):.2f} {cy(w):.2f}' for v, w in pts)
        p.add(f'<path data-air="{t}" d="{d}" fill="none" stroke="{shade}" stroke-width="3"/>')
        for v, w in pts:
            p.add(f'<circle data-air="{t}" data-wind="{v}" data-wc="{w:.2f}" cx="{cx(v):.2f}" cy="{cy(w):.2f}" r="2.6" fill="{shade}"/>')
        p.text(c['x1'] + 6, cy(pts[-1][1]) + 5, f'{t} °F air', 'tiny')
    ex = wind_chill(0, 15)
    p.add(f'<circle id="nws-example" cx="{cx(15):.2f}" cy="{cy(ex):.2f}" r="8" fill="none" stroke="{REVERSE}" stroke-width="2.6"/>')
    p.lead((cx(15) + 6, cy(ex) - 6), (300, 112))
    p.lines(306, 104, ['0 °F, 15 mph: -19 °F;', 'skin can freeze in 30 min'], 'tiny warn')
    p.lines(634, 96, ['cover every patch of', 'skin: mask, goggles,', 'mittens, hood'], 'tiny')
    p.lines(634, 178, ['brief essential tasks', 'only; buddy face checks'], 'tiny')
    p.lines(634, 248, ['sun can raise wind chill', 'by 10 to 18 °F; the', 'chart assumes none'], 'tiny')
    p.band('Tingling or numb white skin, or shivering and clumsiness: stop the exposure and get warm.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P03
def z12_p03():
    p = Plate('Z12-P03', 'Vent while working, seal and add a dry layer at rest',
              'One winter route in two phases. Working uphill: vents open and a layer off before sweating starts, at a '
              'steady pace that keeps sweat low, because sweating can lead to a chill and hypothermia. Resting: vents '
              'closed, out of the wind and a dry insulating layer pulled on at once. Crossed out: climbing zipped in a '
              'heavy parka until soaked, then shivering at the stop. Conceptual, not to scale.')
    p.panel(24, 46, 852, 196, 'ok', '✓ WORK, THEN REST')
    p.add(f'<path d="M40 228L380 120L460 120L860 120V232H40z" fill="{SNOW}" stroke="#9aa59c" stroke-width="1.6"/>')
    p.add(person(210, 176, 64, fill='#5a6f78'))
    p.add('<path d="M196 130l-14-10M224 130l14-10" stroke="#9b7fd4" stroke-width="3"/>')
    for k in range(3):
        p.arrow(f'M{240 + k * 6} {116 + k * 10}l22-10', 'air', 2)
    p.lines(260, 90, ['WORK: vents open, layer', 'off, steady pace'], 'tiny')
    p.add('<path d="M520 120q4-46 46-50q40 0 44 50z" fill="#8f9a93" stroke="#183a30" stroke-width="2"/>')
    for k in range(3):
        p.arrow(f'M{470} {84 + k * 12}h40', 'air', 2)
    p.add(person(640, 120, 64, fill='#b35c3a'))
    p.lines(660, 150, ['REST: vents closed, out of', 'the wind, dry layer on'], 'tiny')
    p.panel(24, 252, 852, 84, 'bad', '✕ ZIPPED PARKA UPHILL')
    p.lines(40, 302, ['soaked base layer, then shivering at the stop: sweating can lead to a chill and hypothermia'], 'tiny')
    p.lines(40, 323, ['keep the base layer dry; carry a dedicated dry layer at the top of the pack'], 'tiny')
    p.band('Wet clothing, rising wind and no dry spares: end travel and move to warm refuge now.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P09
def car(x, y, fill='#7c8c95'):
    return (f'<path d="M{x} {y + 50}v-22l26-6 26-28h96l30 28 32 6v22z" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
            f'<path d="M{x + 58} {y + 18}l20-22h36v22zM{x + 120} {y + 18}v-22h28l22 22z" fill="#cfe6ef" stroke="{INK}" stroke-width="1.6"/>'
            f'<circle cx="{x + 48}" cy="{y + 52}" r="13" fill="#2f3b40"/><circle cx="{x + 176}" cy="{y + 52}" r="13" fill="#2f3b40"/>')


def z12_p09():
    p = Plate('Z12-P09', 'Stranded in snow: winter supplies and the exhaust hazard',
              'Left: a stranded vehicle with warm supplies inside and a bright cloth for visibility. The drawing '
              'summarizes NWS emergency heating precautions for a vehicle stuck in a winter storm: about 10 minutes '
              'of engine operation each hour, an exhaust outlet verified clear from safe access, and a window open '
              'a little. If the exhaust cannot be checked safely, keep the engine off. These precautions do not '
              'certify safe air. Right: snow obstructs a tailpipe and exhaust can enter the cabin. CO has no warning '
              'smell. Suspected exposure requires immediate escape to fresh air without waiting for equipment '
              'checks, and an emergency call when communication works. No routine charging authorization is shown. '
              'Conceptual, not to scale.')
    p.panel(24, 46, 540, 290, 'neutral', 'STRANDED: BOUNDED PRECAUTIONS')
    p.panel(578, 46, 298, 290, 'bad', '✕ BLOCKED TAILPIPE')
    p.add(f'<path d="M40 268q120-30 260-6t250-10V320H40z" fill="{SNOW}" stroke="#9aa59c" stroke-width="1.6"/>')
    p.add(car(150, 196))
    p.add('<path d="M330 216v-70" stroke="#2f3b40" stroke-width="2"/><path d="M330 146l26 8-26 8z" fill="#c4472f"/>')
    p.add('<path d="M154 238h-24" stroke="#4a4f52" stroke-width="5"/><path d="M118 230q-10 -14 -2 -28M108 230q-12 -16 -4 -32" fill="none" stroke="#9aa59c" stroke-width="2"/>')
    p.add('<rect x="244" y="194" width="10" height="20" fill="#ffffff" stroke="#183a30" stroke-width="1"/>')
    p.lines(40, 96, ['exhaust clear before use;', 'check only from safe access'], 'tiny')
    p.lead((96, 120), (128, 226))
    p.lines(372, 152, ['bright cloth on', 'the antenna'], 'tiny')
    p.lines(372, 210, ['window open a little'], 'tiny')
    p.lead((370, 206), (256, 202))
    p.add('<circle cx="396" cy="104" r="16" fill="#ffffff" stroke="#183a30" stroke-width="2"/><path d="M396 104v-10M396 104l7 4" stroke="#183a30" stroke-width="2"/>')
    p.lines(418, 100, ['heat only: about', '10 min each hour'], 'tiny')
    p.lines(40, 296, ['kit and blankets inside; stay awake;', 'clearance/window do not prove safe air'], 'tiny')
    p.add(f'<path d="M594 268q80-20 266-6V320H594z" fill="{SNOW}" stroke="#9aa59c" stroke-width="1.6"/>')
    p.add(car(620, 196, '#9aa59c'))
    p.add(f'<path d="M596 232h30v24h-30z" fill="{SNOW}" stroke="#9aa59c" stroke-width="1.2"/>')
    for k in range(3):
        p.arrow(f'M{640 + k * 18} {236 - k * 4}q20-30 {50 - k * 6}-22', 'reverse', 2.2)
    p.add(cross(830, 112, 12))
    p.lines(594, 96, ['snow-blocked tailpipe:', 'exhaust and CO can enter'], 'tiny warn')
    p.lines(594, 296, ['CO has no warning smell.', 'Suspected exposure: escape now.'], 'tiny warn')
    p.band('CO suspected: fresh air now; call 911 if signal. Never walk blind in blowing snow.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P10
def z12_p10():
    p = Plate('Z12-P10', 'Ice storms load trees and lines; stay indoors and away from downed wires',
              'Glaze from freezing rain coats a tree and a power line until a limb breaks and the line comes down; '
              'heavy ice can bring down trees and topple utility poles. Nobody goes near the downed line, which is '
              'reported to the police or 911. Even small amounts of ice make steps and roads dangerous. People wait '
              'indoors, where the outage can last days. Conceptual, not to scale.')
    p.panel(24, 46, 560, 290, 'bad', '✕ GLAZE LOAD AND DOWNED LINE')
    p.panel(598, 46, 278, 290, 'ok', '✓ WAIT INDOORS')
    p.add('<path d="M120 320V170" stroke="#5b4630" stroke-width="12"/>')
    for d in ('M120 200q-40-30-80-34', 'M120 186q40-40 90-44', 'M120 230q50-10 96 10'):
        p.add(f'<path d="{d}" fill="none" stroke="#5b4630" stroke-width="6"/><path d="{d}" fill="none" stroke="{ICE}" stroke-width="3" stroke-dasharray="10 3"/>')
    p.add('<path d="M218 240l60 70" stroke="#5b4630" stroke-width="6"/><path d="M216 238l6-6M222 246l-8-2" stroke="#8b3825" stroke-width="2"/>')
    p.add('<path d="M440 320V110M422 120h36" stroke="#5b4630" stroke-width="7"/>')
    p.add(f'<path d="M40 146Q240 186 440 124" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M40 146Q240 186 440 124" fill="none" stroke="{ICE}" stroke-width="5" stroke-opacity=".7"/>')
    p.add(f'<path d="M440 124Q470 230 380 300" fill="none" stroke="{INK}" stroke-width="2.4"/><path d="M376 296l-8 6 6 4-8 6" fill="none" stroke="#f2c94c" stroke-width="2.6"/>')
    p.add(person(520, 300, 56))
    p.add(cross(476, 270, 11))
    p.lines(40, 98, ['heavy ice brings down', 'trees, poles and lines'], 'tiny')
    p.lines(232, 196, ['never go near a downed', 'line; warn others, call', '911/police if phones work'], 'tiny warn')
    p.add('<path d="M640 230l40-40 40 40v70h-80z" fill="#e9e4d8" stroke="#183a30" stroke-width="2"/>')
    p.add('<rect x="652" y="246" width="20" height="20" fill="#f2c94c"/>')
    p.add(person(704, 296, 40))
    p.add(f'<path d="M760 300h24v-10h24v-10h24" fill="none" stroke="{INK}" stroke-width="2"/><path d="M760 300h72" stroke="{ICE}" stroke-width="5" stroke-opacity=".9"/>')
    p.lines(614, 96, ['stay indoors; the', 'outage can last days'], 'tiny')
    p.lines(614, 160, ['even small amounts of', 'ice: icy steps, roads'], 'tiny')
    p.band('Snapping limbs, downed lines or glare ice: stay indoors; never touch or clear downed wires.')
    return p.svg()


PLATES = {'Z12-P02': z12_p02, 'Z15-P11': z15_p11, 'Z12-P03': z12_p03, 'Z12-P09': z12_p09, 'Z12-P10': z12_p10}


def checks():
    from xml.etree import ElementTree
    ns = '{http://www.w3.org/2000/svg}'
    root = ElementTree.fromstring(z15_p11())
    pts = [e for e in root.iter(ns + 'circle') if e.get('data-wc')]
    formula_ok = all(abs(float(e.get('data-wc')) - wind_chill(float(e.get('data-air')), float(e.get('data-wind')))) < 0.006 for e in pts)
    geometry_ok = all(abs(float(e.get('cx')) - cx(float(e.get('data-wind')))) < 0.006
                      and abs(float(e.get('cy')) - cy(wind_chill(float(e.get('data-air')), float(e.get('data-wind'))))) < 0.006 for e in pts)
    example = round(wind_chill(0, 15))
    out = {'Z15-P11': dict(points=len(pts), formula_values=formula_ok, plotted_positions=geometry_ok, nws_example=example,
                           accepted=formula_ok and geometry_ok and example == -19 and len(pts) == 24)}
    p02, p09, p10 = z12_p02(), z12_p09(), z12_p10()
    out['Z12-P02'] = dict(objects_not_below_air='never below' in p02, accepted='never below' in p02)
    out['Z12-P09'] = dict(engine_interval='10 min each hour' in p09, blocked_tailpipe='BLOCKED TAILPIPE' in p09,
                          immediate_escape='fresh air now' in p09, no_odor_trigger='CO smell' not in p09,
                          no_air_guarantee='do not prove safe air' in p09,
                          accepted='10 min each hour' in p09 and 'BLOCKED TAILPIPE' in p09
                          and 'fresh air now' in p09 and 'CO smell' not in p09 and 'do not prove safe air' in p09)
    out['Z12-P10'] = dict(downed_line_rule='never go near a downed' in p10, accepted='never go near a downed' in p10)
    out['Z12-P03'] = dict(accepted='sweating can lead to a chill' in z12_p03())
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
    print(f'{len(PLATES)} batch W2C-B09 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
