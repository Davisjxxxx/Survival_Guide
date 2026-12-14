# Medical continuity workstream: CLI handoff
Date: 2026-12-13
Status: DRAFT — NOT APPROVED FOR FIELD USE. No clinical, botanical or visual release approvals.
PR: https://github.com/Davisjxxxx/Survival_Guide/pull/14
Branch: review/medical-continuity-20261213
Parent review branch: review/visual-production-v1.2-20261205
Verified pre-handoff generated-output checkpoint: 466daa31c25d93c554f7fb96558d31222d50ed70

## 1. Deliverables and verified counts
- 120 condition groups: 92 previously registered, 28 added as gap candidates (D93–D120). Some groups need splitting or deduplication; not a complete disease census.
- 34 authored, source-linked candidate medical cards covering 43 condition groups.
- 44 source records used in the candidate cards. Source excerpts were consulted; this is not claim-by-claim clinician signoff or an archived offline source library.
- 1,080 research slots (120 groups × 9 pathways). 135 are linked to candidate-card evidence; 945 remain unsearched in this ledger. All dispositions remain OPEN.
- 34 photographic/training-illustration briefs; zero assets accepted, zero clinical approvals.
- Dependency-free offline HTML reader, Markdown manuscript, visual register CSV, pathway queue CSV, validation report JSON.
- 15 structural/self-tests passed when the authored pure JavaScript builder functions were executed against repository data. All five generated outputs were read back and matched deterministic regeneration. The Node command wrapper and browser/print rendering have not been executed on the workstation.
- No changes to accepted reader pages, main, parent review branch or existing publication assets. Do not merge the draft PR until the relevant gates pass.

## 2. Artifact map
- [Candidate cards](candidate_cards.json) — canonical text, role, practical resources, action, pediatric limitations, escalation, exclusions, source IDs and visual brief per card.
- [Condition and pathway register](condition_pathway_register.json) — stable IDs, previous screening and explicit research status.
- [All-age clinical standards](ALL_AGE_MEDICAL_PATHWAY_REVIEW.md) — mandatory all-pathway and pediatric requirements.
- [Original regional index](REGIONAL_DISEASE_AND_NATURAL_REMEDY_INDEX.md) — preserved prior work.
- [Essential treatment continuity](MEDICAL_CONTINUITY_AND_RECONSTRUCTION.md) — insulin and other manufactured treatment dependencies; historical infrastructure.
- [Builder](build_review.cjs) — draft-only, fail-closed structural checks.
- [Offline HTML](review/medical_review.html) / [Markdown reader](review/medical_review.md) — generated, not field-approved.
- [Visual register](review/visual_production_register.csv) / [Pathway queue](review/pathway_review_queue.csv) / [Validation report](review/validation_report.json).

## 3. Recover and verify the exact remote branch
From the existing Survival_Guide checkout. Preserve unrelated local changes. Inspect status, origin, current branch, and the actual remote head before changing anything.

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

Node.js 18+ is required for the builder; no npm dependencies. If the proposed worktree path exists, use an unused path. If the branch moved after this handoff, compare the verified checkpoint to the new head and inspect the diff; do not reset or discard work. Before modifying the worktree, create a new continuation branch. Open project/research/medical-continuity/review/medical_review.html locally. Verify desktop, mobile, keyboard access, offline navigation, anchor links, print layout, and visible draft warnings. These checks are outstanding.

## 4. Next execution sequence (owner priority: families and children)
1. Inventory the currently active manuscript, chapter allocator, approved medical/first aid/water/foraging content, and image production rules. Reconcile existing chapter IDs and accepted plates; preserve them. Do not replace or duplicate accepted content. The medical workstream is staged separately from the wider visual remediation.
2. Verify the first 34 cards claim by claim, including all quantities, temperatures, first-aid actions, age restrictions, emergency escalation, medicines and excluded alternatives. Record authoritative sources, dates, exact indication and formulation, relevant study population, limitations and reviewer disposition. Archive permissible evidence metadata; retain licensing. Give priority to infant feeding, diarrhea/dehydration, respiratory distress, fever in young infants, poisoning, hypoglycemia and insulin supply interruption. Review ORS measurements and low-resource containers explicitly. Do not treat these drafts as approved instructions.
3. Extend every condition using the nine-pathway matrix. Search for plausible plants, food, animals, fungi/microbes, minerals, physical care, environmental control, medicine continuity and historical reconstruction; do not narrowly assume a botanical answer. Record negative findings rather than inventing cures. Maintain stable IDs, split grouped diagnoses and add symptom-first entries as evidence warrants. Treat UNSEARCHED as work pending, not no evidence; DRAFT_CARD_LINKED is not independently evidence-verified.
4. Perform a clinical and botanical red-team pass. Include newborns, infants, toddlers, school-age children and adolescents, pregnancy, lactation, older adults and relevant chronic conditions. Require intervention-specific safety, dosing or preparation validity where established, and no extrapolation from adult herbal evidence. Put life-threatening emergencies before symptom remedies. Require qualified medical/pharmacy, pediatric, nutrition and botanical specialists as appropriate. Do not publish dangerous historical recipes, crude extracts, or uncontrolled sterile manufacture. Animal-derived insulin belongs in specialist infrastructure research, not a home-treatment procedure.
5. Produce real-world photographic sequences and verified field-identification references using the existing visual production standard. Never generate plant-identification imagery as sole evidence, fake clinical photos or generic cartoons. For plants, verify actual Midwest species, habitat, phenology, collection/processing, winter access, safe parts, lookalikes, contaminants and conservation/legal constraints. Document source licenses, photographic provenance, hashes, accessibility captions and independent QA. Review each card's visual brief, adapting to primitive tools and no manufactured containers where relevant; do not imply a substitute for a missing essential item. Use trained models or explicitly labeled reviewed illustrations where actual clinical photography is unavailable or inappropriate.
6. Develop 20–40-page review batches of clinically and visually validated content, with no arbitrary total page cap. Integrate symptom-first, diagnosis-first and available-resource indexes; add emergency recognition panels and limited-literacy visual sequences. Verify offline reader links, print proof, accessibility, preserved accepted pages, test results and source ledgers.
7. Commit at each completed checkpoint. Maintain a persistent progress log, file list, test commands/results, source/claim status, blockers and next exact step. Update PR #14 or a linked continuation PR. Do not automatically release, merge or mark reviewed on the strength of an AI-only review. No paid services without explicit approval.

## 5. Builder contract and limits
Edit canonical JSON, not generated outputs. Preserve source IDs and condition/card mapping. For the current draft schema, re-synchronize pathway slots whenever card links change. The current builder intentionally rejects any claim of approval and has no release option; any future approval workflow needs explicit qualified reviewer evidence and separately reviewed schema changes. Rebuild with:
```sh
node project/research/medical-continuity/build_review.cjs
node project/research/medical-continuity/build_review.cjs --check
```
A PASS establishes structural consistency only. It does not establish efficacy, safety, species-level field identification, clinical equivalence, or publication readiness.

## 6. Current disposition
Handoff ready for local integration and further research, not a finished medical encyclopedia. 77 of 120 groups have no authored candidate card yet; 945 pathway slots lack a recorded independent search; all 34 candidate cards require clinical review; no imagery generated or accepted; current full guide integration and local rendering pending. The 120 groups and 34 cards are counts, not proof of 120 treatments or 34 finished pages. Reassess completeness against evidence and field needs rather than a fixed page target.
