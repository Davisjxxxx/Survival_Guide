"""Wave 2C batch W2C-B20: winter storm readiness.

Four P1 source-linked plates: roof snow overload and ice dams with ground-only raking
(Z13-P31), Watch and Warning lead time for pre-storm staging (Z15-P09), winter highway
planning, pull-over and stuck-vehicle rules (Z15-P12), and an early daylight move to a
community warming location (Z15-P15).

Sources: claims U32 (FEMA P-957), D29 (Ready.gov Winter Weather), D30 (Ready.gov Power
Outages), D31 (Ready.gov Evacuation), D32 (NWS During a Winter Storm), D33 (NWS Ground
Blizzards), plus U01, U10, U12, D14, D17, T12 as cited on the cards. Labels follow
evidence decisions W2C-E099 to W2C-E109; editorial (ED) card steps are drawn only as
safety boundaries.
Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (FLOW, INK, LOAD, REVERSE, WATER_EDGE, Plate, check, cross, person)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'

# Z15-P09 lead-time axis: hours before onset -> x (48 h at x=64, onset at x=832)
LEAD_X0, LEAD_PX_PER_H, LEAD_SPAN_H = 64, 16, 48
WATCH_H = (48, 12)      # Ready.gov: Watch usually issued 12 to 48 hours before
WARNING_H = (24, 12)    # Ready.gov: Warning usually issued 12 to 24 hours before

# Z15-P12 engine bar: one hour = 240 px; NWS: run the motor about 10 minutes each hour
HOUR_PX, RUN_MIN = 240, 10


def lead_x(hours_before):
    return LEAD_X0 + (LEAD_SPAN_H - hours_before) * LEAD_PX_PER_H


# ---------------------------------------------------------------- Z13-P31 roof snow overload and ice dams
def z13_p31():
    p = Plate('Z13-P31', 'Read roof-overload signs; rake only from the ground or leave it',
              'Left: roof cross-section with heavy snow and an eave ice dam where melting snow refreezes, '
              'beside the FEMA P-957 overload warning signs—sagging ceilings or roof lines, popping, cracking '
              'or creaking framing, doors or windows that stop opening or closing, new wall cracks or severe '
              'leaks—which mean evacuate promptly and have a qualified design professional inspect. Right: if '
              'snow is cleared at all, a person on solid ground uses a long-handled non-metallic rake on the '
              'lower eave, leaving a few inches of snow and keeping the rake clear of overhead wires and '
              'sliding snow; climbing onto an icy roof is crossed out, and picks or axes are never used on ice '
              'dams. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'bad', '✕ ROOF OVERLOAD SIGNS & ICE DAM')
    p.panel(482, 46, 394, 290, 'ok', '✓ GROUND-ONLY RAKE, OR LEAVE IT')

    # Left: house with heavy roof snow, sag line and eave ice dam
    p.add(f'<rect x="52" y="200" width="166" height="116" fill="#e5dcc8" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M40 200L135 134L230 200Z" fill="#b8a894" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M34 196L135 122L236 196L230 200L135 134L40 200Z" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>'
          f'<path d="M74 182Q135 164 196 182" fill="none" stroke="{REVERSE}" stroke-width="2.2" stroke-dasharray="6 4"/>'
          f'<path d="M216 192L240 196L240 207L216 203Z" fill="#dcecf3" stroke="{WATER_EDGE}" stroke-width="1.8"/>'
          f'<path d="M222 205V222M230 206V218M237 207V226" stroke="{WATER_EDGE}" stroke-width="2"/>'
          f'<rect x="96" y="246" width="34" height="70" fill="#c9b48a" stroke="{INK}" stroke-width="1.6"/>')
    p.text(64, 236, 'sag line', 'tiny warn')
    p.text(262, 92, 'WARNING SIGNS:', 'tiny warn')
    p.lines(262, 116, ['• sagging ceiling/roof',
                       '• popping, creaking',
                       '• doors/windows stick',
                       '• new wall cracks/leaks'], 'tiny', pitch=22)
    p.text(262, 214, 'EVACUATE PROMPTLY', 'tiny warn')
    p.text(262, 236, '+ get it inspected', 'tiny')
    p.lead((258, 284), (242, 206))
    p.lines(262, 288, ['ICE DAM: snow melts and', 'refreezes at the eave'], 'tiny', pitch=20)

    # Right: ground-only checklist, raker on solid ground, crossed-out roof climber
    p.text(498, 92, 'IF YOU CLEAR SNOW AT ALL:', 'tiny ok')
    p.lines(498, 116, ['• non-metal rake, lower eave only',
                       '• stand on solid ground',
                       '• leave a few inches of snow',
                       '• rake clear of wires & sliding snow'], 'tiny', pitch=21)
    p.text(498, 210, 'NEVER climb an icy roof', 'tiny warn')
    p.text(498, 231, 'NO picks or axes on ice dams', 'tiny warn')
    p.add(f'<line x1="496" y1="300" x2="862" y2="300" stroke="{INK}" stroke-width="2.4"/>'
          f'<rect x="772" y="256" width="86" height="44" fill="#e5dcc8" stroke="{INK}" stroke-width="1.8"/>'
          f'<path d="M752 256L858 214L858 256Z" fill="#b8a894" stroke="{INK}" stroke-width="1.8"/>'
          f'<path d="M748 252L858 208L858 214L752 256Z" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>'
          f'<line x1="568" y1="262" x2="746" y2="250" stroke="{FLOW}" stroke-width="3.2"/>'
          f'<line x1="744" y1="242" x2="748" y2="258" stroke="{FLOW}" stroke-width="4"/>'
          + person(556, 300, 62, fill=FLOW)
          + person(826, 226, 38, fill=REVERSE)
          + cross(848, 190, 11))
    p.text(586, 322, 'solid ground', 'tiny ok')

    p.band('Sag, creaks or stuck doors -> evacuate; clear snow only from the ground with a non-metal rake')
    return p


# ---------------------------------------------------------------- Z15-P09 Watch / Warning lead time
def z15_p09():
    p = Plate('Z15-P09', 'Use the Watch lead time to stage; shelter when the Warning hits',
              'Proportional lead-time bar of hours before winter storm onset, 48 to 0: Ready.gov says a Winter '
              'Storm Watch is usually issued 12 to 48 hours before the storm and a Winter Storm Warning usually '
              '12 to 24 hours before. Under a Watch: fill the vehicle tank, refill critical prescriptions, stage '
              'water, food and supplies for several days without power, charge phones and medical batteries, '
              'test smoke and CO alarms, and ask which heating locations will open. Under a Warning: find '
              'shelter right away, stay off roads if at all possible and cancel non-essential trips; if trapped '
              'in a car, stay inside. Conceptual, not to scale apart from the hours axis.',
              scale_note='NOT TO SCALE EXCEPT HOURS AXIS')
    p.panel(24, 46, 852, 134, 'neutral', 'USUAL ALERT LEAD TIME BEFORE STORM ONSET')
    wx0, wx1 = lead_x(WATCH_H[0]), lead_x(WATCH_H[1])
    rx0, rx1 = lead_x(WARNING_H[0]), lead_x(WARNING_H[1])
    onset = lead_x(0)
    p.add(f'<rect x="{wx0}" y="84" width="{wx1 - wx0}" height="24" rx="4" fill="{FLOW}" stroke="{INK}" stroke-width="1.6"/>'
          f'<rect x="{rx0}" y="116" width="{rx1 - rx0}" height="24" rx="4" fill="{REVERSE}" stroke="{INK}" stroke-width="1.6"/>'
          f'<line x1="{onset}" y1="80" x2="{onset}" y2="152" stroke="{INK}" stroke-width="3"/>'
          f'<line x1="{lead_x(48)}" y1="152" x2="{onset}" y2="152" stroke="{INK}" stroke-width="1.6"/>')
    p.text((wx0 + wx1) / 2, 101, 'WATCH usually issued 12–48 h ahead', 'tiny inv', anchor='middle')
    p.text(rx0 - 10, 133, 'WARNING usually 12–24 h ahead', 'tiny warn', anchor='end')
    p.text(onset - 8, 133, 'ONSET', 'tiny', anchor='end')
    for h in (48, 36, 24, 12, 0):
        x = lead_x(h)
        p.add(f'<line x1="{x}" y1="148" x2="{x}" y2="156" stroke="{INK}" stroke-width="1.6"/>')
        p.text(x, 172, f'{h} h' if h else '0', 'tiny', anchor='middle')

    p.panel(24, 190, 420, 146, 'ok', '✓ UNDER A WATCH: STAGE')
    p.lines(40, 244, ['• fill the tank; refill prescriptions',
                      '• water, food & supplies for days',
                      '• charge phones; test smoke/CO alarms',
                      '• ask which warming sites will open'], 'tiny', pitch=21)
    p.panel(456, 190, 420, 146, 'bad', '✕ UNDER A WARNING: NO TRIPS')
    p.text(472, 246, 'FIND SHELTER RIGHT AWAY', 'tiny warn')
    p.lines(472, 270, ['• stay off roads if at all possible',
                       '• cancel non-essential trips',
                       '• trapped in a car? stay inside'], 'tiny', pitch=22)

    p.band('Watch (usually 12–48 h ahead): stage supplies; Warning (12–24 h): shelter now and stay off roads')
    return p


# ---------------------------------------------------------------- Z15-P12 winter drive decisions
def z15_p12():
    p = Plate('Z15-P12', 'Plan the winter drive, pull over when you cannot see, stay with a stuck car',
              'Three stages from NWS and Ready.gov. Before you go: check NWS forecasts, warnings and road '
              'reports, tell someone your route, keep a full tank, a charged phone and car charger, and a car kit '
              '(blankets, warm clothes, sand, jumper cables, flashlight, water, snacks); ground blizzards can '
              'form with little or no new snow when strong wind lifts snow already on the ground. If you cannot '
              'see: pull over and stop until visibility improves, with lights off and the parking brake set so '
              'no one follows your tail lights. If stuck: stay in the vehicle, run the motor about 10 minutes '
              'each hour (bar drawn to scale) with a window cracked and the exhaust pipe clear of snow, and be '
              'visible with the dome light, a bright cloth and a raised hood after snow stops. Conceptual, not '
              'to scale apart from the time bar.', scale_note='NOT TO SCALE EXCEPT TIME BAR')
    p.panel(24, 46, 272, 290, 'neutral', '1 · BEFORE YOU GO')
    p.panel(306, 46, 272, 290, 'bad', '2 · CAN’T SEE')
    p.panel(588, 46, 288, 290, 'ok', '3 · STUCK? STAY IN')

    p.lines(40, 96, ['• NWS forecast, warnings',
                     '  & road reports',
                     '• tell someone your route',
                     '• full tank of gas',
                     '• charged phone + charger',
                     '• kit: blankets, warm',
                     '  clothes, sand, cables,',
                     '  light, water, snacks'], 'tiny', pitch=21)
    p.lines(40, 286, ['Ground blizzard: wind lifts', 'old snow into whiteout'], 'tiny warn', pitch=20)

    p.lines(322, 96, ['Trouble seeing?',
                      'PULL OVER & STOP',
                      'until visibility improves'], 'tiny warn', pitch=22)
    p.lines(322, 176, ['Lights OFF + parking',
                       'brake on, so no one',
                       'follows your tail lights'], 'tiny', pitch=21)
    # Car pulled over in blowing snow
    p.add(f'<rect x="346" y="266" width="132" height="30" rx="8" fill="#8fa3ad" stroke="{INK}" stroke-width="1.8"/>'
          f'<path d="M370 266L386 248H440L458 266Z" fill="#c9d5cc" stroke="{INK}" stroke-width="1.6"/>'
          f'<circle cx="374" cy="298" r="9" fill="{LOAD}"/><circle cx="452" cy="298" r="9" fill="{LOAD}"/>'
          f'<path d="M500 250L560 238M496 270L556 260M504 290L564 282" stroke="#b9c4c9" stroke-width="2.4"/>')

    p.text(604, 96, 'STAY IN THE VEHICLE', 'tiny ok')
    p.lines(604, 118, ['leaving gets you lost', 'in wind-driven snow'], 'tiny', pitch=20)
    p.text(604, 172, 'motor about 10 min each hour:', 'tiny')
    run_px = HOUR_PX * RUN_MIN // 60
    p.add(f'<rect x="604" y="182" width="{HOUR_PX}" height="22" rx="3" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>'
          f'<rect x="604" y="182" width="{run_px}" height="22" rx="3" fill="{FLOW}" stroke="{INK}" stroke-width="1.6"/>')
    p.text(604 + run_px + 8, 199, '10 of 60 min', 'tiny')
    p.lines(604, 228, ['• window cracked open',
                       '• exhaust pipe clear of snow',
                       '• be seen: dome light,',
                       '  bright cloth, hood up'], 'tiny', pitch=21)

    p.band('Plan, full tank, tell your route; can’t see -> pull over, lights off; stuck -> stay in the car')
    return p


# ---------------------------------------------------------------- Z15-P15 warming locations
def z15_p15():
    p = Plate('Z15-P15', 'Move to a warming location early, in daylight, before deep cold',
              'Left: when a winter outage drags on, ask local officials (battery radio, or 211 where active) '
              'which heating locations are open, their overnight hours, accessibility and pet policy—public '
              'shelters may admit only service animals—then move from the cooling home to the community '
              'location with power early and in daylight. Right: a night departure into a blizzard is crossed '
              'out; before leaving, turn off space heaters and stoves, protect water lines, and take the kit, '
              'medications, chargers, IDs and pets. If roads are impassable, stay: one small room, layers and '
              'blankets, never heat with a stove, oven or grill indoors, and call 911 if phones work. '
              'Conceptual, not to scale.')
    p.panel(24, 46, 420, 290, 'ok', '✓ FIND OUT, THEN GO EARLY')
    p.panel(456, 46, 420, 290, 'bad', '✕ DON’T WAIT FOR DEEP COLD')

    p.lines(40, 94, ['Outage dragging on? Ask local',
                     'officials (battery radio, or',
                     '211 where active):',
                     '• which heating sites are open',
                     '• overnight hours & access',
                     '• pets: shelters may admit',
                     '  only service animals'], 'tiny', pitch=21)
    # Home -> daylight move -> warming site
    p.add(f'<rect x="48" y="262" width="62" height="50" fill="#e5dcc8" stroke="{INK}" stroke-width="1.8"/>'
          f'<path d="M42 262L79 236L116 262Z" fill="#b8a894" stroke="{INK}" stroke-width="1.6"/>'
          f'<rect x="318" y="248" width="110" height="64" fill="#e7f0ea" stroke="{FLOW}" stroke-width="2"/>'
          f'<circle cx="214" cy="250" r="12" fill="#f2c94c" stroke="#b07d1c" stroke-width="1.6"/>')
    p.arrow('M122 296L310 296', 'flow', 3.4)
    p.text(146, 284, 'leave in daylight', 'tiny ok')
    p.text(373, 278, 'WARMING', 'tiny ok', anchor='middle')
    p.text(373, 302, 'SITE', 'tiny ok', anchor='middle')

    p.add(f'<path d="M488 104a16 16 0 1 0 14 24a13 13 0 1 1 -14 -24Z" fill="#6b7f8c" stroke="{INK}" stroke-width="1.4"/>'
          + cross(524, 112, 11))
    p.lines(544, 108, ['Night drive in a blizzard:', 'trapped, sites closed'], 'tiny warn', pitch=20)
    p.text(472, 166, 'BEFORE LEAVING:', 'tiny')
    p.lines(472, 188, ['• space heaters & stoves off',
                       '• protect water lines',
                       '• kit, meds, chargers, IDs, pets'], 'tiny', pitch=20)
    p.add(f'<rect x="472" y="244" width="388" height="84" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>'
          + check(494, 280, 11))
    p.lines(514, 266, ['Roads impassable? STAY: one room,',
                       'layers; NO stove/oven/grill heat;',
                       'call 911 if phones work'], 'tiny', pitch=22)

    p.band('Ask which warming sites are open; leave early in daylight; roads impassable -> one warm room')
    return p


PLATES = {
    'Z13-P31': z13_p31,
    'Z15-P09': z15_p09,
    'Z15-P12': z15_p12,
    'Z15-P15': z15_p15,
}


def checks():
    """Numeric geometry: the lead-time axis and the engine bar are drawn to scale."""
    assert lead_x(48) == 64 and lead_x(0) == 832 and lead_x(24) == 448 and lead_x(12) == 640
    watch_w = lead_x(WATCH_H[1]) - lead_x(WATCH_H[0])
    warn_w = lead_x(WARNING_H[1]) - lead_x(WARNING_H[0])
    assert watch_w == (WATCH_H[0] - WATCH_H[1]) * LEAD_PX_PER_H == 576
    assert warn_w == (WARNING_H[0] - WARNING_H[1]) * LEAD_PX_PER_H == 192 and watch_w == 3 * warn_w
    assert HOUR_PX * RUN_MIN // 60 == 40 and 6 * 40 == HOUR_PX


def verify_plates():
    for pid, fn in PLATES.items():
        ElementTree.fromstring(fn().svg())
    checks()
    p31, p09, p12, p15 = (fn().svg() for fn in PLATES.values())
    assert 'non-metal rake' in p31 and 'EVACUATE PROMPTLY' in p31 and 'aluminum' not in p31.lower()
    assert '12–48 h' in p09 and '12–24 h' in p09 and 'FIND SHELTER RIGHT AWAY' in p09
    assert 'PULL OVER &amp; STOP' in p12 and 'STAY IN THE VEHICLE' in p12 and '10 of 60 min' in p12
    assert 'half' not in p12.lower() and 'follow tail lights' not in p12.lower()
    assert 'leave in daylight' in p15 and 'call 911 if phones work' in p15
    print(f'PASS: {len(PLATES)} W2C-B20 plates parse cleanly, satisfy semantic checks and numeric geometry')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', type=Path, default=OUT)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    if args.check:
        verify_plates()
        return
    checks()
    args.out.mkdir(parents=True, exist_ok=True)
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
        (args.out / f'{pid}.svg').write_text(text, encoding='utf-8')
    print(f'Wrote {len(PLATES)} W2C-B20 SVGs to {args.out}')


if __name__ == '__main__':
    main()
