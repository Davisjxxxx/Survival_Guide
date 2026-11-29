"""Wave 2C batch W2C-B17: food safety, kitchen hygiene and pantry resilience.

Six P1 source-linked conceptual plates covering safe produce washing (Z14-P36),
rejecting the smell/taste test for pathogens and botulinum toxin (Z14-P42), kitchen
cross-contamination isolation (Z14-P43), dry-staple storage and rancidity/pest control
(Z14-P75), commercial can defect screening (Z14-P76), and commercial food dating
versus infant-formula Use-By safety limits (Z14-P77).

Sources: claims F01, F03, F04, P06, P09, P10, P15, P16, P18, P42, P43, W07, W29.
Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (FLOW, INK, REVERSE, STEEL, WATER, WATER_EDGE, Plate, check, cross, pipe)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def can_icon(x, y, w=48, h=62, bulge=False, seam_dent=False, flat_dent=False, rust=False, label=''):
    out = []
    if bulge:
        out.append(f'<path d="M{x} {y + 8}Q{x + w / 2} {y - 8} {x + w} {y + 8}'
                   f'L{x + w} {y + h - 8}Q{x + w / 2} {y + h + 8} {x} {y + h - 8}Z" '
                   f'fill="{STEEL}" stroke="{REVERSE}" stroke-width="2.2"/>')
    elif seam_dent:
        out.append(f'<path d="M{x} {y + 6}L{x + w - 12} {y + 6}L{x + w - 2} {y + 18}'
                   f'L{x + w} {y + h - 6}L{x} {y + h - 6}Z" fill="{STEEL}" stroke="{REVERSE}" stroke-width="2.2"/>'
                   f'<path d="M{x + w - 14} {y + 5}L{x + w - 1} {y + 20}" stroke="{REVERSE}" stroke-width="3.2"/>')
    elif flat_dent:
        out.append(f'<path d="M{x} {y + 6}H{x + w}V{y + 24}Q{x + w - 6} {y + 32} {x + w} {y + 40}'
                   f'V{y + h - 6}H{x}Z" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>')
    else:
        out.append(f'<rect x="{x}" y="{y + 6}" width="{w}" height="{h - 12}" rx="3" fill="{STEEL}" stroke="{INK}" stroke-width="2"/>')
    # top/bottom seams
    if not bulge:
        out.append(f'<line x1="{x - 2}" y1="{y + 6}" x2="{x + w + 2}" y2="{y + 6}" stroke="{INK}" stroke-width="2.8"/>'
                   f'<line x1="{x - 2}" y1="{y + h - 6}" x2="{x + w + 2}" y2="{y + h - 6}" stroke="{INK}" stroke-width="2.8"/>')
    if rust:
        out.append(f'<circle cx="{x + 12}" cy="{y + 14}" r="5" fill="#9b4a26"/>'
                   f'<circle cx="{x + 34}" cy="{y + 42}" r="6" fill="#9b4a26"/>'
                   f'<circle cx="{x + 22}" cy="{y + 28}" r="4" fill="#b85d30"/>')
    if label:
        out.append(f'<text x="{x + w / 2}" y="{y + h / 2 + 5}" class="tiny" text-anchor="middle" font-size="11">{label}</text>')
    return ''.join(out)


def jar_icon(x, y, w=48, h=64, fill='#f5eedc', label=''):
    return (f'<rect x="{x + 8}" y="{y}" width="{w - 16}" height="10" rx="2" fill="#8b9aa3" stroke="{INK}" stroke-width="1.8"/>'
            f'<rect x="{x}" y="{y + 10}" width="{w}" height="{h - 10}" rx="8" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            + (f'<text x="{x + w / 2}" y="{y + h * 0.68}" class="tiny" text-anchor="middle" font-size="11">{label}</text>' if label else ''))


# ---------------------------------------------------------------- Z14-P36 produce washing
def z14_p36():
    p = Plate('Z14-P36', 'Wash produce under running potable water; never soap or bleach',
              'Left: fresh produce (melon and root vegetables) rinsed under cool running potable water and '
              'scrubbed with a dedicated clean produce brush BEFORE cutting or peeling, so a knife blade does '
              'not drag rind soil bacteria onto inner flesh; discard damaged outer leaves and dry with a clean '
              'towel; during Boil Water or Do Not Drink notices use bottled or boiled-and-cooled safe water. '
              'Right: soaking produce in a basin with dish soap, detergent, or bleach crossed out because '
              'porous plant skins absorb toxic chemical residues. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ RUNNING POTABLE WATER ONLY')
    p.panel(482, 46, 394, 290, 'bad', '✕ NEVER SOAP, DETERGENT OR BLEACH')

    # Left: faucet + running water stream + melon/root + clean brush
    p.add(pipe([(52, 102), (108, 102), (108, 122)], width=10))
    # running water stream
    p.add(f'<path d="M104 128V176M112 128V176" stroke="{WATER_EDGE}" stroke-width="3" stroke-dasharray="6 4"/>'
          # melon / root veg
          f'<ellipse cx="108" cy="196" rx="34" ry="22" fill="#8eb47e" stroke="{INK}" stroke-width="2.2"/>'
          # clean brush
          f'<rect x="150" y="182" width="44" height="14" rx="4" fill="#d9b98c" stroke="{INK}" stroke-width="1.8"/>'
          f'<path d="M154 196v8M162 196v8M170 196v8M178 196v8M186 196v8" stroke="{INK}" stroke-width="1.8"/>')
    p.lines(212, 108, ['rinse under cool RUNNING',
                       'potable water right before',
                       'cutting, peeling or eating',
                       'scrub firm skins with clean',
                       'dedicated produce brush'], 'tiny', pitch=23)
    p.add(f'<rect x="42" y="236" width="408" height="84" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(64, 264, 11))
    p.lines(84, 258, ['wash melons/roots BEFORE peel (knives drag dirt)',
                      'discard bruised outer leaves; dry with clean towel',
                      'Boil/Do-Not-Drink -> bottled or boiled-cooled'], 'tiny', pitch=22)

    # Right: basin + soap & bleach bottles crossed out
    p.add(f'<rect x="504" y="156" width="144" height="58" rx="8" fill="{WATER}" fill-opacity=".65" stroke="{REVERSE}" stroke-width="2.2"/>'
          f'<ellipse cx="576" cy="186" rx="28" ry="15" fill="#d97b6c" stroke="{INK}" stroke-width="1.8"/>'
          # soap bottle + bleach bottle
          f'<rect x="514" y="96" width="38" height="48" rx="4" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
          f'<text x="533" y="126" class="tiny" text-anchor="middle" font-size="11">SOAP</text>'
          f'<rect x="568" y="96" width="52" height="48" rx="4" fill="#fff2d6" stroke="{INK}" stroke-width="2"/>'
          f'<text x="594" y="126" class="tiny" text-anchor="middle" font-size="11">BLEACH</text>'
          + cross(638, 110, 13))
    p.lines(668, 116, ['NO dish soap',
                       'NO detergent',
                       'NO bleach soak',
                       'NO unapproved',
                       'chemical washes'], 'tiny warn', pitch=22)
    p.add(f'<rect x="502" y="236" width="354" height="84" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.lines(518, 260, ['porous produce skins absorb soap & bleach',
                       'chemical residues cause stomach poisoning',
                       'Do-Not-Use notice -> alternate safe water'], 'tiny', pitch=22)

    p.band('Wash produce under running potable water before peeling; never soap/bleach; follow water notices')
    return p


# ---------------------------------------------------------------- Z14-P42 reject smell/taste test
def z14_p42():
    p = Plate('Z14-P42', 'Never smell or taste suspect food; judge by objective records',
              'Left: three objective food-safety screening records that govern every keep-or-discard decision—'
              'verified appliance thermometer at or below 40 F (closed refrigerator about 4 hours), ambient '
              'holding at or below 2 hours (1 hour above 90 F), and exact USDA or NCHFP tested preservation '
              'records with an intact seal. Right: smelling or tasting a clear, normal-smelling home-canned '
              'jar or temperature-abused food crossed out because deadly pathogens and Clostridium botulinum '
              'toxin produce zero visible mold, zero cloudiness, and zero bad odor; isolate suspect food from '
              'people and animals and discard safely without tasting. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ JUDGE ONLY BY OBJECTIVE RECORDS')
    p.panel(482, 46, 394, 290, 'bad', '✕ NEVER SMELL OR TASTE TO TEST')

    # Left: 3 objective criteria rows
    # Row 1: thermometer <=40F
    p.add(f'<rect x="42" y="88" width="408" height="68" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="58" y="98" width="52" height="48" rx="6" fill="#dcecf3" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="84" y="128" class="tiny ok" text-anchor="middle" font-size="13">≤40°F</text>')
    p.lines(126, 114, ['1. Cold-chain thermometer verified ≤40°F',
                       'closed fridge ~4 hr; use per-item chart'], 'tiny', pitch=22)

    # Row 2: ambient time limit
    p.add(f'<rect x="42" y="168" width="408" height="68" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="58" y="178" width="52" height="48" rx="6" fill="#e7f0ea" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="84" y="208" class="tiny ok" text-anchor="middle" font-size="13">≤2 hr</text>')
    p.lines(126, 194, ['2. Ambient time ≤2 hr (≤1 hr above 90°F)',
                       'unknown time or warm outage -> discard'], 'tiny', pitch=22)

    # Row 3: tested USDA/NCHFP record
    p.add(f'<rect x="42" y="248" width="408" height="68" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="58" y="258" width="52" height="48" rx="6" fill="#fffdf4" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="84" y="288" class="tiny ok" text-anchor="middle" font-size="12">USDA</text>')
    p.lines(126, 274, ['3. Exact USDA/NCHFP tested canning recipe',
                       'sealed lid alone never proves safe process'], 'tiny', pitch=22)

    # Right: normal-looking jar + fork crossed out + zero-odor pathogens box
    p.add(jar_icon(514, 96, 54, 72, '#e8f0d8', 'CLEAR') + cross(572, 102, 13))
    p.lines(596, 108, ['clear liquid & normal smell',
                       'prove NOTHING about safety',
                       'pathogens & botulinum toxin',
                       'make ZERO odor or mold'], 'tiny warn', pitch=22)

    p.add(f'<rect x="500" y="208" width="358" height="110" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.lines(516, 232, ['• one tiny taste of botulinum can be fatal',
                       '• unsealed jar, swollen can or unknown log:',
                       '  DO NOT TASTE; isolate from people & pets',
                       '• discard per NCHFP / local public-health rules'], 'tiny', pitch=22)

    p.band('Deadly pathogens & botulinum have ZERO odor; NEVER taste; discard if history unknown')
    return p


# ---------------------------------------------------------------- Z14-P43 kitchen cross-contamination
def z14_p43():
    p = Plate('Z14-P43', 'Isolate raw meats and garden soil from ready-to-eat foods',
              'Left: physical kitchen separation—refrigerator cutaway placing ready-to-eat greens, fruit, and '
              'leftovers on upper shelves and raw meat, poultry, and seafood sealed in leak-proof rimmed trays '
              'strictly on the lowest shelf so juices cannot drip downward, paired with separate cutting boards '
              'for raw meat versus produce and cooked food. Right: three cross-contamination failures crossed '
              'out—raw meat above salad (discard contaminated raw greens and wash/sanitize shelf), returning '
              'cooked food to an unwashed raw-meat platter, and placing muddy garden produce beside clean '
              'canning jars. Conceptual, not to scale.')
    p.panel(24, 46, 444, 290, 'ok', '✓ PHYSICAL SEPARATION & CLEAN BOARDS')
    p.panel(482, 46, 394, 290, 'bad', '✕ CROSS-CONTAMINATION FAILURES')

    # Left: refrigerator vertical cutaway
    p.add(f'<rect x="44" y="92" width="144" height="222" rx="7" fill="#ffffff" stroke="{INK}" stroke-width="2.2"/>'
          # Top shelf: ready-to-eat
          f'<rect x="54" y="106" width="124" height="52" rx="4" fill="#e7f0ea" stroke="{FLOW}" stroke-width="1.5"/>'
          f'<text x="116" y="128" class="tiny ok" text-anchor="middle" font-size="13">TOP SHELVES</text>'
          f'<text x="116" y="148" class="tiny" text-anchor="middle" font-size="11">salads, leftovers</text>'
          # Mid shelf: washed produce
          f'<rect x="54" y="168" width="124" height="52" rx="4" fill="#eef4ee" stroke="{FLOW}" stroke-width="1.5"/>'
          f'<text x="116" y="190" class="tiny ok" text-anchor="middle" font-size="13">MID SHELF</text>'
          f'<text x="116" y="210" class="tiny" text-anchor="middle" font-size="12">ready foods</text>'
          # Lowest shelf: raw meat in rimmed tray
          f'<rect x="54" y="230" width="124" height="74" rx="4" fill="#fbeee7" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="116" y="252" class="tiny warn" text-anchor="middle" font-size="13">LOWEST SHELF</text>'
          f'<text x="116" y="274" class="tiny" text-anchor="middle" font-size="12">sealed raw meat</text>'
          f'<text x="116" y="296" class="tiny" text-anchor="middle" font-size="11">in rimmed tray</text>')

    # Two separate cutting boards to the right of fridge
    p.add(f'<rect x="208" y="96" width="114" height="44" rx="5" fill="#d9eadc" stroke="{FLOW}" stroke-width="2"/>'
          f'<text x="265" y="123" class="tiny ok" text-anchor="middle" font-size="13">PRODUCE</text>'
          f'<rect x="334" y="96" width="114" height="44" rx="5" fill="#f3d8ce" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="391" y="123" class="tiny warn" text-anchor="middle" font-size="13">RAW MEAT</text>')
    p.lines(208, 168, ['separate boards, knives &',
                       'prep zones for raw meat vs',
                       'ready-to-eat produce',
                       'clean platter for cooked food',
                       'wash hands 20 sec (soap +',
                       'safe water) & sanitize gear'], 'tiny', pitch=23)

    # Right: 3 crossed-out failures
    p.add(f'<rect x="502" y="92" width="354" height="64" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(526, 124, 12))
    p.lines(550, 116, ['raw meat above salad or fruit:',
                       'drip -> discard salad & sanitize shelf'], 'tiny', pitch=22)

    p.add(f'<rect x="502" y="168" width="354" height="64" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(526, 200, 12))
    p.lines(550, 192, ['cooked meat back on raw-meat platter:',
                       're-contaminates cooked food at once'], 'tiny', pitch=22)

    p.add(f'<rect x="502" y="244" width="354" height="68" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>'
          + cross(526, 278, 12))
    p.lines(550, 268, ['muddy garden roots on clean counters:',
                       'keep soil off clean jars, lids & prep zones'], 'tiny', pitch=22)

    p.band('Raw meat on LOWEST shelf in rimmed tray; separate boards & clean platters; soap-water hands')
    return p


# ---------------------------------------------------------------- Z14-P75 dry staple storage
def z14_p75():
    p = Plate('Z14-P75', 'Protect dry staples from heat, moisture, light and pests',
              'Left: dry-staple storage controls and honest fat-rancidity tiers—rigid airtight food-grade '
              'glass, metal, or thick HDPE containers kept off floors on cool (50 to 70 F), dark, dry '
              'shelves; oily whole grains, brown rice, whole-wheat flour, nuts, seeds, and cooking oils '
              'turn rancid within months at warm room temperature (refrigerate or freeze for longer storage), '
              'whereas bone-dry white rice, rolled oats, dry beans, lentils, and salt hold longer when cool '
              'and airtight. Right: warm damp paper sacks crossed out and explicit discard cues—rancid odor, '
              'silk webbing, insects, or damp hard clumping. Conceptual, not to scale.')
    p.panel(24, 46, 464, 290, 'ok', '✓ AIRTIGHT COOL DARK DRY STORAGE')
    p.panel(502, 46, 374, 290, 'bad', '✕ HEAT, MOISTURE & PEST DISCARD')

    # Left: shelf with airtight glass jar + HDPE gasket bucket raised off floor
    p.add(jar_icon(46, 98, 52, 68, '#f5eedc', 'GLASS'))
    p.add(f'<rect x="110" y="108" width="58" height="58" rx="5" fill="#dce6e2" stroke="{INK}" stroke-width="2"/>'
          f'<rect x="106" y="100" width="66" height="10" rx="3" fill="#5a6f78" stroke="{INK}" stroke-width="1.8"/>'
          f'<text x="139" y="144" class="tiny" text-anchor="middle" font-size="11">HDPE</text>'
          # shelf line raised off floor
          f'<line x1="38" y1="170" x2="180" y2="170" stroke="{INK}" stroke-width="3"/>')
    p.lines(196, 108, ['block heat, moisture, light & pests',
                       'cool 50–70°F, dark, dry, off floor',
                       'airtight food-grade glass/HDPE'], 'tiny', pitch=23)

    # Stability contrast box
    p.add(f'<rect x="42" y="192" width="428" height="128" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>')
    p.text(58, 216, 'NATURAL FAT CONTENT SETS STORAGE LIFE', 'tiny ok')
    p.lines(58, 240, ['• FASTER RANCIDITY: whole grains, brown rice,',
                      '  whole-wheat flour, nuts, seeds -> chill/freeze',
                      '• LONGER STABILITY: white rice, rolled oats,',
                      '  dry beans, lentils, salt -> cool, dark, bone-dry'], 'tiny', pitch=22)

    # Right: paper sack on warm floor crossed out + discard list
    p.add(f'<rect x="526" y="96" width="54" height="68" rx="5" fill="#d9c6a3" stroke="{REVERSE}" stroke-width="2"/>'
          f'<text x="553" y="136" class="tiny" text-anchor="middle" font-size="11">SACK</text>'
          + cross(578, 100, 12))
    p.lines(600, 108, ['paper sacks in warm',
                       'damp attics/basements',
                       'invite moths & rancidity'], 'tiny warn', pitch=22)

    p.add(f'<rect x="520" y="192" width="338" height="128" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.text(536, 216, 'INSPECT REGULARLY — DISCARD IF:', 'tiny warn')
    p.lines(536, 240, ['• paint-like or cardboard rancid odor',
                       '• silk webbing, larvae or beetles',
                       '• damp, hard clumping or mold',
                       '• dump stock & wipe shelves clean'], 'tiny', pitch=22)

    p.band('Airtight bins at 50–70°F dark/dry; chill whole grains & nuts; discard on rancidity or pests')
    return p


# ---------------------------------------------------------------- Z14-P76 commercial can defect screening
def z14_p76():
    p = Plate('Z14-P76', 'Discard bulging, leaking, pitted-rust or seam-dented cans',
              'Left: intact commercial pantry can with flat unswollen ends, clean top wiped with a damp '
              'cloth before cutting open, clean manual opener blade washed after use, and a minor shallow '
              'smooth dent on the flat side wall away from seams (safe only if ends stay flat and free of '
              'heavy rust). Right: four automatic zero-taste discard defects—bulging or swollen ends, sharp '
              'or deep dents (a dent you can lay a finger into) or ANY dent on a top, bottom, or side seam, '
              'heavy/pitted rust or seam/interior rust, and leaking, spurting, foaming, or foul-smelling '
              'contents. Conceptual, not to scale.')
    p.panel(24, 46, 368, 290, 'ok', '✓ INTACT CAN & CLEAN OPENING')
    p.panel(406, 46, 470, 290, 'bad', '✕ ZERO-TASTE AUTOMATIC DISCARD')

    # Left: intact can + shallow flat-wall dent can
    p.add(can_icon(54, 100, 50, 68, label='FLAT') + check(106, 102, 11))
    p.lines(124, 112, ['flat, unswollen ends',
                       'wipe lid clean BEFORE cut',
                       'wash opener blade after'], 'tiny', pitch=22)

    p.add(can_icon(54, 206, 50, 68, flat_dent=True, label='SIDE'))
    p.lines(124, 214, ['minor shallow smooth dent',
                       'on flat side wall ONLY:',
                       'safe if away from seams,',
                       'ends flat & no pitted rust'], 'tiny', pitch=22)

    # Right: 2x2 grid of 4 defect icons
    # 1. Bulge
    p.add(can_icon(428, 96, 46, 62, bulge=True) + cross(476, 98, 11))
    p.lines(494, 110, ['bulging / swollen',
                       'ends (botulism risk)'], 'tiny warn', pitch=21)

    # 2. Seam / deep dent
    p.add(can_icon(650, 96, 46, 62, seam_dent=True) + cross(698, 98, 11))
    p.lines(716, 110, ['SEAM dent or deep/',
                       'sharp crease dent'], 'tiny warn', pitch=21)

    # 3. Heavy / seam rust
    p.add(can_icon(428, 198, 46, 62, rust=True) + cross(476, 200, 11))
    p.lines(494, 212, ['pitted, heavy, seam',
                       'or interior rust'], 'tiny warn', pitch=21)

    # 4. Leak / spurt
    p.add(can_icon(650, 198, 46, 62, label='LEAK') + cross(698, 200, 11))
    p.lines(716, 212, ['leaking, spurting,',
                       'foaming or foul odor'], 'tiny warn', pitch=21)

    p.add(f'<rect x="424" y="280" width="434" height="40" rx="6" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.6"/>')
    p.text(440, 306, 'NEVER taste suspect cans; isolate & discard safely', 'tiny warn')

    p.band('Bulge, leak, pitted/seam rust or deep/seam dent -> DISCARD without tasting; wipe lid first')
    return p


# ---------------------------------------------------------------- Z14-P77 Best-By vs safety limits
def z14_p77():
    p = Plate('Z14-P77', 'Separate quality dates from infant-formula and defect safety limits',
              'Left: mandatory hard safety cutoffs that NEVER flex—infant formula carries a federal Use-By '
              'date and must NEVER be bought or used past that date (nutrient loss and safety risk), and '
              'any compromised can (swollen, leaking, seam-dented, pitted rust), rancid fat, or unsealed '
              'home jar is unsafe regardless of printed dates. Right: quality-only commercial product dates '
              '(Best if Used By, Sell By) on intact cool dry pantry stock—rotate high-acid cans (tomatoes, '
              'fruits, pickles) within 12 to 18 months and low-acid cans (meats, vegetables, soups) within '
              '2 to 5 years using FIFO, rejecting fabricated 25-year shelf-life claims. Conceptual, not to scale.')
    p.panel(24, 46, 404, 290, 'bad', '✕ HARD SAFETY CUTOFFS')
    p.panel(442, 46, 434, 290, 'ok', '✓ QUALITY DATES & FIFO ROTATION')

    # Left: Infant formula hard stop + physical defect override
    p.add(can_icon(46, 98, 56, 72, label='INFANT') + cross(104, 100, 13))
    p.lines(126, 108, ['INFANT FORMULA "Use-By"',
                       'federal mandatory safety date',
                       'NEVER buy or use past date',
                       '(nutrient & safety risk)'], 'tiny warn', pitch=22)

    p.add(f'<rect x="42" y="206" width="368" height="112" rx="7" fill="#ffffff" stroke="{REVERSE}" stroke-width="1.8"/>')
    p.text(58, 230, 'DEFECTS OVERRIDE ANY DATE LABEL', 'tiny warn')
    p.lines(58, 254, ['• swollen, leaking or seam-dented cans',
                      '• rancid fats/oils or pest-damaged dry stock',
                      '• unsealed or suspect home-canned jars'], 'tiny', pitch=22)

    # Right: 3 quality bands (Best By = quality, High-acid 12-18 mo, Low-acid 2-5 yr)
    p.add(f'<rect x="462" y="90" width="394" height="62" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          + check(484, 121, 11))
    p.lines(504, 114, ['"Best if Used By" / "Sell By" = peak QUALITY',
                       'on intact, cool, dry shelf-stable foods'], 'tiny', pitch=22)

    p.add(f'<rect x="462" y="164" width="394" height="72" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="476" y="176" width="84" height="48" rx="5" fill="#f7e5d9" stroke="{REVERSE}" stroke-width="1.5"/>'
          f'<text x="518" y="205" class="tiny warn" text-anchor="middle" font-size="13">12–18 mo</text>')
    p.lines(574, 192, ['High-acid commercial cans',
                       '(tomatoes, fruit, pickles) age faster'], 'tiny', pitch=22)

    p.add(f'<rect x="462" y="248" width="394" height="72" rx="7" fill="#ffffff" stroke="{FLOW}" stroke-width="1.6"/>'
          f'<rect x="476" y="260" width="84" height="48" rx="5" fill="#dcecf3" stroke="{FLOW}" stroke-width="1.5"/>'
          f'<text x="518" y="289" class="tiny ok" text-anchor="middle" font-size="13">2–5 yr</text>')
    p.lines(574, 276, ['Low-acid commercial cans (meat/veg)',
                       'FIFO at 50–70°F; reject 25-yr myths'], 'tiny', pitch=22)

    p.band('NEVER use expired infant formula or bad cans; rotate acid (12–18 mo) & low-acid (2–5 yr) FIFO')
    return p


PLATES = {
    'Z14-P36': z14_p36,
    'Z14-P42': z14_p42,
    'Z14-P43': z14_p43,
    'Z14-P75': z14_p75,
    'Z14-P76': z14_p76,
    'Z14-P77': z14_p77,
}


def verify_plates():
    for pid, fn in PLATES.items():
        text = fn().svg()
        ElementTree.fromstring(text)
    assert 'RUNNING POTABLE WATER' in z14_p36().svg() and 'BLEACH' in z14_p36().svg()
    assert 'ZERO odor' in z14_p42().svg() and 'DO NOT TASTE' in z14_p42().svg()
    assert 'LOWEST SHELF' in z14_p43().svg() and 'soap-water hands' in z14_p43().svg()
    assert '50–70°F' in z14_p75().svg() and '3 to 4 days' not in z14_p75().svg()
    assert 'SEAM dent' in z14_p76().svg() and 'NEVER taste' in z14_p76().svg()
    assert 'INFANT FORMULA' in z14_p77().svg() and '12–18 mo' in z14_p77().svg() and '2–5 yr' in z14_p77().svg()
    print(f'PASS: {len(PLATES)} W2C-B17 plates parse cleanly and satisfy semantic boundary checks')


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
    print(f'Wrote {len(PLATES)} W2C-B17 SVGs to {args.out}')


if __name__ == '__main__':
    main()
