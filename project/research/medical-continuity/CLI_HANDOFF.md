# Medical continuity workstream: deferred workstation tasks and continuation checkpoint

Date: 2026-12-13
Status: DRAFT — NOT APPROVED FOR FIELD USE.
PR: https://github.com/Davisjxxxx/Survival_Guide/pull/14
Branch: `review/medical-continuity-20261213`
Verified generated-output checkpoint: `52e484f81abf10894e80280ffbee3e72e47caf4e`

**Owner instruction: continue remotely until CLI is genuinely required. This document is a deferred local-stage reference, not a request to transfer outstanding evidence research to the owner.** It supersedes the earlier 34-card handoff. Publication and clinical approval remain blocked.

## Completed remote work

- All 120 condition groups have initial coverage through 110 draft cards. Condition groups may encompass several diagnoses; the inventory is not exhaustive.
- 147 card source records; 34 resource atlas entries linked to 68 distinct cards with 75 atlas source records (overlap with card sources; do not add counts as unique references).
- 378 of 1,080 condition-pathway slots are linked to preliminary card evidence. 702 remain UNSEARCHED, and all 1,080 remain OPEN. Card linkage is not an independent pathway search, claim-by-claim verification, or qualified approval.
- Every card records the lowest supported useful-action tier, boundary of care, missing-supply plan and review priority. T1: 64; T2: 3; T3: 26; T4: 17. Recognition, prevention or referral alone may be the useful action. Tier does not establish a cure, complete treatment or availability in the field.
- Review priorities: 55 critical, 51 high, 4 standard. Priority is editorial safety-review order, not a patient triage score.
- 12 targeted claim revisions across nine cards recorded in [priority claim revision log](priority_claim_revision_log.json).
- 110 photographic/illustration briefs; zero accepted assets or qualified approvals.
- All 24 structural tests passed in the pure JavaScript builder. All five generated outputs were regenerated and matched their committed contents exactly. Tests cover all 120 condition IDs, resource screens, atlas references, HTML links, draft gate, and deterministic output. The full Node CLI, browser interaction, integrated print layout, and visual asset QA have not been executed on a checkout.
- The medical review branch is isolated from the existing reader and publication baseline.

## Artifact map

- [Candidate cards](candidate_cards.json)
- [Condition and pathway register](condition_pathway_register.json)
- [Resource-first atlas JSON](resource_atlas.json) / [Markdown atlas](RESOURCE_FIRST_MEDICAL_ATLAS.md)
- [All-age pathway requirements](ALL_AGE_MEDICAL_PATHWAY_REVIEW.md)
- [Regional disease inventory](REGIONAL_DISEASE_AND_NATURAL_REMEDY_INDEX.md)
- [Essential treatment continuity](MEDICAL_CONTINUITY_AND_RECONSTRUCTION.md)
- [Builder](build_review.cjs)
- [Offline HTML reader](review/medical_review.html) / [Markdown manuscript](review/medical_review.md)
- [Visual register](review/visual_production_register.csv) / [Pathway queue](review/pathway_review_queue.csv) / [Validation report](review/validation_report.json)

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
```

Node 18+; no npm dependencies. Verify the live reader's filtering, navigation, keyboard use, offline behavior, mobile and desktop layout, and print proof. A structural pass does not establish medical safety. Visual generation and chapter reconstruction remain gated; no paid service or acceptance claim. Reassess completeness against evidence and field needs, not an arbitrary page count.
