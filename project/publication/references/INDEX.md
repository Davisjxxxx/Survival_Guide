# Visual reference library · index 1.2.0

Reusable positive and negative examples for producers and reviewers. Negative examples are machine-enforced through the [rejected-asset registry](../rejected/REJECTED_ASSETS.json); thumbnails live in `../rejected/thumbs/`. Page-level negatives live in [negative/](negative/). Only owner-accepted assets become approved positive references.

## Negative examples

| ID | Example | What failed | Lesson for production and QA |
| --- | --- | --- | --- |
| NR-01 | Water pilot p. 2, generated straining image (registry RJ-Z04-009) | Stainless camp mug pouring into a cloth-covered camp pot; recorded only as the paraphrase "synthetic straining". | The medium was not the defect; purchased camping cookware was. Judge dependencies, not whether an image is generated. |
| NR-02 | [Z04 v2 p. 1](negative/NR-02-v2-p1-annotated-recrop.jpg) (registry RJ-Z04-001, RJ-Z04-002) | The rejected CDC archival frame re-cropped, enlarged and labeled "Stream" and "Cloth"; orange plastic pitcher, bystander's leg and bracelet, tropical vegetation. | PR01–PR04. A rejected photograph stays rejected in every crop. Labels cannot rescue a frame that does not show the action. |
| NR-03 | [Z04 v2 p. A1](negative/NR-03-v2-A1-rights-page.jpg) | Credits and sources moved to an added reader-facing appendix. | PR06 and HF01. Evidence stays in repository records; original assets need no rights page. |
| NR-04 | Z04 v2 covered pot (registry RJ-Z04-006) | A legged camp Dutch oven replaced the dispenser. | PR05. Name the prerequisite (a heat-safe container) and show the lowest tier that meets it. |
| NR-05 | Ten-page pilot `water-cloth.jpg` (registry RJ-Z04-011) | Screw-thread glass jar and stainless folding-handle camp pot. | Photorealism alone is insufficient; the resource doctrine applies to every object. |
| NR-06 | [Producer discard s1001](negative/NR-04-generator-failure-modes-s1001.jpg), first local render of Z04-S02 | Three hands; bark rendered as printed fabric with a red mark; water thick like gravy; riveted pot-like can; undeclared twine. | Typical generator failures. Count hands, check material texture and water behavior, and inventory every object before QA. |
| NR-07 | Seasonal comparisons, sheets 2 and 4–6 ([packet](https://github.com/Davisjxxxx/Survival_Guide/releases/download/three-season-neon-owner-review-20261205/Seasonal-Visual-Acceptance-Comparisons.pdf)) | One tarp photo for three configurations; oversized pre-boil image; corrected p. 186 mismatched the cloth task. | One validated view per named configuration or stage. |
| NR-08 | [Producer pass, quality-authority fail: E-s2505](negative/NR-08-cloth-bypass-E-s2505.jpg) (`../qa/Z04-S02-discards.csv`) | Passed a 15-check producer screen, but at 1:1 the bare can rim shows inside the cloth: the cloth wraps the rim instead of spanning the mouth, so the water bypasses it. | Inspect the mechanism at 1:1, not only the object list. Emphasizing a part in the prompt (here the can rim) can make the generator expose it. |
| NR-09 | Owner-rejected VPE v1.2 asset `Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png` (registry `RJ-Z04-012`) | Impossible origami-like birchbark box with floating rim twig; corroded/galvanized-looking tin can; frayed blue cloth unsecured on 3 sides; muddy water turning crystal clear mid-stream; dry gravel-like crumbs; mismatched arms/sleeves; contrived bushcraft styling; passed binary v1.2 gate because defects were rationalized as watch items. | Non-compensatory 0–5 gate v2.0.0 (`OD-2026-12-06-A`). Never rationalize equipment, physics, or styling failures as watch items. Prefer authentic field photography over synthetic approximations. |

## Positive examples

| ID | Example | Lesson | Status |
| --- | --- | --- | --- |
| PR-01 | *(Withdrawn — demoted to NR-09 / RJ-Z04-012 upon owner rejection 2026-12-06)* | See `NR-09` and `qa/VISUAL_CORRECTIVE_ACTION_Z04-S02_20261206.md`. | Withdrawn · owner rejected |
| PR-02 | Seasonal comparisons, sheet 7 (same packet) | A procedural sequence can carry the key cue when frames are large enough. | Lesson only; asset not reusable |
| PR-03 | Water pilot p. 3 rolling surface | A whole-surface rolling boil is a visible cue; timing comes from text. | Lesson only; asset registered as rejected with v1/v2 (RJ-Z04-008 scope) |
