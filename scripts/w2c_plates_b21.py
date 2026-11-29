"""Wave 2C batch W2C-B21: home produce storage, drying and pickling mechanics.

Six P1 source-linked conceptual plates covering cool-dry winter squash and pumpkin
storage (Z14-P30), adapting modern basements safely for produce storage (Z14-P31),
freeze and rodent exclusion in home storage (Z14-P32), raw-pack vs hot-pack canning
and excluding unauthorized thickeners or pureed squash (Z14-P51), balancing heat,
low humidity and airflow for safe home drying (Z14-P66), and 5% acidity vinegar and
tested brine ratios for quick pickles (Z14-P70).

Sources: claims P06, P07, P08, P09, P11, P12, P13, P18, P39, P40, U13, U40.
Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (AIR, FLOW, INK, REVERSE, STEEL, WATER, WATER_EDGE, Plate, check, cross)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def jar_shape(x, y, w=56, h=78, fill='#eef3e4', label=''):
    return (f'<rect x="{x + 10}" y="{y}" width="{w - 20}" height="11" rx="2" fill="#8b9aa3" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="{x}" y="{y + 11}" width="{w}" height="{h - 11}" rx="9" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
            + (f'<text x="{x + w / 2}" y="{y + h * 0.65}" class="tiny" text-anchor="middle" font-size="11">{label}</text>' if label else ''))


# ---------------------------------------------------------------- Z14-P30 winter squash & pumpkin storage
def z14_p30():
    p = Plate('Z14-P30', 'Store winter squash and pumpkins cool, dry and single-layer',
              'Left: winter squash and pumpkins stored in a single spaced layer with intact stems on dry '
              'slatted shelves at UMN cool-and-dry conditions (50 to 60 F, about 60% relative humidity); '
              'UMN Extension notes winter squash curing is unnecessary (and Table Queen should not be '
              'cured), and gentle minimal handling prolongs storage. Right: three failure modes crossed '
              'out—chilling below 45 F (pumpkins are very sensitive below 45 F) or damp root-cellar air, '
              'stacking heavy fruit that bruises skins and traps moisture, and home-canning pureed squash '
              'or pumpkin (USDA tests cubed squash only; freeze purees instead). Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ COOL & DRY SINGLE-LAYER STORAGE')
    p.panel(482, 46, 394, 290, 'bad', '✕ CHILLING, STACKING & PUREE RISKS')

    # Left: slatted shelf with 3 spaced squashes (intact stems)
    p.add(f'<rect x="44" y="168" width="404" height="10" rx="2" fill="#c9b48a" stroke="{INK}" stroke-width="1.8"/>')
    for sx, rx, col in ((102, 34, '#d99a4e'), (218, 38, '#5f7f58'), (342, 34, '#d97a3a')):
        p.add(f'<ellipse cx="{sx}" cy="144" rx="{rx}" ry="22" fill="{col}" stroke="{INK}" stroke-width="2"/>'
              f'<path d="M{sx} 122V110" stroke="#5a4528" stroke-width="4" stroke-linecap="round"/>')
    p.text(246, 102, 'single layer · airflow · intact stems', 'tiny ok', 'middle')

    p.add(f'<rect x="44" y="196" width="404" height="122" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.lines(60, 220, ['• UMN cool & dry: 50–60°F, ~60% RH',
                      '• winter squash curing is unnecessary',
                      '  (do NOT cure Table Queen variety)',
                      '• inspect regularly; use soft spots first'], 'tiny', pitch=23)

    # Right: 3 crossed-out hazards
    p.add(f'<rect x="500" y="88" width="358" height="66" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(524, 121, 12))
    p.lines(548, 113, ['Cold/damp cellar or <45°F:',
                       'pumpkins are very sensitive below 45°F'], 'tiny warn', pitch=22)

    p.add(f'<rect x="500" y="166" width="358" height="66" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(524, 199, 12))
    p.lines(548, 191, ['Piling heavy squash multi-deep:',
                       'bruises skins & traps hidden moisture'], 'tiny', pitch=22)

    p.add(f'<rect x="500" y="244" width="358" height="74" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(524, 281, 12))
    p.lines(548, 271, ['NEVER can pureed squash or pumpkin:',
                       'USDA tests CUBED only (freeze purees)'], 'tiny warn', pitch=22)

    p.band('Hold squash & pumpkins cool/dry (50–60°F; avoid <45°F); single layer; remove soft spots early')
    return p


# ---------------------------------------------------------------- Z14-P31 adapt modern basements
def z14_p31():
    p = Plate('Z14-P31', 'Adapt a cool basement corner cleanly without dampening framing',
              'Left: cutaway residential basement separating a naturally cooler exterior-wall corner '
              '(UMN cool-and-dry basement baseline 50 to 60 F, ~60% RH, with ventilation, rodent '
              'exclusion, thermometer monitoring, and bins elevated off bare concrete on slatted shelves) '
              'from the warm furnace and water-heater zone. Right: moisture and safety boundaries—keep '
              'moist roots in perforated plastic bags or clean insulated bins rather than venting damp air '
              'onto wooden joists, keep structural framing dry, and relocate crops if temperatures drop '
              'toward 32 F. Conceptual, not to scale.')
    p.panel(24, 46, 468, 290, 'ok', '✓ PARTITIONED COOL BASEMENT CORNER')
    p.panel(506, 46, 370, 290, 'neutral', '✓ MOISTURE & FREEZE LIMITS')

    # Left: basement floor plan / cutaway
    # Cool corner (left) vs insulated wall vs warm furnace room (right)
    p.add(f'<rect x="44" y="92" width="234" height="222" rx="6" fill="#dcecf3" stroke="{FLOW}" stroke-width="2"/>'
          f'<text x="161" y="116" class="tiny ok" text-anchor="middle" font-size="13">COOL CORNER (50–60°F)</text>'
          # Slatted shelf raised off floor with 2 bins
          f'<rect x="64" y="148" width="84" height="44" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="106" y="175" class="tiny" text-anchor="middle" font-size="11">PERF BAG</text>'
          f'<rect x="164" y="148" width="94" height="44" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="211" y="175" class="tiny" text-anchor="middle" font-size="11">DRY BIN</text>'
          f'<line x1="56" y1="202" x2="266" y2="202" stroke="#8a7350" stroke-width="5"/>'
          f'<text x="161" y="232" class="tiny" text-anchor="middle" font-size="12">raised off concrete floor</text>'
          f'<text x="161" y="256" class="tiny ok" text-anchor="middle" font-size="12">vent + rodent mesh + thermo</text>'
          # Partition wall
          f'<rect x="284" y="92" width="16" height="222" fill="#8a7350" stroke="{INK}" stroke-width="1.6"/>'
          # Warm furnace room
          f'<rect x="306" y="92" width="168" height="222" rx="6" fill="#fbeee7" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="390" y="116" class="tiny warn" text-anchor="middle" font-size="13">FURNACE ZONE</text>'
          f'<rect x="342" y="142" width="96" height="72" rx="5" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>'
          f'<text x="390" y="183" class="tiny" text-anchor="middle" font-size="12">HEAT / H2O</text>'
          f'<text x="390" y="246" class="tiny warn" text-anchor="middle" font-size="12">too warm (~68°F+)</text>'
          + cross(390, 276, 12))

    # Right: rules
    p.add(f'<rect x="524" y="88" width="334" height="126" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.lines(540, 112, ['• use perforated bags for moderate-',
                       '  term cold-moist root crops',
                       '• keep any straw/shavings clean',
                       '• keep moisture off wood joists',
                       '• check floors for damp or rodents'], 'tiny', pitch=22)

    p.add(f'<rect x="524" y="226" width="334" height="92" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.text(540, 250, 'STOP & ADJUST IF:', 'tiny warn')
    p.lines(540, 274, ['• joists sweat/drip condensation',
                       '• thermometer drops toward 32°F'], 'tiny', pitch=22)

    p.band('Partition cool exterior corner from furnace; elevate slatted bins; keep joists dry & >32°F')
    return p


# ---------------------------------------------------------------- Z14-P32 freeze & rodent protection
def z14_p32():
    p = Plate('Z14-P32', 'Guard stored food against freezing splits and rodent entry',
              'Three-part food-storage protection boundary. Left (Rodent exclusion): screen cellar vents, '
              'gaps, and door sweeps with 1/4-inch galvanized hardware cloth and seal dry staples in rigid '
              'glass, metal, or thick food-grade bins (never cardboard or thin bags). Center (Freeze '
              'protection): keep glass canning jars, liquids, and stored roots strictly above 32 F because '
              'freezing expands liquid, cracks glass, and silently pops vacuum seals. Right (Fouled food '
              'stop rule): discard any chewed or fouled package cleanly using gloved wet-wipe cleanup—'
              'never dry-sweep rodent droppings, which aerosolizes dust. Conceptual, not to scale.')
    p.panel(24, 46, 274, 290, 'ok', '1. RODENT BARRIERS')
    p.panel(312, 46, 272, 290, 'ok', '2. FROST-FREE (>32°F)')
    p.panel(598, 46, 278, 290, 'bad', '3. FOULED FOOD STOP')

    # Panel 1: hardware cloth mesh + rigid bin
    p.add(f'<rect x="52" y="96" width="72" height="54" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="2"/>')
    for gx in range(62, 120, 12):
        p.add(f'<line x1="{gx}" y1="96" x2="{gx}" y2="150" stroke="#5a6f78" stroke-width="1.4"/>')
    for gy in range(106, 148, 12):
        p.add(f'<line x1="52" y1="{gy}" x2="124" y2="{gy}" stroke="#5a6f78" stroke-width="1.4"/>')
    p.text(140, 118, '1/4-in hardware', 'tiny ok')
    p.text(140, 140, 'cloth on vents', 'tiny ok')
    p.lines(42, 186, ['• seal gaps & door sweeps',
                      '• rigid glass/metal/HDPE bins',
                      '  (thin bags get chewed)',
                      '• sweep spilled grains clean',
                      '• inspect for droppings/gnaw'], 'tiny', pitch=24)

    # Panel 2: thermometer >32F + intact jar vs cracked frozen jar
    p.add(jar_shape(334, 92, 54, 72, '#dcecf3', '>32°F') + check(390, 96, 11))
    p.add(jar_shape(420, 92, 54, 72, '#fbeee7', 'SPLIT') + cross(476, 96, 11))
    p.lines(330, 192, ['• water expands when frozen',
                       '• cracks glass & pops seals',
                       '• NEVER store jars in unheated',
                       '  garages or freezing porches',
                       '• monitor with thermometer'], 'tiny', pitch=24)

    # Panel 3: fouled package discard + gloved wet wipe
    p.add(f'<rect x="616" y="94" width="242" height="104" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>'
          + cross(640, 122, 11))
    p.lines(662, 118, ['Chewed or fouled',
                       'package -> DISCARD',
                       'never salvage part'], 'tiny warn', pitch=22)

    p.lines(616, 224, ['• wear gloves & WET-WIPE',
                       '  droppings with disinfectant',
                       '• NEVER dry-sweep or vacuum',
                       '  (aerosolizes rodent dust)',
                       '• wash hands soap + water'], 'tiny warn', pitch=22)

    p.band('Screen vents with 1/4-in mesh; keep glass jars & roots >32°F; wet-wipe droppings (never dry-sweep)')
    return p


# ---------------------------------------------------------------- Z14-P51 raw vs hot pack & no thickeners
def z14_p51():
    p = Plate('Z14-P51', 'Preserve canning heat flow; never add thickeners or purees',
              'Left: validated USDA/NCHFP jar heat-penetration physics—matching exact recipe pack style '
              '(hot-pack into ~180 F water vs raw-pack into ~140 F water to prevent jar thermal shock) '
              'with cubed pieces in free-convecting liquid so sterilizing heat reaches the jar center on '
              'schedule. Right: unauthorized thickeners and purees crossed out—flour, cornstarch, roux, '
              'dairy, pasta, rice, barley, extra oils/fats, and mashed/pureed winter squash or pumpkin '
              'block convection currents and insulate cold jar centers (botulism hazard); freeze thickened '
              'or pureed recipes instead. Conceptual, not to scale.')
    p.panel(24, 46, 424, 290, 'ok', '✓ FREE CONVECTION & MATCHED PACK')
    p.panel(462, 46, 414, 290, 'bad', '✕ BLOCKED HEAT -> COLD CENTER')

    # Left: jar with cubed pieces + upward convection arrows
    p.add(jar_shape(56, 98, 86, 118, '#dcecf3'))
    for cx, cy in ((78, 134), (108, 134), (78, 162), (108, 162), (93, 190)):
        p.add(f'<rect x="{cx}" y="{cy}" width="16" height="16" rx="2" fill="#e6b05c" stroke="{INK}" stroke-width="1.4"/>')
    p.arrow('M70 202V122', 'flow', 2.4)
    p.arrow('M128 202V122', 'flow', 2.4)
    p.lines(160, 108, ['CUBED pieces in thin liquid:',
                       'convection currents carry',
                       'heat evenly to jar center',
                       '• Hot-pack -> ~180°F water',
                       '• Raw-pack -> ~140°F water'], 'tiny', pitch=23)

    p.add(f'<rect x="42" y="238" width="388" height="80" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(64, 268, 11))
    p.lines(84, 262, ['Follow ONE indivisible USDA/NCHFP recipe:',
                      'piece size, liquid, jar size, headspace & time'], 'tiny', pitch=22)

    # Right: dense puree jar with trapped cold spot + banned ingredients list
    p.add(jar_shape(492, 98, 86, 118, '#d9a468'))
    p.add(f'<circle cx="535" cy="166" r="22" fill="#7c9eb2" stroke="{REVERSE}" stroke-width="2.2" stroke-dasharray="4 3"/>'
          f'<text x="535" y="170" class="tiny inv" text-anchor="middle" font-size="11">COLD</text>'
          + cross(578, 102, 12))
    p.lines(596, 108, ['NEVER add to home canning:',
                       '• flour, cornstarch or roux',
                       '• milk, cream, cheese, extra oil',
                       '• pasta, noodles, rice, barley',
                       '• pureed pumpkin or squash'], 'tiny warn', pitch=23)

    p.add(f'<rect x="480" y="238" width="378" height="80" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.lines(496, 262, ['Dense puree/starch stops heat -> botulism risk',
                       'FREEZE thickened soups & purees instead'], 'tiny warn', pitch=22)

    p.band('Match hot/raw pack; ZERO flour, dairy, pasta, rice or pureed squash in canning (freeze instead)')
    return p


# ---------------------------------------------------------------- Z14-P66 home drying mechanics
def z14_p66():
    p = Plate('Z14-P66', 'Balance controlled heat, low humidity and steady airflow to dry food',
              'Left: three simultaneous NCHFP drying pillars—controlled food-specific warm temperature '
              '(following exact tested NCHFP targets per food and pre-heating meat per jerky guidelines), '
              'low ambient humidity, and continuous fan airflow moving vapor away across uniform thin '
              'non-overlapping slices on mesh trays, then conditioning dried fruit before airtight storage. '
              'Right: two drying failures crossed out—too hot early causing case-hardening (a scorched dry '
              'crust sealing wet interiors that mold in storage jars) and slow damp drying causing sticky '
              'condensation or sour spoilage (discard affected trays). Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ THREE DRYING PILLARS + EVEN SLICES')
    p.panel(482, 46, 394, 290, 'bad', '✕ CASE-HARDENING & DAMP SPOILAGE')

    # Left: mesh tray with uniform thin slices + airflow arrows
    p.add(f'<line x1="56" y1="162" x2="236" y2="162" stroke="{INK}" stroke-width="3" stroke-dasharray="6 4"/>')
    for sx in (68, 110, 152, 194):
        p.add(f'<rect x="{sx}" y="144" width="30" height="14" rx="4" fill="#d9b468" stroke="{INK}" stroke-width="1.8"/>')
    p.arrow('M48 124H240', 'flow', 3)
    p.text(142, 114, 'warm dry airflow -> vapor out', 'tiny ok', 'middle')
    p.text(142, 184, 'uniform thin single layer', 'tiny', 'middle')

    p.lines(268, 112, ['1. Controlled NCHFP',
                       '   temp per food',
                       '2. Low humidity',
                       '3. Continuous fan',
                       '   exhaust airflow'], 'tiny ok', pitch=22)

    p.add(f'<rect x="44" y="230" width="404" height="88" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(66, 260, 11))
    p.lines(86, 254, ['Blanch vegetables per tested guide; pre-heat',
                      'jerky meat per NCHFP; condition dried fruit',
                      'before airtight storage in cool dark jars'], 'tiny', pitch=22)

    # Right: case-hardened slice cross-section (hard dark shell + wet blue center)
    p.add(f'<rect x="514" y="100" width="96" height="44" rx="8" fill="#8b4d25" stroke="{REVERSE}" stroke-width="3"/>'
          f'<rect x="530" y="112" width="64" height="20" rx="4" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="1.6"/>'
          f'<text x="562" y="126" class="tiny" text-anchor="middle" font-size="11">WET CORE</text>'
          + cross(612, 102, 11))
    p.lines(634, 108, ['TOO HOT EARLY:',
                       'case-hardened crust traps',
                       'wet center -> molds in jar'], 'tiny warn', pitch=21)

    p.add(f'<rect x="502" y="192" width="354" height="126" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>'
          + cross(524, 222, 11))
    p.lines(546, 218, ['TOO SLOW / HUMID AIR:',
                       'open-air humid drying fails;',
                       'sticky condensation or sour',
                       'odor -> DISCARD trays cleanly'], 'tiny', pitch=23)

    p.band('Combine tested NCHFP temp + low RH + continuous airflow; uniform slices; discard sour/damp trays')
    return p


# ---------------------------------------------------------------- Z14-P70 5% vinegar quick pickles
def z14_p70():
    p = Plate('Z14-P70', 'Use 5% acidity vinegar and exact tested brine ratios for pickles',
              'Left: safe tested quick-pickle acidification following NCHFP/USDA rules—verify commercially '
              'standardized 5% acidity on the vinegar bottle label, keep the exact tested vinegar-to-water '
              'ratio unaltered, use pure canning-and-pickling salt (not iodized or anti-caking table salt), '
              'and either process shelf-stable jars in a tested boiling-water canner or store refrigerator '
              'pickles strictly at or below 40 F. Right: unsafe acidification errors crossed out—diluting '
              'vinegar to cut tartness (raises pH above safe 4.6 limit) and using 4% specialty or unknown '
              'homemade vinegar for shelf-stable canning. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ 5% VINEGAR & EXACT TESTED RATIO')
    p.panel(482, 46, 394, 290, 'bad', '✕ UNSAFE DILUTION OR UNKNOWN %')

    # Left: 5% vinegar bottle + canning salt box + safe branch
    p.add(f'<rect x="52" y="102" width="52" height="72" rx="6" fill="#fffdf4" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="66" y="88" width="24" height="14" rx="2" fill="#5a6f78" stroke="{INK}" stroke-width="1.6"/>'
          f'<text x="78" y="136" class="tiny ok" text-anchor="middle" font-size="14">5%</text>'
          f'<text x="78" y="156" class="tiny" text-anchor="middle" font-size="10">VINEGAR</text>'
          + check(106, 102, 11))
    p.lines(126, 106, ['CHECK LABEL: standardized 5% acidity',
                       'NEVER dilute tested vinegar:water ratio',
                       'use pure canning/pickling salt',
                       '(not iodized or anti-caking salt)'], 'tiny', pitch=22)

    p.add(f'<rect x="44" y="210" width="404" height="108" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.text(60, 234, 'TWO SAFE STORAGE PATHS ONLY:', 'tiny ok')
    p.lines(60, 258, ['1. Shelf-stable: exact tested USDA/NCHFP',
                      '   boiling-water canner process (+ altitude)',
                      '2. Refrigerator pickles: keep strictly ≤40°F'], 'tiny', pitch=22)

    # Right: 4% / homemade bottle + diluted jar crossed out
    p.add(f'<rect x="504" y="102" width="56" height="72" rx="6" fill="#fbeee7" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="532" y="134" class="tiny warn" text-anchor="middle" font-size="12">4% / ?</text>'
          f'<text x="532" y="154" class="tiny warn" text-anchor="middle" font-size="10">UNSAFE</text>'
          + cross(562, 102, 11))
    p.lines(582, 110, ['NEVER can shelf-stable with:',
                       '• 4% specialty/rice vinegar',
                       '• unknown homemade vinegar',
                       '• cut vinegar / extra water'], 'tiny warn', pitch=22)

    p.add(f'<rect x="502" y="210" width="354" height="108" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.lines(518, 236, ['Diluting brine raises jar pH -> unsafe',
                       'acidification & botulism risk.',
                       'Altered or unknown-% brine -> refrigerate',
                       'and eat promptly or discard cleanly.'], 'tiny', pitch=22)

    p.band('Verify 5% acidity vinegar & exact tested ratio; boiling-water process OR keep strictly ≤40°F')
    return p


PLATES = {
    'Z14-P30': z14_p30,
    'Z14-P31': z14_p31,
    'Z14-P32': z14_p32,
    'Z14-P51': z14_p51,
    'Z14-P66': z14_p66,
    'Z14-P70': z14_p70,
}


def verify_plates():
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
    assert '50–60°F' in z14_p30().svg() and '45°F' in z14_p30().svg() and 'Table Queen' in z14_p30().svg()
    assert '50–60°F' in z14_p31().svg() and '32°F' in z14_p31().svg()
    assert '1/4-in' in z14_p32().svg() and 'WET-WIPE' in z14_p32().svg()
    assert 'COLD' in z14_p51().svg() and 'pureed pumpkin' in z14_p51().svg()
    assert 'WET CORE' in z14_p66().svg() and 'NCHFP' in z14_p66().svg()
    assert '5%' in z14_p70().svg() and '4% / ?' in z14_p70().svg()
    print(f'PASS: {len(PLATES)} W2C-B21 plates parse cleanly and satisfy semantic boundary checks')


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
    print(f'Wrote {len(PLATES)} W2C-B21 SVGs to {args.out}')


if __name__ == '__main__':
    main()
