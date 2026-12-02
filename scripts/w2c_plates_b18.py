"""Wave 2C batch W2C-B18: disaster alerts, continuity, cascading outages and shelter/evacuation.

Six P1 source-linked conceptual plates covering local hazard profile & multi-channel
warning stacks (Z15-P01), vital documents & small cash reserves (Z15-P06), grab-and-go
evacuation bags vs stay-home resilience kits (Z15-P08), cascading regional blackout
failures & household buffers (Z15-P42), municipal water-advisory tiers (Z15-P44), and
objective shelter-in-place vs evacuation decisions (Z15-P50).

Sources: claims D01, D02, D03, D08, D10, D11, D12, D14, D15, D16, D17, D18, E24, T12,
T13, T14, T15, U01, U08, U16, U17, W01, W07, W14, W21, W29. Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (FLOW, INK, REVERSE, STEEL, WATER, WATER_EDGE, Plate, check, cross, jug, pipe)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


# ---------------------------------------------------------------- Z15-P01 multi-channel warning stack
def z15_p01():
    p = Plate('Z15-P01', 'Layer three independent local alert channels over county hazard maps',
              'Left: single-channel warning failure crossed out—outdoor tornado sirens or social media alone '
              'fail indoors, overnight, or when cell towers lose power. Right: three independent official '
              'warning channels anchored to your county hazard and evacuation-zone map—Wireless Emergency '
              'Alerts (WEA), county/municipal opt-in text or voice alerts, and a battery or hand-crank NOAA '
              'Weather Radio with SAME county coding, backed by a paper local agency and radio card reviewed '
              'twice yearly. Conceptual, not to scale.')
    p.panel(24, 46, 326, 290, 'bad', '✕ SINGLE-CHANNEL BLIND SPOT')
    p.panel(364, 46, 512, 290, 'ok', '✓ THREE-CHANNEL LOCAL ALERT STACK')

    # Left: outdoor siren + dead social feed crossed out
    p.add(f'<circle cx="68" cy="118" r="22" fill="#e5d5c8" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="68" y="123" class="tiny warn" text-anchor="middle" font-size="11">SIREN</text>'
          + cross(90, 98, 11))
    p.lines(112, 108, ['outdoor sirens are not',
                       'designed to wake indoors'], 'tiny', pitch=22)

    p.add(f'<rect x="46" y="168" width="44" height="44" rx="6" fill="#ffffff" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="68" y="195" class="tiny warn" text-anchor="middle" font-size="11">APP</text>'
          + cross(90, 170, 11))
    p.lines(112, 180, ['social feeds die when',
                       'power & cell towers fail'], 'tiny', pitch=22)

    p.add(f'<rect x="42" y="236" width="290" height="82" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>')
    p.lines(56, 260, ['never use outdated or',
                      'out-of-state zone maps;',
                      'verify with county EM'], 'tiny warn', pitch=22)

    # Right: 3 independent layers + county map header
    p.add(f'<rect x="384" y="86" width="472" height="58" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="398" y="96" width="56" height="38" rx="4" fill="#dce6e2" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="426" y="120" class="tiny ok" text-anchor="middle" font-size="12">WEA</text>')
    p.lines(468, 109, ['1. Smartphone Wireless Emergency Alerts (WEA)',
                       'enabled for severe weather & evacuation orders'], 'tiny', pitch=21)

    p.add(f'<rect x="384" y="156" width="472" height="58" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="398" y="166" width="56" height="38" rx="4" fill="#dcecf3" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="426" y="190" class="tiny ok" text-anchor="middle" font-size="11">LOCAL</text>')
    p.lines(468, 179, ['2. County / municipal opt-in alert enrollment',
                       'local floodplains, evacuation zones & advisories'], 'tiny', pitch=21)

    p.add(f'<rect x="384" y="226" width="472" height="58" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="398" y="236" width="56" height="38" rx="4" fill="#e7f0ea" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="426" y="260" class="tiny ok" text-anchor="middle" font-size="11">NOAA</text>')
    p.lines(468, 249, ['3. Battery / crank NOAA Weather Radio (SAME)',
                       'VHF direct from NWS; test local reception ahead'], 'tiny', pitch=21)

    p.text(386, 314, '+ Paper list of county EM, utility & local AM/FM (review 2x/yr)', 'tiny ok')

    p.band('Map local county hazards; layer WEA + county opt-in + NOAA radio; verify maps with local EM')
    return p


# ---------------------------------------------------------------- Z15-P06 vital documents & small cash
def z15_p06():
    p = Plate('Z15-P06', 'Stage waterproof vital records, encrypted backup and small cash',
              'Four-part household financial continuity kit. Top left: sealed waterproof grab-and-go pouch '
              'holding paper copies of photo IDs, birth/marriage records, prescription and medical lists, '
              'insurance policies, deeds/leases, and pet vaccinations. Top right: encrypted offline USB '
              'or drive backup because cloud portals fail when power and internet drop. Bottom left: '
              'small-denomination cash ($1s, $5s, $10s, $20s) stored securely because blackouts shut down '
              'ATMs and card terminals and stores lack change. Bottom right: annual room-by-room home '
              'inventory photos/videos stored offline for claims; never expose unencrypted IDs or pay '
              'unverified solicitors. Conceptual, not to scale.')
    p.panel(24, 46, 418, 140, 'ok', '1. WATERPROOF PAPER POUCH')
    p.panel(456, 46, 420, 140, 'ok', '2. ENCRYPTED OFFLINE BACKUP')
    p.panel(24, 196, 418, 140, 'ok', '3. SMALL-BILL CASH RESERVE')
    p.panel(456, 196, 420, 140, 'ok', '4. ANNUAL ROOM PHOTOS')

    # 1. Pouch icon
    p.add(f'<rect x="44" y="88" width="64" height="78" rx="6" fill="#ffffff" stroke="{FLOW}" stroke-width="2.2"/>'
          f'<line x1="48" y1="100" x2="104" y2="100" stroke="{FLOW}" stroke-width="3"/>'
          f'<text x="76" y="128" class="tiny ok" text-anchor="middle" font-size="11">IDs</text>'
          f'<text x="76" y="148" class="tiny" text-anchor="middle" font-size="11">Rx / POL</text>')
    p.lines(126, 102, ['photo IDs, deeds & policies',
                       'medical, Rx & immunization',
                       'bank/utility & pet vax list'], 'tiny', pitch=24)

    # 2. Encrypted USB
    p.add(f'<rect x="480" y="96" width="54" height="62" rx="5" fill="#dce6e2" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="494" y="84" width="26" height="12" rx="2" fill="{STEEL}" stroke="{INK}" stroke-width="1.6"/>'
          f'<text x="507" y="132" class="tiny ok" text-anchor="middle" font-size="11">LOCK</text>')
    p.lines(552, 102, ['encrypted offline USB/drive',
                       'cloud portals fail in outages',
                       'never leave IDs unencrypted'], 'tiny', pitch=24)

    # 3. Small cash bills
    p.add(f'<rect x="44" y="246" width="68" height="44" rx="4" fill="#d9eadc" stroke="{INK}" stroke-width="2"/>'
          f'<text x="78" y="274" class="tiny ok" text-anchor="middle" font-size="13">$1–$20</text>')
    p.lines(128, 252, ['small bills stored securely',
                       'ATMs & card terminals die',
                       'stores often lack change'], 'tiny', pitch=24)

    # 4. Camera / inventory photos
    p.add(f'<rect x="478" y="246" width="62" height="46" rx="6" fill="#dcecf3" stroke="{INK}" stroke-width="2"/>'
          f'<circle cx="509" cy="269" r="12" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
    p.lines(556, 252, ['annual room & garage photos',
                       'capture tools & serial numbers',
                       'guard info from scammers'], 'tiny', pitch=24)

    p.band('Stage waterproof paper IDs/Rx, encrypted offline backup, small cash & annual home photos')
    return p


# ---------------------------------------------------------------- Z15-P08 go-bag vs stay-home kit
def z15_p08():
    p = Plate('Z15-P08', 'Separate lightweight go-bags from heavy stay-home resilience bins',
              'Left: lightweight grab-and-go evacuation bag staged by exit or vehicle trunk so each carrier '
              'can lift and leave within two minutes during fire, flood, or hazmat orders—72-hour water and '
              'no-cook food, headlamp, NOAA/hand radio, phone bank, rain/warm layers, basic first aid, N95, '
              'waterproof document pouch, cash, and 7-day spare medications. Right: heavy stay-home bins '
              'kept separately at home (14 to 30 day rotated pantry, multi-gallon water jugs, bucket '
              'sanitation, sleeping bags, tools, clean-room fan/filter); never delay urgent evacuation to '
              'pack heavy stay-home tubs. Conceptual, not to scale.')
    p.panel(24, 46, 424, 290, 'ok', '✓ GRAB-AND-GO BAG (2-MIN EXIT)')
    p.panel(462, 46, 414, 290, 'neutral', '✓ STAY-HOME BINS (SHELTER AT HOME)')

    # Left: backpack icon
    p.add(f'<rect x="46" y="96" width="66" height="86" rx="12" fill="#7ea08d" stroke="{INK}" stroke-width="2.2"/>'
          f'<rect x="58" y="128" width="42" height="32" rx="5" fill="#e7f0ea" stroke="{INK}" stroke-width="1.6"/>'
          f'<text x="79" y="149" class="tiny ok" text-anchor="middle" font-size="11">72 hr</text>')
    p.lines(128, 108, ['one liftable pack per carrier',
                       'staged by exit or car trunk',
                       'water, no-cook food, light',
                       'NOAA radio, bank, N95, layers',
                       'ID pouch, cash, 7-day meds'], 'tiny', pitch=23)

    p.add(f'<rect x="42" y="242" width="388" height="76" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(64, 270, 11))
    p.lines(84, 264, ['use for wildfire, flood or hazmat evacuation',
                      'inspect 2x/yr: batteries, clothes & Rx dates'], 'tiny', pitch=22)

    # Right: stacked heavy bins + water jug
    p.add(f'<rect x="484" y="102" width="72" height="44" rx="4" fill="#c9cdd0" stroke="{INK}" stroke-width="2"/>'
          f'<text x="520" y="129" class="tiny" text-anchor="middle" font-size="11">PANTRY</text>'
          f'<rect x="484" y="152" width="72" height="44" rx="4" fill="#b8c4c8" stroke="{INK}" stroke-width="2"/>'
          f'<text x="520" y="179" class="tiny" text-anchor="middle" font-size="10">SAN/GEAR</text>'
          + jug(566, 128, 66, 'H2O'))
    p.lines(620, 108, ['14–30 day rotated food',
                       'bulk drinking water jugs',
                       'bucket sanitation & bags',
                       'blankets, tools & filter fan',
                       'too heavy for fast exit'], 'tiny', pitch=23)

    p.add(f'<rect x="480" y="242" width="378" height="76" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(502, 270, 11))
    p.lines(522, 264, ['NEVER delay an urgent evacuation to haul',
                       'heavy stay-home tubs; lives & go-bags first'], 'tiny warn', pitch=22)

    p.band('Keep 2-min go-bags light by exits; store bulky water/pantry separately; refresh kits 2x/yr')
    return p


# ---------------------------------------------------------------- Z15-P42 cascading grid failures
def z15_p42():
    p = Plate('Z15-P42', 'Buffer cascading fuel, payment, water and comms outages',
              'Left: wide-area electrical outage cascading across four dependent systems—gas-station fuel '
              'pumps stop, ATMs and card terminals fail, cell towers rely on limited backup power, and '
              'elevators, well/septic pumps, and water pressure can drop (triggering Boil Water notices). '
              'Right: practical household planning buffers staged before storms—keeping vehicle fuel above '
              'half-tank, small cash, stored potable water, NOAA/AM-FM radio, and paper contacts/meds—plus '
              'Xcel Energy\'s Minnesota public-safety and broad-service priorities. These are a utility-specific '
              'example, not a fixed repair sequence or household deadline. Conceptual, not to scale.')
    p.panel(24, 46, 412, 290, 'bad', '✕ CASCADING GRID BLACKOUT')
    p.panel(450, 46, 426, 290, 'ok', '✓ HOUSEHOLD BUFFERS & RESTORATION')

    # Left: Grid hub branching to 4 dependent boxes
    p.add(f'<rect x="42" y="146" width="76" height="58" rx="6" fill="#fbeee7" stroke="{REVERSE}" stroke-width="2.2"/>'
          f'<text x="80" y="172" class="tiny warn" text-anchor="middle" font-size="12">GRID</text>'
          f'<text x="80" y="192" class="tiny warn" text-anchor="middle" font-size="12">OFF</text>')
    nodes = [
        (106, 'Fuel pumps stop (no gas)'),
        (158, 'ATMs & card readers die'),
        (210, 'Cell backup power limited'),
        (262, 'Well/septic & water pressure'),
    ]
    for ny, label in nodes:
        p.arrow(f'M118 175L154 {ny}', 'reverse', 2.4)
        p.add(f'<rect x="160" y="{ny - 18}" width="258" height="36" rx="5" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.5"/>')
        p.text(172, ny + 5, label, 'tiny')
    p.text(44, 314, 'Water pressure loss can trigger Boil Water orders', 'tiny warn')

    # Right: Practical buffers + bounded utility-specific restoration guidance
    p.add(f'<rect x="468" y="88" width="390" height="108" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.text(484, 110, 'PRE-STORM HOUSEHOLD BUFFERS (PLANNING)', 'tiny ok')
    p.lines(484, 134, ['• vehicle fuel ≥1/2 tank & small-bill cash',
                       '• stored potable water (independent of pumps)',
                       '• NOAA/AM-FM radio & paper contacts/meds'], 'tiny', pitch=22)

    p.add(f'<rect x="468" y="210" width="390" height="108" rx="7" fill="#ffffff" stroke="{INK}" stroke-width="1.5"/>')
    p.text(484, 232, 'RESTORATION IS INCIDENT-SPECIFIC', 'tiny')
    p.lines(484, 256, ['Xcel MN: public-safety hazards first',
                       'Then jobs serving many customers',
                       'No guaranteed household repair time'], 'tiny', pitch=22)

    p.band('Grid loss hits fuel, ATMs, comms & water; stage buffers early; exit before heat/meds fail')
    return p


# ---------------------------------------------------------------- Z15-P44 municipal water advisory tiers
def z15_p44():
    p = Plate('Z15-P44', 'Match household actions to exact municipal water advisory tier',
              'Three-tier municipal water advisory ladder following CDC guidance. Tier 1 (Boil Water — '
              'microbial risk only): boil tap water as directed or use bottled safe water for drinking, '
              'brushing teeth, produce, and formula; shut off automatic icemakers. Tier 2 (Do Not Drink — '
              'chemical or non-microbial hazard): NEVER boil tap water because boiling can volatilize or '
              'concentrate contaminants; use an alternate safe supply. Tier 3 (Do Not Use — severe hazard): '
              'do not use tap water for any purpose unless authorities direct otherwise. Wait for formal '
              'utility lab clearance and flushing directions even if tap water runs clear. Conceptual, not to scale.')
    p.panel(24, 46, 270, 290, 'neutral', '1. BOIL WATER')
    p.panel(308, 46, 274, 290, 'bad', '2. DO NOT DRINK')
    p.panel(596, 46, 280, 290, 'bad', '3. DO NOT USE')

    # Tier 1: Boil Water
    p.add(f'<rect x="42" y="88" width="234" height="36" rx="5" fill="#e7f0ea" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<text x="159" y="111" class="tiny ok" text-anchor="middle" font-size="13">MICROBIAL ONLY</text>')
    p.lines(42, 152, ['• boil tap water as directed',
                      '  or use bottled safe water',
                      '• safe water for drinking,',
                      '  teeth, produce & formula',
                      '• shut OFF icemakers',
                      '• follow local notice rules'], 'tiny', pitch=24)

    # Tier 2: Do Not Drink
    p.add(f'<rect x="326" y="88" width="238" height="36" rx="5" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>'
          f'<text x="445" y="111" class="tiny warn" text-anchor="middle" font-size="13">CHEMICAL / NON-MICROBIAL</text>')
    p.lines(326, 152, ['• NEVER BOIL tap water:',
                      '  boiling can volatilize or',
                      '  concentrate chemicals',
                      '• use alternate safe supply',
                      '• shut OFF icemakers',
                      '• follow exact local limits'], 'tiny warn', pitch=24)

    # Tier 3: Do Not Use
    p.add(f'<rect x="614" y="88" width="244" height="36" rx="5" fill="#ffffff" stroke="{REVERSE}" stroke-width="2.2"/>'
          f'<text x="736" y="111" class="tiny warn" text-anchor="middle" font-size="13">NO TAP USE AT ALL</text>')
    p.lines(614, 152, ['• DO NOT use tap water for',
                      '  ANY purpose (no bathing',
                      '  or dishwashing unless told)',
                      '• alternate safe supply only',
                      '• clear flow ≠ safe water',
                      '• wait for official clearance'], 'tiny warn', pitch=24)

    p.band('Read EXACT tier: never boil chemical Do-Not-Drink water; wait for formal utility lab clearance')
    return p


# ---------------------------------------------------------------- Z15-P50 shelter-in-place vs evacuation
def z15_p50():
    p = Plate('Z15-P50', 'Sort shelter-in-place versus evacuation by hazard and official order',
              'Left: EVACUATE IMMEDIATELY whenever authorities issue a mandatory evacuation order (orders '
              'override guarding property), wildfire or floodwater threatens routes, indoor gas, CO, fire, '
              'or structural hazards occur, or prolonged outage pushes indoor temperatures or medical '
              'batteries past safe floors while roads remain open; return only after official clearance. '
              'Right: SHELTER IN PLACE when going outside is more lethal—active Tornado Warnings (lowest '
              'interior room of sturdy building), lightning/derecho squalls, blinding whiteout blizzards, '
              'impassable flash floods, or official short-term hazmat shelter orders (shut outside air if '
              'directed). Re-evaluate continuously as conditions evolve. Conceptual, not to scale.')
    p.panel(24, 46, 420, 290, 'bad', '→ EVACUATE IMMEDIATELY')
    p.panel(458, 46, 418, 290, 'ok', '⌂ SHELTER IN PLACE')

    # Left: Evacuate
    p.add(f'<rect x="42" y="88" width="384" height="140" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.text(58, 112, 'LEAVE NOW WHEN:', 'tiny warn')
    p.lines(58, 136, ['• mandatory official evacuation order',
                      '• wildfire or flood threatens escape routes',
                      '• indoor gas leak, CO alarm, fire or damage',
                      '• cold/heat/medical battery line before trap'], 'tiny', pitch=22)

    p.lines(46, 256, ['• follow official open routes & go-bags first',
                      '• mandatory orders ALWAYS override property',
                      '• return ONLY after official all-clear'], 'tiny warn', pitch=23)

    # Right: Shelter in place
    p.add(f'<rect x="476" y="88" width="382" height="140" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.8"/>')
    p.text(492, 112, 'STAY INSIDE WHEN OUTSIDE IS LETHAL:', 'tiny ok')
    p.lines(492, 136, ['• active Tornado Warning (sturdy low room)',
                       '• severe lightning, derecho or whiteout',
                       '• active flash flood blocking roadways',
                       '• official short-term hazmat shelter order'], 'tiny', pitch=22)

    p.lines(480, 256, ['• hazmat order: shut outside air if directed',
                       '• never shelter inside a fire/gas/CO hazard',
                       '• re-check stay vs go as conditions shift'], 'tiny', pitch=23)

    p.band('Mandatory order, fire, flood, gas or CO -> EVACUATE; tornado/blizzard/hazmat order -> SHELTER')
    return p


PLATES = {
    'Z15-P01': z15_p01,
    'Z15-P06': z15_p06,
    'Z15-P08': z15_p08,
    'Z15-P42': z15_p42,
    'Z15-P44': z15_p44,
    'Z15-P50': z15_p50,
}


def verify_plates():
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
    assert 'WEA' in z15_p01().svg() and 'NOAA' in z15_p01().svg()
    assert '$1–$20' in z15_p06().svg() and 'encrypted' in z15_p06().svg()
    assert '72 hr' in z15_p08().svg() and '14–30 day' in z15_p08().svg()
    restoration = z15_p42().svg()
    assert 'hours to a day' not in restoration and 'PRIORITY ORDER' not in restoration
    assert 'RESTORATION IS INCIDENT-SPECIFIC' in restoration
    assert 'No guaranteed household repair time' in restoration
    assert 'NEVER BOIL' in z15_p44().svg() and 'NO TAP USE' in z15_p44().svg()
    assert 'EVACUATE IMMEDIATELY' in z15_p50().svg() and 'SHELTER IN PLACE' in z15_p50().svg()
    print(f'PASS: {len(PLATES)} W2C-B18 plates parse cleanly and satisfy semantic boundary checks')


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
    print(f'Wrote {len(PLATES)} W2C-B18 SVGs to {args.out}')


if __name__ == '__main__':
    main()
