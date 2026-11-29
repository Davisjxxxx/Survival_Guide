"""Persistent work reservations over the W2C register.

next previews a group. reserve PAGE... --basis SECTION --group MECHANISM claims
source-reviewed work. Each reservation survives restart. record PAGE... --state
STATE --basis REASON records a failure, correction request or dependency.
Use queued to reopen. checkpoint verifies register, artwork and batch receipts
before accepting finished reservations and atomically saving the current report.
All commands run from the existing production worktree.
"""
import argparse
from collections import Counter
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

from w2c_register import AUDIT, FOUND, ROOT, digest, queue_rows, rows

JOURNAL = AUDIT / 'W2C_WORK_EVENTS.json'
REPORT = AUDIT / 'W2C_COMPLETION.json'
STATES = {'PROVISIONAL_EDITORIAL_CANDIDATE': 'completed_editorial_candidate',
          'HELD_SPECIALIST_INPUT': 'specialist_blocked', 'HELD_SOURCE_GAP': 'source_blocked',
          'HELD_AUTHENTIC_EVIDENCE': 'external_asset_blocked',
          'REJECTED_RETAIN_PREDECESSOR': 'validation_failed', 'QUEUED': 'queued'}
BLOCKERS = {'source_blocked', 'specialist_blocked', 'external_asset_blocked', 'validation_failed'}


def save(path, value):
    with NamedTemporaryFile(mode='w', dir=path.parent, delete=False) as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(stream.name, path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['next', 'reserve', 'record', 'report', 'checkpoint'])
    parser.add_argument('pages', nargs='*')
    parser.add_argument('--group', default='')
    parser.add_argument('--basis', default='')
    parser.add_argument('--state', choices=sorted(BLOCKERS | {'queued'}))
    args = parser.parse_args()
    gitdir = subprocess.check_output(['git', 'rev-parse', '--absolute-git-dir'], cwd=ROOT, text=True).strip()
    with (Path(gitdir) / 'w2c-controller.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        run(args)


def run(args):
    register = rows(AUDIT / 'W2C_PRODUCTION_REGISTER.csv')
    queue = {r['page_id']: r for r in queue_rows()}
    if len(register) != len(queue) or {r['page_id'] for r in register} != queue.keys():
        raise SystemExit('Queue and production register disagree')
    events = json.loads(JOURNAL.read_text()) if JOURNAL.exists() else []
    latest = {e['page']: e for e in events}
    tasks = {}
    for r in register:
        pid = r['page_id']
        event = latest.get(pid, {})
        state = event.get('state', STATES[r['w2c_status']])
        tasks[pid] = dict(state=state, priority=r['priority'], group=event.get('group') or r['review_family'],
                          mechanism=queue[pid]['mechanism'], source_dependencies=queue[pid]['sources'],
                          source_basis=event.get('basis') or r['source_basis'], batch=r['batch'],
                          reviewer=r['specialist'], dependencies=r['remaining_dependencies'],
                          predecessor_sha256=r['predecessor_sha256'] or digest(FOUND / f'reader/visuals/{pid}.svg'),
                          revised_sha256=r['revised_sha256'])
    if args.action == 'next':
        pending = sorted((k for k,v in tasks.items() if v['state']=='queued' and v['source_dependencies']),
                         key=lambda k: (tasks[k]['priority'], k))
        if args.group:
            pending = [k for k in pending if args.group.lower() in
                       (tasks[k]['group']+' '+tasks[k]['mechanism']).lower()]
        if pending:
            first = tasks[pending[0]]
            for k in [k for k in pending if tasks[k]['group']==first['group']][:12]:
                print(k, tasks[k]['priority'], tasks[k]['mechanism'], tasks[k]['source_dependencies'])
        return
    if args.action in {'reserve', 'record'}:
        if not args.pages or len(set(args.pages)) != len(args.pages) or not args.basis.strip():
            raise SystemExit('Supply distinct page IDs and a verified source locator or correction in --basis')
        if args.action == 'reserve' and not args.group or args.action == 'record' and not args.state:
            raise SystemExit('reserve requires --group and record requires --state')
        states = {r['page_id']:r['w2c_status'] for r in register}
        for pid in args.pages:
            if pid not in tasks or tasks[pid]['state'] == 'completed_editorial_candidate':
                raise SystemExit(f'{pid} unavailable')
            if args.action == 'reserve' and (states[pid] != 'QUEUED' or tasks[pid]['state'] != 'queued'):
                raise SystemExit(f'{pid} unavailable')
            events.append(dict(page=pid, state='in_progress' if args.action=='reserve' else args.state,
                               group=args.group or tasks[pid]['group'], basis=args.basis))
        save(JOURNAL, events)
        return
    if args.action == 'checkpoint':
        for script in ('check_w2c.py', 'test_foundation_controls.py', 'test_grid_down_adversarial.py',
                       'check_foundations.py', 'check_a04.py', 'check_rt01.py'):
            subprocess.run([sys.executable, str(ROOT / 'scripts' / script)], check=True)
        for r in register:
            pid = r['page_id']
            if r['w2c_status'] != 'QUEUED' and pid in latest:
                tasks[pid].update(state=STATES[r['w2c_status']], source_basis=r['source_basis'])
                if latest[pid]['state'] != tasks[pid]['state']:
                    events.append(dict(page=pid, state=tasks[pid]['state'], group=tasks[pid]['group'], basis=r['source_basis']))
        save(JOURNAL, events)
    counts = dict(sorted(Counter(t['state'] for t in tasks.values()).items()))
    report = dict(publication='HOLD', register_sha256=digest(AUDIT / 'W2C_PRODUCTION_REGISTER.csv'),
                  counts=counts, tasks=tasks)
    if args.action == 'checkpoint':
        save(REPORT, report)
        print(counts)
    else:
        print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
