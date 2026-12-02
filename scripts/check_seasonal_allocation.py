#!/usr/bin/env python3
"""Read-only preflight for the prepared seasonal setup kit.

This checks the exact M22 baseline before setup metadata is installed. It accepts
the recorded original staged checkout or a clean checkout of the approved common
checkpoint. It never stages, commits, copies, builds, rewrites, uploads, fetches,
or modifies repository files. Later metadata or editorial commits need a
separate working-change review; this preflight does not accept descendants.
"""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

def sha(data):
    return hashlib.sha256(data).hexdigest()

def load(path):
    return json.loads(path.read_text(encoding='utf-8'))

def git_read(source, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_NO_LAZY_FETCH='1')
    return subprocess.check_output(['git','--no-optional-locks',*args],cwd=source,env=env)

def safe_path(root, relative):
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError('Path is outside repository: ' + relative)
    return path

def verify_model(ownership, editions, references):
    errors = []
    rows = ownership['pages']
    ids = [x['page_id'] for x in rows]
    known = set(ids)
    if len(ids) != len(known):
        errors.append('Duplicate page IDs in ownership data.')
    if len(ids) != ownership['expected_page_count']:
        errors.append('Ownership page count does not match expected count.')
    valid = {'shared_core','winter','three_season','decision'}
    for row in rows:
        pid, cls = row['page_id'], row['primary_class']
        if cls not in valid:
            errors.append('Unknown primary class: ' + pid)
        expected_owner = {'shared_core':'three_season_shared_core','winter':'winter','three_season':'three_season','decision':'unassigned_owner_decision'}.get(cls)
        if row['proposed_editing_owner'] != expected_owner:
            errors.append('Owner does not match the agreed workstream: ' + pid)
        if row.get('winter_preparation') and cls != 'three_season':
            errors.append('Winter preparation must be Three-Season-owned: ' + pid)
    if known != set(references):
        errors.append('Dependency graph does not cover the same page IDs.')
    for edition, data in editions.items():
        members = data['page_ids']
        selected = set(members)
        if len(members) != len(selected):
            errors.append('Duplicate edition page: ' + edition)
        if data['expected_page_count'] != len(selected):
            errors.append('Edition count mismatch: ' + edition)
        if not selected <= known:
            errors.append('Unknown page in edition: ' + edition)
        for row in rows:
            pid, cls = row['page_id'], row['primary_class']
            required = cls in ('shared_core','decision',edition)
            if edition == 'three_season' and (row.get('winter_preparation') or row.get('three_season_preparation_inclusion')):
                required = True
            if edition in row.get('required_supplemental_editions',[]):
                required = True
            if required and pid not in selected:
                errors.append('Required whole page omitted: '+edition+' / '+pid)
        for pid in selected:
            for target in references.get(pid,[]):
                if target not in selected:
                    errors.append('Unresolved edition dependency: '+edition+' / '+pid+' -> '+target)
    if set().union(*(set(x['page_ids']) for x in editions.values())) != known:
        errors.append('At least one page is absent from both edition plans.')
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,required=True,help='Existing complete M22 repository; read only.')
    parser.add_argument('--kit',type=Path,default=Path(__file__).resolve().parents[1],help='Prepared setup-kit root.')
    args = parser.parse_args()
    source, kit = args.source.resolve(), args.kit.resolve()
    baseline = load(kit/'project/seasonal/baseline.json')
    ownership = load(kit/'project/seasonal/page-ownership.json')
    references = load(kit/'project/seasonal/page-dependencies.json')['dependencies']
    editions = {e:load(kit/'editions'/e.replace('_','-')/'manifest.json') for e in ('three_season','winter')}
    errors = verify_model(ownership,editions,references)
    common = baseline.get('approved_common_commit')
    common_valid = isinstance(common,str) and re.fullmatch(r'[0-9a-f]{40}',common) is not None
    if not common_valid:
        errors.append('Approved common checkpoint must be recorded as a full commit SHA.')
    for edition, data in editions.items():
        if data.get('common_commit') != common:
            errors.append('Edition common checkpoint does not match the baseline: '+edition)
    git_state = 'UNVERIFIED'
    current = load(source/'foundations/reader/page-manifest.json')
    current_ids = {x['id'] for x in current}
    if current_ids != {x['page_id'] for x in ownership['pages']}:
        errors.append('Ownership does not cover the current manuscript page IDs exactly.')
    if any(x['publication'] != 'HOLD' for x in current):
        errors.append('Baseline publication hold changed.')
    block_hashes = {}
    for path in sorted((source/'foundations/manuscripts').glob('*.cards')):
        raw = path.read_bytes()
        hits = list(re.finditer(rb'(?m)^(Z\d{2}-[PR]\d{2,3}) \|',raw))
        for index, hit in enumerate(hits):
            pid = hit[1].decode()
            if pid in block_hashes:
                errors.append('Duplicate manuscript block: ' + pid)
            block_hashes[pid] = sha(raw[hit.start():hits[index+1].start() if index+1<len(hits) else len(raw)])
    for row in ownership['pages']:
        pid = row['page_id']
        if block_hashes.get(pid) != row['baseline_manuscript_block_sha256']:
            errors.append('Manuscript block differs from M22: '+pid)
    checked_files = 0
    for row in baseline['file_checks']:
        path = safe_path(source,row['path'])
        if not path.is_file() or sha(path.read_bytes()) != row['sha256']:
            errors.append('Baseline file missing or changed: '+row['path'])
        checked_files += 1
    if (source/'.git').exists():
        if common_valid:
            resolved = git_read(source,'rev-parse','--verify',common+'^{commit}').decode().strip()
            checkpoint_tree = git_read(source,'rev-parse',common+'^{tree}').decode().strip()
            checkpoint_parents = git_read(source,'rev-list','--parents','-n','1',common).decode().split()
            if resolved != common:
                errors.append('Approved common checkpoint does not resolve to the recorded commit.')
            if checkpoint_tree != baseline['expected_staged_tree']:
                errors.append('Approved common checkpoint tree differs from the exact M22 tree.')
            if checkpoint_parents != [common,baseline['parent_commit']]:
                errors.append('Approved common checkpoint does not have exactly the recorded sole parent.')
        head = git_read(source,'rev-parse','HEAD').decode().strip()
        status = git_read(source,'status','--porcelain=v1','-z')
        index = git_read(source,'ls-files','--stage','-z')
        if head == baseline['parent_commit']:
            git_state = 'ORIGINAL_STAGED_M22'
            if sha(status) != baseline['original_status_sha256']:
                errors.append('Original Git status differs from the recorded untouched staged baseline.')
        elif common_valid and head == common:
            git_state = 'CLEAN_M22_CHECKPOINT'
            if status:
                errors.append('Checkpoint checkout is not clean; run this preflight before installing setup metadata.')
        else:
            errors.append('Git HEAD is neither the recorded staged parent nor the exact approved common checkpoint; later commits are outside this preflight.')
        if sha(index) != baseline['original_index_listing_sha256']:
            errors.append('Git index differs from the recorded exact M22 index.')
    else:
        errors.append('Source is not a Git checkout; common history cannot be checked.')
    result = {'status':'FAIL' if errors else 'PASS','scope':'Read-only exact M22 preflight before setup metadata installation; no seasonal build, Git import or merge executed.','git_state':git_state,'approved_common_commit':common,'pages':len(current),'manuscript_blocks':len(block_hashes),'files_checked':checked_files,'primary_counts':dict(Counter(x['primary_class'] for x in ownership['pages'])),'edition_pages':{e:len(x['page_ids']) for e,x in editions.items()},'errors':errors}
    print(json.dumps(result,indent=2))
    return 1 if errors else 0

if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as exc:
        print(json.dumps({'status':'FAIL','error':str(exc)},indent=2))
        sys.exit(1)
