# Root-cause audit · Visual Production Enforcement v1.2

| Field | Record |
| --- | --- |
| Standards | 1.2.0 |
| Role | Publication architect and quality authority (did not produce Z04 v1 or v2) |
| Directive | [OD-2026-12-05-A and OD-2026-12-05-B](../OWNER_DIRECTIVES.md) |
| Inputs | Branch `review/emergency-water-r2` at `6cc3fa2`; rendered v2 PDF SHA-256 `46e723400d5eb4740cf815745f69adedd70b33749eaeca1529340f8ef7e44ee3`; owner-review release `three-season-neon-owner-review-20261205` (water pilot, v1, v2) |
| Method | Read every publication standard, register, brief, chapter source and QA record. Rendered all v2 pages. Viewed each Z04 image and the earlier generated pilot images. Compared asset records by source hash. Surveyed the workstation for a registered local image generator. The corpus-wide audit was not repeated (OD-2026-12-05-B §7). |

## Failure chain

1. The owner rejected water pilot pp. 1, 2 and 4. Page 2 was a photorealistic generated image whose visible defect was purchased camping cookware: a stainless mug pouring into a cloth-covered camp pot ([RJ-Z04-009](../rejected/REJECTED_ASSETS.json)). The agent recorded the cause as "Synthetic straining · Unverified demonstration substituted for authentic workflow" (D02).
2. The paraphrase became enforced rules: publication standard 1.1.0 "Use genuine documented photography for physical instruction … Require explicit authorization for new generated imagery", criterion C03 "No new synthetic imagery without explicit authorization", visual standard 1.1.0 §2 "Use genuine instructional photography by default" and regression R02.
3. The rule left only third-party stock and archival photographs. By construction those carry attribution duties, modern props, people and foreign settings, and none shows cloth straining in a north-woods setting without purchased gear. v1 used them. The owner rejected the page credits, the human framing and the gear.
4. v2 kept the same sources. CDC PHIL 17431 was re-cropped, enlarged and given "Stream" and "Cloth" labels; the NPS bloom photograph was re-cropped; the dispenser became a legged camp Dutch oven; the credits moved to a reader-facing "Sources and image rights" page. The asset registry itself records the identical source hashes: W-A02/W-A07 `4464c930…` and W-A01/W-A06 `fdbcc836…`.
5. Independent QA passed every hard failure because its checklist was the producer's own standard: "The archival crop shows the action hand, with a small amount of unobtrusive context"; "The cooling frame shows a plain cast-iron pot". Its disposition was "PASS for owner visual review", which left the owner as the effective quality gate.

## Root causes and corrective controls

| RC | Root cause | Evidence | Corrective control in 1.2.0 |
| --- | --- | --- | --- |
| RC1 | Owner directives were stored only as agent paraphrase, and the paraphrase became the rule. | D02; no owner wording existed in the repository before this run. | [OWNER_DIRECTIVES.md](../OWNER_DIRECTIVES.md) holds verbatim text. QA reads it directly. Interpretations cite a directive ID. |
| RC2 | A quality rejection was encoded as a medium ban, which made the owner's other requirements unsatisfiable. | C03; publication standard 1.1.0 bullet 3; visual standard 1.1.0 §2. | Original photorealistic imagery is the default. Third-party photographs are a recorded exception. |
| RC3 | Nothing remembered rejected assets across versions. The only duplicate screen compared exact decoded images inside one PDF. | `verify_editorial_controls.repeated_images`; W-A06 and W-A07 reuse rejected sources. | [Rejected-asset registry](../rejected/REJECTED_ASSETS.json) with source identifiers, SHA-256, perceptual hashes and crop-robust SIFT fingerprints. `pipeline/screen.py` checks every candidate. The test suite replays the v2 crop and fails it. |
| RC4 | Corrections were judged against the symptom, not the requirement. | The resolution table in `EMERGENCY_WATER_RESOLUTION.md` answers each hard failure with a crop, a page move or a product swap. | Prohibited resolutions PR01–PR06 are automatic failures. Each resolution names the underlying requirement it satisfies. |
| RC5 | QA was circular. The reviewer applied producer-written standards to producer-framed evidence. | `EMERGENCY_WATER_VISUAL_QA.md`. | [Visual QA protocol](VISUAL_QA_PROTOCOL.md): reviewer differs from producer; inputs are verbatim directives, negative references, the scene brief and the image; a blind description test precedes the brief; `pipeline/gate.py` refuses any visual FAIL whatever the automated result. |
| RC6 | Doctrine pre-authorized purchased equipment, no resource tiers existed, and the primitive-module register was not connected to publication work. | Visual standard 1.1.0 preflight: "A pot appropriate for heat and a clean cloth can support a basic emergency water procedure." The v03 briefs list kits as `required_equipment`. | [Resource doctrine](../RESOURCE_DOCTRINE.md) tiers T1–T4. Scene briefs declare every depicted object and its tier. QA Q5 inventories visible objects against the brief. |
| RC7 | Regression rules were prose. Only the HF01 text screen and exact repeats were executable. | `REGRESSION_REGISTER.csv` R02, R05, R07, R10–R13. | R14–R20 each name an executable check or a gate condition. |
| RC8 | Capability discovery failed. The workstation's registered local generator was never found; earlier attempts used external tools (Gemini returned 503). | `foundations/visual/v03_realistic/GENERATION_STATUS.md`; the local AI infrastructure registers `image_generation` on ComfyUI with FLUX.2 [klein]. | The [pipeline](../pipeline/README.md) names the backend, model, licence and launch procedure. A blocker is reported specifically. |
| RC9 | Annotation was institutionalized as quality. | R07; visual standard 1.1.0 "Check each leader endpoint on the rendered detail." | Text, arrows and labels only for an essential technical detail, with the reason in the scene brief. R07 is superseded. |
| RC10 | Evidence and reader material shared one artifact, so credits moved within it. | `chapter.html` `<article class="sheet appendix">`. | Evidence lives in repository records. Reader chapters carry no rights pages for original assets. Legally required attribution for any retained third-party item goes to the book-level credits. |

## Retained infrastructure

The role structure, HF01–HF05, the HF01 field-text screen (`verify_editorial_controls.py`), chapter briefs, the discovery and regression registers, the decision log, the publication backlog, the Neon primitive-module register and the specialist holds all remain. Version 1.2.0 amends the conflicting lines rather than adding a parallel system.

## Capability findings

Recorded in the [qualification record](VISUAL_PRODUCTION_QUALIFICATION_Z04-S02.md) after the cloth-straining test.
