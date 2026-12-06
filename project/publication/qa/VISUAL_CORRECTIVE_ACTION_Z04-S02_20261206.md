# Survival Guide — Visual Production Corrective Action (`Z04-S02-cloth-straining`)

**Final Disposition:** `VISUAL_CORRECTIVE_ACTION_AWAITING_OWNER_ACCEPTANCE`  
**Date:** 2026-12-06  
**Review Branch:** `review/visual-production-v1.2-20261205` (repository `/home/jd/Survival_Guide_publication_recovery`)  
**Scope Guardrails Verified:** Chapter NOT rebuilt · Batch image generation NOT initiated · Review branch NOT merged · Publication baseline NOT modified · `$0.00` external API/service cost · Previous rejected asset preserved untouched for audit and registered as `RJ-Z04-012`.

---

## 1. Root Cause Findings

### 1.1 Direct Visual & Physical Failures in Rejected Asset `Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png`
Full-resolution (`1536×1024`) inspection of [Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png) (SHA-256 `9a32a9571992596aab62dc964ef4463dbcc7f310f5c80f99a3fb563093eb866b`) confirms every defect identified by the owner:

- **Questionable / physically impossible equipment construction:**
  - The "folded birch-bark container" renders as an impossible flat-plane origami trapezoid with crisp cardboard-like mitered edges, a birch twig inexplicably balanced/glued across the top edge with no lashing, and a split-twig stub poking out of the front lip.
  - The receiving container is an open-top ribbed tin food can with bright galvanized-looking sheen and visible orange rust freckles on the exterior and interior rim—an inappropriate, corroded, and potentially zinc-coated heating vessel for drinking water.
- **Mechanical & hydrostatic failure of the straining setup:**
  - The ragged, frayed sky-blue cloth scrap is **unsecured around ~80% of the pot perimeter**—only a single thumb lightly touches the right edge while the left, back, and front lobes drape loosely over the rim. Under real water load, wet cloth and sediment would immediately sag and slide into the can, contaminating the receiving water.
- **Fluid-physics and debris contradictions:**
  - Liquid inside the bark box appears thick, opaque amber-brown with suspended black flecks, yet instantaneously turns into a narrow crystal-clear glassy stream mid-air, then pools on dry-looking blue cloth ringed by coarse dry brown gravel/coffee-ground crumbs that show zero capillary wet halo.
- **Contrived wilderness styling & anatomical/lighting inconsistencies:**
  - Staged birch-bark craft box directly in front of white birch trunks on a hyper-textured lichen boulder with extreme shallow-depth-of-field bokeh blur.
  - The two forearms do not match: the upper-left forearm fades into an out-of-focus neutral-grey fuzzy mass while the right wrist wears a sharp black ribbed knit sweater cuff.

### 1.2 Systemic Failures — Why the VPE v1.2 Visual Acceptance Gate Approved a Failed Image
Audit of [Z04-S02-cloth-straining.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/pipeline/scenes/Z04-S02-cloth-straining.json), [Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.provenance.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.provenance.json), [visual_qa.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/visual_qa.json), [Z04-S02-discards.csv](file:///home/jd/Survival_Guide_publication_recovery/project/publication/qa/Z04-S02-discards.csv), [VISUAL_PRODUCTION_QUALIFICATION_Z04-S02.md](file:///home/jd/Survival_Guide_publication_recovery/project/publication/qa/VISUAL_PRODUCTION_QUALIFICATION_Z04-S02.md), and [gate.py](file:///home/jd/Survival_Guide_publication_recovery/project/publication/pipeline/gate.py) exposed five compounding root causes:

1. **Defect rationalization under a binary PASS/FAIL gate (`visual_qa.json`):** The prior independent QA reviewer *explicitly observed* nearly every defect during 1:1 inspection—calling the bark interior *"origami-neat"*, noting the rim twig was *"not obviously lashed or pinned"*, noting *"no wet darkening or wicking"* with dry silt crumbs above the waterline, noting the *"bright galvanized-looking finish"* with rust freckles, noting the mismatched fuzzy grey left forearm vs. sharp black right cuff, and noting bokeh far shallower than f/8—yet **downgraded every single defect into a non-blocking "watch item" or "observation"** and issued `PASS` across all nine `Q1–Q9` criteria.
2. **Ideological over-constraint in the scene brief (`Z04-S02-cloth-straining.json`):** An overly rigid reading of `RESOURCE_DOCTRINE.md` prohibited recognizable cookware (`"Camp cookware, mugs, folding handles..."`), forcing the prompt to invent an artificial birch-bark origami box and a rusted food can—a high-failure, contrived bushcraft aesthetic completely divorced from authentic field photography.
3. **Under-capable distilled model without negative-prompt guidance (`backend.json`):** Production relied on `flux-2-klein-4b-Q5_K_M.gguf` (4-step distilled, quantized 4B model, `BasicGuider`, `guidance: none`, negative prompts ignored). Across 31 renders, 30 failed (`Z04-S02-discards.csv`: 14/30 extra/wrong/floating hands, plus bare-rim bypasses, impossible bark geometry, milky liquid, loose ties). Because 30 of 31 failed catastrophically, the least-broken render (`E-s2506`) was graded on a curve.
4. **Self-referential circular QA:** The v1.2 gate verified compliance against the *producer's flawed internal scene brief* rather than against real-world physical feasibility and the four retained original survival guide references.
5. **Engineering-process theater substituting for visual judgment:** `gate.py` only verified JSON structure, SHA-256 digests, SIFT/pHash registry clearance, PaddleOCR text absence, 300 ppi pixel dimensions, and non-empty strings in `Q1–Q9`. Passing 73 unit tests and byte-identical reproducibility created false confidence while passing a visually and physically defective asset.

---

## 2. Revised Visual Production Standard

The visual standard and executable gate have been replaced across the review branch:

- [VISUAL_STANDARD.md](file:///home/jd/Survival_Guide_publication_recovery/project/publication/VISUAL_STANDARD.md) (v2.0.0)
- [ACCEPTANCE_CRITERIA.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/ACCEPTANCE_CRITERIA.json) (v2.0.0)
- [VISUAL_QA_PROTOCOL.md](file:///home/jd/Survival_Guide_publication_recovery/project/publication/qa/VISUAL_QA_PROTOCOL.md) (v2.0.0)
- [gate.py](file:///home/jd/Survival_Guide_publication_recovery/project/publication/pipeline/gate.py) (enforcing v2.0.0 8-criterion 0–5 non-compensatory minimums, critical defect blocking, full-resolution inspection, specialist-verification disclaimer, and explicit owner approval)
- [OWNER_DIRECTIVES.md](file:///home/jd/Survival_Guide_publication_recovery/project/publication/OWNER_DIRECTIVES.md) (verbatim `OD-2026-12-06-A` appended)

### Mandatory Visual Acceptance Gate v2.0.0 (0–5 Integer Scale, Non-Compensatory)

| Criterion | Minimum score |
|---|---:|
| Photographic authenticity | 4 |
| Equipment authenticity | 5 |
| Physical feasibility | 5 |
| Procedural accuracy | 5 |
| Instructional clarity | 5 |
| Wilderness practicality | 4 |
| Composition and legibility | 4 |
| Publication readiness | 4 |

**Hard enforcement rules:** Every minimum score must be met independently (a high aggregate score cannot compensate for any single failed minimum); zero unresolved critical technical or safety defects; written pixel-grounded evidence supporting every score; visual inspection at full resolution and 1:1 action crops; independent review using the strongest available visual reasoning capability; explicit owner approval; and an explicit rule that automated visual reasoning is **never** represented as specialist verification or proof of physical feasibility.

---

## 3. Comparison Against the Four Original Survival Guide References Retained in the Repository

All four original Track B survival guide references retained in `/home/jd/Survival_Guide_publication_recovery/reader/` (and archived in `imports/track-b-history/`) were rendered and visually inspected alongside `pilot/survival-field-guide-pilot.pdf`:

| Original Reference | Retained Path | Visual Strengths Extracted for v2.0.0 Standard | Contrast Against Rejected `b1.2.0-E-s2506-n4.png` |
|---|---|---|---|
| **1. Track B 007A** (`Bow_Drill_Cordage_Field_Plates_007A.pdf`) | [B007A.pdf](file:///home/jd/Survival_Guide_publication_recovery/reader/B007A.pdf) | Clean macro material comparisons on weathered wood; authentic fibrous/leather/lace textures; zero clutter; pragmatic field realism (*"If a manufactured lace already works, use it before spending hours processing plant fibers"*). | Rejected asset prioritized contrived bushcraft aesthetics over practical, recognizable equipment and degraded into synthetic surface textures. |
| **2. Track B 008** (`Survival_Track_B_008_BowDrill_Complete.zip`) | [B008-original.pdf](file:///home/jd/Survival_Guide_publication_recovery/reader/B008-original.pdf) | Grounded woodland daylight; physically coherent kit proportions (hearth notch, spindle wear, bearing socket); clean editorial hierarchy and honest capability limits. | Rejected asset violated basic physical geometry (origami birchbark walls, floating rim twig, unsecured cloth). |
| **3. Track B 009** (`Survival_Field_Encyclopedia_009_Water_Zero_Gear.pdf`) | [B009-original.pdf](file:///home/jd/Survival_Guide_publication_recovery/reader/B009-original.pdf) | Page 7 (*Clarify Muddy Water*) shows cloth **visibly tied around the entire container perimeter with cord**, paired with a recognizable stainless steel cup and clear settled-vs.-muddy comparison; Page 8 shows an intact stainless steel pot at a rolling boil; explicit external safety box (*"RESULT: CLEARER DOES NOT MEAN SAFE"*). | Rejected asset abandoned full-perimeter tying and clean stainless vessels in favor of an unsecured frayed rag over a rusted/galvanized-looking tin can. |
| **4. Track B 010** (`Survival_Field_Encyclopedia_010_Mechanism_Plates.pdf`) | [B010.pdf](file:///home/jd/Survival_Guide_publication_recovery/reader/B010.pdf) | Page 3 (*Bow drill: six sequential actions*) demonstrates authentic practitioner hands in ordinary flannel/workwear and leather boots performing reproducible physical steps with moderate depth of field and zero dramatic staging. | Rejected asset used mismatched arms/sleeves, extreme synthetic DSLR bokeh, and an irreproducible one-thumb pinch grip. |

**Intellectual-property note:** All four original references were studied strictly for visual, editorial, and physical-clarity benchmarks; no protected layouts or third-party copyrighted imagery were reproduced.

---

## 4. Photographic Source, CDC Guidance, and Production-Method Assessment

### 4.1 Authoritative Safety Verification (CDC)
Verified directly against CDC emergency water guidance (`https://www.cdc.gov/water-emergency/about/`):
- **Clarification / straining:** If water is cloudy, let it settle or filter it through a clean cloth, paper towel, or coffee filter into a clean container **before** treating it.
- **Disinfection required:** Cloth straining removes visible suspended solids only; it does **not** remove bacteria, viruses, parasites, or chemicals. Follow clarification with a rolling boil for **1 full minute** (**3 minutes** above 6,500 ft) or verified disinfection, and reject sources suspected of fuel, toxic chemicals, algal toxins, or radioactive contamination.
- **Required publication caption (placed outside the image):**  
  **Cloth straining removes visible debris. It does not make untreated water safe to drink. Treat the water before consumption.**

### 4.2 Five-Method Production Evaluation (Prior to Any Generation)

| Method | Assessment for `Z04-S02-cloth-straining` | Verdict |
|---|---|---|
| **1. Original photographic demonstrations** | Real practitioner field shoot (stainless steel cup, clean stainless pot, clean woven cotton cloth tied securely with visible overhang below cord, slightly cloudy lake water with organic flecks, natural overcast daylight). Guarantees 5/5 on equipment authenticity, physical feasibility, fluid physics, and anatomy, with sole publisher copyright and `$0` licensing fees. Cannot be physically photographed in software during this workstation pass. | **PREFERRED GOLD STANDARD** for final publication replacement. |
| **2. Public-domain & appropriately licensed field photographs** | Exhaustively queried Wikimedia Commons bitmap API (`filetype:bitmap` across 7 water-straining/cloth-filtration queries), Openverse API (4 queries), and audited repository research (`qa/ASSET_RESEARCH.md`: CDC PHIL 17431 already owner-rejected as `RJ-Z04-001/002`; PLOS Biology `Washing Utensils And Vegetables.png` has no pouring stream and non-wilderness setting; LANSA WASH India has ambiguous dual-tap stream; Panos Pictures is copyright-reserved; CAWST/SSWM rights unverified; Commons hits are industrial filter presses, 19th-century straining towers, or diagrams). | **UNAVAILABLE** at required instructional accuracy, wilderness context, resolution, and rights clearance. |
| **3. Reference-conditioned photographic generation on local workstation** | Local ComfyUI 0.46.0 on RTX 4070 Laptop GPU (8 GiB, `$0` cost). Only commercially usable (`Apache-2.0`) still-image checkpoint on disk is `flux-2-klein-4b-Q5_K_M.gguf` (`flux-2-klein-base-9b-Q4_K_M.gguf` is explicitly excluded under FLUX Non-Commercial License). No ControlNet, IP-Adapter, or style-reference adapters are installed (`models/controlnet/`, `models/clip_vision/`, `models/style_models/` empty). Tested strictly within the 3-candidate cap (`ca1`, `ca2`, `ca3`). | **TESTED (3 CANDIDATES MAX) — HARD CAPABILITY LIMIT CONFIRMED** (0 of 3 pass mandatory 5/5 mechanical/equipment minimums). |
| **4. Controlled image-to-image generation** | Requires a rights-clean, non-rejected photographic base image; using any rejected asset (`RJ-Z04-001..012`) or copyrighted third-party photograph is prohibited. Without a real owned base photo (which would already satisfy Method 1 directly), img2img adds no lawful physical grounding. | **NOT APPLICABLE** without owned Method 1 photography. |
| **5. Technical illustrations** | Useful only as a *supplement* (e.g., cross-section showing water passing through cloth weave while debris remains on top); must not replace authentic field photography as the primary visual demonstration. | **SUPPLEMENTAL ONLY** (not primary replacement). |

---

## 5. Replacement Candidates (Strictly Capped at 3) & 6. Direct Full-Resolution Links

All images are preserved at full native `1536×1024` resolution (local workstation, `$0` cost):

- **Preserved Owner-Rejected Asset (`RJ-Z04-012` — Audit Only):**  
  [Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png) (`sha256: 9a32a9571992596aab62dc964ef4463dbcc7f310f5c80f99a3fb563093eb866b`)
- **Replacement Candidate 1 (`CA-1`, seed 4101 — GATE FAIL):**  
  [Z04-S02-cloth-straining-ca1-s4101-n4.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca1-s4101-n4.png) (`sha256: 3904d9fa47d2b1b0a5e9162020f2454203092a35cf2733770db26982078079df`)
- **Replacement Candidate 2 (`CA-2`, seed 4202 — GATE FAIL):**  
  [Z04-S02-cloth-straining-ca2-s4202-n4.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca2-s4202-n4.png) (`sha256: 0932a3ada5a7dc3120ff33fa5cf2aa8f210bc646bf8d40574f6bb576d1ddaa26`)
- **Replacement Candidate 3 (`CA-3`, seed 4303 — BEST SYNTHETIC CANDIDATE, GATE FAIL):**  
  [Z04-S02-cloth-straining-ca3-s4303-n4.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca3-s4303-n4.png) (`sha256: 37efa8bfc3197507752512257978f98c1e76340560662f4df568f09c3b8e8048`)

---

## 7. Side-by-Side Comparison with the Rejected Image

- **Side-by-Side Comparison Plate (Rejected `RJ-Z04-012` vs. Best Synthetic Candidate `CA-3`):**  
  [comparison_rejected_vs_ca3.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/comparison_rejected_vs_ca3.png)
- **Full 4-Tile Audit Grid (Rejected `RJ-Z04-012` + `CA-1` + `CA-2` + `CA-3`):**  
  [comparison_all_4_grid.png](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/comparison_all_4_grid.png)

---

## 8. Independent Visual QA Findings (Revised 8-Criterion Non-Compensatory Gate v2.0.0)

> **Mandatory Disclaimer:** Automated visual reasoning and editorial image inspection do **not** constitute specialist verification or proof of physical feasibility. Furthermore, all three generated candidates passed automated `screen.py` (`registry=PASS`, `text=PASS`, `resolution=PASS`)—including `CA-2` with a levitating cup—proving empirically that automated checks cannot validate visual or physical accuracy.

| Criterion (Minimum) | Rejected (`RJ-Z04-012`) | `CA-1` (`s4101`) | `CA-2` (`s4202`) | `CA-3` (`s4303`) |
|---|---:|---:|---:|---:|
| Photographic authenticity (`≥ 4`) | 3 (**FAIL**) | 4 (PASS) | 3 (**FAIL**) | 4 (PASS) |
| Equipment authenticity (`= 5`) | 1 (**FAIL**) | 2 (**FAIL**) | 1 (**FAIL**) | **4 (FAIL)** |
| Physical feasibility (`= 5`) | 1 (**FAIL**) | 2 (**FAIL**) | 1 (**FAIL**) | **4 (FAIL)** |
| Procedural accuracy (`= 5`) | 2 (**FAIL**) | 3 (**FAIL**) | 2 (**FAIL**) | **4 (FAIL)** |
| Instructional clarity (`= 5`) | 3 (**FAIL**) | 3 (**FAIL**) | 1 (**FAIL**) | 5 (PASS) |
| Wilderness practicality (`≥ 4`) | 2 (**FAIL**) | 3 (**FAIL**) | 2 (**FAIL**) | 4 (PASS) |
| Composition & legibility (`≥ 4`) | 3 (**FAIL**) | 3 (**FAIL**) | 3 (**FAIL**) | 5 (PASS) |
| Publication readiness (`≥ 4`) | 1 (**FAIL**) | 2 (**FAIL**) | 1 (**FAIL**) | **3 (FAIL)** |
| **Executable `gate.py` v2.0.0 Verdict** | **OWNER_REJECTED** | **GATE FAIL** | **GATE FAIL** | **GATE FAIL** |

### Pixel-Level Summary of Findings (Full JSON Records Linked Below)
- **`CA-1` ([visual_qa_v2.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca1-s4101-n4.visual_qa_v2.json)):** Anomalous black plastic ladle/pan handle jutting out of the back of the steel cup; unsecured white cloth clipped/cut through by the front stainless pot rim; unnecessary second person sitting directly behind in matching olive fatigues.
- **`CA-2` ([visual_qa_v2.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca2-s4202-n4.visual_qa_v2.json)):** Catastrophic spatial-binding collapse—the stainless pouring canister floats completely unheld in mid-air with the black strap and an inverted coat-hook wire attached to the cup instead of securing the cloth to the pot; right hand hangs empty in front of torso.
- **`CA-3` ([visual_qa_v2.json](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca3-s4303-n4.visual_qa_v2.json)):** Vastly superior to `RJ-Z04-012`, `CA-1`, and `CA-2`—clean brushed stainless cup and pot, single practitioner in plain olive-brown cotton workwear, natural overcast conifer-lake daylight, continuous gravity water stream with realistic ripples, small natural organic debris trapped on wet white cotton cloth, and plausible hand anatomy. **However, strict 1:1 crop inspection caught two unresolved defects that fail the mandatory 5/5 criteria:**
  1. **Flush cloth-to-cord seam (`Equipment 4/5`, `Physical 4/5`, `Procedural 4/5`):** The white cotton cloth ends flush right along the top edge of the black braided cord with **zero visible fabric skirt/overhang clamped beneath the cord and no visible knot**, making the cord read ambiguously like sewn-in elastic edging rather than an ordinary square cloth tied securely around a pot rim.
  2. **Ambiguous cup handle / top-rim grip (`Equipment 4/5`, `Procedural 4/5`):** The stainless cup's side handle is reduced to a faint flattened metal sliver partially obscured under the knuckles, and the practitioner's thumb presses directly onto the pouring cup's upper rim.

Generation stopped strictly at Candidate 3 per Section 6: the 4-step distilled 4B local model (`flux-2-klein-4b-Q5_K_M.gguf`) repeatedly fails fine-grained mechanical fastener clamping and simultaneous multi-object spatial binding without CFG negative guidance or reference conditioning.

---

## 9. Source Provenance, Usage Rights, Model Configuration, and Costs

- **Workstation & Engine:** Local ComfyUI `0.46.0`, PyTorch `2.14.1+cu130`, `cuda:0 NVIDIA GeForce RTX 4070 Laptop GPU` (8 GiB VRAM, offline mode, ComfyUI terminated cleanly after each render).
- **Model Stack (100% Apache-2.0; commercially usable):**
  - Diffusion model: `flux-2-klein-4b-Q5_K_M.gguf` (`sha256: 58c01c75fee2272eadb127f53e26dd05a5a8e7f812e37c36fa44603301f91e54`, Apache-2.0)
  - Text encoder: `Qwen3-4B-Q5_K_M.gguf` (`sha256: aca596860e8cb40af6539e3f2ea40df305f42515deac56d49c08d39a02e6533f`, Apache-2.0)
  - VAE: `flux2-vae.safetensors` (`sha256: ca70d2202afe6415bdbcb8793ba8cd99fd159cfe6192381504d6c4d3036e0f04`, Apache-2.0)
  - Excluded model respected: `flux-2-klein-base-9b-Q4_K_M.gguf` was **not** used (FLUX Non-Commercial License).
- **Sampling Configuration:** `1536×1024`, `steps=4`, `sampler=euler`, `BasicGuider` (no CFG; negative constraints enforced via positive structural wording + Gate v2.0.0 visual rejection criteria).
- **Provenance & Workflow Records:**
  - [CA-1 provenance](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca1-s4101-n4.provenance.json) · [workflow](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca1-s4101-n4.workflow.json)
  - [CA-2 provenance](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca2-s4202-n4.provenance.json) · [workflow](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca2-s4202-n4.workflow.json)
  - [CA-3 provenance](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca3-s4303-n4.provenance.json) · [workflow](file:///home/jd/Survival_Guide_publication_recovery/project/publication/assets/Z04-S02-cloth-straining/corrective-action-20261206/Z04-S02-cloth-straining-ca3-s4303-n4.workflow.json)
- **Usage Rights:** Project-original outputs generated exclusively from Apache-2.0 local weights with zero third-party input images.
- **Total External / API / Licensing Cost:** **`$0.00`** (72.2 s total local GPU render time across all 3 candidates).

---

## 10. Recommendation & Justification

1. **Primary Recommendation — Commission/Capture Method 1 Original Field Photography (Preferred):**  
   **None of the 3 locally generated candidates passes the mandatory 5/5 non-compensatory minimums** for Equipment Authenticity, Physical Feasibility, and Procedural Accuracy under Visual Acceptance Gate v2.0.0. Rather than repeating the v1.2 mistake of rationalizing 1:1 physical defects to force a synthetic PASS, the publication should capture an **authentic original field photograph** (stainless steel camping cup held cleanly by its side handle, clean stainless camping pot, clean tightly woven cotton cloth visibly tied around the pot rim with cloth overhang clamped beneath the cord and visible knot, slightly cloudy lake water with fine organic debris, natural overcast daylight). This requires ~10 minutes of real-world staging, incurs `$0` licensing/API cost, achieves guaranteed 5/5 physical/equipment fidelity, and matches the photographic publication objective set by the original reference guides.
2. **Best Synthetic Candidate for Owner Inspection — Candidate 3 (`Z04-S02-cloth-straining-ca3-s4303-n4.png`):**  
   Among the 3 local workstation renders, **Candidate 3** is decisively the strongest (eliminating contrived birchbark, corroded tin cans, extra people, floating vessels, and dramatic bokeh). It is staged cleanly in `corrective-action-20261206/` and in [ASSET_REGISTRY.csv](file:///home/jd/Survival_Guide_publication_recovery/project/publication/ASSET_REGISTRY.csv) with its **honest `GATE FAIL` (4/5 on Equipment, Physics, and Procedure)** disposition intact, awaiting explicit owner direction before any further action.

**Stopped at Owner Acceptance Gate: `VISUAL_CORRECTIVE_ACTION_AWAITING_OWNER_ACCEPTANCE`.**
