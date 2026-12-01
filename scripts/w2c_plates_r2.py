"""Wave 2C batch W2C-R2: three-authority natural-gas and propane shutoff boundary plate.

Replaces the generic escalation template on Z13-P26 with a three-panel diagram
reconciling Ready.gov Safety Skills (U34), CenterPoint Energy Minnesota natural-gas
meter restrictions (U35, U36), PERC propane tank valve guidance (U37), and PHMSA
pipeline leak safety (U33).

Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (FLOW, INK, REVERSE, STEEL, Plate, check, cross, pipe)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def meter_icon(x, y):
    return (pipe([(x + 12, y + 48), (x + 12, y + 66), (x + 48, y + 66), (x + 48, y + 48)], width=6)
            + f'<rect x="{x}" y="{y}" width="60" height="48" rx="6" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>'
            + f'<rect x="{x + 12}" y="{y + 10}" width="36" height="14" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>'
            + f'<text x="{x + 30}" y="{y + 40}" class="tiny" text-anchor="middle" font-size="11">METER</text>')


def propane_tank_icon(x, y):
    return (f'<rect x="{x + 18}" y="{y}" width="24" height="10" rx="2" fill="#5a6f78" stroke="{INK}" stroke-width="1.6"/>'
            f'<circle cx="{x + 30}" cy="{y + 4}" r="5" fill="#d96b52" stroke="{INK}" stroke-width="1.4"/>'
            f'<rect x="{x}" y="{y + 10}" width="60" height="44" rx="14" fill="#e6ece8" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x + 30}" y="{y + 37}" class="tiny" text-anchor="middle" font-size="11">LP TANK</text>')


def z13_p26():
    p = Plate('Z13-P26', 'Natural-gas meter vs propane tank shutoff and restoration rules',
              'Three-panel gas shutoff boundary reconciling FEMA Ready.gov, Minnesota CenterPoint Energy, '
              'PHMSA, and PERC guidance. Panel 1 (Routine outage): leave natural gas ON during normal power '
              'outages and storm prep; never practice by turning the valve. Panel 2 (Suspected leak — leave '
              'first with zero sparks): natural-gas meters belong to the provider (CenterPoint restricts '
              'meter shutoff to trained people); close an outside main valve only if your provider permits '
              'customers to, you know the procedure, and it is safely reachable outdoors without walking '
              'back toward hissing or odor. For a propane tank, PERC allows closing the clockwise supply '
              'valve ONLY if safe outdoors—never approach a hissing, frosted, damaged, or leaking tank. '
              'Panel 3 (Restoration): once turned off for any reason, ONLY a qualified professional turns '
              'gas back on; stay out offline until cleared. Conceptual, not to scale.')
    p.panel(24, 46, 232, 290, 'ok', '1. ROUTINE OUTAGE')
    p.panel(270, 46, 362, 290, 'neutral', '2. LEAK: LEAVE FIRST')
    p.panel(646, 46, 230, 290, 'bad', '3. NEVER RESTORE')

    # Panel 1: Routine outage -> leave gas ON
    p.add(meter_icon(108, 92) + check(172, 98, 11))
    p.lines(40, 186, ['leave natural gas ON',
                      'in normal outages &',
                      'storm preparation',
                      'never practice turning',
                      'unneeded shutoff cuts',
                      'heat until pro arrives'], 'tiny', pitch=23)

    # Panel 2: Two stacked boxes (Natural Gas Meter vs Propane Tank)
    p.add(f'<rect x="284" y="84" width="334" height="118" rx="7" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    p.add(meter_icon(294, 102))
    p.text(366, 108, 'NATURAL-GAS METER', 'tiny warn')
    p.lines(366, 132, ['provider-owned (MN:',
                       'trained staff only);',
                       'close ONLY if allowed & safe'], 'tiny', pitch=22)

    p.add(f'<rect x="284" y="212" width="334" height="118" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.add(propane_tank_icon(294, 240))
    p.text(366, 236, 'PROPANE TANK (PERC)', 'tiny ok')
    p.lines(366, 260, ['clockwise ONLY if safe',
                       'outdoors on exit path;',
                       'hiss/frost/odor: DO NOT GO'], 'tiny', pitch=22)

    # Panel 3: Never restore yourself
    p.add(meter_icon(730, 92) + cross(794, 98, 12))
    p.lines(662, 186, ['ONLY a qualified pro',
                       'turns gas back on',
                       'never re-enter, relight',
                       'or DIY repair lines',
                       'offline: stay out until',
                       'pro/responder clears'], 'tiny warn', pitch=23)

    p.band('Routine outage: leave gas ON | Leak: leave first; valve ONLY if allowed & safe | Pro restores ONLY')
    return p


PLATES = {
    'Z13-P26': z13_p26,
}


def verify_plates():
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
    s = z13_p26().svg()
    assert 'leave natural gas ON' in s and 'trained staff only' in s
    assert 'PROPANE TANK (PERC)' in s and 'DO NOT GO' in s
    assert 'ONLY a qualified pro' in s and 'offline: stay out' in s
    print(f'PASS: {len(PLATES)} W2C-R2 plate parses cleanly and satisfies gas-reconciliation checks')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', type=Path, default=OUT)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    if args.check:
        verify_plates()
        return
    args.out.mkdir(parents=True, exist_ok=True)
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
        (args.out / f'{pid}.svg').write_text(text, encoding='utf-8')
    print(f'Wrote {len(PLATES)} W2C-R2 SVG to {args.out}')


if __name__ == '__main__':
    main()
