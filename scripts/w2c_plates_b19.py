"""Wave 2C batch W2C-B19: environmental mechanics, mountain and coastal hazards.

Six P1 source-linked conceptual plates covering cold-weather equipment degradation
(Z12-P11), mountain elevation cooling, thin UV air & fast storms (Z12-P37),
post-wildfire burn-scar debris flows (Z12-P44), high-altitude boiling & CO limits
showing both the CDC 6,500 ft and EPA 5,000 ft thresholds (Z12-P46), natural
tsunami warning signs & immediate evacuation to high ground (Z12-P58), and hurricane
storm-surge evacuation & calm-eye hazards (Z12-P59).

Sources: claims C05, C15, C16, C23, E04, E06, E07, E09, E15, E17, E18, E24, E46, E47,
N06, T13, T14, T16, W02, W26, W28, W40, X10, X11, X16, X17, X23, X32, X33, X34, X35.
Labels follow the W2C-B19 evidence decisions W2C-E088 to W2C-E098.
Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (FLOW, INK, REVERSE, STEEL, WATER, WATER_EDGE, Plate, check, cross, flame, gas)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


# ---------------------------------------------------------------- Z12-P11 cold-weather gear failure
def z12_p11():
    p = Plate('Z12-P11', 'Anticipate cold-weather battery, fuel, filter and frozen-water failures',
              'Left: four cold-weather equipment failures—electronics and batteries drain faster and become '
              'unreliable, upright butane canisters lose pressure because butane stays liquid below 31 F, '
              'wet hollow-fiber water filters can suffer invisible freeze damage (replace if suspected '
              'frozen per maker manual; visual inspection cannot verify integrity), and water in hoses and '
              'bottles freezes while liquid canister fuel causes frostbite on bare skin. Right: cold-ready '
              'mitigations—spare batteries and a paper map, a cold-tested stove and gloves for refuelling, '
              'insulated bottles and a boiling backup, and aborting to warm refuge if primary gear fails. '
              'Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'bad', '✕ COLD-WEATHER FAILURE MODES')
    p.panel(482, 46, 394, 290, 'ok', '✓ COLD-READY MITIGATIONS')

    # Left: 4 failure cards
    fails = [
        (88, 'BAT', 'Electronics & batteries drain fast'),
        (146, 'GAS', 'Upright butane canisters lose pressure'),
        (204, 'FIL', 'Wet filters can freeze-damage unseen'),
        (262, 'ICE', 'Water freezes; liquid fuel frostbites skin'),
    ]
    for fy, tag, desc in fails:
        p.add(f'<rect x="42" y="{fy}" width="408" height="46" rx="6" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.5"/>'
              f'<rect x="52" y="{fy + 8}" width="46" height="30" rx="4" fill="#fbeee7" stroke="{REVERSE}" stroke-width="1.4"/>'
              f'<text x="75" y="{fy + 28}" class="tiny warn" text-anchor="middle" font-size="11">{tag}</text>')
        p.text(110, fy + 28, desc, 'tiny')

    # Right: mitigations + W28 filter replacement boundary
    p.add(f'<rect x="500" y="88" width="358" height="132" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.lines(516, 112, ['• spare batteries & a paper map',
                       '• cold-tested stove; gloves to refuel',
                       '• insulated bottles & boiling backup',
                       '• test gear outdoors in freezing air first',
                       '• carry repair tape & low-tech backups'], 'tiny', pitch=23)

    p.add(f'<rect x="500" y="232" width="358" height="86" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(522, 260, 11))
    p.lines(544, 254, ['Frozen filter: do NOT trust by eye;',
                       'follow maker manual (replace) or boil.',
                       'Gear fails + no backup -> abort early.'], 'tiny', pitch=22)

    p.band('Test winter gear in freezing air pre-trip; never trust a frozen filter by eye; abort on failure')
    return p


# ---------------------------------------------------------------- Z12-P37 elevation cooling & mountain storms
def z12_p37():
    p = Plate('Z12-P37', 'Prepare for steep elevation cooling, thin UV air and afternoon storms',
              'Left: mountain elevation cross-section showing colder, windier air higher up (NPS: snow is '
              'possible even in July at high points, so be prepared for sudden 10 to 20 F temperature drops) '
              'plus open-pass wind chill, stronger ultraviolet intensity in thinner high-altitude air, and '
              'clear mornings building into afternoon lightning, hail or snow squalls above treeline. Right: '
              'mountain checklist—check the forecast for the summit or pass rather than near home, carry a '
              'full rain/wind shell, warm mid-layer, hat/gloves and UV eyewear regardless of morning sun, '
              'start early to be off peaks and ridges by noon, and descend below treeline toward lower trees '
              'when clouds tower or thunder or hail starts (this only lessens lightning risk). '
              'Conceptual, not to scale.')
    p.panel(24, 46, 464, 290, 'neutral', 'ELEVATION PROFILE & ALPINE SHIFTS')
    p.panel(502, 46, 374, 290, 'ok', '✓ ALPINE LAYERS & EARLY DESCENT')

    # Mountain silhouette from valley (left-bottom) to alpine ridge (right-top)
    p.add(f'<path d="M44 314L170 236L282 150L364 114L468 230L468 314Z" fill="#c9d5cc" stroke="{INK}" stroke-width="2"/>'
          # Treeline dashed line
          f'<line x1="44" y1="216" x2="468" y2="216" stroke="{FLOW}" stroke-width="1.8" stroke-dasharray="6 4"/>'
          f'<text x="54" y="210" class="tiny ok" font-size="12">TREELINE</text>'
          # Sun/UV top left + storm cloud over summit
          f'<circle cx="108" cy="116" r="14" fill="#f2c94c" stroke="#b07d1c" stroke-width="1.6"/>'
          f'<text x="108" y="146" class="tiny" text-anchor="middle" font-size="12">stronger UV</text>'
          # Storm cloud above peak
          f'<path d="M312 104Q322 86 346 90Q364 80 384 92Q404 92 406 108Z" fill="#6b7f8c" stroke="{INK}" stroke-width="1.8"/>'
          # Lightning bolt
          f'<path d="M356 108L348 126L358 126L350 144" fill="none" stroke="{REVERSE}" stroke-width="2.6"/>')
    p.text(44, 296, 'Valley: warm & sunny', 'tiny')
    p.text(286, 174, 'Pass: be ready for', 'tiny warn')
    p.text(286, 194, '10–20°F drops + wind', 'tiny warn')
    p.text(224, 272, 'afternoon squalls & hail', 'tiny warn')

    # Right: checklist + early descent
    p.add(f'<rect x="520" y="88" width="338" height="122" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.lines(536, 112, ['• read SUMMIT/PASS forecast (not valley)',
                       '• pack full rain/wind shell & warm layers',
                       '• wear UV eyewear, hat & sunscreen even',
                       '  when alpine air feels cool',
                       '• start early; off peaks/ridges by noon'], 'tiny', pitch=22)

    p.add(f'<rect x="520" y="222" width="338" height="96" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.text(536, 246, 'DESCEND BELOW TREELINE NOW IF:', 'tiny warn')
    p.lines(536, 270, ['• clouds tower, thunder or hail starts',
                       '• wind chill or wet cold drops fast'], 'tiny', pitch=22)

    p.band('Check pass elevation forecasts; carry cold/rain layers & UV protection; descend early before storms')
    return p


# ---------------------------------------------------------------- Z12-P44 burn-scar debris flows
def z12_p44():
    p = Plate('Z12-P44', 'Climb uphill out of the channel away from burn-scar debris flows',
              'Left: cross-section of a steep post-wildfire burn scar whose burned soil can be as '
              'water-repellent as pavement, so a few minutes of intense rain can send fast mud, boulder and '
              'log debris flows down the canyon channel, contrasted with the escape arrow climbing uphill and '
              'out of the channel. Right: warning cues—a rumbling roar growing louder, a sudden muddy surge '
              'or drop in creek flow, cracking ground, tilting trees or knocking boulders, or a Flash Flood '
              'Warning near a recent burn—and never camping in burn-scar channels or trying to outrun a flow, '
              'which can travel faster than a person can run. Conceptual, not to scale.')
    p.panel(24, 46, 456, 290, 'bad', '✕ BURN-SCAR DEBRIS FLOW MECHANISM')
    p.panel(494, 46, 382, 290, 'ok', '✓ CUES & UPHILL ESCAPE')

    # Left: steep hydrophobic burned slope shedding mud/rocks into canyon floor + uphill escape arrow
    p.add(f'<path d="M44 106L238 264L290 264L462 146L462 316L44 316Z" fill="#b8a894" stroke="{INK}" stroke-width="2"/>'
          # Charred dead trees on left slope
          f'<line x1="88" y1="142" x2="88" y2="112" stroke="#3b3b3b" stroke-width="3"/>'
          f'<line x1="126" y1="172" x2="126" y2="144" stroke="#3b3b3b" stroke-width="3"/>'
          # Debris flow surging down channel
          f'<path d="M214 252Q264 238 312 252L294 276L234 276Z" fill="#7a5438" stroke="{REVERSE}" stroke-width="2"/>')
    # Downward runoff arrows
    p.arrow('M96 144L216 240', 'reverse', 3.2)
    p.text(146, 134, 'water-repellent', 'tiny warn')
    p.text(146, 154, 'burned soil', 'tiny warn')
    # Uphill escape arrow out of the channel on right slope
    p.arrow('M312 246L426 168', 'flow', 3.6)
    p.text(334, 244, 'ESCAPE UPHILL', 'tiny ok')
    p.text(334, 265, 'OUT OF CHANNEL', 'tiny ok')
    p.text(162, 300, 'canyon channel = lethal trap', 'tiny warn')

    # Right: immediate warning cues + exit rule
    p.add(f'<rect x="512" y="88" width="346" height="132" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>')
    p.text(528, 110, 'IMMEDIATE DEBRIS-FLOW CUES', 'tiny warn')
    p.lines(528, 134, ['• growing rumbling roar from upslope',
                       '• sudden muddy creek surge or abrupt drying',
                       '• cracking soil, tilting trees or rolling rocks',
                       '• Flash Flood Warning near recent burn scar'], 'tiny', pitch=22)

    p.add(f'<rect x="512" y="232" width="346" height="86" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(534, 260, 11))
    p.lines(554, 254, ['Climb UPHILL, out of the channel, now.',
                       'Never camp in burn-scar channels or try',
                       'to outrun flows down a canyon road.'], 'tiny', pitch=22)

    p.band('Burn scars shed heavy rain as fast mud/rock surges; roar or muddy surge -> evacuate uphill NOW')
    return p


# ---------------------------------------------------------------- Z12-P46 high-altitude boiling & CO
def z12_p46():
    p = Plate('Z12-P46', 'Extend boiling time at altitude and keep all stoves outdoors',
              'Left: altitude boiling comparison noting that CDC and EPA use different elevation thresholds: '
              'rolling boil 1 full minute at lower elevation, and 3 full minutes above 6,500 feet per CDC '
              '(EPA uses 5,000 feet); longer boils burn more stove fuel, so pack extra; boiling does not '
              'remove chemical contaminants. Right: high-altitude carbon monoxide hazard crossed out—'
              'CPSC warns that the risk of CO poisoning is increased at high altitudes, so never run fuel stoves, '
              'heaters or lanterns inside tents, vestibules, or snow caves even with vents cracked. Conceptual, '
              'not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ ALTITUDE BOILING & FUEL RESERVE')
    p.panel(482, 46, 394, 290, 'bad', '✕ HIGH-ALTITUDE CO HAZARD')

    # Left: Proportional 1 min vs 3 min bars + CDC/EPA elevation boundary note
    p.text(44, 102, 'Rolling boil after clarifying (microbes only):', 'tiny')
    # 1 min bar
    p.add(f'<rect x="44" y="116" width="100" height="32" rx="4" fill="#7ea08d" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="94" y="137" class="tiny inv" text-anchor="middle" font-size="13">1 MIN</text>')
    p.text(156, 137, 'Lower elevation (full rolling boil)', 'tiny')

    # 3 min bar (3x width = 300px)
    p.add(f'<rect x="44" y="160" width="300" height="32" rx="4" fill="#205b68" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="194" y="181" class="tiny inv" text-anchor="middle" font-size="13">3 FULL MINUTES</text>')
    p.lines(44, 214, ['High-elevation threshold (sources differ):',
                      '• CDC: >6,500 ft = 3 min  |  EPA: >5,000 ft = 3 min',
                      '• Longer boils burn more fuel -> pack extra',
                      '• Boiling does NOT remove metals, fuel or toxins'], 'tiny', pitch=23)

    # Right: Tent with stove inside crossed out + CO cloud
    p.add(f'<path d="M510 198L566 106L622 198Z" fill="#e5dcc8" stroke="{INK}" stroke-width="2.2"/>'
          + flame(566, 192, 0.8)
          + gas(534, 146, 64, 26, '#8b3825', 0.25)
          + cross(618, 114, 13))
    p.lines(638, 116, ['CPSC: CO poisoning risk',
                       'is higher at altitude',
                       'NEVER run inside tents,',
                       'vestibules or snow caves'], 'tiny warn', pitch=22)

    p.add(f'<rect x="500" y="222" width="358" height="96" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.lines(516, 246, ['• operate fuel stoves strictly outdoors on',
                       '  level cleared ground away from fabric',
                       '• cracked vents do NOT stop lethal CO',
                       '• storm blocks outdoor cooking -> cold meals'], 'tiny', pitch=22)

    p.band('High altitude: boil 3 min (CDC >6,500 ft / EPA >5,000 ft); pack extra fuel; ZERO tent/vestibule stoves')
    return p


# ---------------------------------------------------------------- Z12-P58 natural tsunami warnings
def z12_p58():
    p = Plate('Z12-P58', 'Move immediately to high ground on any natural tsunami sign',
              'Left: three natural coastal tsunami warning signs that trigger immediate evacuation without '
              'waiting for sirens or alerts—(1) strong or long coastal ground shaking (Drop, Cover, Hold On '
              'until shaking stops), (2) a sudden loud ocean roar, or (3) sudden unusual ocean drawback '
              'exposing seafloor or an incoming wall of water; a tsunami may arrive within minutes. '
              'Right: immediate evacuation uphill and '
              'inland along local tsunami routes, staying on high ground for hours until officials issue a '
              'verified all-clear because multiple destructive waves arrive over hours and the first wave '
              'is often not the largest. Conceptual, not to scale.')
    p.panel(24, 46, 404, 290, 'bad', '1. NATURAL TSUNAMI WARNINGS')
    p.panel(442, 46, 434, 290, 'ok', '2. HIGH GROUND NOW & STAY HIGH')

    # Left: 3 natural cues
    cues = [
        (90, 'QUAKE', 'Strong or long coastal shaking', '(Drop/Cover/Hold; move when stops)'),
        (166, 'ROAR', 'Sudden loud ocean roar', '(tsunami may arrive in minutes)'),
        (242, 'DRAW', 'Unusual rapid ocean recession', '(exposed seafloor or water wall)'),
    ]
    for cy, tag, line1, line2 in cues:
        p.add(f'<rect x="42" y="{cy}" width="368" height="62" rx="6" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
              f'<rect x="52" y="{cy + 12}" width="64" height="38" rx="4" fill="#fbeee7" stroke="{REVERSE}" stroke-width="1.4"/>'
              f'<text x="84" y="{cy + 36}" class="tiny warn" text-anchor="middle" font-size="11">{tag}</text>')
        p.lines(126, cy + 25, [line1, line2], 'tiny', pitch=21)

    # Right: Coastal slope graphic showing wave + uphill foot route + high-ground hold
    p.add(f'<path d="M462 216L528 216L638 124L856 124L856 236L462 236Z" fill="#c9d5cc" stroke="{INK}" stroke-width="2"/>'
          # Surge wave on left
          f'<path d="M462 216Q490 170 520 206L520 216Z" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="2"/>')
    p.arrow('M532 202L632 118', 'flow', 3.6)
    p.text(644, 114, 'DESIGNATED HIGH GROUND', 'tiny ok')
    p.text(644, 152, 'Do NOT wait for a siren', 'tiny warn')
    p.text(644, 176, 'Follow local evac route', 'tiny')
    p.text(644, 200, 'Stay off exposed seafloor', 'tiny warn')

    p.add(f'<rect x="462" y="248" width="394" height="72" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(484, 278, 11))
    p.lines(504, 272, ['Stay high for HOURS until official all-clear',
                       'Multiple waves arrive; 1st is often not largest'], 'tiny', pitch=22)

    p.band('Quake, roar or drawback -> move uphill/inland NOW without sirens; stay high until all-clear')
    return p


# ---------------------------------------------------------------- Z12-P59 hurricane storm surge
def z12_p59():
    p = Plate('Z12-P59', 'Evacuate coastal storm-surge zones early; calm eye is not all-clear',
              'Left: coastal storm-surge hazard profile showing ocean water pushed onshore by hurricane '
              'winds flooding barrier islands, causeways, low floodplains, mobile homes, and anchored '
              'boats hours before peak winds arrive, plus the deceptive calm storm eye where violent '
              'winds return rapidly from the opposite direction. Right: hurricane evacuation actions—'
              'obey official zone evacuation orders early along open routes, never stay in coastal surge '
              'zones or boats, and if trapped late move to the highest safe interior refuge away from '
              'rising water without entering floodwater. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'bad', '✕ STORM SURGE & CALM-EYE TRAP')
    p.panel(482, 46, 394, 290, 'ok', '✓ EARLY INLAND EVACUATION')

    # Left: Coastal surge rising over causeway/low cottage
    p.add(f'<path d="M44 218L220 218L320 176L448 176L448 232L44 232Z" fill="#d9c6a3" stroke="{INK}" stroke-width="1.8"/>'
          # Rising surge water covering road & low cottage
          f'<rect x="44" y="182" width="236" height="36" fill="{WATER}" fill-opacity=".75" stroke="{WATER_EDGE}" stroke-width="2"/>'
          # Submerged low cottage
          f'<rect x="148" y="162" width="44" height="32" fill="#e5d5c8" stroke="{REVERSE}" stroke-width="1.8"/>'
          f'<path d="M144 162L170 144L196 162Z" fill="#c08a72" stroke="{REVERSE}" stroke-width="1.8"/>'
          + cross(196, 150, 11))
    p.arrow('M58 164L130 164', 'reverse', 3.2)
    p.text(50, 148, 'STORM SURGE', 'tiny warn')
    p.text(224, 136, 'causeways flood', 'tiny warn')
    p.text(224, 157, 'BEFORE peak wind', 'tiny warn')

    p.add(f'<rect x="42" y="242" width="408" height="76" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.lines(58, 266, ['• Surge & inland flood cause most hurricane deaths',
                      '• CALM EYE ≠ storm over: violent winds reverse fast',
                      '• Never ride out in coastal cottages, trailers or boats'], 'tiny warn', pitch=21)

    # Right: Early evacuation + late-trap fallback
    p.add(f'<rect x="500" y="88" width="358" height="128" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(522, 116, 11))
    p.lines(544, 110, ['Know your coastal zone ahead',
                       'Obey official evac orders EARLY',
                       'Leave before bridges/roads flood',
                       'Use NOAA radio + WEA + go-bag',
                       'Return ONLY after official all-clear'], 'tiny', pitch=22)

    p.add(f'<rect x="500" y="228" width="358" height="90" rx="7" fill="#ffffff" stroke="{INK}" stroke-width="1.6"/>')
    p.text(516, 250, 'IF TRAPPED LATE (ONLINE OR OFFLINE):', 'tiny warn')
    p.lines(516, 274, ['• highest safe interior refuge above surge',
                       '• never enter floodwater; call 911 if able;',
                       '  stay clear of downed lines even offline'], 'tiny', pitch=21)

    p.band('Storm surge floods roads before peak wind; obey coastal evac orders early; calm eye ≠ storm over')
    return p


PLATES = {
    'Z12-P11': z12_p11,
    'Z12-P37': z12_p37,
    'Z12-P44': z12_p44,
    'Z12-P46': z12_p46,
    'Z12-P58': z12_p58,
    'Z12-P59': z12_p59,
}


def verify_plates():
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
    p11, p37, p44, p46 = z12_p11().svg(), z12_p37().svg(), z12_p44().svg(), z12_p46().svg()
    assert 'by eye' in p11 and 'abort' in p11 and 'frostbite' in p11 and 'snap' not in p11
    assert 'TREELINE' in p37 and '10–20°F' in p37 and 'per 1,000 ft' not in p37
    assert 'ESCAPE UPHILL' in p44 and 'OUT OF CHANNEL' in p44 and 'PERPENDICULAR' not in p44.upper()
    assert '6,500 ft' in p46 and '5,000 ft' in p46 and 'ZERO tent' in p46 and 'W2C-E' not in p46
    assert 'CPSC: CO poisoning risk' in p46 and 'lower O2' not in p46 and 'incomplete combustion' not in p46
    assert 'Lower boil temp' not in p46
    assert 'DESIGNATED HIGH GROUND' in z12_p58().svg() and 'siren' in z12_p58().svg()
    assert 'STORM SURGE' in z12_p59().svg() and 'CALM EYE' in z12_p59().svg()
    print(f'PASS: {len(PLATES)} W2C-B19 plates parse cleanly and satisfy semantic boundary checks')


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
    print(f'Wrote {len(PLATES)} W2C-B19 SVGs to {args.out}')


if __name__ == '__main__':
    main()
