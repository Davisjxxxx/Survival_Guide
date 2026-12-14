# Medical continuity workstream: deferred workstation tasks and continuation checkpoint

Date: 2026-12-13
Status: DRAFT — NOT APPROVED FOR FIELD USE.
PR: https://github.com/Davisjxxxx/Survival_Guide/pull/14
Branch: `review/medical-continuity-20261213`
Verified generated-output and atlas checkpoint: `ccc2372b963f9197a29d391d4c81db5d2d1bf345`

**Owner instruction: continue remotely until CLI is genuinely required. This document is a deferred local-stage reference, not a request to transfer outstanding evidence research to the owner.** It supersedes the earlier 34-card handoff. Publication and clinical approval remain blocked.

## Completed remote work

- All 120 condition groups have initial coverage through 110 draft cards. Condition groups may encompass several diagnoses; the inventory is not exhaustive.
- 149 card source records; 34 resource atlas entries linked to 68 distinct cards with 76 atlas source records (overlap with card sources; do not add counts as unique references).
- 378 of 1,080 condition-pathway slots are linked to preliminary card evidence. 702 remain UNSEARCHED, and all 1,080 remain OPEN. Card linkage is not an independent pathway search, claim-by-claim verification, or qualified approval.
- Every card records the lowest supported useful-action tier, boundary of care, missing-supply plan and review priority. T1: 65; T2: 3; T3: 25; T4: 17. Recognition, prevention or referral alone may be the useful action. Tier does not establish a cure, complete treatment or availability in the field.
- Review priorities: 55 critical, 51 high, 4 standard. Priority is editorial safety-review order, not a patient triage score.
- 12 targeted claim revisions across nine cards recorded in [priority claim revision log](priority_claim_revision_log.json).
- 144 visual coverage units (110 cards and 34 resource entries), all blocked pending approved scene-level evidence and authentic, qualified visual production. 21 tailored safety-critical briefs. No images or qualified approvals.
- All 55 structural tests passed (24 existing plus 31 visual guard tests) in JavaScript against the canonical repository inputs. The seven generated outputs were regenerated and read back byte-for-byte from GitHub. The build, test, check and release-rejection command branches were also exercised with an in-memory filesystem simulation. Actual Node execution on the full checkout, browser interaction, print layout and image QA remain unverified.
- Life-safety imagery standard 1.0.0 is bound in the verbatim owner directive OD-2026-12-13-MED-VIS, root agent startup, publication standard, visual standard and medical research standards. Draft-only visual guard blocks mock media, stale claims, downgraded required visual classes and invented approval states. The guard cannot verify image pixels or credentials, and does not replace the separate parent production gate.
- 16 targeted official-source claim screens and six field revisions to MC13 and MC55 were recorded in the visual evidence ledger, including current CDC tick removal guidance and 2025 AHA/AAP infant/child obstruction and CPR distinctions. These remain draft claims subject to qualified review.
- The medical review branch is isolated from the existing reader and publication baseline.

## Artifact map

- [Candidate cards](candidate_cards.json)
- [Condition and pathway register](condition_pathway_register.json)
- [Resource-first atlas JSON](resource_atlas.json) / [Markdown atlas](RESOURCE_FIRST_MEDICAL_ATLAS.md)
- [All-age pathway requirements](ALL_AGE_MEDICAL_PATHWAY_REVIEW.md)
- [Regional disease inventory](REGIONAL_DISEASE_AND_NATURAL_REMEDY_INDEX.md)
- [Essential treatment continuity](MEDICAL_CONTINUITY_AND_RECONSTRUCTION.md)
- [Life-safety visual standard](../../publication/LIFE_SAFETY_VISUAL_STANDARD.md), [coverage plan](life_safety_visual_plan.json), [source-linked claim screens](visual_claim_evidence_20261213.json), [draft guard](visual_guard.cjs)
- [Builder](build_review.cjs)
- [Offline HTML reader](review/medical_review.html) / [Markdown manuscript](review/medical_review.md)
- [Visual register](review/visual_production_register.csv) / [Life-safety visual register](review/life_safety_visual_register.csv) / [Visual guard report](review/visual_guard_report.json) / [Pathway queue](review/pathway_review_queue.csv) / [Validation report](review/validation_report.json)

## Remaining remote research (no owner CLI requirement)

1. Continue the independent nine-pathway searches, recording both positive and negative findings, exact indications, preparations, relevant human evidence, regional availability and exclusions. Do not close a slot simply because its card exists.
2. Prioritize the 55 critical cards and child/infant safety, especially emergency recognition, dehydration, respiratory distress, fever in young infants, poisoning, diabetes and infant feeding. Verify quantitative claims and preparation-specific limits against authoritative sources. Preserve actual local species restrictions, seasonality, lookalikes, contamination and sustainability. No wild resource is an approved harvesting or dosing instruction.
3. Preserve separate distinctions between symptom relief, disease treatment, nutrition, prevention, stabilization and historical pharmaceutical reconstruction. Never imply a raw biological source can replace a regulated product. Require qualified review and avoid unsafe improvised manufacturing or medicinal dosing.
4. Maintain the canonical JSON, synchronized pathway links and atlas. Run the draft tests, regenerate, commit and read back all artifacts at each checkpoint. Do not fabricate completed reviews or move unresolved evidence to the owner.

## Actual local-workstation dependency

Remote GitHub connector edits and read-back succeed. An attempt to use Git from the isolated execution environment failed because it could not resolve github.com. Thus the exact remote checkout, full Node command wrapper, actual browser and integrated print rendering, local publication QA and the registered ComfyUI/backend image pipeline have not been verified here. These are specific workstation-dependent tasks; the remaining research does not require that workstation.

The parent publication branch's owner directives and visual standard remain authoritative: authentic photographic evidence is preferred, actual clinical and botanical identification images require verified provenance, and the registered local pipeline governs any permitted original photorealistic production. OD-2026-12-06-B prohibits chapter reconstruction, batch image production and merging before the owner gate. Do not bypass that gate. No medical image generation, chapter integration or publication is authorized by this draft alone. Qualified clinical, pharmacy, pediatric, nutrition and botanical review as applicable is a separate human requirement, not a CLI capability.

## Deferred local-stage verification commands

Use these only when the local verification stage is reached. Preserve unrelated work. Inspect the branch and worktree; do not reset, discard changes or merge. If the proposed worktree path exists, use an unused path.

```sh
git status --short
git remote -v
git fetch origin refs/heads/review/medical-continuity-20261213
git log -1 --format='%H %s' FETCH_HEAD
git worktree add --detach ../Survival_Guide-medical-review FETCH_HEAD
cd ../Survival_Guide-medical-review
node project/research/medical-continuity/build_review.cjs --test
node project/research/medical-continuity/build_review.cjs --check
node project/research/medical-continuity/visual_guard.cjs --check
```

Node 18+; no npm dependencies. Verify the live reader's filtering, navigation, keyboard use, offline behavior, mobile and desktop layout, and print proof. A structural pass does not establish medical safety. Visual generation and chapter reconstruction remain gated; no paid service or acceptance claim. Reassess completeness against evidence and field needs, not an arbitrary page count.
