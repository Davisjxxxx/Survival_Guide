"""Wave 2C batch W2C-B16: residential utility resilience and outage boundaries.

Six P1 source-linked conceptual plates covering residential utility shutoff mapping
(Z13-P01), portable battery power station load sizing (Z13-P09), blackout communications
redundancy (Z13-P15), passive cold-weather heat retention and condensation control
(Z13-P32), extended outage waste containment (Z13-P52), and indoor habitability loss
and evacuation thresholds (Z13-P64).

Every plate preserves the five-step grid-down decision structure (immediate protection,
concurrent emergency activation when communication works, no-communications fallback,
prohibited actions, and escalation) and normal-dry versus do-not-touch boundaries.

Sources: claims U01, U08, U09, U10, U11, U12, U13, U14, U16, U17, U18, U28, C07, C16,
D05, D09, D13, E27, F01, T10, T11, T15. Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (AIR, FLOW, INK, REVERSE, STEEL, WATER, WATER_EDGE, Plate, alarm, check, cross,
                     flame, gas, person, pipe)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def breaker_icon(x, y, w=48, h=62):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>',
           f'<rect x="{x + 6}" y="{y + 7}" width="{w - 12}" height="10" rx="2" fill="#2f3b40"/>']
    for i in range(3):
        ry = y + 23 + i * 11
        out.append(f'<rect x="{x + 7}" y="{ry}" width="14" height="7" rx="1.5" fill="#4a5459"/>')
        out.append(f'<rect x="{x + w - 21}" y="{ry}" width="14" height="7" rx="1.5" fill="#4a5459"/>')
    return ''.join(out)


def battery_box(x, y, w=92, h=58, label='UL BATT'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#dce6e2" stroke="{INK}" stroke-width="2.2"/>'
            f'<rect x="{x + 14}" y="{y - 8}" width="{w - 28}" height="8" rx="3" fill="#5a6f78" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{x + 10}" y="{y + 10}" width="26" height="16" rx="2" fill="#205b68"/>'
            f'<circle cx="{x + w - 18}" cy="{y + 18}" r="7" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>'
            f'<text x="{x + w / 2}" y="{y + 46}" class="tiny" text-anchor="middle" font-size="12">{label}</text>')


def thermometer(x, y, h=56, fill='#205b68', level=0.45):
    bar_h = h * level
    return (f'<rect x="{x}" y="{y}" width="12" height="{h}" rx="6" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="{x + 3}" y="{y + h - bar_h}" width="6" height="{bar_h}" rx="3" fill="{fill}"/>'
            f'<circle cx="{x + 6}" cy="{y + h + 4}" r="9" fill="{fill}" stroke="{INK}" stroke-width="1.8"/>')


# ---------------------------------------------------------------- Z13-P01 utility shutoff map
def z13_p01():
    p = Plate('Z13-P01', 'Map residential utility shutoffs and outage roles in daylight',
              'Four-zone residential pre-storm utility map. Top left: main water shutoff valve tagged in '
              'daylight for dry, safe access. Top right: electrical breaker panel with clear dry 3-foot access '
              'and flashlight; never touch if flooded, wet, hot or buzzing. Bottom left: gas meter location noted '
              'with the gas provider\'s written emergency-shutoff rule; never practice by turning it; if gas is '
              'smelled, leave first upwind with zero sparks; close an outside valve only if the provider permits '
              'customers to and it can be reached safely outdoors; only a qualified professional turns gas back '
              'on. Bottom right: paper '
              'utility contact binder with LED light and assigned household roles. Conceptual, not to scale.')
    # 2x2 grid: top row y=46..186 (h=140), bottom row y=196..336 (h=140)
    p.panel(24, 46, 418, 140, 'ok', '1. MAIN WATER VALVE (DRY ACCESS)')
    p.panel(456, 46, 420, 140, 'ok', '2. BREAKER PANEL (DRY ONLY)')
    p.panel(24, 196, 418, 140, 'neutral', '3. GAS METER — PROVIDER RULE')
    p.panel(456, 196, 420, 140, 'ok', '4. PAPER CONTACTS & ROLES')

    # Panel 1: pipe + red shutoff wheel + tag
    p.add(pipe([(44, 136), (138, 136)], width=10))
    p.add(f'<circle cx="90" cy="112" r="14" fill="#d96b52" stroke="{INK}" stroke-width="2.2"/>'
          f'<line x1="90" y1="126" x2="90" y2="136" stroke="{INK}" stroke-width="3.2"/>'
          f'<rect x="74" y="148" width="52" height="18" rx="3" fill="#fff7d6" stroke="{INK}" stroke-width="1.4"/>'
          f'<text x="100" y="161" class="tiny" text-anchor="middle" font-size="11">MAIN</text>')
    p.lines(154, 102, ['walk & tag in daylight',
                       'shut off ONLY if floor is dry',
                       'clear path before freeze'], 'tiny', pitch=24)

    # Panel 2: breaker panel + 3ft clear mark
    p.add(breaker_icon(478, 86, 48, 62))
    p.add(f'<line x1="472" y1="164" x2="536" y2="164" stroke="{FLOW}" stroke-width="2" stroke-dasharray="4 3"/>'
          f'<text x="504" y="178" class="tiny ok" text-anchor="middle" font-size="12">3 ft dry</text>')
    p.lines(548, 102, ['label circuits in daylight',
                       'stage LED flashlight nearby',
                       'wet/hot/buzzing: DO NOT TOUCH'], 'tiny', pitch=24)

    # Panel 3: gas meter + red X
    p.add(f'<rect x="50" y="246" width="58" height="44" rx="5" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="62" y="256" width="34" height="14" rx="2" fill="#ffffff" stroke="{INK}" stroke-width="1.4"/>'
          f'<text x="79" y="284" class="tiny" text-anchor="middle" font-size="11">GAS</text>')
    p.lines(134, 250, ['note location; never practice turning',
                       'leak: leave first, zero sparks, upwind',
                       'close only if provider allows & safe',
                       'only a pro turns gas back on'], 'tiny', pitch=22)

    # Panel 4: paper binder + flashlight
    p.add(f'<rect x="478" y="242" width="48" height="62" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
          f'<line x1="488" y1="258" x2="516" y2="258" stroke="{INK}" stroke-width="2"/>'
          f'<line x1="488" y1="270" x2="516" y2="270" stroke="{FLOW}" stroke-width="2"/>'
          f'<line x1="488" y1="282" x2="514" y2="282" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="502" y="299" class="tiny" text-anchor="middle" font-size="10">LIST</text>')
    p.lines(544, 254, ['paper numbers: 911, utility, relay',
                       'assign roles: alarms, fridge, batteries',
                       'Wi-Fi & billing apps die in outage'], 'tiny', pitch=24)

    p.band('Tag water & dry panel in daylight; keep paper contacts; gas meter: provider rule; never restore')
    return p


# ---------------------------------------------------------------- Z13-P09 portable battery sizing
def z13_p09():
    p = Plate('Z13-P09', 'Match indoor portable battery stations to low-draw essentials',
              'Left: UL or NRTL-listed portable battery station operating indoors with zero exhaust for '
              'low-draw essentials—medical CPAP or monitor reserve budgeted first, LED lights, NOAA/AM-FM '
              'radio, phone charging, and intermittent refrigerator within listed continuous and startup '
              'surge ratings, allowing for inverter and cold-room derating. Right: high-draw electric '
              'resistance heat loads (space heaters, kettles, toasters, furnace blowers) crossed out '
              'because they exhaust portable stations rapidly; thermal-fault stop cues (heat, swelling, '
              'odor, noise, leaks) require immediate stop, evacuation, and calling 911 if reachable or '
              'staying clear offline. Conceptual, not to scale.')
    p.panel(24, 46, 434, 290, 'ok', '✓ INDOOR LOW-DRAW ESSENTIALS')
    p.panel(472, 46, 404, 290, 'bad', '✕ HIGH-DRAW HEAT & FAULT LIMITS')

    # Left: UL battery box feeding 4 priority rows
    p.add(battery_box(42, 118, 92, 58, 'UL/NRTL'))
    p.text(88, 198, 'zero exhaust', 'tiny ok', 'middle')
    p.text(88, 222, 'indoor safe', 'tiny ok', 'middle')

    # Branched connectors to priority list
    for py in (104, 146, 188, 230):
        p.arrow(f'M134 147L168 {py}', 'flow', 2.4)
    p.text(178, 109, '1. Medical / CPAP reserve FIRST', 'tiny ok')
    p.text(178, 151, '2. LED lights & NOAA/phone comms', 'tiny')
    p.text(178, 193, '3. Intermittent fridge (check surge)', 'tiny')
    p.text(178, 235, '4. Verify continuous + surge label', 'tiny')

    p.lines(42, 276, ['match manufacturer manual & UL/NRTL listing',
                      'allow for inverter loss & cold-room derating',
                      'budget medical reserve separately on paper'], 'tiny', pitch=22)

    # Right: high-draw heat crossed out + thermal runaway stop
    # Resistance heater icon
    p.add(f'<rect x="494" y="92" width="66" height="48" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
          f'<line x1="506" y1="104" x2="548" y2="104" stroke="{REVERSE}" stroke-width="3"/>'
          f'<line x1="506" y1="116" x2="548" y2="116" stroke="{REVERSE}" stroke-width="3"/>'
          f'<line x1="506" y1="128" x2="548" y2="128" stroke="{REVERSE}" stroke-width="3"/>'
          + cross(556, 96, 12))
    p.lines(578, 102, ['electric space heaters & kettles',
                       'toasters & hardwired furnace fans',
                       'drain battery banks rapidly'], 'tiny warn', pitch=21)

    # Thermal fault box
    p.add(f'<rect x="490" y="178" width="368" height="142" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.text(506, 202, 'STOP USE & EVACUATE ON FAULT', 'tiny warn')
    p.lines(506, 226, ['• hot case/cord, swelling, noise, odor or leak',
                       '• overload trip: unplug non-essential loads',
                       '• thermal smoke/swelling: do NOT handle cells',
                       '• exit now; call 911 if able; stay clear offline'], 'tiny', pitch=22)

    p.band('Check label continuous & surge watts; budget medical first; stop for heat, swelling or odor')
    return p


# ---------------------------------------------------------------- Z13-P15 home outage comms
def z13_p15():
    p = Plate('Z13-P15', 'Maintain battery radio, SMS and paper contacts during blackouts',
              'Left: home equipment that fails immediately when AC grid power drops—Wi-Fi router, VoIP '
              'cable modem, and AC-powered cordless phone base—plus congested cellular voice calls. '
              'Right: three independent grid-down communication layers: battery or hand-crank NOAA Weather '
              'Radio and AM/FM broadcast radio for continuous alerts, low-power cell phone with power bank '
              'using short SMS text messages (keeping voice primary for 911 where reachable), and a printed '
              'paper contact card with utility hotlines and an out-of-area family relay. Conceptual, not to scale.')
    p.panel(24, 46, 336, 290, 'bad', '✕ DIES WHEN POWER DROPS')
    p.panel(374, 46, 502, 290, 'ok', '✓ INDEPENDENT GRID-DOWN LAYERS')

    # Left: dead wall plug + Wi-Fi + cordless base
    p.add(f'<rect x="46" y="96" width="44" height="44" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
          f'<circle cx="68" cy="112" r="4" fill="{INK}"/><circle cx="68" cy="126" r="4" fill="{INK}"/>'
          + cross(90, 98, 12))
    p.lines(112, 106, ['Wi-Fi router & VoIP modem',
                       'fail instantly without AC'], 'tiny', pitch=22)

    p.add(f'<rect x="46" y="168" width="44" height="44" rx="5" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="56" y="176" width="24" height="28" rx="3" fill="{STEEL}" stroke="{INK}" stroke-width="1.5"/>'
          + cross(90, 170, 12))
    p.lines(112, 178, ['AC cordless phone base',
                       'handsets lose dial tone'], 'tiny', pitch=22)

    p.add(f'<rect x="42" y="240" width="300" height="78" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.5"/>')
    p.lines(56, 264, ['cellular voice congests fast',
                      'cloud-only contacts lock out',
                      'medically fragile + no 911 -> relocate'], 'tiny warn', pitch=22)

    # Right: 3 stacked resilient layers
    # Layer 1: NOAA / AM-FM radio
    p.add(f'<rect x="394" y="88" width="462" height="68" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="408" y="102" width="52" height="38" rx="4" fill="#d8e3e6" stroke="{INK}" stroke-width="2"/>'
          f'<line x1="454" y1="102" x2="466" y2="86" stroke="{INK}" stroke-width="2"/>'
          f'<text x="434" y="126" class="tiny" text-anchor="middle" font-size="11">NOAA</text>')
    p.lines(478, 112, ['1. Battery / crank NOAA Weather & AM/FM radio',
                       'works without cell/Wi-Fi; test reception ahead'], 'tiny', pitch=22)

    # Layer 2: Cell + SMS + power bank
    p.add(f'<rect x="394" y="168" width="462" height="68" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="418" y="178" width="30" height="48" rx="4" fill="#dce6e2" stroke="{INK}" stroke-width="2"/>'
          f'<text x="433" y="207" class="tiny" text-anchor="middle" font-size="10">SMS</text>')
    p.lines(478, 192, ['2. Low-power cell + power bank + short SMS',
                       'texts pass busy towers; voice primary for 911'], 'tiny', pitch=22)

    # Layer 3: Paper contacts + out-of-area relay
    p.add(f'<rect x="394" y="248" width="462" height="68" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="412" y="258" width="42" height="48" rx="3" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>'
          f'<line x1="420" y1="272" x2="446" y2="272" stroke="{INK}" stroke-width="1.6"/>'
          f'<line x1="420" y1="283" x2="446" y2="283" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<line x1="420" y1="294" x2="442" y2="294" stroke="{INK}" stroke-width="1.6"/>')
    p.lines(478, 272, ['3. Paper contact card & out-of-area relay',
                       'dispatch, utility, medical & fixed meeting points'], 'tiny', pitch=22)

    p.band('Cordless & Wi-Fi fail at once; use NOAA/AM-FM & SMS; offline medical risk -> relocate early')
    return p


# ---------------------------------------------------------------- Z13-P32 cold-outage heat retention
def z13_p32():
    p = Plate('Z13-P32', 'Retain indoor heat safely without indoor combustion or ember CO',
              'Left: cutaway residential room showing passive thermal retention—south-facing window shades '
              'opened during bright midday sun and heavy drapes or blankets closed tightly before dusk, '
              'rolled towel draft blockers along exterior door sweeps, daily wiping of window-sill '
              'condensation, and consolidating occupants into one interior room. Right: two lethal '
              'carbon-monoxide hazards crossed out—closing a fireplace damper while live embers remain '
              '(shut damper ONLY when firebox is stone-cold) and using camp stoves, charcoal, or fuel '
              'heaters indoors even with cracked windows. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ PASSIVE HEAT & MOISTURE CONTROL')
    p.panel(482, 46, 394, 290, 'bad', '✕ CO & COMBUSTION HAZARDS')

    # Left: cutaway window + midday sun vs dusk drape + door sweep
    # Window frame
    p.add(f'<rect x="50" y="96" width="110" height="86" rx="3" fill="#d9edf5" stroke="{INK}" stroke-width="2.2"/>'
          f'<line x1="105" y1="96" x2="105" y2="182" stroke="{INK}" stroke-width="1.8"/>'
          f'<line x1="50" y1="139" x2="160" y2="139" stroke="{INK}" stroke-width="1.8"/>'
          # Heavy drape on right half
          f'<rect x="122" y="96" width="38" height="86" fill="#6b8b7b" fill-opacity=".85" stroke="{INK}" stroke-width="1.6"/>'
          # Midday sun outside left
          f'<circle cx="72" cy="116" r="11" fill="#f2c94c" stroke="#b07d1c" stroke-width="1.6"/>')
    p.arrow('M86 122L116 146', 'load', 2.4)
    p.lines(178, 108, ['midday south sun: open shades',
                       'before dusk: close heavy drapes',
                       'wipe wet window sills daily'], 'tiny', pitch=23)

    # Door sweep + rolled towel
    p.add(f'<rect x="50" y="212" width="66" height="84" rx="2" fill="#e5dcc8" stroke="{INK}" stroke-width="2"/>'
          f'<circle cx="104" cy="256" r="3.5" fill="{INK}"/>'
          f'<rect x="46" y="294" width="74" height="14" rx="7" fill="#5a7f8c" stroke="{INK}" stroke-width="1.8"/>')
    p.lines(142, 232, ['seal door sweeps & hatches',
                       'consolidate in 1 interior room',
                       'air briefly midday if very damp',
                       'approaching freeze -> relocate'], 'tiny', pitch=22)

    # Right: fireplace cutaway with embers + closed damper -> CO arrow + crossed camp stove
    p.add(f'<rect x="506" y="92" width="102" height="106" rx="4" fill="#d5cfc6" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="524" y="136" width="66" height="62" fill="#2f3538" stroke="{INK}" stroke-width="1.8"/>'
          # closed damper bar
          f'<line x1="528" y1="114" x2="586" y2="114" stroke="{REVERSE}" stroke-width="5"/>'
          + flame(557, 188, 0.85)
          + gas(526, 138, 62, 26, '#8b3825', 0.22)
          + cross(604, 98, 12))
    p.lines(624, 108, ['NEVER shut damper',
                       'with live embers (CO)',
                       'shut ONLY when firebox',
                       'is stone-cold & unused'], 'tiny warn', pitch=21)

    # Zero indoor combustion box
    p.add(f'<rect x="504" y="220" width="352" height="98" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>'
          + cross(528, 250, 12))
    p.lines(552, 244, ['ZERO indoor combustion',
                       'no charcoal, camp stove or fuel heater',
                       'cracked windows do NOT stop CO',
                       'CO alarm -> exit; call 911 if able'], 'tiny', pitch=21)

    p.band('Midday sun, dusk drapes & dry sills; stone-cold damper only; near-freeze -> relocate early')
    return p


# ---------------------------------------------------------------- Z13-P52 outage trash & waste containment
def z13_p52():
    p = Plate('Z13-P52', 'Separate wet food waste outdoors and never burn trash indoors',
              'Three-zone waste containment diagram for prolonged municipal service halts. Left: clean, '
              'flattened dry cardboard, rinsed cans, and dry plastics staged indoors or in a shed so rigid '
              'outdoor bins remain free. Center: wet organic scraps and spoiled outage food double-bagged '
              'inside a rigid, tightly lidded, wildlife-latched outdoor bin placed away from doors and '
              'wellheads, followed by handwashing with soap and safe water. Right: two forbidden hazards '
              'crossed out—piling thawed meat bags on an open porch (wildlife/rodents) and burning plastics, '
              'treated wood, or garbage indoors or in barrels (toxic fumes and fire). Conceptual, not to scale.')
    p.panel(24, 46, 252, 290, 'ok', '✓ 1. DRY INDOORS')
    p.panel(290, 46, 298, 290, 'ok', '✓ 2. WET BIN OUTDOORS')
    p.panel(602, 46, 274, 290, 'bad', '✕ 3. NEVER PILE OR BURN')

    # Zone 1: flattened cardboard & rinsed cans
    p.add(f'<rect x="58" y="102" width="84" height="54" rx="4" fill="#d9c6a3" stroke="{INK}" stroke-width="2"/>'
          f'<line x1="68" y1="116" x2="132" y2="116" stroke="{INK}" stroke-width="1.6"/>'
          f'<line x1="68" y1="130" x2="132" y2="130" stroke="{INK}" stroke-width="1.6"/>'
          f'<rect x="160" y="108" width="38" height="48" rx="4" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>'
          f'<text x="179" y="137" class="tiny" text-anchor="middle" font-size="11">CAN</text>')
    p.lines(44, 194, ['flatten dry cardboard',
                      'rinse cans & clean plastic',
                      'keep dry indoors or shed',
                      'saves rigid outdoor bins'], 'tiny', pitch=24)

    # Zone 2: rigid latched outdoor bin + soap/water handwash
    p.add(f'<rect x="316" y="108" width="76" height="84" rx="6" fill="#6b7f8c" stroke="{INK}" stroke-width="2.2"/>'
          f'<rect x="310" y="96" width="88" height="14" rx="4" fill="#4a5a62" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="344" y="106" width="20" height="12" rx="2" fill="#f2c94c" stroke="{INK}" stroke-width="1.6"/>'
          f'<text x="354" y="150" class="tiny inv" text-anchor="middle" font-size="12">2x BAG</text>'
          f'<text x="354" y="176" class="tiny inv" text-anchor="middle" font-size="11">LATCH</text>')
    p.lines(406, 114, ['spoiled meat & scraps',
                       'double-bagged tight',
                       'rigid latched bin',
                       'away from doors/wells'], 'tiny', pitch=23)
    p.add(f'<rect x="308" y="226" width="262" height="90" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(330, 254, 11))
    p.lines(350, 248, ['wash hands with SOAP +',
                       'SAFE WATER every time',
                       'follow county debris drop-off'], 'tiny', pitch=22)

    # Zone 3: open bag + fire crossed out
    p.add(f'<path d="M636 158Q632 120 656 114Q682 120 678 158Z" fill="#a88b76" stroke="{INK}" stroke-width="2"/>'
          + cross(678, 114, 11))
    p.lines(696, 122, ['open porch meat bags',
                       'draw rodents & wildlife'], 'tiny warn', pitch=21)

    p.add(f'<rect x="628" y="190" width="52" height="58" rx="4" fill="#5a5f63" stroke="{INK}" stroke-width="2"/>'
          + flame(654, 210, 0.9)
          + cross(678, 192, 11))
    p.lines(696, 204, ['NEVER burn plastics,',
                       'treated wood or trash',
                       'indoors or in barrels'], 'tiny warn', pitch=21)
    p.text(620, 286, 'toxic dioxins & house-fire risk', 'tiny warn')
    p.text(620, 310, 'sewage/chemical debris -> county', 'tiny')

    p.band('Double-bag wet waste in rigid latched outdoor bin; soap-water hands; never burn trash indoors')
    return p


# ---------------------------------------------------------------- Z13-P64 indoor habitability thresholds
def z13_p64():
    p = Plate('Z13-P64', 'Evacuate on air, utility or structural red lines before trapped',
              'Three-tier residential habitability and evacuation ladder. Tier 1 (manageable short outage): '
              'indoor thermometer in safe band, CO and smoke alarms silent, dry intact structure, and medical '
              'batteries above reserve floor. Tier 2 (relocate early in daylight): indoor temperature '
              'approaching freezing or dangerous heat without cooling, or medical batteries nearing reserve '
              'floor—leave in daylight before roads close. Tier 3 (evacuate now): persistent CO alarm, '
              'unresolved gas or fuel odor, indoor smoke, raw sewage or floodwater, or structural distress '
              '(sagging roof, cracked load wall, jammed doors)—leave immediately, do not inspect or re-enter, '
              'call 911 or utility if communication works, and stay clear offline. Conceptual, not to scale.')
    p.panel(24, 46, 254, 290, 'ok', '1. MANAGEABLE')
    p.panel(292, 46, 274, 290, 'neutral', '2. RELOCATE EARLY')
    p.panel(580, 46, 296, 290, 'bad', '3. EVACUATE NOW')

    # Tier 1: thermometer normal + check
    p.add(thermometer(48, 96, 56, FLOW, 0.52) + check(88, 124, 12))
    p.lines(42, 184, ['indoor temp inside safe band',
                      'CO & smoke alarms clear',
                      'dry, undamaged structure',
                      'medical batteries well above',
                      'written reserve floor'], 'tiny', pitch=23)

    # Tier 2: thermometer extreme + early daylight departure
    p.add(thermometer(314, 96, 56, '#c47b2b', 0.22) + thermometer(342, 96, 56, REVERSE, 0.88))
    p.lines(374, 108, ['approaching freeze',
                       'or severe heat',
                       'without cooling'], 'tiny', pitch=21)
    p.lines(310, 194, ['• vulnerable occupants or',
                       '  medical batteries near floor',
                       '• leave in DAYLIGHT before',
                       '  roads close or icing traps',
                       '• go to pre-planned shelter'], 'tiny', pitch=22)

    # Tier 3: alarm + gas + sagging roof -> exit now
    p.add(alarm(616, 118, 'co', 15) + cross(658, 118, 12))
    # sagging roof line icon
    p.add(f'<path d="M686 120Q714 134 742 120L742 142L686 142Z" fill="#e5d5c8" stroke="{REVERSE}" stroke-width="2.2"/>'
          f'<text x="754" y="130" class="tiny warn" font-size="13">sag/crack</text>')
    p.lines(598, 174, ['• CO alarm or gas/fuel odor',
                       '• indoor smoke or raw sewage',
                       '• floodwater or sagging roof /',
                       '  cracked wall / jammed doors',
                       '• EXIT NOW; never inspect/re-enter',
                       '• call 911 if able; stay clear offline'], 'tiny warn', pitch=22)

    p.band('CO, gas, sewage, flood or sagging roof -> leave NOW; cold/heat/battery line -> leave in daylight')
    return p


PLATES = {
    'Z13-P01': z13_p01,
    'Z13-P09': z13_p09,
    'Z13-P15': z13_p15,
    'Z13-P32': z13_p32,
    'Z13-P52': z13_p52,
    'Z13-P64': z13_p64,
}


def verify_plates():
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
    p01 = z13_p01().svg()
    assert 'DO NOT TOUCH' in p01 and 'PROVIDER RULE' in p01 and 'never practice turning' in p01
    assert 'only a pro turns gas back on' in p01 and 'DO NOT TURN' not in p01 and 'operate gas valves' not in p01
    assert '1,500' not in z13_p09().svg() and 'swelling' in z13_p09().svg()
    assert 'NOAA' in z13_p15().svg() and 'SMS' in z13_p15().svg()
    assert 'stone-cold' in z13_p32().svg() and 'ZERO indoor combustion' in z13_p32().svg()
    assert 'SOAP +' in z13_p52().svg() and 'NEVER burn plastics' in z13_p52().svg()
    assert 'EVACUATE NOW' in z13_p64().svg() and 'DAYLIGHT' in z13_p64().svg()
    print(f'PASS: {len(PLATES)} W2C-B16 plates parse cleanly and satisfy semantic boundary checks')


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
    print(f'Wrote {len(PLATES)} W2C-B16 SVGs to {args.out}')


if __name__ == '__main__':
    main()
