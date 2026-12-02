"""Wave 2C batch W2C-B13: life jackets, float plans and radio, marine warning tiers and distress signals.

Plates draw the life-jacket fit, wear, inflatable and child rules; the float plan left ashore
with the radio watch and forecasts; the NWS Grand Rapids warning tiers on a proportional knots
scale with waves growing over the fetch; and the order and lawful use of distress signals.
Checks: tier edges sit at 22, 34, 48 and 64 knots on the scale; drawn wave height grows with
fetch; the distress steps run in order.
Sources: claims X24-X31 (USCG life jacket page; 33 CFR 175; USCG NAVCEN radio page; NOAA
SARSAT FAQ; USCG Auxiliary float plan; NWS Grand Rapids marine definitions; NWS Great Lakes
mariner's guide; NOAA JetStream waves; read 2026-11-28). Run with --out, --write or --check.
"""
import argparse
from math import sin, pi
from pathlib import Path

from w2c_svg import FLOW, INK, REVERSE, WATER, WATER_EDGE, Plate, check, cross, person

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'
VEST = '#e0703a'


def vest_person(x, y, h=70):
    """Standing figure wearing a life jacket (feet at y)."""
    return person(x, y, h) + (f'<rect x="{x - h * .15:.1f}" y="{y - h * .78:.1f}" width="{h * .30:.1f}" height="{h * .30:.1f}" '
                              f'rx="4" fill="{VEST}" stroke="{INK}" stroke-width="1.4"/>')


# ---------------------------------------------------------------- Z12-P62 life jackets
def z12_p62():
    p = Plate('Z12-P62', 'A life jacket works only when it fits, is worn and is serviceable',
              'Four checks from the U.S. Coast Guard. Snug fit: lifted at the shoulders, a worn life jacket must not '
              'rise above the chin or ears; check the label for weight and chest size and try it in the water. Worn, not '
              'stowed: cold shock can begin at once, so a jacket under a seat cannot help at capsize; people in a canoe '
              'wear theirs. Inflatables: a full cylinder and every status indicator green, or the jacket is not '
              'serviceable, and inflatables are not for weak or non-swimmers. Children under 13 must wear one while under '
              'way unless below decks or in an enclosed cabin, under federal law; states may add rules. Conceptual, not '
              'to scale.')
    w, h = 422, 141
    cells = [(24, 46, 'ok', '✓ SNUG: CANNOT RIDE UP'), (454, 46, 'ok', '✓ WORN, NOT STOWED'),
             (24, 195, 'neutral', 'INFLATABLES'), (454, 195, 'neutral', 'CHILDREN UNDER 13')]
    for x0, y0, kind, title in cells:
        p.panel(x0, y0, w, h, kind, title)
    # fit
    p.add(vest_person(80, 176, 92))
    p.add('<path d="M58 96h44" stroke="#8b3825" stroke-width="1.6" stroke-dasharray="5 4"/>')
    p.arrow('M66 132V112', 'reverse', 2.4)
    p.arrow('M94 132V112', 'reverse', 2.4)
    p.lines(130, 98, ['lift at the shoulders: it must not', 'rise above the chin or ears;', 'check label weight and chest size'], 'tiny')
    # worn
    p.add(vest_person(520, 174, 54) + vest_person(590, 174, 54))
    p.add(f'<path d="M470 160q90 22 180 0l-10 16h-160z" fill="#9aa59c" stroke="{INK}" stroke-width="1.8"/>')
    p.add(check(640, 104, 10))
    p.lines(668, 98, ['cold shock can start', 'at once: a stowed', 'jacket cannot help', 'at capsize'], 'tiny')
    # inflatables
    p.add(f'<rect x="44" y="236" width="70" height="40" rx="8" fill="#e8c547" stroke="{INK}" stroke-width="1.6"/>'
          f'<rect x="54" y="246" width="26" height="12" rx="4" fill="#8f9aa0"/><circle cx="96" cy="252" r="7" fill="#3f9a4f" stroke="{INK}" stroke-width="1.2"/>')
    p.add(f'<rect x="44" y="284" width="70" height="40" rx="8" fill="#e8c547" stroke="{INK}" stroke-width="1.6"/>'
          f'<rect x="54" y="294" width="26" height="12" rx="4" fill="#ffffff" stroke="#8f9aa0"/><circle cx="96" cy="300" r="7" fill="#c4472f" stroke="{INK}" stroke-width="1.2"/>')
    p.add(check(130, 256, 9), cross(130, 304, 9))
    p.lines(150, 246, ['full cylinder, every indicator', 'green: serviceable; otherwise', 'not; inflatables are not for', 'weak or non-swimmers'], 'tiny')
    # children
    p.add(vest_person(500, 318, 62))
    p.lines(540, 246, ['must wear one while under way', '(federal law) unless below decks', 'or in an enclosed cabin;', 'states may add rules'], 'tiny')
    p.band('Never launch with missing, damaged, unbuckled or wrong-size life jackets.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P63 float plan, radio, forecasts
def z12_p63():
    p = Plate('Z12-P63', 'Leave a float plan ashore, keep a radio watch and check marine forecasts',
              'Left: a float plan left with a reliable person ashore, recording the vessel and its colors and '
              'registration, the people aboard, the launch, route and destination, radios, MMSI and beacons, and a '
              'check-in time; if you are overdue the holder calls the Coast Guard. Update the holder on changes or delays, '
              'close the plan when you return and never file it with the Coast Guard. Upper right: VHF Channel 16 is the '
              'distress, safety and calling channel; keep a watch whenever the radio is on and call MAYDAY on 16 first '
              'unless out of range. Lower right: NOAA Weather Radio broadcasts marine forecasts continuously with an alarm '
              'tone for severe weather, and waves grow with wind speed, duration and fetch. Conceptual, not to scale.')
    p.panel(24, 46, 422, 290, 'ok', 'FLOAT PLAN, LEFT ASHORE')
    p.add(f'<rect x="44" y="86" width="150" height="190" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    for k in range(6):
        p.add(f'<path d="M58 {112 + k * 28}h{120 - (k % 2) * 30}" stroke="#9fb3bc" stroke-width="3"/>')
    rows = ['vessel, colors, registration', 'people aboard', 'launch, route, destination', 'radios, MMSI, PLB/EPIRB', 'check-in time']
    p.lines(206, 104, rows, 'tiny')
    p.add(person(400, 232, 58))
    p.arrow('M200 214H380', 'flow', 3)
    p.lines(206, 248, ['overdue: the holder calls', 'the Coast Guard'], 'tiny warn')
    p.lines(40, 300, ['update on changes; close it when back;', 'never file it with the Coast Guard'], 'tiny')
    p.panel(454, 46, 422, 140, 'ok', 'RADIO WATCH')
    p.add(f'<rect x="474" y="86" width="34" height="80" rx="6" fill="#2f3b40"/><rect x="480" y="96" width="22" height="16" rx="2" fill="#9cc3cf"/>'
          f'<path d="M500 86v-14" stroke="#2f3b40" stroke-width="4"/>')
    p.lines(524, 98, ['VHF Channel 16: distress, safety', 'and calling; keep watch when on;', 'MAYDAY on 16 first unless', 'out of range'], 'tiny')
    p.panel(454, 194, 422, 142, 'neutral', 'FORECASTS BEFORE AND DURING')
    p.add(f'<rect x="474" y="236" width="56" height="34" rx="6" fill="#d9dfe0" stroke="{INK}" stroke-width="1.6"/>'
          f'<circle cx="490" cy="253" r="9" fill="#8f9aa0"/><rect x="504" y="246" width="18" height="6" fill="#2f3b40"/>')
    p.lines(546, 246, ['NOAA Weather Radio: marine', 'forecasts nonstop, alarm tone', 'for severe weather; waves grow', 'with wind, time and fetch'], 'tiny')
    p.band('Cancel if warnings are active, radios fail checks or no one ashore holds the plan.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P64 warning tiers and fetch
KT = dict(x0=80, x1=800, max=70, y=120, h=18)
TIERS = [('Small Craft', 22, 34, '#e8c547'), ('Gale', 34, 48, '#ee8f3a'), ('Storm', 48, 64, '#d64b3a'), ('Hurricane force', 64, 70, '#7a2234')]
FETCH = dict(x0=120, x1=800, y=290, a0=1.0, a1=14.0, cycles=9)


def kx(kt):
    return KT['x0'] + kt * (KT['x1'] - KT['x0']) / KT['max']


def amplitude(x):
    f = FETCH
    return f['a0'] + (f['a1'] - f['a0']) * (x - f['x0']) / (f['x1'] - f['x0'])


def z12_p64():
    p = Plate('Z12-P64', 'NWS Grand Rapids marine warning tiers, and waves that grow over the fetch',
              'Top: National Weather Service Grand Rapids warning tiers on a proportional wind scale in knots: Small '
              'Craft Advisory for sustained winds or frequent gusts of 22 to 33 knots (or waves over 4 feet), Gale Warning '
              '34 to 47 knots, Storm Warning 48 to 63 knots and Hurricane Force Wind Warning 64 knots or more; a Special '
              'Marine Warning covers thunderstorm gusts of 34 knots or more, hail three-quarters of an inch or larger, or '
              'waterspouts. Advisory criteria vary by forecast area and do not establish a safe limit for every craft. '
              'Bottom: wind blowing across a lake from a sheltered launch; waves grow with wind speed, '
              'duration and fetch, the open distance the wind blows across, so the far side can be much rougher than the '
              'launch. Conceptual, not to scale apart from the knots scale.', scale_note='NOT TO SCALE EXCEPT KNOTS SCALE')
    k = KT
    p.panel(24, 46, 852, 160, 'neutral', 'MARINE WARNING TIERS (NWS GRAND RAPIDS)')
    p.add(f'<rect x="{k["x0"]}" y="{k["y"]}" width="{k["x1"] - k["x0"]}" height="{k["h"]}" fill="#e9e3cf" stroke="{INK}" stroke-width="1.2"/>')
    for name, lo, hi, color in TIERS:
        p.add(f'<rect data-tier="{name}" data-lo="{lo}" x="{kx(lo):.2f}" y="{k["y"]}" width="{kx(hi) - kx(lo):.2f}" height="{k["h"]}" fill="{color}"/>')
    for kt in (0, 10, 22, 34, 48, 64):
        p.add(f'<path d="M{kx(kt):.2f} {k["y"] + k["h"]}v5" stroke="{INK}" stroke-width="1.4"/>')
        p.text(kx(kt), k['y'] + k['h'] + 20, str(kt), 'tiny', anchor='middle')
    p.text(860, k['y'] + k['h'] + 20, 'knots', 'tiny mute', anchor='end')
    p.text((kx(22) + kx(34)) / 2, 108, 'Small Craft 22-33', 'tiny', anchor='middle')
    p.text((kx(34) + kx(48)) / 2, 108, 'Gale 34-47', 'tiny', anchor='middle')
    p.text((kx(48) + kx(64)) / 2, 108, 'Storm 48-63', 'tiny', anchor='middle')
    p.text(860, 108, 'Hurricane force 64+', 'tiny', anchor='end')
    p.lines(40, 180, ['Small Craft Advisory also for waves over 4 ft. Special Marine Warning: thunderstorm gusts 34 kt+,',
                      'hail 3/4 in+ or waterspouts. Check the criteria for the actual forecast area.'], 'tiny mute')
    f = FETCH
    p.panel(24, 214, 852, 122, 'ok', 'WAVES GROW WITH WIND, TIME AND FETCH')
    p.add(f'<path d="M24 {f["y"] - 8}h{f["x0"] - 34}l20 46H24z" fill="#c9b48a" stroke="#8a7350" stroke-width="1.4"/>')
    pts = []
    for i in range(0, 341):
        x = f['x0'] + i * (f['x1'] - f['x0']) / 340
        pts.append((x, f['y'] - amplitude(x) * sin(2 * pi * f['cycles'] * (x - f['x0']) / (f['x1'] - f['x0']))))
    p.add('<path d="M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in pts) + f'" fill="none" stroke="{WATER_EDGE}" stroke-width="2.4"/>')
    p.add(f'<path data-amp-start="{amplitude(f["x0"]):.2f}" data-amp-end="{amplitude(f["x1"]):.2f}" d="M{f["x0"]} {f["y"] + 16}H{f["x1"]}" '
          f'stroke="{WATER}" stroke-width="10" stroke-opacity=".6"/>')
    for x0 in (180, 420, 660):
        p.arrow(f'M{x0} 252h60', 'flow', 3)
    p.text(40, 326, 'sheltered launch: calm', 'tiny')
    p.text(860, 326, 'far side: waves built over the fetch', 'tiny warn', anchor='end')
    p.band('Advisory for your craft, building whitecaps or a squall line: stay ashore or land now.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P67 distress signals
STEPS67 = [('1 MAYDAY ON CH 16', ['MAYDAY x3, THIS IS, boat x3,', 'position, the problem, help', 'needed, people aboard, OVER;', 'or press the DSC distress key']),
           ('2 406 MHz BEACON', ['PLB: carried, switched on by', 'hand; EPIRB: on the boat, auto', 'or manual; register it with', 'NOAA; GPS models send position']),
           ('3 VISUAL, ONCE SEEN', ['day: orange flag or smoke;', 'night: electric distress light', 'or red flares; save them for a', 'boat or aircraft in sight'])]


def z12_p67():
    p = Plate('Z12-P67', 'Distress signals in order, carried and used lawfully',
              'Three steps in grave danger. First, a MAYDAY on VHF Channel 16 (MAYDAY three times, THIS IS, the boat\'s name '
              'three times, position, the problem, help needed, people aboard, OVER) or the DSC distress key. Second, a '
              'registered 406 MHz beacon: a PLB is carried and switched on by hand, an EPIRB stays with the boat and works '
              'automatically or by hand, and GPS models send their position. Third, visual signals once a boat or aircraft '
              'is in sight: orange flag or smoke by day, an electric distress light or red flares at night. On the Great '
              'Lakes and coastal waters, boats 16 feet and longer carry day and night signals and smaller boats carry night '
              'signals from sunset to sunrise; signals must be reachable and unexpired, and displaying distress signals '
              'when no help is needed is prohibited. Conceptual, not to scale.')
    w = (852 - 16) / 3
    for i, (title, rows) in enumerate(STEPS67):
        x0 = 24 + i * (w + 8)
        p.panel(x0, 46, w, 180, 'ok')
        p.text(x0 + 14, 72, title, 'head ok', extra=f' data-step="{i + 1}"')
        p.lines(x0 + 14, 140, rows, 'tiny')
    p.add('<rect x="44" y="86" width="20" height="40" rx="4" fill="#2f3b40"/><path d="M58 86v-10" stroke="#2f3b40" stroke-width="3"/>'
          '<path d="M74 100q8 6 0 12M82 96q12 10 0 20" fill="none" stroke="#205b68" stroke-width="2"/>')
    p.add('<rect x="330" y="88" width="24" height="36" rx="5" fill="#e8c547" stroke="#183a30" stroke-width="1.6"/><path d="M342 88V70" stroke="#183a30" stroke-width="2.4"/>')
    p.add('<path d="M614 124V80" stroke="#183a30" stroke-width="2"/><path d="M614 80h30v18h-30z" fill="#ee8f3a" stroke="#183a30" stroke-width="1.4"/>'
          '<rect x="660" y="98" width="10" height="26" fill="#c4472f"/><path d="M665 98q-6-10 0-18q6 8 0 18" fill="#e8c547"/>')
    p.panel(24, 234, 852, 102, 'neutral', 'CARRY THEM; NEVER MISUSE THEM')
    p.lines(40, 282, ['Great Lakes and coast: boats 16 ft+ carry day', 'and night signals; under 16 ft, night signals', 'from sunset to sunrise (33 CFR 175)'], 'tiny')
    p.lines(470, 282, ['keep them reachable and unexpired; signal', 'distress only when help is needed; cancel', 'a false alert with the Coast Guard'], 'tiny')
    p.band('Hold flares downwind, over the water, clear of fuel, faces and hands.')
    return p.svg()


PLATES = {'Z12-P62': z12_p62, 'Z12-P63': z12_p63, 'Z12-P64': z12_p64, 'Z12-P67': z12_p67}


def checks():
    from xml.etree import ElementTree
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    p62 = z12_p62()
    out['Z12-P62'] = dict(accepted='chin or ears' in p62 and 'indicator' in p62 and 'under way' in p62)
    p63 = z12_p63()
    out['Z12-P63'] = dict(accepted='Channel 16' in p63 and 'check-in time' in p63 and 'Coast Guard' in p63)
    root = ElementTree.fromstring(z12_p64())
    tiers = {e.get('data-tier'): (int(e.get('data-lo')), float(e.get('x'))) for e in root.iter(ns + 'rect') if e.get('data-tier')}
    edges_ok = all(abs(x - kx(lo)) < 0.01 for lo, x in tiers.values()) and [v[0] for v in tiers.values()] == [22, 34, 48, 64]
    amp = [e for e in root.iter(ns + 'path') if e.get('data-amp-start')][0]
    grows = float(amp.get('data-amp-end')) > float(amp.get('data-amp-start'))
    region_ok = 'NWS GRAND RAPIDS' in z12_p64() and 'actual forecast area' in z12_p64()
    out['Z12-P64'] = dict(edges=[v[0] for v in tiers.values()], wave_grows=grows,
                         regional_scope=region_ok, accepted=edges_ok and grows and region_ok)
    root = ElementTree.fromstring(z12_p67())
    steps = sorted((float(e.get('x')), e.get('data-step')) for e in root.iter(ns + 'text') if e.get('data-step'))
    out['Z12-P67'] = dict(order=[s for _, s in steps], accepted=[s for _, s in steps] == ['1', '2', '3'] and '33 CFR 175' in z12_p67())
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
    print(f'{len(PLATES)} batch W2C-B13 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
