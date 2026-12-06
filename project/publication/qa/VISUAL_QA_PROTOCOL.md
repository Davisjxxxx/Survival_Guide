# Visual QA protocol 2.0.0

**Authority** · [OD-2026-12-06-A](../OWNER_DIRECTIVES.md) (Visual Production Corrective Action). Replaces 1.0.0 binary Q1–Q9 checklist, which failed when reviewers rationalized equipment, physics, and styling defects as non-blocking watch items.

## Independence and visual reasoning discipline

- The reviewer did not produce the candidate, write its prompts, or select it (`reviewer_id != producer_id`; enforced by `pipeline/gate.py`).
- Inspect the candidate at **full native resolution** plus **1:1 zoomed crops** of every mechanical contact surface, fastener, liquid boundary, container geometry, and hand/digit.
- Use the strongest available visual reasoning capability for independent review.
- **Mandatory disclaimer:** Automated visual reasoning is an editorial screening discipline—it is **never** specialist verification or proof of physical feasibility.
- Cryptographic hashes, file format, resolution, OCR clearance, SIFT clearance, and unit test completion are engineering preconditions only and **never** establish visual or instructional quality.

## Non-compensatory 8-criterion rubric (0–5 integer scale)

Every criterion must receive an integer score from `0` to `5` supported by specific pixel-level written evidence. **A high aggregate score cannot compensate for any single failed minimum.** Never downgrade a failed requirement into a "non-blocking watch item."

| Criterion key | Display name | Minimum score | Fail triggers (non-exhaustive) |
|---|---|---:|---|
| `photographic_authenticity` | Photographic authenticity | 4 | CGI/illustration look, plastic skin, synthetic HDR, excessive bokeh blur, mismatched lighting or inconsistent sleeves/arms |
| `equipment_authenticity` | Equipment authenticity | 5 | Artificially constructed birchbark containers, impossible geometry, fused/ambiguous handles, corroded/galvanized-looking containers, ambiguous cloth fasteners |
| `physical_feasibility` | Physical feasibility | 5 | Unsupported or floating cloth, levitating containers, water bypassing cloth, contradictory fluid opacity, malformed hands/fingers, mechanically unverified clamping |
| `procedural_accuracy` | Procedural accuracy | 5 | Technique cannot be safely/practically reproduced as shown, missing perimeter cloth support, raw-water hygiene errors, contradiction of CDC guidance |
| `instructional_clarity` | Instructional clarity | 5 | Action, containers, cloth attachment, pouring stream, or retained debris are unclear without embedded text/arrows |
| `wilderness_practicality` | Wilderness practicality | 4 | Decorative survival aesthetics, unnecessary bushcraft props, dramatic staging, impractical attire or bystanders |
| `composition_and_legibility` | Composition and legibility | 4 | Distracting background elements, poor framing of containers or pouring action, illegible at planned print scale or grayscale |
| `publication_readiness` | Publication readiness | 4 | Embedded text/watermarks, unresolved defects, below print-scale quality, or inferior to the four retained original survival guide references |

## Mandatory admission conditions

All of the following must hold simultaneously (`pipeline/gate.py` enforces every machine-checkable field):

1. Every one of the 8 minimum scores is met (`score >= min_score`) with non-empty pixel-grounded written evidence.
2. `unresolved_critical_defects` is an empty list (`[]`).
3. `full_resolution_inspected` is `true` (with inspected crop regions recorded).
4. `specialist_verification_disclaimer` is `true` (explicitly stating automated visual reasoning does not constitute specialist verification or proof of physical feasibility).
5. `overall` is `"PASS"` (contradicting any failed criterion or non-empty critical defect list fails the gate).
6. Explicit owner approval (`owner_approval_status == "APPROVED"`) is recorded before any asset enters a publication baseline or chapter build; prior to owner approval, a passing candidate stops at `AWAITING_OWNER_APPROVAL` and a failing candidate is `FAIL` / `VISUAL_CORRECTIVE_ACTION_AWAITING_OWNER_ACCEPTANCE`.
