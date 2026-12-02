"""Focused regression checks for the M22 source and instruction-surface repairs.

These checks detect specific previously observed defects. They are not a clinical,
field, equipment, image-rights or specialist approval.
"""
from copy import deepcopy
import re
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from build_foundations import instruction_surfaces
from test_grid_down_adversarial import load_all, svg_desc, svg_drawn_labels, html_alt

LEGACY = {'E25', 'X06', 'P04', 'P05', 'P17', 'W13'}


def stale_operational_references(cards):
    out = []
    for pid, card in cards.items():
        if pid.startswith('Z16-'):
            continue
        for item in [*card['action'], card['verify'], card['stop'], card.get('failure', {'claims': []})]:
            out.extend((pid, ref) for ref in item['claims'] if ref in LEGACY)
    return out


def surfaces(card):
    return [*(text for _, text in instruction_surfaces(card)), svg_drawn_labels(card['id']), svg_desc(card['id']), html_alt(card['id'])]


def fixed_restoration_sequence(text):
    return bool(re.search(r'priority order|taps restored last|hospitals.*main feeders|days longer than downtown', text, re.I))


def sanitizer_rinse(text):
    return bool(re.search(r'safe rinse|rinse once|rinse again|rinse cleanly with safe water|sanitize[-/\s]+rinse|saniti\w+[^.;]{0,200}(?:then|and|&)\s+rinse', text, re.I))


def false_tide_clearance(text):
    return bool(re.search(r'only (?:on |at |during )?(?:a )?falling tide|falling tide only|only cross.{0,35}falling', text, re.I))


class M22SafetyControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = load_all()

    def test_legacy_scope_claims_absent_from_operational_cards(self):
        self.assertEqual(stale_operational_references(self.cards), [])
        mutant = deepcopy(self.cards)
        mutant['Z13-P34']['action'][0]['claims'].append('W13')
        self.assertIn(('Z13-P34', 'W13'), stale_operational_references(mutant))

    def test_restoration_has_no_universal_sequence_or_deadline(self):
        for text in surfaces(self.cards['Z15-P42']):
            self.assertFalse(fixed_restoration_sequence(text), text)
        labels = svg_drawn_labels('Z15-P42').lower()
        self.assertIn('incident-specific', labels)
        self.assertIn('no guaranteed', labels)
        self.assertTrue(fixed_restoration_sequence('Utility priority order: hospitals, main feeders, rural taps restored LAST'))

    def test_water_container_sanitizing_keeps_air_dry_endpoint(self):
        for text in surfaces(self.cards['Z13-P34']):
            self.assertFalse(sanitizer_rinse(text), text)
        self.assertIn('air-dry', svg_drawn_labels('Z13-P34').lower())
        for mutant in ('CDC dilute bleach swirl + safe rinse', 'Sanitize then rinse', 'Rinse once with safe water',
                       "sanitize interior walls per CDC's labeled dilute-bleach rinse protocol (at least 30 seconds contact), and rinse cleanly with safe water before filling",
                       'Wash, sanitize 30 s per CDC & rinse', 'CDC 30-second sanitize/rinse'):
            self.assertTrue(sanitizer_rinse(mutant), mutant)

    def test_rotten_produce_has_a_discard_route_in_figure(self):
        labels = svg_drawn_labels('Z14-P23').lower()
        self.assertIn('discard', labels)
        self.assertIn('rotten', labels)
        self.assertNotIn('use first', labels)
        self.assertIn('keep out of food', labels)
        self.assertIn('discard', self.cards['Z14-P23']['stop']['text'].lower())

    def test_tide_stage_alone_is_not_a_route_clearance(self):
        for text in surfaces(self.cards['Z12-P54']):
            self.assertFalse(false_tide_clearance(text), text)
        self.assertTrue(false_tide_clearance('Cross headlands ONLY on falling tide'))
        self.assertTrue(false_tide_clearance('Only cross during a falling tide'))

    def test_prior_wave_wash_is_not_a_safe_boundary(self):
        verify = self.cards['Z12-P57']['verify']['text'].lower()
        self.assertIn('does not establish safety', verify)
        self.assertNotRegex(' '.join(surfaces(self.cards['Z12-P57'])).lower(),
                            r'stay above the highest previous|camp above the highest|above the highest prior')

    def test_engine_off_charging_and_co_escape_priority(self):
        card = self.cards['Z13-P14']
        text = ' '.join(surfaces(card)).lower()
        self.assertNotRegex(text, r'co smell|pull.*out.*before.*start|move.*out.*before.*start')
        self.assertRegex(card['action'][0]['text'].lower(), r'engine (?:switched )?off|engine-off')
        stop = card['stop']['text'].lower()
        self.assertRegex(stop, r'leave|exit|escape')
        self.assertIn('do not delay', stop)

    def test_bird_exclusion_is_not_a_toxicity_classification(self):
        labels = svg_drawn_labels('Z06-P23').lower()
        self.assertIn('exclusion', labels)
        self.assertNotIn('toxic lookalike', labels)
        self.assertIn('never shoot or disturb', labels)

    def test_model_and_route_limits_replace_universal_numbers(self):
        forbidden = {
            'Z13-P24': r'1\s*[–-]\s*3\s*ft|clear every storm|hand-shoveled airflow',
            'Z14-P22': r'cool morning|1\s*[–-]\s*2\s*in.*stem',
            'Z14-P29': r'½\s*in|damp sand|sand/peat',
            'Z14-P34': r'10\s*[–-]\s*12\s*in',
            'Z12-P74': r'water/fuel/daylight\s*>\s*50',
        }
        for pid, pattern in forbidden.items():
            with self.subTest(page=pid):
                self.assertNotRegex(' '.join(surfaces(self.cards[pid])).lower(), pattern)

    def test_snow_exit_figure_uses_recorded_surface_tent_supersession(self):
        root = Path(__file__).resolve().parents[1] / 'foundations'
        labels = svg_drawn_labels('Z02-P49').lower()
        self.assertIn('manufactured surface tent', labels)
        self.assertIn('actual doorway', labels)
        self.assertIn('no combustion inside', labels)
        self.assertIn('no air-quality or escape guarantee', labels.replace(' | ', ' '))
        self.assertNotRegex(labels, r'raised bed|vent hole|snow cavity|snow cave')
        manifest = json.loads((root / 'visual/w2c_technical/MANIFEST.json').read_text())
        entry = next(e for e in manifest if e['page_id'] == 'Z02-P49')
        self.assertEqual(entry['batch'], 'W2C-R3')
        self.assertTrue(entry['supersession_basis'])
        self.assertEqual(entry['predecessor_sha256'], entry['supersedes_a04_candidate_sha256'])
        self.assertEqual(entry['revised_sha256'], entry['active_reader_sha256'])
        self.assertEqual(entry['publication'], 'HOLD')

    def test_frozen_atlas_comparison_rejects_changed_snapshot_bytes(self):
        from check_a04 import check_atlas
        root = Path(__file__).resolve().parents[1] / 'foundations'
        target = root / 'visual/a04_comparison/atlas/sources/visuals/Z13-P24.svg'
        read_bytes = Path.read_bytes

        def corrupted_snapshot(path):
            data = read_bytes(path)
            return data + b'<!-- corrupted comparison -->' if path == target else data

        with patch.object(Path, 'read_bytes', corrupted_snapshot):
            with self.assertRaisesRegex(ValueError, 'preserved baseline custody: Z13-P24.svg'):
                check_atlas()

    def test_co_vehicle_figure_does_not_use_odor_as_a_detector(self):
        for text in surfaces(self.cards['Z12-P09']):
            self.assertNotRegex(text.lower(), r'co smell|smell of co|carbon-monoxide-safe|zero co sleep')
        stop = self.cards['Z12-P09']['stop']['text'].lower()
        self.assertIn('do not delay for equipment checks or shutdown', stop)


if __name__ == '__main__':
    unittest.main()
