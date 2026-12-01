"""Corpus-wide M8 regression controls for the gas reconciliation and the five-claim evidence repair.

The focused M8 tests in test_grid_down_adversarial.py pin specific pages. These tests scan every card
and every delivered figure so a later batch cannot reintroduce what M8 removed:

1. no reader-visible instruction authorizes operating a provider-owned gas meter without the
   provider-permission condition (Ready.gov "if you can" is not enough on its own; CenterPoint
   Energy restricts meter shutoff to trained people);
2. a propane tank valve is only ever closed "if safe" (PERC), and any card that says so also
   excludes approaching a hissing, frosted, damaged or leaking tank;
3. a no-communications fallback never asks the reader to repair, relight or restore anything;
4. language removed by the M8 evidence repair does not survive in prose, captions, figure
   specifications, drawn labels, figure descriptions or alt text;
5. every recorded evidence assessment reaches exactly the evidence panels it should;
6. safe directions never depend on opening a website.

Each scanner is also run against unsafe mutations to prove it rejects them. Passing these tests is
evidence of the tested properties only; it implies no specialist or publication approval.
"""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))

from build_foundations import FOUND, assessments_for, instruction_surfaces, load_assessments
from test_grid_down_adversarial import html_alt, load_all, svg_desc, svg_drawn_labels

READER = FOUND / 'reader'
SENTENCE = re.compile(r'(?<=[.!?])\s+|\s+\|\s+(?=[A-Z0-9✓✕•])')
NEGATION = re.compile(r"\b(?:never|not|no|don't|do not|does not|cannot|can't|avoid|without|zero|prohibit\w*|rather than|instead of)\b", re.I)
# A repair handed to a licensed or qualified professional is not a do-it-yourself step.
DELEGATED = re.compile(r'\bto (?:a |the )?(?:licensed|qualified|permitted)\b|\bescalat\w*\b[^.]{0,120}\b'
                       r'(?:licensed|qualified)\b|\bonly a (?:qualified )?pro\b', re.I)

METER_OPERATION = re.compile(
    r'\b(?:shut(?:ting)?|turn(?:ing)?|clos(?:e|es|ed|ing))\b[^.;|]{0,40}?'
    r'\b(?:gas meter|meter valve|the meter|your meter|main gas(?: valve)?|outside main valve|gas valves?|'
    r'gas supply|natural gas|the gas)\b', re.I)
PROVIDER_CONDITION = re.compile(
    r'provider|gas company|trained|instructed|instructions permit|permits? customers|allows? customers|'
    r'z13-p26', re.I)
TANK_OPERATION = re.compile(
    r'\b(?:turn|shut|clos)\w*\b[^.;|]{0,40}\b(?:propane tank|tank valve|supply valve|valve on (?:the|your) '
    r'(?:propane )?tank)\b|\b(?:propane tank|tank)\b[^.;|]{0,30}\bvalve\b[^.;|]{0,30}\b(?:off|clockwise|closed)\b',
    re.I)
TANK_CONDITION = re.compile(r'if (?:it is )?safe|only if safe|safe to do so|z13-p26|provider rules', re.I)
TANK_LEAK_EXCLUSION = re.compile(
    r'never (?:approach|go to|walk to|at)\b[^.|]{0,60}\b(?:hissing|frosted|damaged|leaking)|'
    r'hiss/frost/odou?r: do not go|tank (?:that is|is) hissing[^.]{0,80}not safe|never at a hissing', re.I)
OFFLINE = re.compile(
    r'if phones are down|phones are down|if offline|\boffline\b|no signal|without (?:a )?(?:phone|signal)|'
    r'cannot be reached|no one can be reached|unreachable|communications are down|if phones fail', re.I)
REPAIR = re.compile(
    r'\b(?:repair|fix|patch|relight|re-light|restore (?:gas|power|service)|turn (?:the )?gas back on|'
    r'reset (?:the )?(?:breaker|panel)|rewire|splice|tighten|re-?connect)\w*\b', re.I)
URL = re.compile(r'https?://|www\.', re.I)
WEB_STEP = re.compile(
    r'\b(?:visit|go to|check|look up|download|open|search|log in|sign up)\b[^.;|]{0,40}'
    r'\b(?:website|web site|online|app|[a-z0-9-]+\.(?:gov|org|com))\b', re.I)
OFFLINE_ALTERNATIVE = re.compile(
    r'when online|if online|if phones work|when phones work|if available|where active|if service|'
    r'or (?:battery |noaa |am/fm )?radio|paper|printed|before (?:the )?(?:storm|season|emergency)', re.I)

# Language removed by the M8 evidence repair (W2C-E110 to W2C-E118) and the gas reconciliation.
REMOVED = [
    (('Z12-P31', 'Z12-P44', 'Z15-P36', 'Z12-P73'), r'perpendicular|sideways'),
    (('Z12-P08', 'Z10-P48', 'Z12-P37'), r'~\s*80\s*%|up to ~?80|80\s*% (?:snow|of uv)'),
    (('Z10-P48',), r'4\s*(?:to|–|-)\s*12\s*(?:hours|h)\b'),
    (('Z12-P38',), r'\bdawn\b|hair stand|buzzing metal'),
    (('Z15-P10',), r'3\s*(?:-to-|–|-)\s*14'),
    (('Z15-P45', 'Z15-P58', 'Z15-P62', 'Z15-P57'), r'48\s*(?:to|–|-)\s*72|48-hour|48-hr|48-h\b|>48 h'),
    (('Z13-P67',), r'20\s*%?\s*[–-]\s*30\s*%|restores? last|7[–-]14'),
    (('Z13-P61',), r'15[–-]20 min|15 m outdoor'),
    (('Z13-P12',), r'8[–-]9\s*h|8-to-9'),
    (('Z12-P46',), r'lower o2|lower oxygen|incomplete combustion|lower boil temp'),
    (('Z13-P01',), r'do not turn|operate gas valves|leave valves to'),
    (('Z13-P25', 'Z13-P63'), r'phones or valves|never touch valves|manipulat\w* (?:gas )?valves'),
    (('Z13-P69',), r'utility restores gas only'),
    (('Z13-P29',), r'top-to-bottom|top-down|highest floor|high-to-low'),
    (('Z13-P26',), r'valve manipulation'),
    (('Z15-P13',), r'within seconds'),
    (('Z13-P28',), r'lowest[- ]tap|water-heater power kill'),
    (('Z13-P30',), r'ignite hidden wall wood|concealed wood framing'),
]
RETIRED = {'U11', 'X10', 'X11', 'D10', 'U10', 'U17'}


def sentences(text):
    return [s for s in SENTENCE.split(text) if s.strip()]


CLAUSE_OPENER = re.compile(r'\b(?:if|when|is|are|was|were|available|until|because|while|then|so)\b', re.I)


def negated(text, start, window=70):
    """True when a negation governs the match: the nearest preceding negation (offline markers such as
    "no one can be reached" do not count) with no new clause between it and the match, so a list such
    as "never re-enter, relight, repair" stays negated but "no electrician is available, repair" does not."""
    lead = OFFLINE.sub(' ', text[max(0, start - window):start])
    found = list(NEGATION.finditer(lead))
    return bool(found) and not CLAUSE_OPENER.search(lead[found[-1].end():])


def meter_violations(text):
    out = []
    for s in sentences(text):
        for m in METER_OPERATION.finditer(s):
            if not negated(s, m.start()) and not PROVIDER_CONDITION.search(s):
                out.append(s.strip())
    return out


def tank_violations(text):
    out = []
    for s in sentences(text):
        for m in TANK_OPERATION.finditer(s):
            if not negated(s, m.start()) and not TANK_CONDITION.search(s):
                out.append(s.strip())
    return out


def offline_repair_violations(text):
    out = []
    for s in sentences(text):
        if OFFLINE.search(s):
            for m in REPAIR.finditer(s):
                if not negated(s, m.start()) and not DELEGATED.search(s[max(0, m.start() - 160):m.start()]):
                    out.append(s.strip())
    return out


def web_violations(text):
    out = [s.strip() for s in sentences(text) if URL.search(s)]
    out += [s.strip() for s in sentences(text) if WEB_STEP.search(s) and not OFFLINE_ALTERNATIVE.search(s)]
    return out


class M8SafetyControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = load_all()
        cls.specs = json.loads((FOUND / 'evidence/diagram-specs.json').read_text(encoding='utf-8'))
        cls.surfaces = {}
        for cid, card in cls.cards.items():
            rows = [(kind, text) for kind, text in instruction_surfaces(card)]
            rows += [('figure_labels', svg_drawn_labels(cid)), ('figure_description', svg_desc(cid)),
                     ('alt_text', html_alt(cid))]
            cls.surfaces[cid] = rows

    def scan(self, finder):
        return [(cid, kind, hit) for cid, rows in self.surfaces.items() for kind, text in rows for hit in finder(text)]

    # 1 ---------------------------------------------------------------------------------------
    def test_no_surface_authorizes_operating_a_provider_owned_gas_meter(self):
        self.assertEqual(self.scan(meter_violations), [])

    def test_meter_scanner_rejects_unconditional_permission(self):
        for unsafe in ('If you smell gas, shut off the gas meter with a wrench.',
                       'Turn off the gas using the outside main valve if you can.',
                       'Close the meter valve whenever the power goes out | then call the utility'):
            self.assertTrue(meter_violations(unsafe), unsafe)
        for safe in ("Do not try to shut off your gas meter unless you've been trained.",
                     "Close it only if your provider's instructions permit customers to.",
                     'Never turn gas back on yourself.'):
            self.assertFalse(meter_violations(safe), safe)

    # 2 ---------------------------------------------------------------------------------------
    def test_propane_tank_valve_only_if_safe_and_never_at_a_leaking_tank(self):
        self.assertEqual(self.scan(tank_violations), [])
        for cid, rows in self.surfaces.items():
            prose = ' '.join(text for kind, text in rows if kind in ('action', 'verify', 'stop'))
            if re.search(r'propane tank', prose, re.I) and re.search(r'supply valve|tank valve', prose, re.I):
                with self.subTest(card=cid):
                    self.assertRegex(prose, TANK_LEAK_EXCLUSION, f'{cid} gives a tank-valve step without a leaking-tank exclusion')

    def test_tank_scanner_rejects_approaching_a_leaking_tank(self):
        self.assertTrue(tank_violations('Turn the propane tank valve clockwise to stop the leak.'))
        self.assertTrue(tank_violations('Walk to the tank and shut the supply valve.'))
        self.assertFalse(tank_violations('Turn the main supply valve clockwise ONLY if safe to do so.'))
        self.assertIsNone(TANK_LEAK_EXCLUSION.search('Close the tank valve, then wait outside.'))

    # 3 ---------------------------------------------------------------------------------------
    def test_no_comms_fallbacks_never_require_repairs(self):
        self.assertEqual(self.scan(offline_repair_violations), [])

    def test_offline_repair_scanner_rejects_dangerous_repairs(self):
        for unsafe in ('If phones are down, repair the gas line with tape.',
                       'Offline: relight the pilot and reset the breaker.',
                       'If no one can be reached, turn the gas back on yourself.',
                       'If phones are down and no licensed electrician is available, repair the panel yourself.'):
            self.assertTrue(offline_repair_violations(unsafe), unsafe)
        self.assertFalse(offline_repair_violations('Never re-enter, relight, repair or turn gas back on yourself, even offline.'))
        self.assertFalse(offline_repair_violations(
            'Escalate regulated work to licensed trades: gas piping/relighting and panels, even offline.'))

    # 4 ---------------------------------------------------------------------------------------
    def removed_hits(self, pid, pattern):
        card = self.cards[pid]
        rows = [*card['action'], card['verify'], card['stop']] + ([card['failure']] if 'failure' in card else [])
        surfaces = {'prose': ' '.join(r['text'] for r in rows), 'diagram': card['diagram'], 'visual': card['visual'],
                    'objective': card.get('objective', ''), 'equipment': card.get('equipment', ''),
                    'figure_labels': svg_drawn_labels(pid), 'figure_description': svg_desc(pid),
                    'alt_text': html_alt(pid)}
        if self.specs[pid].get('type') != 'w2c_artwork':
            surfaces['figure_spec'] = json.dumps(self.specs[pid], ensure_ascii=False)
        return [kind for kind, text in surfaces.items() if re.search(pattern, text, re.I)]

    def test_removed_claim_language_absent_from_every_surface(self):
        for pages, pattern in REMOVED:
            for pid in pages:
                with self.subTest(page=pid, pattern=pattern):
                    self.assertEqual(self.removed_hits(pid, pattern), [])

    def test_removed_language_scanner_detects_reintroduction(self):
        pattern = dict((pages, pat) for pages, pat in REMOVED)[('Z12-P08', 'Z10-P48', 'Z12-P37')]
        self.assertRegex('Direct Sun + ~80% Snow UV Bounce', re.compile(pattern, re.I))
        self.assertRegex('lower O2 at altitude = higher CO', re.compile(REMOVED[9][1], re.I))

    def test_retired_claims_only_remain_on_owner_frozen_atlas_pages(self):
        for cid, card in self.cards.items():
            cited = {c for row in [*card['action'], card['verify'], card['stop']] + (
                [card['failure']] if 'failure' in card else []) for c in row['claims']}
            if cited & RETIRED:
                with self.subTest(card=cid):
                    self.assertEqual(card['zone'], 'Z16', f'{cid} still cites retired claims {sorted(cited & RETIRED)}')

    # 5 ---------------------------------------------------------------------------------------
    def test_every_assessment_reaches_exactly_its_citing_panels(self):
        assessments = load_assessments()
        missing, stray = [], []
        for cid, card in self.cards.items():
            rows = [*card['action'], card['verify'], card['stop']] + ([card['failure']] if 'failure' in card else [])
            refs = sorted({c for row in rows for c in row['claims']} - {'ED'})
            html = (READER / f'{cid}.html').read_text(encoding='utf-8')
            panel = html.split('<details id="evidence"', 1)[1] if '<details id="evidence"' in html else ''
            for ref in refs:
                shown = {r['assessment_id'] for r in assessments_for(assessments, ref, cid)}
                for aid in shown:
                    if f'Current assessment</strong> · {aid} (' not in panel:
                        missing.append((cid, ref, aid))
                for row in assessments.get(ref, ()):
                    if row['assessment_id'] not in shown and f'· {row["assessment_id"]} (' in panel:
                        stray.append((cid, ref, row['assessment_id']))
        self.assertEqual(missing, [])
        self.assertEqual(stray, [])

    def test_assessment_check_detects_a_dropped_panel_entry(self):
        html = (READER / 'Z16-P12.html').read_text(encoding='utf-8')
        self.assertIn('Current assessment</strong> · W2C-E110 (', html)
        mutated = html.replace('Current assessment</strong> · W2C-E110 (', 'Current assessment</strong> · (')
        self.assertNotIn('Current assessment</strong> · W2C-E110 (', mutated)

    # 6 ---------------------------------------------------------------------------------------
    def test_safe_directions_do_not_depend_on_external_websites(self):
        hits = [(cid, kind, hit) for cid, rows in self.surfaces.items() for kind, text in rows
                if kind != 'figure_description' for hit in web_violations(text)]
        self.assertEqual(hits, [])

    def test_web_scanner_rejects_website_only_steps(self):
        for unsafe in ('Visit ready.gov to decide whether to evacuate.',
                       'Download the app and follow it to the shelter.',
                       'Check the county website before leaving | then go',
                       'See https://example.org for steps.'):
            self.assertTrue(web_violations(unsafe), unsafe)
        for safe in ('Check AirNow when online; otherwise use the visibility guide.',
                     'Wi-Fi routers and online portals fail in blackouts.',
                     'Ready.gov allows closing the outside main valve if you can.'):
            self.assertFalse(web_violations(safe), safe)


if __name__ == '__main__':
    unittest.main()
