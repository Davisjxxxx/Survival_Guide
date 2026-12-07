# Publication recovery decisions

Standards version 1.0.0. These decisions apply to provisional chapter Z04 and to related diagnostics. They use the existing owner and specialist gates.

| ID | Decision | Evidence and effect |
| --- | --- | --- |
| P01 | Preserve the old pilot and the seasonal release assets. Retain the current research and source records. Recompose the reading sequence as two complete decision groups. | The four-page pilot separated connected actions. The comparison preserves all four historical folios and places each alongside the relevant new page. Page count follows instructional structure. |
| P02 | Place a visible reason to reject water beside the source decision. Use a real documented cloth pour with literal cue leaders. | NPS and CDC photography, corrected R3 leaders, scoped caption. Archival captions do not override current guidance. |
| P03 | Pair real boil states at the same visual scale. Use a real transfer photo and a separately labeled cap diagram. | Hold cue appears beside the wait state. Photo demonstrates clearance; diagram demonstrates closure. The cap artwork is registered with a source hash. |
| P04 | Review production, visual QA and source-based technical evidence separately. | The orchestrator produced the chapter. Independent agents reviewed actual pages and technical claims. Specialist H02/H03, physical use and owner acceptance stay open. |
| P05 | Triage the seasonal editions using existing decoded rasters, text and layout, then inspect selected pages. | Backlog records the evidence scope on each row. Owners of future chapters should validate applicable candidate defects when opening that work. |
| P06 | Deliver unique provisional artifacts through existing release assets. | This stage authorizes inspection of this exact chapter. Accepted-baseline changes and later chapters require their existing gates. |

## Owner rejection and revised doctrine · 1.1.0

| ID | Decision | Evidence and effect |
| --- | --- | --- |
| P07 | Close Z04 v1 as owner-rejected and preserve its PDF and local checkpoint. | The v1 review proved its prior scope and the owner then rejected its reader-page credits, human framing and gear assumptions. Apply HF01–HF05 to this and every later candidate. |
| P08 | Reframe Z04 as Emergency drinking water. | Use basic available tools, remove the dispenser, bottle, cap diagram and filter-product assumption. Teach covered same-pot cooling for prompt use after boiling. Include a resupply or rescue decision when the reader cannot boil. |
| P09 | Keep the main two pages free of editorial material. | Photo rights and evidence remain in a separately marked appendix and in the asset registry and technical record. Rendered pages receive independent hard-fail review before handoff. |
| P10 | Reuse only genuine images showing the actual cue. | Reframe the surface streaks and hand-level cloth action. Keep the real boil pair. The new real covered-pot photograph shows a fitted lid without flames, branding or people. |

## Visual Production Enforcement v1.2 · 1.2.0

Authority: [OD-2026-12-05-A and OD-2026-12-05-B](OWNER_DIRECTIVES.md). Root causes: [audit](qa/ROOT_CAUSE_AUDIT_VPE12.md).

| ID | Decision | Evidence and effect |
| --- | --- | --- |
| P11 | Record owner directives verbatim and treat D- and P- rows as interpretations. | D02 turned a cookware defect into a medium ban. The verbatim record governs every summary. |
| P12 | Make original photorealistic imagery the default; withdraw C03, the photography default, the cookware pre-authorization and leader annotation. | Standards 1.2.0. Third-party photographs become recorded exceptions with their attribution retained. |
| P13 | Generate on the workstation's registered local backend: ComfyUI with FLUX.2 [klein] 4B, Qwen3-4B encoder and FLUX.2 VAE, all Apache-2.0. Exclude the 9B model (non-commercial licence). | `pipeline/backend.json` records file hashes and licences. Local inference keeps cost at $0. |
| P14 | Keep a rejected-asset registry with source identifiers, SHA-256, perceptual hashes and crop-robust features; register the Z04 pilot, v1 and v2 assets. | `rejected/REJECTED_ASSETS.json`. The test suite replays the v2 re-crop and fails it. |
| P15 | Adopt the survival resource doctrine; the cloth-straining scene uses a bark pour vessel (CR-014), cotton cloth from clothing and a salvaged steel can as the heat-safe vessel. | Every depicted object carries a tier, prerequisite and limit in the scene brief. Boiling without a heat-safe container stays unavailable rather than improvised. |
| P16 | Require independent, ordered visual QA and an executable gate; automated success never overrides a visual rejection. | `qa/VISUAL_QA_PROTOCOL.md`, `pipeline/gate.py`. |
| P17 | Keep provenance and QA in repository records; reader chapters carry no rights pages for original assets. | Qualified assets wait in `assets/<scene-id>/` for owner acceptance. |
| P18 | Limit this run to the visual production gate: no chapter rebuild and no further chapter imagery. | Z04 remains without an accepted baseline. |
| P19 | Share the GPU through the gateway's ComfyUI admission check and release VRAM after each batch; never borrow another project's token. | `pipeline/backend.json` GPU etiquette. |
| P20 | Correct the Z04-S02 brief to 1.2.0 instead of advancing a borderline candidate: a ribbed food can, translucent water, the bark's inner face, and faded blue shirt cotton (variant E) so the clothing source reads. | Sweep 1 produced no candidate meeting every cue; two blind viewers read the can as a pot. Brief 1.1.0 is kept in commit `a8a4e9c`. |
| P21 | Select E-s2506 for the gate after 1:1 mechanism inspection; discard E-s2505 although it passed the producer screen. | E-s2505's cloth wrapped the rim and the water bypassed it (NR-08). Independent visual QA passed E-s2506 on Q1–Q9 and the gate exited 0. |
| P22 | Make public-record privacy and the brief's print minimum executable controls. | The registry refuses absolute local paths, the screen records repo-relative paths, and the gate enforces `placement.min_pixels` (R22, tests 10l–10m). |


## Visual Production Corrective Action · 2.0.0 (2026-12-06)

Authority: [OD-2026-12-06-A](OWNER_DIRECTIVES.md). Full audit & findings: [VISUAL_CORRECTIVE_ACTION_Z04-S02_20261206.md](qa/VISUAL_CORRECTIVE_ACTION_Z04-S02_20261206.md).

| ID | Decision | Evidence and effect |
| --- | --- | --- |
| P18 | Record owner rejection of `Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png`, preserve the file untouched for audit, register it as `RJ-Z04-012`, and demote `PR-01` to `NR-09`. | Prevents reuse across crops/renames while keeping complete forensic audit trail. |
| P19 | Recover original publication visual standard from all four retained Track B survival guide references (`B007A`, `B008-original`, `B009-original`, `B010`) and replace contrived birchbark/tin-can styling with recognizable, physically accurate equipment. | `VISUAL_STANDARD.md` 2.0.0 prioritizes authentic field photography (Methods 1–2) over synthetic generation (Methods 3–4). |
| P20 | Replace the binary Q1–Q9 gate with the 8-criterion 0–5 non-compensatory Visual Acceptance Gate v2.0.0 (`gate.py`, `ACCEPTANCE_CRITERIA.json`, `VISUAL_QA_PROTOCOL.md`). | Enforces mandatory 5/5 minimums on equipment authenticity, physical feasibility, procedural accuracy, and instructional clarity, plus owner approval and specialist-verification disclaimer. |
| P21 | Document zero qualifying public-domain/CC cloth-straining photos after Wikimedia Commons bitmap & Openverse searches, then run a strictly bounded 3-candidate local evaluation (`ca1`, `ca2`, `ca3`) at $0 cost on `flux-2-klein-4b-Q5_K_M.gguf` (Apache-2.0). | All 3 generated candidates pass automated `screen.py` but FAIL revised Gate v2.0.0 at 1:1 inspection (`ca3` is best synthetic candidate, failing 5/5 minimums at 4/5 due to flush cord/cloth termination with no visible clamped cloth overhang and vague cup handle). |
| P22 | Stop at `VISUAL_CORRECTIVE_ACTION_AWAITING_OWNER_ACCEPTANCE` without modifying the publication baseline, rebuilding chapters, or merging the review branch. Recommend Method 1 real field photography as the gold-standard fix. | Honest capability boundary reported; owner holds sole acceptance and next-step authority. |


## Visual Production Architecture Recovery · 2.1.0 (2026-12-06)

Authority: [OD-2026-12-06-B](OWNER_DIRECTIVES.md). Master deliverables: [VISUAL_PRODUCTION_ARCHITECTURE_RECOVERY_20261206.md](architecture/VISUAL_PRODUCTION_ARCHITECTURE_RECOVERY_20261206.md).

| ID | Decision | Evidence and effect |
| --- | --- | --- |
| P23 | Record owner rejection of CA-1, CA-2, and CA-3 (`RJ-Z04-013`, `RJ-Z04-014`, `RJ-Z04-015`) and halt further cloth-straining T2I generation on the current local 4B distilled model. | Empirical yield across all 34 local FLUX.2 [klein] 4B renders is 0/34 (0.0%) under Gate v2.0.0; 88.2% equipment geometry defects, 67.6% hand/anatomy defects, 58.8% cloth/fastener failures. |
| P24 | Establish the 8-panel Original-Guide Visual Benchmark Contact Sheet (`BM-01`–`BM-08`) from `B007A`, `B008-original`, `B009-original`, and `B010` and classify all 1,016 baseline visual assets into Categories A–F (941 active instructional + 75 Z16 hero retirements). | Separates photography-first categories (A, B, F) and vector-first categories (D, E topology) from the narrow physical-procedure core (C, ~72 assets / ~35–45 batched setups). |
| P25 | Verify scalable agency/open-license photo sourcing at the individual asset level (USFS, NPS, BLM, USFWS, NOAA, Wikimedia Commons) and confirm strong coverage for Categories A, B, and F (pending specialist sign-off) alongside severe open-archive scarcity for clean Category C procedures. | Published verified shortlist (`PH-01`–`PH-15`) with direct URLs, pixel dimensions, license/attribution rules, and visual inspection thumbnails (catching costumed re-enactors and low-res agency images). |
| P26 | Propose a **$0-default Hybrid Production Architecture** (Method 2 agency/open photography ~49% + Method 5 editable vector SVG ~39% + Method 1 batched real photography ~8–10% across ~35–45 setups; zero core reliance on local T2I) and stop at `VISUAL_PRODUCTION_ARCHITECTURE_AWAITING_OWNER_REVIEW`. | Preserves publication baseline, avoids chapter rebuild/batch generation, and gives the owner an actionable architecture and 6-asset pilot plan via accessible GitHub links. |
