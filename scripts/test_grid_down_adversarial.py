"""Focused adversarial scenario tests for B14.5 Grid-Down Safety Cleanup and B15 Household Hazards.

Tests every affected card across eight adversarial conditions:
  1. Grid electricity unavailable
  2. Cellular communication unavailable
  3. Emergency responders delayed or unreachable
  4. No trained personnel present
  5. Darkness or poor visibility
  6. Flooded or damaged electrical equipment
  7. Multiple simultaneous hazards
  8. Reader following only the illustration instead of the prose

A card does not pass merely by containing generic keywords like 'call 911', 'warning',
'do not', or 'safe'. Every test verifies concrete decision-sequence invariants across
manuscript prose, captions, alt text, standalone SVG drawn labels, and atlas summaries,
plus negative mutation probes confirming the checks reject unsafe regressions.
"""
import json
import re
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

from build_foundations import FOUND, load_cards, load_evidence

READER = FOUND / 'reader'
NS = '{http://www.w3.org/2000/svg}'


def load_all():
    _, claims = load_evidence()
    return load_cards(sorted((FOUND / 'manuscripts').glob('*.cards')), claims)


def svg_drawn_labels(page):
    root = ElementTree.parse(READER / 'visuals' / f'{page}.svg').getroot()
    return ' | '.join(' '.join(''.join(t.itertext()).split()) for t in root.iter(NS + 'text') if ''.join(t.itertext()).strip())


def svg_desc(page):
    root = ElementTree.parse(READER / 'visuals' / f'{page}.svg').getroot()
    d = root.find(NS + 'desc')
    return (d.text or '').strip() if d is not None else ''


def html_alt(page):
    text = (READER / f'{page}.html').read_text(encoding='utf-8')
    m = re.search(r'<img src="visuals/[^"]+" alt="([^"]*)"', text)
    return m.group(1) if m else ''


def card_prose(card):
    rows = [*card['action'], card['verify'], card['stop']]
    if 'failure' in card:
        rows.append(card['failure'])
    return ' '.join(r['text'] for r in rows)


def has_all(text, patterns):
    low = text.lower()
    return all(re.search(p, low) for p in patterns)


def check_panel_isolation_rule(text):
    """Verify electrical panel shutoff is conditioned on dry, undamaged access—never universal."""
    low = text.lower()
    # Reject unconditional shutoff when wet/flooded/buzzing/damaged
    if re.search(r'switch the well off;\s*call', low):
        return False
    if re.search(r'shut off affected breakers or main switch if safe\b', low) and 'dry' not in low:
        return False
    return bool(re.search(r'only if.*dry|never touch.*wet|not touch.*wet|panel is dry|standing water', low))


def check_no_comms_fallback(text, patterns):
    """Verify explicit safe fallback when phones, cell service, internet, or utilities are unavailable."""
    low = text.lower()
    has_offline_branch = bool(re.search(
        r'if phones are down|if offline|when phones work|if phones work|if signal|without (?:a )?phone|without signal|'
        r'no signal|no phone|offline|if able|in-person|cannot be confirmed|unreachable|cannot be contacted|communications are down',
        low,
    ))
    return has_offline_branch and has_all(text, patterns)


class GridDownAdversarialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = load_all()

    # --- 1. Emergency activation preserved & concurrent; no-comms fallback explicit ---

    def test_z11_p63_rt01_01_preserved_with_no_signal_fallback(self):
        c = self.cards['Z11-P63']
        prose = card_prose(c)
        labels = svg_drawn_labels('Z11-P63')
        # Immediate concurrent activation preserved (RT01-01)
        self.assertIn('call, text or press SOS now; do not stop to write notes first', prose)
        # No-signal fallback present in both prose and standalone SVG labels
        self.assertTrue(check_no_comms_fallback(prose, [r'stay with an unstable casualty', r'within your training', r'never attempt unverified']))
        self.assertTrue(check_no_comms_fallback(labels, [r'location first', r'no signal', r'within training|in training']))

    def test_z12_p22_mn_dnr_order_preserved_with_no_phone_fallback(self):
        c = self.cards['Z12-P22']
        prose = card_prose(c)
        labels = svg_drawn_labels('Z12-P22')
        # MN DNR sequence 1..4 preserved
        self.assertRegex(labels, r'1 CALL 911.*2 SHOUT.*3 REACH.*4 THROW')
        # Concurrent/conditional activation + explicit no-phone fallback without entering ice
        self.assertTrue(check_no_comms_fallback(prose, [r'solid shore', r'shout.*reach.*throw', r'do not enter the water or go onto ice']))
        self.assertTrue(check_no_comms_fallback(labels, [r'if none.*keep shore steps|even without a phone', r'stay on solid shore', r'let go']))

    def test_z12_p19_pet_on_ice_no_signal_stays_on_shore(self):
        prose = card_prose(self.cards['Z12-P19'])
        labels = svg_drawn_labels('Z12-P19')
        self.assertTrue(check_no_comms_fallback(prose, [r'stay on solid shore', r'never walk or crawl']))
        self.assertTrue(check_no_comms_fallback(labels, [r'stay on shore', r'never walk or crawl|never walk onto ice', r'even without signal|if able']))

    # --- 2. Carbon monoxide, fire, gas, and fuel: immediate exit, no re-entry when offline ---

    def test_co_and_outage_evacuation_cards_prohibit_reentry_offline(self):
        for pid in ('Z13-P20', 'Z13-P56', 'Z15-P43'):
            with self.subTest(page=pid):
                prose = card_prose(self.cards[pid])
                labels = svg_drawn_labels(pid)
                self.assertTrue(check_no_comms_fallback(prose, [r'outside|fresh air|relocate', r'never re-enter|without re-entering']), pid)
                self.assertTrue(check_no_comms_fallback(labels, [r'outside|exit|relocate', r'never re-enter|stay out|if able']), pid)

    def test_z13_p57_fire_extinguisher_evacuation_first_offline(self):
        prose = card_prose(self.cards['Z13-P57'])
        labels = svg_drawn_labels('Z13-P57')
        self.assertTrue(check_no_comms_fallback(prose, [r'evacuate first', r'close doors', r'never stay inside']))
        self.assertTrue(check_no_comms_fallback(labels, [r'leave first', r'clear escape route', r'close doors|get out']))

    def test_gas_and_fuel_cards_zero_spark_no_reentry_no_valve_diy(self):
        for pid in ('Z13-P25', 'Z13-P26', 'Z13-P60'):
            with self.subTest(page=pid):
                prose = card_prose(self.cards[pid])
                self.assertTrue(check_no_comms_fallback(prose, [r'leave|evacuat', r'never re-enter|never turn it back on|never move a leaking']))
        labels_p60 = svg_drawn_labels('Z13-P60')
        self.assertTrue(check_no_comms_fallback(labels_p60, [r'leave upwind', r'no switches', r'never move']))

    # --- 3. Flooded / damaged electrical equipment: NO universal isolation steps ---

    def test_flooded_or_damaged_electrical_boundaries(self):
        # Z13-P41 (W2C plate + prose): breaker shutoff ONLY if panel is dry
        self.assertTrue(check_panel_isolation_rule(card_prose(self.cards['Z13-P41'])))
        self.assertTrue(check_panel_isolation_rule(svg_drawn_labels('Z13-P41')))
        self.assertTrue(check_no_comms_fallback(svg_drawn_labels('Z13-P41'), [r'only if panel is dry', r'stored water']))
        # Z13-P05 (prose): conditional dry/undamaged panel shutoff; evacuate if wet/hot/buzzing
        self.assertTrue(check_panel_isolation_rule(card_prose(self.cards['Z13-P05'])))
        self.assertTrue(check_no_comms_fallback(card_prose(self.cards['Z13-P05']), [r'only if the panel is dry', r'do not touch the panel', r'without diy wiring']))
        # Z13-P04, Z13-P06, Z13-P07, Z13-P08, Z13-P54
        for pid, req in [
            ('Z13-P04', [r'battery led', r'never candles', r'without touching damaged']),
            ('Z13-P06', [r'fresh outdoor air', r'not re-enter']),
            ('Z13-P07', [r'not touch exposed live', r'leave the generator disconnected']),
            ('Z13-P08', [r'keep away from wet or sparking', r'stay outside without re-entering']),
            ('Z13-P54', [r'do not enter a flooded basement', r'stay completely out']),
        ]:
            with self.subTest(page=pid):
                self.assertTrue(check_no_comms_fallback(card_prose(self.cards[pid]), req), pid)

    def test_z10_p26_electrical_chemical_burn_boundary_offline(self):
        prose = card_prose(self.cards['Z10-P26'])
        self.assertTrue(check_no_comms_fallback(prose, [
            r'stay back from energized',
            r'never touch an energized victim',
            r'rather than improvising wetting|never improvise wetting',
        ]))
        # RT01-03 surface requirements preserved
        self.assertIn('confirmed safe', svg_drawn_labels('Z10-P26'))
        self.assertIn('Poison Control', svg_drawn_labels('Z10-P26'))
        self.assertIn('stay back until confirmed safe', html_alt('Z10-P26'))

    # --- 4. Water, sanitation, and septic: never guess clearance offline ---

    def test_water_and_septic_offline_isolation_and_no_guessing(self):
        cases = [
            ('Z04-P51', [r'ready-to-feed', r'bottled'], [r'ready-to-feed', r'bottled']),
            ('Z13-P36', [r'never guess', r'full precautions'], [r'never guess', r'precaution']),
            ('Z13-P37', [r'icemaker', r'rather than guessing'], [r'icemaker', r'never guess']),
            ('Z13-P43', [r'never boil', r'stored or bottled'], [r'safe water', r'nitrate']),
            ('Z13-P44', [r'stop.*tap', r'do not assume boiling'], [r'stop tap water', r'stored water']),
            ('Z13-P48', [r'never pump', r'two-bucket'], [r'stop plumbing', r'never pump']),
        ]
        for pid, prose_req, svg_req in cases:
            with self.subTest(page=pid):
                self.assertTrue(check_no_comms_fallback(card_prose(self.cards[pid]), prose_req), f'{pid} prose')
                self.assertTrue(check_no_comms_fallback(svg_drawn_labels(pid), svg_req), f'{pid} svg')

    # --- 5. Weather, multi-hazard, darkness, desert, and smoke offline resilience ---

    def test_weather_and_multi_hazard_offline_fallbacks(self):
        cases = [
            ('Z12-P09', [r'stay with the vehicle', r'whiteout', r'tailpipe|exhaust'], [r'tailpipe', r'never walk blind']),
            ('Z12-P10', [r'downed power line', r'never touch, move or drive'], [r'never go near a downed', r'never touch or clear']),
            ('Z15-P32', [r'heavy visible smoke', r'closed house.*dangerous|cooled space'], [r'offline without airnow', r'cooled space']),
            ('Z12-P32', [r'shade', r'never.*closed parked car', r'rather than walking'], [r'shade beside', r'never walk into heat']),
            ('Z12-P28', [r'shade', r'cooling', r'never force fluids'], [r'cool now', r'no fluids if vomiting']),
        ]
        for pid, prose_req, svg_req in cases:
            with self.subTest(page=pid):
                self.assertTrue(check_no_comms_fallback(card_prose(self.cards[pid]), prose_req), f'{pid} prose')
                self.assertTrue(check_no_comms_fallback(svg_drawn_labels(pid), svg_req), f'{pid} svg')

    # --- 6. Atlas summaries and assessment layer ---

    def test_atlas_compact_and_evidence_panel_carry_grid_down_fallbacks(self):
        atlas_pages = ['Z16-P03', 'Z16-P04', 'Z16-P05', 'Z16-P06', 'Z16-P08',
                       'Z16-P10', 'Z16-P12', 'Z16-P14', 'Z16-P19', 'Z16-P26', 'Z16-P35']
        compact = (FOUND / 'visual/w2c_atlas_compact/index.html').read_text(encoding='utf-8')
        for pid in atlas_pages:
            with self.subTest(atlas=pid):
                # Authoritative Z16 page shows W2C-E078 in evidence panel
                html = (READER / f'{pid}.html').read_text(encoding='utf-8')
                self.assertIn('Current assessment</strong> · W2C-E078', html)
                # Compact atlas candidate carries explicit Grid-down / no-comms fallback block
                sec = compact[compact.index(f'id="{pid}"'):]
                sec = sec[:sec.index('</section>')]
                self.assertIn('Grid-down / no-comms fallback', sec)

    # --- 7. B15 Household hazards: normal dry operation vs do-not-touch & figure-alone ---

    def test_b15_household_hazards_figure_alone_and_prose(self):
        b15_cases = [
            ('Z13-P51',
             [r'plain.*water', r'never mix.*ammonia', r'chloramine', r'chlorine', r'fresh air', r'not re-enter|without re-entering'],
             [r'plain water', r'chloramine', r'chlorine', r'fresh air', r'stay out offline|not re-enter']),
            ('Z13-P25',
             [r'rotten-egg|sulfur', r'zero.*sparks|no.*switches', r'350 feet.*upwind', r'never re-enter', r'z13-p26'],
             [r'1 spot leak.*2 zero sparks.*3 exit upwind.*4 call or stay', r'no switches, phones or flames inside', r'350 ft\+', r'z13-p26', r'no re-entry']),
            ('Z13-P63',
             [r'touching no switches.*damaged panels', r'35 feet.*minimum only', r'not universally safe', r'wet ground|floodwater', r'only if access is dry', r'stop and evacuate'],
             [r'do not touch', r'≥35 ft min', r'not universally safe', r'wet/flood', r'only.*floor and access are dry', r'stop and evacuate']),
            ('Z13-P16',
             [r'rated for the exact appliance load', r'cord length', r'environment', r'manufacturer instructions', r'never.*daisy-chain', r'unplugging safely', r'retiring the cord'],
             [r'rated for load', r'length, environment & maker manual', r'coiled under load', r'ground pin', r'retire cord']),
            ('Z13-P07',
             [r'licensed electrician', r'never connect.*wall, dryer', r'live prongs', r'leave the generator disconnected'],
             [r'licensed transfer', r'backfeeds live', r'never diy', r'leave damaged gear disconnected']),
            ('Z13-P66',
             [r'never run portable generators.*balconies', r'stairwell', r'never re-enter'],
             [r'balcony', r'co seeps', r'stairwell', r'ul indoor battery']),
            ('Z13-P17',
             [r'only when the panel and floor are completely dry', r'leave it off', r'do-not-touch', r'without diy panel repair'],
             [r'normal dry panel', r'leave off', r'do not touch', r'evacuate now']),
            ('Z13-P69',
             [r'when access and equipment are dry and undamaged', r'never touch flooded, fire-damaged', r'never wiring, gas, or installation'],
             [r'safe normal operation \(dry\)', r'do not touch', r'installation or repair specs']),
        ]
        for pid, prose_req, svg_req in b15_cases:
            with self.subTest(b15_page=pid):
                prose = card_prose(self.cards[pid])
                labels = svg_drawn_labels(pid)
                self.assertTrue(has_all(prose, prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(labels, svg_req), f'{pid} SVG alone missing required boundary')
                # All emergency B15 cards except pure cord-retirement Z13-P16 must have explicit offline/conditional comms branch
                if pid != 'Z13-P16':
                    self.assertTrue(check_no_comms_fallback(prose, [r'.']), f'{pid} prose lacks offline branch')
                    self.assertTrue(check_no_comms_fallback(labels, [r'.']), f'{pid} svg lacks offline branch')
        # Panel isolation guard on Z13-P17 and Z13-P63
        self.assertTrue(check_panel_isolation_rule(card_prose(self.cards['Z13-P17'])))
        self.assertTrue(check_panel_isolation_rule(svg_drawn_labels('Z13-P17')))

    def test_z13_p63_and_z13_p16_targeted_safety_refinements(self):
        # Z13-P63: 35-ft minimum only, never universally safe; wet-ground greater-distance uncertainty on ALL surfaces
        p63_all = ' | '.join([
            card_prose(self.cards['Z13-P63']),
            self.cards['Z13-P63']['diagram'],
            self.cards['Z13-P63']['visual'],
            svg_desc('Z13-P63'),
            svg_drawn_labels('Z13-P63'),
            html_alt('Z13-P63'),
        ]).lower()
        for surface_name, text in [
            ('prose', card_prose(self.cards['Z13-P63'])),
            ('diagram', self.cards['Z13-P63']['diagram']),
            ('visual', self.cards['Z13-P63']['visual']),
            ('svg_desc', svg_desc('Z13-P63')),
            ('svg_labels', svg_drawn_labels('Z13-P63')),
            ('html_alt', html_alt('Z13-P63')),
        ]:
            low = text.lower()
            self.assertRegex(low, r'35\s*(?:ft|feet).*min', f'Z13-P63 {surface_name} missing 35-ft minimum')
            self.assertRegex(low, r'wet|flood', f'Z13-P63 {surface_name} missing wet-condition greater-distance uncertainty')
        self.assertIn('not universally safe', p63_all)

        # Z13-P16: NO universal 10-12 AWG / 16 AWG prescription anywhere; equipment-rated selection on ALL surfaces
        for surface_name, text in [
            ('prose', card_prose(self.cards['Z13-P16'])),
            ('diagram', self.cards['Z13-P16']['diagram']),
            ('visual', self.cards['Z13-P16']['visual']),
            ('svg_desc', svg_desc('Z13-P16')),
            ('svg_labels', svg_drawn_labels('Z13-P16')),
            ('html_alt', html_alt('Z13-P16')),
        ]:
            self.assertNotRegex(text, r'\b10[–-]12\s*AWG\b|\b12-AWG\b|\b10-AWG\b|\b16-?AWG\b|\b16-gauge\b',
                                f'Z13-P16 {surface_name} still carries universal gauge prescription')
            low = text.lower()
            self.assertRegex(low, r'load.*length|length.*load', f'Z13-P16 {surface_name} missing load/length rating basis')
            self.assertRegex(low, r'environment|outdoor|wet', f'Z13-P16 {surface_name} missing environment basis')
            self.assertRegex(low, r'manual|manufacturer', f'Z13-P16 {surface_name} missing manufacturer instructions')

    def test_b16_utility_resilience_figure_alone_and_prose(self):
        b16_cases = [
            ('Z13-P01',
             [r'dry.*access|dry.*undamaged', r'never touch flooded', r'provider.*shutoff rule|not cleared by your provider', r'turn gas back on yourself', r'stay clear offline'],
             [r'only if floor is dry', r'do not touch', r'provider rule', r'only a pro turns gas back on', r'zero sparks']),
            ('Z13-P09',
             [r'continuous.*surge', r'manufacturer', r'heat, swelling', r'stay(?:ing)? clear offline'],
             [r'medical / cpap reserve first', r'continuous \+ surge', r'swelling', r'stay clear offline']),
            ('Z13-P15',
             [r'die immediately', r'noaa', r'voice dialing primary for 911', r'out-of-area', r'relocation'],
             [r'fail instantly', r'noaa', r'voice primary for 911', r'out-of-area', r'relocate early']),
            ('Z13-P32',
             [r'stone-cold', r'zero indoor charcoal', r'stay out offline', r'relocation'],
             [r'stone-cold', r'zero indoor combustion', r'cracked windows do not stop co', r'relocate']),
            ('Z13-P52',
             [r'rigid.*lidded', r'never burn household plastics', r'soap and safe water', r'alcohol rub only'],
             [r'double-bagged', r'soap \+.*safe water', r'never burn plastics']),
            ('Z13-P64',
             [r'without inspecting or re-entering', r'daylight', r'stay clear.*offline'],
             [r'daylight', r'never inspect/re-enter', r'stay clear offline']),
        ]
        for pid, prose_req, svg_req in b16_cases:
            with self.subTest(b16_page=pid):
                prose = card_prose(self.cards[pid])
                labels = svg_drawn_labels(pid)
                self.assertTrue(has_all(prose, prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(labels, svg_req), f'{pid} SVG alone missing required boundary')
        # W2C-E083: no unsourced 1,500 W / 35-minute universal battery arithmetic on Z13-P09
        for text in (card_prose(self.cards['Z13-P09']), svg_drawn_labels('Z13-P09'), html_alt('Z13-P09')):
            self.assertNotRegex(text, r'1,500|1,800|35 minutes')

    def test_b17_food_safety_and_pantry_figure_alone_and_prose(self):
        b17_cases = [
            ('Z14-P36',
             [r'running.*potable water', r'never wash.*soap.*bleach', r'boil water|do not drink'],
             [r'running.*potable water', r'no dish soap', r'no bleach', r'boil/do-not-drink']),
            ('Z14-P42',
             [r'zero visible mold|zero.*odor', r'never taste', r'≤40°f', r'isolating.*from people and animals'],
             [r'≤40°f', r'≤2 hr', r'zero odor', r'do not taste', r'isolate from people']),
            ('Z14-P43',
             [r'lowest refrigerator shelf', r'separate cutting boards', r'soap and safe water', r'unwashed platter'],
             [r'lowest shelf', r'separate boards', r'raw-meat platter', r'soap-water hands']),
            ('Z14-P75',
             [r'50–70°f', r'whole grains.*rancid', r'silk webbing', r'discarding'],
             [r'50–70°f', r'faster rancidity', r'silk webbing', r'discard']),
            ('Z14-P76',
             [r'bulging/swollen', r'dented on a top, bottom, or side seam', r'heavily rusted', r'without tasting'],
             [r'bulging / swollen', r'seam dent', r'pitted, heavy, seam', r'never taste']),
            ('Z14-P77',
             [r'infant formula', r'use-by', r'12–18 months', r'2–5 years'],
             [r'infant formula', r'use-by', r'12–18 mo', r'2–5 yr']),
        ]
        for pid, prose_req, svg_req in b17_cases:
            with self.subTest(b17_page=pid):
                prose = card_prose(self.cards[pid])
                labels = svg_drawn_labels(pid)
                self.assertTrue(has_all(prose, prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(labels, svg_req), f'{pid} SVG alone missing required boundary')
        # W2C-E084: no unsourced 0 F 3-to-4-day egg-kill freezing claim on Z14-P75
        for text in (card_prose(self.cards['Z14-P75']), svg_drawn_labels('Z14-P75'), html_alt('Z14-P75')):
            self.assertNotRegex(text, r'3 to 4 days|pantry-moth/weevil eggs')

    def test_section11_unsupported_clause_cleanup(self):
        forbidden = [
            ('Z14-P40', r'snowbank|\$500'),
            ('Z14-P39', r'each week|weekly'),
            ('Z15-P11', r'under 10 minutes|in minutes|just five minutes|instant contact frostbite'),
            ('Z12-P33', r'seat\s*belt|belted'),
            ('Z12-P17', r'rock'),
            ('Z12-P18', r'thrown rock|\brock\b|\brocks\b'),
            ('Z12-P24', r'pea-less|outer jacket'),
            ('Z12-P28', r'cacti|plant juice|mouth closed'),
            ('Z12-P62', r'pea-less|waterproof strobe'),
            ('Z12-P64', r'wind-against-tide'),
            ('Z14-P23', r'brush loose dry|dry gentle soil brushing'),
            ('Z14-P26', r'damp sand|sawdust'),
        ]
        for pid, pat in forbidden:
            with self.subTest(cleanup_page=pid):
                combined = ' | '.join([
                    card_prose(self.cards[pid]),
                    self.cards[pid]['diagram'],
                    self.cards[pid]['visual'],
                    svg_drawn_labels(pid),
                    html_alt(pid),
                ])
                self.assertNotRegex(combined.lower(), pat, f'{pid} still contains removed unsupported clause {pat}')
        # Z15-P11 must retain NWS -19 F / 30 min benchmark across prose and stage label
        self.assertRegex(card_prose(self.cards['Z15-P11']).lower(), r'-19°f.*30 minutes|30 minutes')
        self.assertRegex(self.cards['Z15-P11']['diagram'].lower(), r'-19°f.*30 min')

    def test_b18_disaster_continuity_and_advisories_figure_alone_and_prose(self):
        b18_cases = [
            ('Z15-P01', [r'wea', r'opt-in', r'noaa weather radio'], [r'wea', r'opt-in', r'noaa']),
            ('Z15-P06', [r'waterproof', r'encrypted offline', r'small-denomination cash'], [r'waterproof', r'encrypted offline', r'\$1–\$20']),
            ('Z15-P08', [r'grab-and-go', r'stay-home', r'never delay an urgent evacuation'], [r'72 hr', r'14–30 day', r'never delay']),
            ('Z15-P42', [r'limited backup power', r'half-tank', r'incident-specific', r'does not guarantee|no household deadline', r'updates are unavailable|without updates'], [r'fuel pumps stop', r'limited', r'incident-specific', r'no guaranteed']),
            ('Z15-P44', [r'boil water', r'do not drink', r'do not use', r'official utility lab clearance'], [r'microbial only', r'never boil', r'no tap use', r'official clearance']),
            ('Z15-P50', [r'evacuate immediately', r'shelter in place', r'mandatory evacuation orders always override'], [r'evacuate immediately', r'shelter in place', r'mandatory orders always override']),
        ]
        for pid, prose_req, svg_req in b18_cases:
            with self.subTest(b18_page=pid):
                self.assertTrue(has_all(card_prose(self.cards[pid]), prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(svg_drawn_labels(pid), svg_req), f'{pid} SVG alone missing required boundary')
        for text in (card_prose(self.cards['Z15-P42']), svg_drawn_labels('Z15-P42'), html_alt('Z15-P42')):
            self.assertNotRegex(text, r'hours to a day')
            self.assertNotRegex(text.lower(), r'priority order|taps restored last|hospitals.*main feeders|days longer than downtown')

    def test_b19_environmental_mountain_and_coastal_figure_alone_and_prose(self):
        b19_cases = [
            ('Z12-P11', [r'visual inspection cannot verify', r'replace if suspected frozen', r'abort'], [r'not trust by eye', r'abort early']),
            ('Z12-P37', [r'10°f–20°f', r'summit/pass', r'below treeline', r'by noon', r'only lessens lightning risk'], [r'10–20°f', r'treeline', r'descend below treeline', r'by noon']),
            ('Z12-P44', [r'water-repellent', r'uphill, out of valley floors', r'rumbling', r'faster than you can run', r'do not wait for a warning'], [r'water-repellent', r'escape uphill', r'out of channel']),
            ('Z12-P46', [r'6,500', r'5,000', r'3 full minutes', r'zero indoor/tent/vestibule'], [r'6,500 ft', r'5,000 ft', r'3 full minutes', r'zero tent']),
            ('Z12-P58', [r'natural tsunami', r'do not wait for a siren', r'all-clear'], [r'designated high ground', r'not wait for a siren', r'all-clear']),
            ('Z12-P59', [r'storm surge', r'opposite direction', r'if offline'], [r'storm surge', r'calm eye', r'online or offline']),
        ]
        for pid, prose_req, svg_req in b19_cases:
            with self.subTest(b19_page=pid):
                self.assertTrue(has_all(card_prose(self.cards[pid]), prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(svg_drawn_labels(pid), svg_req), f'{pid} SVG alone missing required boundary')
        self.assertNotRegex(card_prose(self.cards['Z12-P11']).lower(), r'instant frostbite')
        self.assertNotRegex(card_prose(self.cards['Z12-P59']).lower(), r'within minutes to an hour')
        # W2C-E088 to E098: unsupported figures and internal decision IDs stay out of prose, labels and alt text.
        for pid, banned in (('Z12-P11', r'buckles? snap|lithium'), ('Z12-P37', r'per 1,000 f|3°f–5°f|3–5°f'),
                            ('Z12-P44', r'perpendicular|sideways'), ('Z12-P46', r'w2c-e\d'),
                            ('Z12-P58', r'jet engine')):
            for text in (card_prose(self.cards[pid]), svg_drawn_labels(pid), html_alt(pid)):
                with self.subTest(b19_banned=pid):
                    self.assertNotRegex(text.lower(), banned)

    def test_b20_winter_readiness_figure_alone_and_prose(self):
        b20_cases = [
            ('Z13-P31', [r'non-metallic', r'solid ground', r'evacuate'], [r'non-metal rake', r'evacuate promptly', r'never climb']),
            ('Z15-P09', [r'12–48 hours', r'find shelter right away', r'stay off roads'], [r'12–48 h', r'12–24 h', r'find shelter right away']),
            ('Z15-P12', [r'full tank', r'pull over and stop', r'stay in the car', r'10 minutes each hour'], [r'pull over & stop', r'stay in the vehicle', r'10 of 60 min']),
            ('Z15-P15', [r'community location with power', r'daylight', r'call 911 if phones work', r'never heat with a stove, oven or grill'],
             [r'leave in daylight', r'call 911 if phones work', r'no stove/oven/grill heat']),
        ]
        for pid, prose_req, svg_req in b20_cases:
            with self.subTest(b20_page=pid):
                self.assertTrue(has_all(card_prose(self.cards[pid]), prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(svg_drawn_labels(pid), svg_req), f'{pid} SVG alone missing required boundary')
        # W2C-E099 to E109: corrected or unsourced statements stay out of prose, labels and alt text.
        for pid, banned in (('Z13-P31', r'aluminum|fiberglass'), ('Z15-P09', r'gutter|plows can clear'),
                            ('Z15-P12', r'half-full|half-tank|>half|follow tail lights blindly|clear blue sky'),
                            ('Z15-P15', r'coordinated emergency rescue')):
            for text in (card_prose(self.cards[pid]), svg_drawn_labels(pid), html_alt(pid)):
                with self.subTest(b20_banned=pid):
                    self.assertNotRegex(text.lower(), banned)

    def test_phase1_three_authority_gas_reconciliation(self):
        # Z13-P26: three-authority reconciliation on prose, SVG labels, caption, and HTML alt
        p26_prose = card_prose(self.cards['Z13-P26']).lower()
        p26_svg = svg_drawn_labels('Z13-P26').lower()
        p26_alt = html_alt('Z13-P26').lower()
        for label, txt in (('prose', p26_prose), ('svg', p26_svg), ('alt', p26_alt)):
            with self.subTest(z13_p26_surface=label):
                self.assertRegex(txt, r'leave.*gas on|leave meter on', f'Z13-P26 {label} missing routine-outage leave-ON')
                self.assertRegex(txt, r'provider|trained', f'Z13-P26 {label} missing provider-owned meter restriction')
                self.assertRegex(txt, r'propane|perc', f'Z13-P26 {label} missing PERC propane tank branch')
                self.assertRegex(txt, r'qualified pro|pro restores|qualified.*professional', f'Z13-P26 {label} missing pro-only restoration')
                self.assertRegex(txt, r'offline', f'Z13-P26 {label} missing offline stay-out fallback')
                # Never grant blanket homeowner permission to shut off utility-owned gas meters
                self.assertNotRegex(txt, r'always shut off.*gas meter|every homeowner should shut off.*meter')
        # Propane guidance explicitly excludes approaching a hissing/frosted/damaged/leaking tank
        self.assertRegex(p26_prose, r'never approach a hissing, frosted, damaged, or leaking tank')
        self.assertRegex(p26_svg, r'hiss/frost/odor: do not go')
        # Z13-P25, Z13-P01, Z13-P63, Z13-P69 carry no blanket permission to operate prohibited meters or DIY restore
        for pid in ('Z13-P25', 'Z13-P26', 'Z13-P01', 'Z13-P63', 'Z13-P69'):
            with self.subTest(gas_card=pid):
                prose = card_prose(self.cards[pid]).lower()
                self.assertNotRegex(prose, r'safe to relight')
                # Safe directions must never depend on opening external websites
                self.assertNotRegex(prose, r'https?://|www\.|visit\s+\w+\.(gov|org|com)')

    def test_phase2_five_claim_and_u11_evidence_repair_and_propagation(self):
        # 1. Zero non-Z16 operational cards may still cite overstated U11, X10, X11, D10, U10, or U17
        retired = {'U11', 'X10', 'X11', 'D10', 'U10', 'U17'}
        for mf in sorted((ROOT / 'foundations/manuscripts').glob('*.cards')):
            if 'z16-atlas' in mf.name:
                continue
            text = mf.read_text(encoding='utf-8')
            for blk in re.split(r'\n\n(?=[A-Z0-9-]+ \|)', text):
                pid = blk.splitlines()[0].split(' | ')[0].strip() if blk.splitlines() else ''
                cited = {c for m in re.findall(r'@([A-Z0-9_,]+)', blk) for c in m.split(',')}
                overlap = retired & cited
                self.assertFalse(overlap, f'Operational card {pid} still cites repaired claim(s) {sorted(overlap)}')
        # 2. Removed unsupported language must not survive in repaired figures, captions, or alt text
        for pid, banned in (
            ('Z12-P46', r'lower o2|incomplete combustion|lower boil temp'),
            ('Z12-P37', r'per 1,000 ft'),
            ('Z12-P44', r'perpendicular'),
        ):
            combined = ' | '.join([
                card_prose(self.cards[pid]),
                self.cards[pid]['diagram'],
                self.cards[pid]['visual'],
                svg_drawn_labels(pid),
                html_alt(pid),
            ]).lower()
            with self.subTest(removed_claim_page=pid):
                self.assertNotRegex(combined, banned)
        # 3. Evidence assessments propagate into rendered HTML <details id="evidence"> on citing cards
        expected_assessments = {
            'Z13-P25': ['U35', 'W2C-E111'],
            'Z13-P26': ['U34', 'U37', 'W2C-E111'],
            'Z13-P29': ['U40', 'W2C-E113'],
            'Z12-P46': ['C24', 'W2C-E115'],
            'Z12-P44': ['X37', 'W2C-E116'],
            'Z15-P42': ['W2C-E119'],
            'Z16-P05': ['W2C-E106'],
            'Z16-P12': ['W2C-E110'],
        }
        for pid, tokens in expected_assessments.items():
            html = (ROOT / f'foundations/reader/{pid}.html').read_text(encoding='utf-8')
            ev = html.split('<details id="evidence"', 1)[1] if '<details id="evidence"' in html else ''
            for tok in tokens:
                with self.subTest(evidence_panel=pid, token=tok):
                    self.assertIn(tok, ev, f'{pid} evidence panel missing {tok}')

    def test_b21_storage_drying_and_pickling_figure_alone_and_prose(self):
        b21_cases = [
            ('Z14-P30', [r'50–60°f', r'curing winter squash is unnecessary', r'45°f', r'cubed only'], [r'50–60°f', r'table queen', r'45°f', r'cubed only']),
            ('Z14-P31', [r'50–60°f', r'perforated bags', r'32°f'], [r'50–60°f', r'perf bag', r'32°f']),
            ('Z14-P32', [r'¼-inch', r'32°f', r'wet-wipe'], [r'1/4-in', r'>32°f', r'wet-wipe']),
            ('Z14-P51', [r'hot-pack', r'raw-pack', r'never add unauthorized thickeners', r'cubed'], [r'~180°f', r'~140°f', r'pureed pumpkin', r'freeze']),
            ('Z14-P66', [r'case-hardening', r'low ambient humidity', r'condition dried fruits'], [r'wet core', r'low humidity', r'condition dried fruit']),
            ('Z14-P70', [r'5% acidity vinegar', r'never dilute', r'≤40°f'], [r'5%', r'never dilute', r'≤40°f']),
        ]
        for pid, prose_req, svg_req in b21_cases:
            with self.subTest(b21_page=pid):
                self.assertTrue(has_all(card_prose(self.cards[pid]), prose_req), f'{pid} prose missing required boundary')
                self.assertTrue(has_all(svg_drawn_labels(pid), svg_req), f'{pid} SVG alone missing required boundary')
        # W2C-E120: no unverified universal 3-band drying temperature table on Z14-P66
        for text in (card_prose(self.cards['Z14-P66']), svg_drawn_labels('Z14-P66'), html_alt('Z14-P66')):
            self.assertNotRegex(text, r'95–115|125–135')

    # --- 8. Negative mutation probes (prove checks reject unsafe text) ---

    def test_negative_mutation_probes_reject_unsafe_sequences(self):
        # Universal breaker shutoff without dry-panel condition must fail
        self.assertFalse(check_panel_isolation_rule(
            'Muddy water, sputtering or a tripping breaker: switch the well off; call a licensed contractor.'
        ))
        self.assertFalse(check_panel_isolation_rule(
            'Shut off affected breakers or main switch if safe and report to your utility.'
        ))
        # Call-only wording without offline fallback must fail even with 'call 911', 'warning', 'do not', 'safe'
        self.assertFalse(check_no_comms_fallback(
            'Warning: do not stay inside. Get to a safe area and call 911 immediately.',
            [r'outside|safe'],
        ))


if __name__ == '__main__':
    unittest.main()
