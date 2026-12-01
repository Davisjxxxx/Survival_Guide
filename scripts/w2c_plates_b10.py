"""Wave 2C batch W2C-B10: heat, smoke and dust around people and vehicles.

Plates draw the six AirNow AQI categories on a proportional scale with EPA's actions for
sensitive groups and everyone else; a parked car's interior heating through the values a
peer-reviewed study reports; and why a car stopped in a dust storm must sit dark and far off
the pavement. Checks: AQI band widths match EPA's ranges; the heating curve passes through
+32 F at 30 minutes (80 percent of the hour's rise) and +40 F at 60 minutes.
Sources: claims D27, D28, E32, E33 (read 2026-11-28). Run with --out, --write or --check.
"""
import argparse
from math import exp, log
from pathlib import Path

from w2c_svg import FLOW, INK, REVERSE, Plate, check, cross, person

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'
AQI = [('Good', 0, 50, '#5aa469', 'be active outside', 'be active outside'),
       ('Moderate', 51, 100, '#e8d44d', 'unusually sensitive: shorter, easier', 'good day to be active'),
       ('Sensitive groups', 101, 150, '#ee8f3a', 'shorter, less intense, more breaks', 'less likely to be affected'),
       ('Unhealthy', 151, 200, '#d64b3a', 'avoid long or intense activity', 'reduce long or intense activity'),
       ('Very unhealthy', 201, 300, '#8d4fa0', 'avoid all outdoor activity', 'avoid long or intense activity'),
       ('Hazardous', 301, 500, '#7a2234', 'remain indoors, keep activity low', 'avoid all outdoor activity')]
BAR = dict(x0=60, x1=840, y=72, h=14, amax=500)
CURVE = dict(x0=96, x1=420, y0=280, y1=96, tmax=60, rmax=45.0, rise60=40.0, frac30=0.8)


def ax(a):
    b = BAR
    return b['x0'] + a * (b['x1'] - b['x0']) / b['amax']


def rise(t):
    """Schematic interior rise (F) after t minutes through the study's summary values."""
    tau = 30 / log(1 / (1 / CURVE['frac30'] - 1))
    amp = CURVE['rise60'] / (1 - exp(-60 / tau))
    return amp * (1 - exp(-t / tau))


def cx(t):
    c = CURVE
    return c['x0'] + t * (c['x1'] - c['x0']) / c['tmax']


def cy(r):
    c = CURVE
    return c['y0'] - r * (c['y0'] - c['y1']) / c['rmax']


# ---------------------------------------------------------------- Z15-P32
def z15_p32():
    b = BAR
    p = Plate('Z15-P32', 'AirNow AQI categories and what sensitive groups and everyone else do',
              'Top: the six AirNow Air Quality Index categories drawn to scale from 0 to 500: Good 0 to 50, Moderate 51 to '
              '100, Unhealthy for Sensitive Groups 101 to 150, Unhealthy 151 to 200, Very Unhealthy 201 to 300 and Hazardous '
              '301 to 500. Below, for each category, EPA\'s action for sensitive groups (heart or lung disease, older adults, '
              'children and teens, outdoor workers) and for everyone else, from being active outside up to avoiding all '
              'outdoor activity. Without air conditioning in extreme heat, a closed house can itself be dangerous. '
              'Conceptual, not to scale apart from the AQI bar.', scale_note='NOT TO SCALE EXCEPT AQI BAR')
    for name, lo, hi, color, _, _ in AQI:
        p.add(f'<rect data-lo="{lo}" data-hi="{hi}" x="{ax(lo):.2f}" y="{b["y"]}" width="{ax(hi) - ax(lo):.2f}" height="{b["h"]}" fill="{color}"/>')
    for a in (0, 50, 100, 150, 200, 300, 500):
        p.add(f'<path d="M{ax(a):.2f} {b["y"] + b["h"]}v5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(ax(a), b['y'] + b['h'] + 19, str(a), 'tiny', anchor='middle')
    p.text(40, 128, 'AQI category', 'tiny mute')
    p.text(300, 128, 'sensitive groups', 'tiny mute')
    p.text(600, 128, 'everyone else', 'tiny mute')
    for i, (name, lo, hi, color, sens, all_) in enumerate(AQI):
        y = 152 + i * 30
        p.add(f'<rect x="40" y="{y - 14}" width="16" height="16" rx="3" fill="{color}" stroke="{INK}" stroke-width="1"/>')
        p.text(64, y, f'{name} {lo}-{hi}', 'tiny')
        p.text(300, y, sens, 'tiny')
        p.text(600, y, all_, 'tiny')
    p.lines(40, 336, ['Offline without AirNow: treat heavy smoke or irritation as severe; no A/C in extreme heat: seek cooled space.'], 'tiny warn')
    p.band('Wheezing or chest tightness: clean air now, rescue inhaler; call 911 if severe or seek care.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P32
def z12_p32():
    c = CURVE
    p = Plate('Z12-P32', 'A closed parked car heats fast; wait in shade beside it',
              'Left: the rise in a parked car\'s interior temperature over 60 minutes on clear days, drawn as a schematic '
              'curve through the values a study of a dark sedan reports: about 40 degrees F hotter after an hour, 80 percent '
              'of that within the first 30 minutes, at outside temperatures of 72 to 96 F; windows cracked open did not slow '
              'it. Right: in a breakdown, people rest in shade beside the car, off hot asphalt, with the hood raised so '
              'searchers can see it, instead of sitting inside or walking away into the heat. Conceptual, not to scale '
              'apart from the curve.', scale_note='NOT TO SCALE EXCEPT CURVE')
    p.panel(24, 46, 440, 290, 'bad', '✕ INSIDE A PARKED CAR')
    p.panel(478, 46, 398, 290, 'ok', '✓ SHADE BESIDE THE CAR')
    p.add(f'<path d="M{c["x0"]} {c["y1"]}V{c["y0"]}H{c["x1"]}" fill="none" stroke="{INK}" stroke-width="1.8"/>')
    for t in range(0, 61, 10):
        p.add(f'<path d="M{cx(t):.1f} {c["y0"]}v5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(cx(t), c['y0'] + 19, str(t), 'tiny', anchor='middle')
    p.text((c['x0'] + c['x1']) / 2, c['y0'] + 44, 'minutes parked', 'tiny', anchor='middle')
    for r in (0, 10, 20, 30, 40):
        p.add(f'<path d="M{c["x0"] - 5} {cy(r):.1f}H{c["x1"]}" stroke="#e3d5cd" stroke-width="1"/>')
        p.text(c['x0'] - 9, cy(r) + 5, f'+{r}', 'tiny', anchor='end')
    pts = [(t / 2, rise(t / 2)) for t in range(0, 121)]
    p.add('<path d="M' + 'L'.join(f'{cx(t):.2f} {cy(r):.2f}' for t, r in pts) + f'" fill="none" stroke="{REVERSE}" stroke-width="3"/>')
    for t in (30, 60):
        p.add(f'<circle data-minute="{t}" data-rise="{rise(t):.3f}" cx="{cx(t):.2f}" cy="{cy(rise(t)):.2f}" r="5" fill="{REVERSE}"/>')
    p.lines(214, 222, ['+32 °F by 30 min (80%)', '+40 °F by 60 min'], 'tiny warn')
    p.lines(214, 266, ['cracked windows: no slower'], 'tiny')
    p.text(42, 96, '°F', 'tiny')
    p.add('<path d="M494 276H860" stroke="#8a7350" stroke-width="3"/>')
    p.add('<path d="M500 262v-30h30l26-28h80l24 28h30v30z" fill="#9aa59c" stroke="#183a30" stroke-width="2.2"/>'
          '<circle cx="534" cy="264" r="11" fill="#2f3b40"/><circle cx="660" cy="264" r="11" fill="#2f3b40"/>'
          '<path d="M690 232l26-38 8 4-20 34z" fill="#9aa59c" stroke="#183a30" stroke-width="2"/>'
          '<path d="M600 204v-36" stroke="#2f3b40" stroke-width="2"/><path d="M600 168l20 6-20 6z" fill="#c4472f"/>')
    p.add('<path d="M640 206L852 196" stroke="#7c8c95" stroke-width="2.4"/><path d="M640 206L852 196l0 8L640 212z" fill="#d9a441" fill-opacity=".85"/>'
          '<path d="M850 200v76" stroke="#7c8c95" stroke-width="3"/>')
    p.add('<path d="M736 274h96" stroke="#8a7350" stroke-width="5"/>')
    p.add(person(760, 272, 50) + person(810, 272, 50))
    p.lines(494, 96, ['shade tarp on the shaded side, off asphalt'], 'tiny')
    p.lines(494, 318, ['hood up, bright cloth: stay visible'], 'tiny')
    p.band('Stay in shade beside car, never walk into heat; cool heat illness; call 911/SOS if signal.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P33
def car_side(x, y, fill, lights=False):
    out = (f'<path d="M{x} {y + 30}v-14l18-4 16-16h60l18 16 20 4v14z" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
           f'<circle cx="{x + 28}" cy="{y + 32}" r="8" fill="#2f3b40"/><circle cx="{x + 104}" cy="{y + 32}" r="8" fill="#2f3b40"/>')
    if lights:
        out += (f'<rect x="{x - 4}" y="{y + 14}" width="6" height="8" fill="#e0453a"/>'
                f'<path d="M{x - 6} {y + 18}h-26" stroke="#e0453a" stroke-width="3" stroke-opacity=".5"/>')
    return out


def z12_p33():
    p = Plate('Z12-P33', 'In a dust storm, pull far off the road and sit dark',
              'A wall of blowing dust over a highway. Crossed out: a car stopped on the shoulder with its tail lights lit; a '
              'following driver steers toward the lights and hits it. Correct: a car pulled off the pavement as far as '
              'possible, stopped with the emergency brake set, lights off and the driver\'s foot off the brake so the tail '
              'lights are dark, waiting inside until the dust passes, which usually takes only a few minutes. If pulling off '
              'is impossible, drive at a speed suited to the visibility with lights on and sound the horn now and then. '
              'Conceptual, not to scale.')
    p.panel(24, 46, 852, 214, 'neutral', 'DUST WALL OVER THE HIGHWAY')
    p.add('<path d="M40 74q82-20 164 0t164 0 164 0 164 0 164 0V246H40z" fill="#b89a6a" fill-opacity=".45"/>')
    p.add('<path d="M40 150H860M40 214H860" stroke="#4c5d55" stroke-width="3"/><path d="M40 182H860" stroke="#ffffff" stroke-width="3" stroke-dasharray="18 14"/>')
    p.add('<path d="M40 214h820v32h-820z" fill="#c9b48a" fill-opacity=".7"/>')
    p.add(car_side(330, 152, '#9aa59c', lights=True))
    p.add(car_side(150, 152, '#7c8c95'))
    p.arrow('M290 172L322 172', 'reverse', 3)
    p.add(cross(310, 140, 11))
    p.lines(60, 100, ['✕ stopped at the road edge, tail lights lit:', 'the driver behind steers into it'], 'tiny warn')
    p.add(car_side(640, 216, '#5f8fa3'))
    p.add(check(796, 222, 11))
    p.lines(560, 100, ['✓ far off the pavement, dark:', 'lights off, emergency brake on,', 'foot off the brake'], 'tiny ok')
    p.panel(24, 270, 852, 66, 'ok')
    p.lines(40, 296, ['wait inside until the dust passes (usually a few minutes); cannot pull off: speed for visibility,'], 'tiny')
    p.lines(40, 317, ['lights on, horn now and then'], 'tiny')
    p.band('Never drive blind into a dense dust wall or step out onto a highway shoulder in the dust.')
    return p.svg()


PLATES = {'Z15-P32': z15_p32, 'Z12-P32': z12_p32, 'Z12-P33': z12_p33}


def checks():
    from xml.etree import ElementTree
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    root = ElementTree.fromstring(z15_p32())
    bands = [e for e in root.iter(ns + 'rect') if e.get('data-lo')]
    widths_ok = all(abs(float(e.get('width')) - (ax(float(e.get('data-hi'))) - ax(float(e.get('data-lo'))))) < 0.01 for e in bands)
    ranges = [(int(e.get('data-lo')), int(e.get('data-hi'))) for e in bands]
    out['Z15-P32'] = dict(bands=ranges, widths_proportional=widths_ok,
                          accepted=widths_ok and ranges == [(0, 50), (51, 100), (101, 150), (151, 200), (201, 300), (301, 500)])
    root = ElementTree.fromstring(z12_p32())
    marks = {int(e.get('data-minute')): float(e.get('data-rise')) for e in root.iter(ns + 'circle') if e.get('data-minute')}
    out['Z12-P32'] = dict(rise_30=round(marks[30], 2), rise_60=round(marks[60], 2),
                          accepted=abs(marks[60] - 40.0) < 0.01 and abs(marks[30] - 32.0) < 0.01)
    p33 = z12_p33()
    out['Z12-P33'] = dict(lights_off='lights off' in p33, foot_off='foot off the brake' in p33,
                          accepted='lights off' in p33 and 'foot off the brake' in p33)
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
    print(f'{len(PLATES)} batch W2C-B10 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
