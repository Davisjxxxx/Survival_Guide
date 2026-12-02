"""Persistent work reservations over the W2C register.

next previews a group. reserve PAGE... --basis SECTION --group MECHANISM claims
source-reviewed work. Each reservation survives restart. record PAGE... --state
STATE --basis REASON records a failure, correction request or dependency.
Use queued to reopen or reviewed to attest a rendered revision after inspection. checkpoint verifies register, artwork and batch receipts
before accepting finished reservations and atomically saving the current report.
All commands run from the existing production worktree.
"""

import argparse
from collections import Counter, defaultdict
import csv
import fcntl
import json
import os
import re
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

from build_foundations import load_evidence
from w2c_register import AUDIT, FOUND, ROOT, digest, queue_rows, rendered_inputs, rows

JOURNAL = AUDIT / "W2C_WORK_EVENTS.json"
REPORT = AUDIT / "W2C_COMPLETION.json"
STATES = {
    "PROVISIONAL_EDITORIAL_CANDIDATE": "completed_editorial_candidate",
    "HELD_SPECIALIST_INPUT": "specialist_blocked",
    "HELD_SOURCE_GAP": "source_blocked",
    "HELD_AUTHENTIC_EVIDENCE": "external_asset_blocked",
    "REJECTED_RETAIN_PREDECESSOR": "validation_failed",
    "QUEUED": "queued",
}
BLOCKERS = {
    "source_blocked",
    "specialist_blocked",
    "external_asset_blocked",
    "validation_failed",
}


def save(path, value):
    with NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as stream:
        json.dump(value, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(stream.name, path)


def inspection_inputs(page, batch):
    receipt = FOUND / "visual/w2c_technical/qa" / (batch + "-VISUAL-QA.json")
    return {
        **rendered_inputs(page),
        receipt.relative_to(FOUND).as_posix(): digest(receipt),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "action",
        choices=["next", "reserve", "record", "resume", "report", "checkpoint"],
    )
    parser.add_argument("pages", nargs="*")
    parser.add_argument("--group", default="")
    parser.add_argument("--basis", default="")
    parser.add_argument("--state", choices=sorted(BLOCKERS | {"queued", "reviewed"}))
    args = parser.parse_args()
    gitdir = subprocess.check_output(
        ["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT, text=True
    ).strip()
    with (Path(gitdir) / "w2c-controller.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        recovery = Path(gitdir) / "w2c-checkpoint-recovery.json"
        if recovery.exists():
            # An interrupted package refresh has not validated the candidate.
            previous = json.loads(recovery.read_text())
            save(REPORT, previous["report"])
            save(JOURNAL, previous["events"])
            recovery.unlink()
            print(
                "Recovered pre-checkpoint state. Re-run checkpoint after correcting any failed check.",
                file=sys.stderr,
            )
        run(args, recovery)


def run(args, recovery):
    register = rows(AUDIT / "W2C_PRODUCTION_REGISTER.csv")
    queue = {r["page_id"]: r for r in queue_rows()}
    if len(register) != len(queue) or {r["page_id"] for r in register} != queue.keys():
        raise SystemExit("Queue and production register disagree")
    packaged = json.loads(REPORT.read_text())["tasks"]
    sources, claims = load_evidence()
    reader_cards = {
        c["id"]: c
        for c in json.loads((FOUND / "reader/page-manifest.json").read_text())
    }
    assessments = defaultdict(list)
    with (FOUND / "evidence/assessments.tsv").open(newline="") as stream:
        for item in csv.DictReader(stream, delimiter="\t"):
            assessments[item["claim_id"]].append(item)
    events = json.loads(JOURNAL.read_text()) if JOURNAL.exists() else []
    latest = {e["page"]: e for e in events}
    tasks = {}
    for r in register:
        pid = r["page_id"]
        event = latest.get(pid, {})
        state = event.get("state", STATES[r["w2c_status"]])
        cited = dict.fromkeys(
            claim
            for group in queue[pid]["sources"].split("|")
            for claim in re.findall(
                r"\b[A-Z]{1,3}[0-9]{0,3}\b", group.partition("§")[0]
            )
            if claim in assessments
        )
        card = reader_cards[pid]
        statements = [*card["action"], card["verify"], card["stop"]]
        if "failure" in card:
            statements.append(card["failure"])
        reader_refs = sorted(
            {ref for item in statements for ref in item["claims"]} - {"ED"}
        )
        cited.update(dict.fromkeys(reader_refs))
        findings = [
            a["assessment_id"]
            for c in cited
            for a in assessments[c]
            if (a["pages"] == "*" or pid in a["pages"].split())
            and a["status"].startswith(
                ("Open:", "Not re-verified", "Partial", "Reopened:")
            )
        ]
        if (
            state == "completed_editorial_candidate"
            and packaged.get(pid, {}).get("revised_sha256") != r["revised_sha256"]
        ):
            state = "review_required"
        tasks[pid] = dict(
            source_findings=findings,
            state=state,
            priority=r["priority"],
            group=event.get("group") or r["review_family"],
            mechanism=queue[pid]["mechanism"],
            source_dependencies=queue[pid]["sources"],
            reader_claim_ids=reader_refs,
            source_basis=event.get("basis") or r["source_basis"],
            batch=r["batch"],
            reviewer=r["specialist"],
            dependencies=r["remaining_dependencies"],
            predecessor_sha256=r["predecessor_sha256"]
            or digest(FOUND / f"reader/visuals/{pid}.svg"),
            revised_sha256=r["revised_sha256"],
        )
        held_original = FOUND / "visual/w2c_context/held_predecessors" / f"{pid}.svg"
        if held_original.exists() and not r["revised_sha256"]:
            tasks[pid]["predecessor_sha256"] = digest(held_original)
            tasks[pid]["current_brief_sha256"] = digest(
                FOUND / f"reader/visuals/{pid}.svg"
            )
            tasks[pid]["preserved_brief"] = held_original.relative_to(FOUND).as_posix()
        previous = packaged.get(pid, {}).get("inspection_inputs")
        if previous:
            tasks[pid]["inspection_inputs"] = previous
            if (
                state == "completed_editorial_candidate"
                and previous != inspection_inputs(pid, r["batch"])
            ):
                tasks[pid]["state"] = "review_required"
    if args.action == "resume":
        for pid, task in tasks.items():
            if task["state"] in {
                "in_progress",
                "reviewed",
                "validation_failed",
                "review_required",
            }:
                print(pid, task["state"], task["group"], task["source_basis"])
        return
    if args.action == "next":
        pending = sorted(
            (
                k
                for k, v in tasks.items()
                if v["state"] == "queued" and v["source_dependencies"]
            ),
            key=lambda k: (tasks[k]["priority"], bool(tasks[k]["source_findings"]), k),
        )
        if args.group:
            pending = [
                k
                for k in pending
                if args.group.lower()
                in (tasks[k]["group"] + " " + tasks[k]["mechanism"]).lower()
            ]
        if pending:
            first = tasks[pending[0]]
            terms = set(re.findall(r"[a-z]{4,}", first["mechanism"].lower()))
            related = [
                k
                for k in pending
                if tasks[k]["group"] == first["group"]
                and tasks[k]["priority"] == first["priority"]
            ]
            related.sort(
                key=lambda k: (
                    bool(tasks[k]["source_findings"]),
                    -len(
                        terms.intersection(
                            re.findall(r"[a-z]{4,}", tasks[k]["mechanism"].lower())
                        )
                    ),
                )
            )
            for k in related[:12]:
                print(
                    k,
                    tasks[k]["priority"],
                    tasks[k]["mechanism"],
                    tasks[k]["source_dependencies"],
                )
        return
    if args.action in {"reserve", "record"}:
        if (
            not args.pages
            or len(set(args.pages)) != len(args.pages)
            or not args.basis.strip()
        ):
            raise SystemExit(
                "Supply distinct page IDs and a verified source locator or correction in --basis"
            )
        if (
            args.action == "reserve"
            and not args.group
            or args.action == "record"
            and not args.state
        ):
            raise SystemExit("reserve requires --group and record requires --state")
        states = {r["page_id"]: r["w2c_status"] for r in register}
        for pid in args.pages:
            if (
                pid not in tasks
                or (
                    tasks[pid]["state"] == "completed_editorial_candidate"
                    and not (args.action == "record" and args.state == "reviewed")
                )
            ):
                raise SystemExit(f"{pid} unavailable")
            if args.action == "reserve" and (
                states[pid] != "QUEUED" or tasks[pid]["state"] != "queued"
            ):
                raise SystemExit(f"{pid} unavailable")
            if args.state == "reviewed" and (
                not tasks[pid]["revised_sha256"]
                or states[pid] != "PROVISIONAL_EDITORIAL_CANDIDATE"
            ):
                raise SystemExit(f"{pid} has no integrated candidate")
            if args.state == "reviewed":
                qa = (
                    FOUND
                    / "visual/w2c_technical/qa"
                    / (tasks[pid]["batch"] + "-VISUAL-QA.json")
                )
                if json.loads(qa.read_text()).get("rendered_inputs", {}).get(
                    pid
                ) != rendered_inputs(pid):
                    raise SystemExit(
                        f"{pid}: render and inspect the current page before recording review"
                    )
            events.append(
                dict(
                    page=pid,
                    state="in_progress" if args.action == "reserve" else args.state,
                    group=args.group or tasks[pid]["group"],
                    basis=args.basis,
                    reviewed_sha256=tasks[pid]["revised_sha256"]
                    if args.state == "reviewed"
                    else None,
                    **(
                        {
                            "inspection_inputs": inspection_inputs(
                                pid, tasks[pid]["batch"]
                            )
                        }
                        if args.state == "reviewed"
                        else {}
                    ),
                    **(
                        {"failed_revision_sha256": tasks[pid]["revised_sha256"]}
                        if args.state == "validation_failed"
                        else {}
                    ),
                )
            )
        save(JOURNAL, events)
        return
    if args.action == "checkpoint":
        missing = [p for p, t in tasks.items() if t["state"] == "review_required"]
        if missing:
            raise SystemExit(
                f"Changed revisions require a fresh rendered inspection: {missing}"
            )
        revised = []
        for row in register:
            pid = row["page_id"]
            if (
                pid not in latest
                or row["w2c_status"] != "PROVISIONAL_EDITORIAL_CANDIDATE"
            ):
                continue
            if tasks[pid]["state"] == "completed_editorial_candidate":
                continue
            if (
                latest[pid]["state"] != "reviewed"
                or latest[pid].get("reviewed_sha256") != row["revised_sha256"]
                or latest[pid].get("inspection_inputs")
                != inspection_inputs(pid, row["batch"])
                or "pending" in row["inspection"].lower()
            ):
                raise SystemExit(
                    f"{pid}: record rendered inspection of this revision before checkpoint"
                )
            revised.append(str(FOUND / "visual/w2c_technical/revised" / (pid + ".svg")))
            tasks[pid]["inspection_inputs"] = latest[pid]["inspection_inputs"]
        if revised:
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/w2c_label_audit.py"), *revised],
                check=True,
            )
        for script in (
            "check_w2c.py",
            "test_foundation_controls.py",
            "test_grid_down_adversarial.py",
            "test_m8_safety_controls.py",
            "test_m22_safety_controls.py",
            "check_a04.py",
            "check_rt01.py",
            "w2c_specialist_packets.py",
        ):
            subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)
        for r in register:
            pid = r["page_id"]
            if r["w2c_status"] != "QUEUED" and pid in latest:
                tasks[pid].update(
                    state=STATES[r["w2c_status"]], source_basis=r["source_basis"]
                )
                if latest[pid]["state"] != tasks[pid]["state"]:
                    events.append(
                        dict(
                            page=pid,
                            state=tasks[pid]["state"],
                            group=tasks[pid]["group"],
                            basis=r["source_basis"],
                        )
                    )
    counts = dict(sorted(Counter(t["state"] for t in tasks.values()).items()))
    report = dict(
        publication="HOLD",
        register_sha256=digest(AUDIT / "W2C_PRODUCTION_REGISTER.csv"),
        counts=counts,
        tasks=tasks,
        reader_evidence={
            ref: {
                "source_id": claims[ref]["source"],
                "section": claims[ref]["locator"],
                "conditions": claims[ref]["conditions"],
                "limitations": claims[ref]["limitations"],
                "url": sources[claims[ref]["source"]]["url"],
                "revision": sources[claims[ref]["source"]]["revision"],
            }
            for ref in sorted(
                {ref for task in tasks.values() for ref in task["reader_claim_ids"]}
            )
        },
        remaining_by_priority=dict(
            Counter(
                t["priority"]
                for t in tasks.values()
                if t["state"] != "completed_editorial_candidate"
            )
        ),
        specialist_holds=rows(FOUND / "audit/a03/SPECIALIST_REVIEW_REGISTER.csv"),
        photography_requirements=dict(
            Counter(
                r["status"]
                for r in rows(
                    FOUND / "visual/DIAGNOSTIC_PHOTOGRAPHY_ACQUISITION_REGISTER.csv"
                )
            )
        ),
        realistic_briefs=dict(
            Counter(
                r["a04_status"]
                for r in rows(
                    FOUND / "audit/a04/REALISTIC_ILLUSTRATION_QUALIFICATION.csv"
                )
            )
        ),
    )
    if args.action == "checkpoint":
        save(
            recovery,
            dict(
                events=json.loads(JOURNAL.read_text()),
                report=json.loads(REPORT.read_text()),
            ),
        )
        save(JOURNAL, events)
        save(REPORT, report)
        # The core archive embeds both JSON files, so package the final state.
        subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts/check_foundations.py"),
                "--write-package",
            ],
            check=True,
        )
        recovery.unlink()
        print(counts)
    else:
        print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
