"""Derive the Wave 2C manifest and production register from the batch ledger.

Inputs: foundations/audit/w2c/W2C_BATCHES.json (decisions per plate), the A04
queue foundations/audit/a04/WAVE_2C_TECHNICAL_QUEUE.csv (375 items) and the W2C repair
queue foundations/audit/w2c/W2C_REPAIR_QUEUE.csv (items added by later review findings,
such as RT01, that sit outside the frozen A04 queue).
Outputs: foundations/visual/w2c_technical/MANIFEST.json (file custody) and
foundations/audit/w2c/W2C_PRODUCTION_REGISTER.csv (status of every queue item).

Use --write to refresh both outputs and --check to confirm they match.
"""
import argparse
import csv
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FOUND = ROOT / 'foundations'
W2C = FOUND / 'visual/w2c_technical'
AUDIT = FOUND / 'audit/w2c'
LEDGER = AUDIT / 'W2C_BATCHES.json'
QUEUE = FOUND / 'audit/a04/WAVE_2C_TECHNICAL_QUEUE.csv'
REPAIR_QUEUE = AUDIT / 'W2C_REPAIR_QUEUE.csv'
QUAL = FOUND / 'audit/a04/V01_V02_VISUAL_QUALIFICATION.csv'
DISPOSITIONS = {'PROVISIONAL_EDITORIAL_CANDIDATE', 'HELD_SPECIALIST_INPUT', 'HELD_SOURCE_GAP',
                'HELD_AUTHENTIC_EVIDENCE', 'REJECTED_RETAIN_PREDECESSOR'}
BUILDERS = {'build_w2c_knots.py': ('Z09-P14', 'Z09-P15'), 'build_w2c_navigation.py': ('Z11-R05',),
            'w2c_plates_b02.py': ('Z13-P44', 'Z13-P37', 'Z13-P48', 'Z13-P41', 'Z13-P53'),
            'w2c_plates_b03.py': ('Z13-P20', 'Z13-P56', 'Z15-P43', 'Z13-P60', 'Z13-P57'),
            'w2c_plates_b04.py': ('Z15-P18', 'Z15-P22', 'Z15-P02', 'Z15-P23'),
            'w2c_plates_b05.py': ('Z14-P55', 'Z14-P56', 'Z14-P57', 'Z14-P53', 'Z14-P48'),
            'w2c_plates_r1.py': ('Z11-P63', 'Z04-P51', 'Z13-P49', 'Z13-P50', 'Z11-P32'),
            'w2c_plates_b06.py': ('Z14-P37', 'Z14-P39', 'Z14-P40', 'Z14-P41', 'Z14-P65'),
            'w2c_plates_b07.py': ('Z04-P42', 'Z04-P39', 'Z04-P40', 'Z04-P35', 'Z04-P45', 'Z04-P49'),
            'w2c_plates_b08.py': ('Z13-P33', 'Z04-P50', 'Z13-P36', 'Z13-P43', 'Z04-P19'),
            'w2c_plates_b09.py': ('Z12-P02', 'Z15-P11', 'Z12-P03', 'Z12-P09', 'Z12-P10'),
            'w2c_plates_b10.py': ('Z15-P32', 'Z12-P32', 'Z12-P33'),
            'w2c_plates_b11.py': ('Z12-P17', 'Z12-P18', 'Z12-P19', 'Z12-P22', 'Z12-P24'),
            'w2c_plates_b12.py': ('Z12-P26', 'Z12-P27', 'Z12-P28'),
            'w2c_plates_b13.py': ('Z12-P62', 'Z12-P63', 'Z12-P64', 'Z12-P67'),
            'w2c_plates_b14.py': ('Z14-P23', 'Z14-P24', 'Z14-P25', 'Z14-P26', 'Z14-P27'),
            'w2c_plates_b15.py': ('Z13-P51', 'Z13-P25', 'Z13-P63', 'Z13-P16', 'Z13-P07', 'Z13-P66', 'Z13-P17', 'Z13-P69'),
            'w2c_plates_b16.py': ('Z13-P01', 'Z13-P09', 'Z13-P15', 'Z13-P32', 'Z13-P52', 'Z13-P64'),
            'w2c_plates_b17.py': ('Z14-P36', 'Z14-P42', 'Z14-P43', 'Z14-P75', 'Z14-P76', 'Z14-P77'),
            'w2c_plates_b18.py': ('Z15-P01', 'Z15-P06', 'Z15-P08', 'Z15-P42', 'Z15-P44', 'Z15-P50'),
            'w2c_plates_b19.py': ('Z12-P11', 'Z12-P37', 'Z12-P44', 'Z12-P46', 'Z12-P58', 'Z12-P59'),
            'w2c_plates_b20.py': ('Z13-P31', 'Z15-P09', 'Z15-P12', 'Z15-P15'),
            'w2c_plates_r2.py': ('Z13-P26',),
            'w2c_plates_r3.py': ('Z02-P49',),
            'w2c_plates_b21.py': ('Z14-P30', 'Z14-P31', 'Z14-P32', 'Z14-P51', 'Z14-P66', 'Z14-P70'),
            'w2c_plates_b22.py': ('Z15-P07', 'Z15-P30', 'Z15-P55'),
            'w2c_plates_b23.py': ('Z14-P07', 'Z14-P08', 'Z14-P10', 'Z14-P12', 'Z14-P16', 'Z14-P17'),
            'w2c_plates_b24.py': ('Z14-P02', 'Z14-P13', 'Z14-P14', 'Z14-P18', 'Z14-P33', 'Z14-P79'),
            'w2c_plates_b25.py': ('Z12-P04', 'Z12-P07', 'Z12-P08'),
            'w2c_plates_b26.py': ('Z12-P35', 'Z12-P55', 'Z12-P68', 'Z12-P69'),
            'w2c_plates_b27.py': ('Z07-P01', 'Z07-P03', 'Z07-P05', 'Z07-P19', 'Z07-P26', 'Z07-P29'),
            'w2c_plates_b28.py': ('Z10-P75', 'Z15-P53', 'Z15-P61', 'Z15-P63'),
            'w2c_plates_b29.py': ('Z14-P05', 'Z14-P11', 'Z14-P69'),
            'w2c_plates_b30.py': ('Z12-P12', 'Z12-P25', 'Z12-P52', 'Z12-P70'),
            'w2c_plates_b31.py': ('Z15-P04', 'Z13-P61', 'Z13-P62', 'Z15-P59', 'Z14-P74'),
            'w2c_plates_b32.py': ('Z10-P06', 'Z10-P66', 'Z10-P74', 'Z12-P20'),
            'w2c_plates_b33.py': ('Z07-P10', 'Z07-P16', 'Z07-P23', 'Z06-P44', 'Z06-P45', 'Z06-P46'),
            'w2c_plates_b34.py': ('Z11-P21', 'Z11-P22', 'Z11-P26', 'Z11-P27', 'Z11-P36', 'Z11-P43', 'Z11-P46', 'Z11-P64'),
            'w2c_plates_b35.py': ('Z01-P14', 'Z01-P15', 'Z01-P16', 'Z01-P17', 'Z01-P18', 'Z01-P19', 'Z01-P22'),
            'w2c_plates_b36.py': ('Z08-P34', 'Z08-P35', 'Z08-P36', 'Z08-P39', 'Z08-P40', 'Z08-P52'),
            'w2c_plates_b37.py': ('Z04-P24', 'Z04-P26', 'Z04-P46', 'Z04-P53', 'Z04-P54', 'Z08-P53', 'Z09-P39'),
            'w2c_plates_b38.py': ('Z11-R01', 'Z11-P11', 'Z11-P15', 'Z11-P16', 'Z11-P47', 'Z11-P53', 'Z11-P60', 'Z11-P67'),
            'w2c_plates_b39.py': ('Z02-P13', 'Z02-P20', 'Z02-P21', 'Z02-P29', 'Z02-P30', 'Z02-P48', 'Z02-P53', 'Z02-P54', 'Z02-P55'),
            'w2c_plates_b40.py': ('Z02-P51', 'Z02-P52', 'Z03-P31', 'Z03-P32', 'Z03-P39', 'Z03-P41', 'Z03-P42', 'Z03-P43'),
            'w2c_plates_b41.py': ('Z08-P10', 'Z08-P14', 'Z08-P18', 'Z08-P24', 'Z08-P27', 'Z08-P48'),
            'w2c_plates_b42.py': ('Z05-P11', 'Z06-P15', 'Z08-P05', 'Z08-P55', 'Z08-P56', 'Z08-P57'),
            'w2c_plates_b43.py': ('Z09-P34', 'Z09-P35', 'Z09-P36', 'Z09-P38', 'Z02-P34', 'Z02-P47'),
            'w2c_plates_b44.py': ('Z11-P13', 'Z11-P19', 'Z11-P25', 'Z11-P28', 'Z11-P33', 'Z11-P44'),
            'w2c_plates_b45.py': ('Z04-P21', 'Z04-P28', 'Z04-P30', 'Z04-P31', 'Z06-P02', 'Z06-P20', 'Z06-P01', 'Z06-P36'),
            'w2c_plates_b46.py': ('Z09-P10', 'Z09-P11', 'Z09-P13', 'Z09-P21', 'Z09-P45', 'Z09-P51', 'Z08-P38', 'Z08-P44'),
            'w2c_plates_b47.py': ('Z08-P13', 'Z08-P21', 'Z08-P23', 'Z08-P28', 'Z08-P30', 'Z08-P32', 'Z08-P51'),
            'w2c_plates_b48.py': ('Z02-P36', 'Z02-P37', 'Z02-P38', 'Z02-P39', 'Z02-P40', 'Z02-P46'),
            'w2c_plates_b49.py': ('Z11-P34', 'Z11-P39', 'Z11-P42', 'Z11-P55', 'Z11-P56', 'Z11-P62', 'Z11-P68', 'Z11-R03', 'Z11-R06', 'Z11-R10'),
            'w2c_plates_b50.py': ('Z09-P01', 'Z09-P02', 'Z09-P05', 'Z09-P06', 'Z09-P08', 'Z09-P09', 'Z09-P37', 'Z09-P47', 'Z09-P49', 'Z09-P50'),
            'w2c_plates_b51.py': ('Z02-P27', 'Z02-P28', 'Z02-P31', 'Z02-P33', 'Z02-P44', 'Z02-P45'),
            'w2c_plates_b52.py': ('Z03-P20', 'Z03-P28', 'Z03-P35', 'Z03-P38', 'Z04-P38', 'Z04-P47', 'Z04-P48', 'Z04-P52'),
            'w2c_plates_b53.py': ('Z03-P17', 'Z03-P21', 'Z03-P22', 'Z03-P23', 'Z03-P25', 'Z03-P26', 'Z03-P36', 'Z03-P44', 'Z03-P45'),
            'w2c_plates_b54.py': ('Z05-P02', 'Z05-P12', 'Z05-P16', 'Z06-P06', 'Z06-P11', 'Z06-P21', 'Z06-P27', 'Z08-P42'),
            'w2c_plates_b55.py': ('Z09-P22', 'Z09-P23', 'Z09-P27', 'Z09-P29', 'Z09-P30', 'Z09-P46')}
REGISTER_FIELDS = ['page_id', 'asset_id', 'priority', 'origin', 'review_family', 'w2c_status', 'batch',
                   'predecessor_sha256', 'revised_sha256', 'physical_relationship', 'source_basis',
                   'geometry_validation', 'inspection', 'card_changes', 'remaining_dependencies',
                   'specialist', 'release']


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def rows(path):
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def ledger_plates():
    data = json.loads(LEDGER.read_text(encoding='utf-8'))
    plates = {}
    for batch in data['batches']:
        for plate in batch['plates']:
            if plate['page_id'] in plates:
                raise ValueError(f"Plate listed twice in the ledger: {plate['page_id']}")
            if plate['disposition'] not in DISPOSITIONS:
                raise ValueError(f"Unknown disposition for {plate['page_id']}: {plate['disposition']}")
            plates[plate['page_id']] = dict(plate, batch=batch['batch'])
    return data, plates


def rendered_inputs(page):
    paths = (f'reader/{page}.html', f'reader/visuals/{page}.svg',
             'reader/edition.css', 'reader/library.css', 'reader/search.js')
    return {path: digest(FOUND / path) for path in paths}


def queue_rows():
    return rows(QUEUE) + (rows(REPAIR_QUEUE) if REPAIR_QUEUE.is_file() else [])


def builder_for(page):
    return next((f'scripts/{name}' for name, pages in BUILDERS.items() if page in pages), '')


def manifest(plates):
    candidates = {r['page_id']: r for r in rows(QUAL)}
    records = []
    for page, plate in sorted(plates.items()):
        original, revised = W2C / 'original' / f'{page}.svg', W2C / 'revised' / f'{page}.svg'
        active = FOUND / 'reader/visuals' / f'{page}.svg'
        record = dict(
            page_id=page, batch=plate['batch'], disposition=plate['disposition'],
            predecessor=f'original/{page}.svg', predecessor_sha256=digest(original),
        )
        if plate['disposition'] == 'PROVISIONAL_EDITORIAL_CANDIDATE':
            record.update(revised=f'revised/{page}.svg', revised_sha256=digest(revised),
                          active_reader_sha256=digest(active))
        if plate.get('intermediate_commit'):
            intermediate = f'intermediate/{page}.svg'
            record.update(intermediate=intermediate, intermediate_commit=plate['intermediate_commit'],
                          intermediate_sha256=digest(W2C / intermediate))
        a04 = candidates.get(page)
        if a04 and (a04['disposition'] == 'RECONSTRUCTION_REQUIRED' or plate.get('supersession_basis')):
            record['supersedes_a04_candidate_sha256'] = a04['candidate_sha256']
            if plate.get('supersession_basis'):
                record['supersession_basis'] = plate['supersession_basis']
        record.update(builder=builder_for(page),
                      classification='Editable conceptual technical illustration; not an engineering, '
                                     'clinical or certified diagram',
                      publication='HOLD')
        records.append(record)
    return json.dumps(records, indent=2) + '\n'


def register(plates, manifest_text):
    custody = {r['page_id']: r for r in json.loads(manifest_text)}
    out = StringIO()
    writer = csv.DictWriter(out, fieldnames=REGISTER_FIELDS, lineterminator='\n')
    writer.writeheader()
    for item in queue_rows():
        page = item['page_id']
        plate, record = plates.get(page), custody.get(page, {})
        writer.writerow(dict(
            page_id=page, asset_id=item['asset_id'], priority=item['priority'], origin=item['origin'],
            review_family=item['review_family'],
            w2c_status=plate['disposition'] if plate else 'QUEUED',
            batch=plate['batch'] if plate else '',
            predecessor_sha256=record.get('predecessor_sha256', ''),
            revised_sha256=record.get('revised_sha256', ''),
            physical_relationship=plate['physical_relationship'] if plate else '',
            source_basis=plate['source_basis'] if plate else item['sources'],
            geometry_validation=plate['geometry_validation'] if plate else '',
            inspection=plate['inspection'] if plate else '',
            card_changes=plate.get('card_changes', '') if plate else '',
            remaining_dependencies=plate['remaining_dependencies'] if plate else item['required_change'],
            specialist=item['specialist'], release='HOLD',
        ))
    return out.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    _, plates = ledger_plates()
    queue = queue_rows()
    queue_pages = {r['page_id'] for r in queue}
    if len(queue_pages) != len(queue):
        raise SystemExit('A page appears in both the A04 queue and the W2C repair queue')
    stray = sorted(set(plates) - queue_pages)
    if stray:
        raise SystemExit(f'Ledger plates outside the Wave 2C queue: {stray}')
    manifest_text = manifest(plates)
    register_text = register(plates, manifest_text)
    targets = {W2C / 'MANIFEST.json': manifest_text, AUDIT / 'W2C_PRODUCTION_REGISTER.csv': register_text}
    if args.write:
        for path, text in targets.items():
            path.write_text(text, encoding='utf-8')
    if args.check:
        for path, text in targets.items():
            if not path.is_file() or path.read_text(encoding='utf-8') != text:
                raise SystemExit(f'{path.relative_to(ROOT)} is stale; run scripts/w2c_register.py --write')
    done = sum(p['disposition'] == 'PROVISIONAL_EDITORIAL_CANDIDATE' for p in plates.values())
    print(f'{len(queue_pages)} queue items: {done} provisional candidates, '
          f'{len(plates) - done} held or rejected, {len(queue_pages) - len(plates)} queued')


if __name__ == '__main__':
    main()
