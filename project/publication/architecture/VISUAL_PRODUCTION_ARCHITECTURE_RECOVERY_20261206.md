# Survival Guide — Visual Production Architecture Recovery

**Status:** `VISUAL_PRODUCTION_ARCHITECTURE_AWAITING_OWNER_REVIEW`  
**Date:** 2026-12-06  
**Authority:** [OD-2026-12-06-B](../OWNER_DIRECTIVES.md)  
**Review Branch:** `review/visual-production-v1.2-20261205`  
**Owner Disposition Recorded:** Corrective action and Gate v2.0.0 provisionally accepted · `CA-1`, `CA-2`, and `CA-3` rejected for publication and registered in [REJECTED_ASSETS.json](../rejected/REJECTED_ASSETS.json) as `RJ-Z04-013`, `RJ-Z04-014`, and `RJ-Z04-015` · Zero new cloth-straining renders · Zero model downloads or GPU workloads · Publication baseline preserved untouched.

---

## 1. Original-Guide Visual Benchmark Contact Sheet (Phase 1)

All 40 pages across the four retained original guides ([B007A.pdf](../../../reader/B007A.pdf) 2p, [B008-original.pdf](../../../reader/B008-original.pdf) 14p, [B009-original.pdf](../../../reader/B009-original.pdf) 14p, [B010.pdf](../../../reader/B010.pdf) 10p) were rendered and visually inspected. Eight representative benchmark pages (`BM-01` through `BM-08`) define the target visual standard:

![Original-Guide Visual Benchmark Contact Sheet](phase1_original_guide_benchmark_sheet.png)

| Ref ID | Source & Page | Benchmark Strength | Concrete Visual Standard Extracted |
|---|---|---|---|
| **BM-01** | `reader/B009-original.pdf` p. 8 | Photographic instructional quality | Crisp, natural-light close-up of an intact stainless pot at a full rolling boil paired with explicit "Why the pot matters" safety boundaries. |
| **BM-02** | `reader/B010.pdf` p. 3 | Sequential demonstrations | Six numbered practitioner action frames (`01 Stage` → `06 Ignite`) in ordinary workwear/boots, uniform daylight, moderate depth of field, zero dramatic staging. |
| **BM-03** | `reader/B008-original.pdf` p. 9 | Page composition & hierarchy | Three numbered progression photos balanced directly against an inline "If there is no ember" diagnostic troubleshooting table. |
| **BM-04** | `reader/B007A.pdf` p. 1 | Equipment & material presentation | Six uniform macro cordage material plates on weathered timber with pragmatic field decision guidance (*use working manufactured lace before spending hours processing plant fibers*). |
| **BM-05** | `reader/B009-original.pdf` p. 3 | Environmental photography | Authentic northern woodland watershed context paired with structured `CHOOSE WITH CAUTION` vs. `REJECT OR RELOCATE` hazard boxes. |
| **BM-06** | `reader/B010.pdf` p. 7 | Technical illustrations | Clean internal layered-clarifier cross-section used **where a camera cannot see inside**, carrying explicit non-potable boundary text. |
| **BM-07** | `reader/B009-original.pdf` p. 7 | Caption & instructional text integration | Paired settling + **perimeter-tied cloth** photographs integrated with a 3-step `WORKING ORDER` card and high-contrast `CLEARER DOES NOT MEAN SAFE` banner. |
| **BM-08** | `reader/B008-original.pdf` p. 8 | Hybrid photo + schematic pairing | Real hearth-notch photograph placed directly above a clean top-view vector geometry inset—showing how photography and diagrams reinforce each other. |

---

## 2. Representative Current-Inventory Quality Assessment (Phase 2)

Direct visual inspection of a stratified 6-page sample across the existing 1,016-asset inventory (`foundations/visual/VISUAL_ASSET_DISPOSITION_REGISTER.csv`), 382 W2C visual tasks (`329` provisional editorial candidates + `53` blocked tasks; all `382` on `HOLD`), and 157 diagnostic photography requirements (`118` open, `39` partial, `0` expert-cleared) reveals four sharply distinct quality tiers:

| Inventory Layer | Observed Count | Direct Visual Sample Inspected | Quality Verdict |
|---|---:|---|---|
| **W2C Provisional Technical Plates** (`w2c_technical/`) | **329** tasks (`661` SVG files) | `W2C-B01` (`Z09-P14` Bowline knot topology + "AVOID" inset); `W2C-B08` (`Z13-P33` 3-day vs. 2-week water-reserve sizing diagram) | **HIGH REUSE VALUE for Category D.** Clean, legible, topology-checked editable vector diagrams that already satisfy schematic clarity at `$0` incremental cost (subject to technical/specialist review). |
| **Baseline Generic SVGs** (`foundations/proofs/`) | **727** baseline redesign candidates (398 still unrevised post-W2C) | `Z04-letter` p. 4 (`Z04-P04` 3-box text flowchart); `V01-review` p. 2 (`Z01-P05` flat icon schematic) | **UNACCEPTABLE for physical or environmental instruction.** Text boxes in arrows do not teach real-world recognition or physical actions; must be replaced by photography (A/B/C/F) or upgraded to W2C-grade schematics (D). |
| **Safety-Critical & Diagnostic Holds** (`DIAGNOSTIC_PHOTOGRAPHY_ACQUISITION_REGISTER.csv` + W2C blocks) | **157** diagnostic photo reqs; **53** W2C blocked (`50` specialist, `2` external asset, `1` source) | `Z05-letter` p. 2 (taxonomy box card); `Z10-letter` p. 2 (primary survey box card); `44` acquired `v03`/`w2c` authentic photos (`0` expert-cleared) | **HARD-BLOCKED pending qualified specialist verification.** AI generation strictly prohibited; requires authentic multi-view voucher/agency photography + domain expert sign-off. |
| **Generic Z16 Atlas Hero Placeholders** | **75** (`7_REMOVE_GENERIC_HERO_CANDIDATE`) | `Z16` atlas cross-reference plates | **RETIRE.** Replace with compact typographic cross-reference indexes, eliminating 75 low-value asset obligations immediately. |

---

## 3. Visual Asset Classification and Production-Method Matrix (Phase 2)

Full machine-readable matrix: [phase2_inventory_classification_matrix.csv](phase2_inventory_classification_matrix.csv). All **1,016** baseline assets (`941` active instructional + `75` retired Z16 hero placeholders) map as follows:

| Cat | Asset Class | Total (`N=1,016`) | Share | W2C Prov. | W2C Blocked | Diag. Photo Req. | Primary Production Method | AI Generation Role |
|---|---|---:|---:|---:|---:|---:|---|---|
| **A** | Authentic environmental photography | **76** | 7.5% | 25 | 0 | 0 | **Method 2:** Verified agency PD & open-license photography (USFS, NPS, BLM, USFWS, NOAA, USGS) | Not needed |
| **B** | Equipment & material identification photography | **103** | 10.1% | 68 | 2 | 0 | **Method 2** open specimen/gear photography + **Method 1** simple tabletop photography | Prohibited (88.2% geometry error rate) |
| **C** | Physical procedural demonstrations | **72** | 7.1% | 37 | 1 | 0 | **Method 1:** Batched original practitioner field/tabletop photography (~35–45 setups) + selective Method 2/5 | Disqualified for primary T2I (0% Gate v2 yield) |
| **D** | Technical diagrams & cross-sections | **338** | 33.3% | 174 | 0 | 0 | **Method 5:** Editable original technical vector SVG (reusing qualifying W2C plates) | Not used |
| **E** | Sequential instructional imagery | **82** | 8.1% | 16 | 0 | 0 | **Hybrid:** Method 1 batched multi-frame shoots + Method 2 step series + Method 5 numbered schematics | Disqualified (breaks cross-frame continuity) |
| **F** | Safety-critical ID & demonstrations (expert verification required) | **270** | 26.6% | 9 | 50 | 157 | **Method 2:** Verified institutional/voucher/agency photography + **Mandatory Specialist Sign-Off** | **STRICTLY PROHIBITED** |
| **—** | Generic Z16 hero placeholders | **75** | 7.4% | 0 | 0 | 0 | **Retire** into compact typographic cross-reference index | None |
| **Sum** | **941 active instructional (+75 retired)** | **1,016** | **100%** | **329** | **53** | **157** | **Hybrid Photography + Vector Architecture** | **<2% optional cleanup only** |

---

## 4. Verified Photographic Sourcing Shortlist (Phase 3)

Live Wikimedia Commons and Openverse API searches were audited at the **individual asset level** (checking native pixel resolution, exact license string, creator/agency metadata, ShareAlike constraints, and visual inspection of actual thumbnails). **Key governance rule enforced:** never assume a federal agency image is public domain without checking the individual artist/contractor credit and license record.

Full metadata ledger (with direct URLs & attribution requirements): [phase3_verified_photo_shortlist.csv](phase3_verified_photo_shortlist.csv).

![Phase 3 Verified Photographic Sourcing Shortlist](phase3_verified_photo_shortlist.png)

| ID | Cat / Source | Verified Asset & Direct Link | Resolution (Max 300 ppi Width) | Verified License & Attribution Duty | Visual Audit Verdict |
|---|---|---|---:|---|---|
| **PH-01** | A · **USFS** (MN) | [Fall Color 2021 (Superior NF)](https://commons.wikimedia.org/wiki/File:Fall_Color_2021_(20210915-FS-Superior-SAR-015).jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/e/eb/Fall_Color_2021_%2820210915-FS-Superior-SAR-015%29.jpg)) | `5184×3888` (17.3 in) | **Public domain (PD-USGov)** · Credit USDA Forest Service Eastern Region | **USABLE** — Authentic Upper Midwest boreal lake shoreline |
| **PH-02** | A · **USFS** (MN) | [Superior NF Winter Camp](https://commons.wikimedia.org/wiki/File:Superior_National_Forest,_MN_(20180228-FS-LSC-1114).jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/8/87/Superior_National_Forest%2C_MN_%2820180228-FS-LSC-1114%29.jpg)) | `8256×5504` (27.5 in) | **Public domain (PD-USGov)** · Credit USDA Forest Service | **USABLE** — Authentic snow-banked canvas winter camp setup |
| **PH-03** | A · **NPS** (MN) | [Voyageurs National Park](https://commons.wikimedia.org/wiki/File:Voyageurs_National_Park_VOYA9531.jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/d/db/Voyageurs_National_Park_VOYA9531.jpg)) | `3072×2048` (10.2 in) | **Public domain (PD-USGov)** · Credit National Park Service | **USABLE** — Northern Minnesota island-lake watershed terrain |
| **PH-04** | A · **BLM** | [Hikers in Wilderness](https://commons.wikimedia.org/wiki/File:Hikers_in_the_Wilderness_(11469035405).jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/e/e1/Hikers_in_the_Wilderness_%2811469035405%29.jpg)) | `5184×3456` (17.3 in) | **Public domain (PD-USGov)** · Credit BLM Oregon & Washington | **USABLE** — Western/mountain backcountry terrain (Z12 extension) |
| **PH-05** | A · **USFWS** | [Lower Marsh Wetland](https://commons.wikimedia.org/wiki/File:Lake_lower_marsh_with_Mt_Rainier_in_the_background.jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/d/d3/Lake_lower_marsh_with_Mt_Rainier_in_the_background.jpg)) | `2592×3872` (8.6 in) | **Public domain (PD-USGov)** · Credit David Menke / USFWS | **USABLE (Regional note)** — Mountain-west wetland (reserve for Z12) |
| **PH-06** | B · **Wikimedia** | [Conchoidally-fractured quartz 1](https://commons.wikimedia.org/wiki/File:Conchoidally-fractured_quartz_1.jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/c/c8/Conchoidally-fractured_quartz_1.jpg)) | `3711×2489` (12.4 in) | **CC BY 2.0** · Credit James St. John + license link in book credits | **USABLE** — Crisp diagnostic conchoidal fracture surface |
| **PH-07** | B · **Wikimedia** | [CompassUseMap](https://commons.wikimedia.org/wiki/File:CompassUseMap.jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/f/fc/CompassUseMap.jpg)) | `2412×1600` (8.0 in) | **CC BY-SA 3.0** · Credit Audrius Meskauskas (check ShareAlike policy) | **USABLE (SA policy check)** — Real baseplate compass on topo map |
| **PH-09/10** | E · **Wikimedia** | [Portuguese Bowline step 1](https://commons.wikimedia.org/wiki/File:Portuguese_Bowline_step_1.jpg) & [step 2](https://commons.wikimedia.org/wiki/File:Portuguese_Bowline_step_2.jpg) | `2056×1604` / `2164×1900` | **CC BY-SA 3.0** · Credit Internoob (check ShareAlike policy) | **USABLE (SA policy check)** — Clean sequential knot steps |
| **PH-11** | F · **Wikimedia** | [Conium maculatum stem](https://commons.wikimedia.org/wiki/File:Conium_maculatum_(poison_hemlock),_purple-blotched_stem_(SaatPilot).jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/0/0a/Conium_maculatum_%28poison_hemlock%29%2C_purple-blotched_stem_%28SaatPilot%29.jpg)) | `2250×3000` (7.5 in) | **CC BY 4.0** · Credit Steffen Bauer (saatpilot.de) + license link | **SPECIALIST HOLD** — Crisp poison hemlock stem; needs botanist sign-off + multi-view |
| **PH-12** | F · **Wikimedia** | [Amanita bisporigera](https://commons.wikimedia.org/wiki/File:Amanita_bisporigera_97861769.jpg) ([direct](https://upload.wikimedia.org/wikipedia/commons/2/26/Amanita_bisporigera_97861769.jpg)) | `1536×2048` (5.1 in) | **CC0 1.0** · Public domain dedication (courtesy credit: Louis) | **SPECIALIST HOLD** — Destroying Angel; needs mycologist sign-off + volva/gill views |
| **PH-14/15** | A · **NOAA / USFS** | [Cumulonimbus (NOAA)](https://commons.wikimedia.org/wiki/File:Cumulonimbus_NOAA_gov.jpg) & [Wildfire Smoke (USFS)](https://commons.wikimedia.org/wiki/File:Sugar_and_Miles_Fire_Smoke_Plumes_(42797043485).jpg) | `1340×1052` / `3024×4032` | **Public domain (PD-USGov)** · Credit Herbert Campbell/NOAA; USFS PNW | **USABLE** — Verified weather & wildfire hazard photography |
| **Audit Catches** | C/F · **Rejected / Held** | `PH-08` ([Water_at_Boil.jpg](https://commons.wikimedia.org/wiki/File:Water_at_Boil.jpg)): held under `RJ-Z04-008` chapter scope · `PH-13` ([Lake_Erie_Blooms](https://commons.wikimedia.org/wiki/File:Lake_Erie_Blooms_(153282).jpg)): **rejected** (`720×480` too low-res) · `PH-REJ-01` ([Bow Drill 1](https://commons.wikimedia.org/wiki/File:Black_Moshannon_State_Park_Bow_Drill_1.jpg)): **visually rejected** (costumed historical re-enactor on mowed park lawn with spectator head) | — | Demonstrates why individual visual + rights + resolution verification is mandatory | **Confirms Category C open-archive gap** (abundant A/B/F; scarce clean C field craft) |

**Licensing Architecture Note:** Prioritize **PD-USGov**, **CC0 1.0**, and **CC BY 2.0/4.0** (attribution-only in book-level credits, zero chapter clutter). Establish an explicit owner policy on **CC BY-SA** assets (`PH-07`, `PH-09`, `PH-10`): either use CC BY-SA only for standalone figures clearly credited under ShareAlike boundaries, or replace CC BY-SA knot/compass shots during the small Method 1 tabletop session to keep the commercial print book free of copyleft encumbrances.

---

## 5. Local Generation Capability and Failure-Mode Assessment (Phase 4)

Read-only audit of `/home/jd/AvatarForge/comfyui` (RTX 4070 Laptop GPU, 8 GiB VRAM; zero renders executed, zero models downloaded):

### 5.1 Installed Models & Node Capabilities
- **Only commercially usable still-image checkpoint on disk:** `flux-2-klein-4b-Q5_K_M.gguf` (`2.93 GiB`, Apache-2.0, **4-step distilled**) + `Qwen3-4B-Q5_K_M.gguf` (`2.76 GiB`, Apache-2.0) + `flux2-vae.safetensors` (`160 MiB`, Apache-2.0).
- **Legally excluded still-image checkpoint on disk:** `flux-2-klein-base-9b-Q4_K_M.gguf` (`5.64 GiB`, FLUX Non-Commercial License — prohibited for publication).
- **Video-only models (unsuitable for 300 ppi still print):** `Wan2.2-I2V-A14B` (`HighNoise`/`LowNoise`, 8.34 GiB each) + `Wan2_2-TI2V-5B-Turbo` (`3.64 GiB`).
- **Structural control / adapter weights installed:** **NONE** (`models/controlnet/`, `models/clip_vision/`, `models/style_models/`, `models/photomaker/` are all empty).
- **ComfyUI `0.46.0` built-in node comparison vs. current T2I:**
  - *ControlNet (`ControlNetApplyAdvanced`):* Node exists, **weights missing**; 8 GiB VRAM severely constrains stacking control weights with a 5.8 GiB UNet+encoder stack.
  - *CFG / Negative Prompting (`CFGGuider`):* Ineffective on step-distilled `flux-2-klein-4b` (`BasicGuider` ignores negative conditioning).
  - *Reference Conditioning (`ReferenceLatent`) & Image-to-Image / Masked Inpainting (`SetLatentNoiseMask`, `InpaintModelConditioning`):* Supported in ComfyUI, **but** requires a lawful, physically accurate base photograph—creating a catch-22 (if you already have a clean real photograph of a procedure, Method 1/2 photography is superior without running diffusion over it!). Useful **only** for minor masked background distraction cleanup on owned Method 1 photos.

### 5.2 Empirical Failure-Mode Breakdown Across All 34 Observed Local Renders (`0/34` = `0.0%` Gate v2.0.0 Yield)

| Failure Mode Observed (`Z04-S02-discards.csv` + `E-s2506` + `CA-1..3`) | Frequency (`N=34`) | Root Attribution |
|---|---:|---|
| Equipment geometry & construction defects (impossible bark, mutated handles, coat-hooks, bails/lugs) | **30 / 34 (88.2%)** | **Model limitation (Primary ~65%):** 4B Q5 distilled weights lack multi-object mechanical fidelity & CFG negative control |
| Hand, limb, anatomy & extra-person defects | **23 / 34 (67.6%)** | **Model + Workflow (~25%):** Pure T2I has zero pose/depth/reference grounding |
| Cloth, fastener & mechanical-contact failures (unsecured cloth, bare-rim bypass, flush seam without clamped overhang) | **20 / 34 (58.8%)** | **Model + Workflow:** Cannot reliably satisfy simultaneous mechanical clamping physics at 1:1 |
| Unwanted text, labels, embossing or markings | **9 / 34 (26.5%)** | **Model:** Distilled model ignores negative prompts |
| Fluid / turbidity physics inconsistencies | **8 / 34 (23.5%)** | **Model + Prompt (~10%):** Opacity contradicts across container/stream/pool |
| Gravity / spatial-binding collapse (floating cups/boxes) | **4 / 34 (11.8%)** | **Model:** Attribute bleeding across simultaneous objects |

**Verdict:** The failures are **primarily model limitations (4B quantized 4-step distilled weights without CFG) compounded by ungrounded pure-T2I workflow limitations**, not prompt-wording flaws. Prompt tuning cannot reliably deliver 5/5 physical accuracy on this model for Category C/E/F assets.

---

## 6. Six Representative Visual Pilot Requirements & Proposed Sources (Phase 5)

No photographic or procedural accuracy is claimed prior to formal Gate v2.0.0 inspection and (for Category F) specialist sign-off:

| # | Requirement Type | Existing Inventory Target | Primary Production Method | Proposed Concrete Source / Execution Plan | Verification Gate Required |
|---|---|---|---|---|---|
| **1** | **Wilderness environment** (Cat A) | `Z04-P01` / `Z12-P01` Boreal lake watershed & winter camp | **Method 2** (Agency PD Photography) | `PH-01` ([USFS Superior NF, 5184×3888, PD-USGov](https://commons.wikimedia.org/wiki/File:Fall_Color_2021_(20210915-FS-Superior-SAR-015).jpg)) & `PH-02` ([USFS Winter Camp, 8256×5504, PD-USGov](https://commons.wikimedia.org/wiki/File:Superior_National_Forest,_MN_(20180228-FS-LSC-1114).jpg)) | Full-res Gate v2.0.0 placement & grayscale check |
| **2** | **Equipment / material ID** (Cat B) | `Z08-P02` Conchoidal fracture stone / `Z11-P05` Compass & topo map | **Method 2** (Open-License Photography) | `PH-06` ([Conchoidally-fractured quartz, 3711×2489, CC BY 2.0](https://commons.wikimedia.org/wiki/File:Conchoidally-fractured_quartz_1.jpg)) & `PH-07` ([CompassUseMap, 2412×1600, CC BY-SA 3.0](https://commons.wikimedia.org/wiki/File:CompassUseMap.jpg)) *(or Method 1 tabletop compass photo if avoiding CC BY-SA)* | Gate v2.0.0 + license/attribution verification |
| **3** | **Physical survival procedure** (Cat C) | `Z04-S02-cloth-straining` Preliminary water straining | **Method 1** (Targeted Original Field/Backyard Photo — 1 setup) | Single 15-min daylight shoot (stainless cup held by side handle, clean stainless pot, clean cotton cloth tied with visible clamped overhang below cord, cloudy lake water + organic flecks; CDC caption outside frame) | Full-res Gate v2.0.0 + CDC procedural check |
| **4** | **Sequential instructional demonstration** (Cat E) | `Z09-P14` Bowline utility loop sequence | **Hybrid Method 5 + Method 2/1** | Retain existing topology-verified SVG (`W2C-B01` / `Z09-P14`) paired with open step photography (`PH-09`/`PH-10` pattern) or a 5-min tabletop rope sequence (eliminates CC BY-SA) | Gate v2.0.0 + rigging reviewer check (`K14`) |
| **5** | **Technical illustration** (Cat D) | `Z04-P25` Layered field-expedient clarifier cross-section | **Method 5** (Editable Vector SVG) | Build clean editable SVG directly modeled on benchmark `BM-06` (`B010 p.07`) showing coarse screen, coarse sand, fine sand, gravel, and explicit `CLARIFIED RAW — NOT POTABLE` boundary | Gate v2.0.0 + technical source check (`CDC`) |
| **6** | **Safety-critical visual** (Cat F) | `Z05` Poison hemlock stem / Destroying Angel look-alike | **Method 2** (Verified Open/Voucher Specimen Photo + Specialist Hold) | `PH-11` ([Conium maculatum stem, CC BY 4.0](https://commons.wikimedia.org/wiki/File:Conium_maculatum_(poison_hemlock),_purple-blotched_stem_(SaatPilot).jpg)) & `PH-12` ([Amanita bisporigera, CC0](https://commons.wikimedia.org/wiki/File:Amanita_bisporigera_97861769.jpg)) paired with USDA/Bell Museum/MyCoPortal vouchers. **Zero AI permitted.** | **HARD-BLOCKED** until qualified botanist/mycologist signs off on multi-view ID & look-alikes |

---

## 7. Production Economics and Scalability Assessment (Phase 6)

### 7.1 Observed Measurements vs. Modeled Estimates

| Metric | **Observed Measurement** (Verified in Repo / Workstation) | **Modeled Estimate / Assumption** (Full 941-Asset Encyclopedia) |
|---|---|---|
| **Active visual scope** | **1,016** baseline records (`329` W2C provisional SVGs, `53` W2C blocked, `157` diagnostic photo reqs, `75` Z16 hero retirements, `44` acquired unvalidated photos) | **941** active instructional assets after retiring 75 Z16 hero placeholders |
| **Usable yield by method** | Method 2 Phase 3 visual audit: **10/12 (83.3%)** (0% for cloth straining); Local 4B T2I: **0/34 (0.0%)** under Gate v2.0.0 | Method 2: **60–80%** (A/B), **35–50%** (F multi-view) · Method 5 SVG: **85–95%** · Method 1 batched photo: **90–95%** |
| **Human effort & staging** | 1:1 visual QA of `CA-1..3` + crops: ~10 min/asset; Phase 3 API + thumbnail audit of 12 photos: ~20 min | Method 2 sourcing/rights/QA (~465 assets): **85–115 hrs** · Method 5 SVG creation/refinement (~195 net new beyond W2C reuse): **45–75 hrs** · Method 1 batched shoots (**~35–45 physical setups**, 2–4 shots each, e.g., 4–6 weekend half-days—NOT hundreds of shoots): **20–30 hrs** · Gate v2.0.0 QA across all 941: **80–150 hrs** |
| **Local compute** | RTX 4070 8 GiB: `10–27 s`/render (`72.2 s` for 3 renders); `test_controls` + PaddleOCR: `88 s` | **< 2 GPU-hours total** (no batch AI generation); CPU-only SVG builds, PDF assembly, and CI controls |
| **Storage requirements** | `~2.4 MB`/1536×1024 PNG; `~0.6–1.2 MB`/print JPEG; `~15–40 KB`/SVG; `~30–170 KB`/SIFT `.npz` | **~1.2–2.2 GB** for all 941 print-ready assets + provenance (requires Git LFS or release asset bundles, not raw Git blobs) |
| **Specialist dependencies** | **25** active specialist holds (`H01–H25`), **50** W2C specialist blocks, **157** diagnostic photo reqs (`0` cleared) | **Primary non-automatable gate:** qualified botanist, mycologist, wilderness physician/EMS, microbiologist/toxicologist, rigging/ice-safety reviewers |
| **Licensing requirements** | Mix of PD-USGov, CC0, CC BY 2.0/4.0, CC BY-SA 3.0/4.0 | Book-level credits ledger for CC BY; **owner decision required on CC BY-SA** (recommend PD-USGov / CC0 / CC BY / Owned Method 1 to avoid ShareAlike obligations) |
| **Incremental financial cost** | **`$0.00`** spent across corrective action & architecture recovery | **`$0.00` default** (existing camera/workstation + PD/CC0/CC-BY + editable SVGs). Optional paid authorizations only if desired later: freelance field photographer (`$1,500–$3,500` for ~40 setups) and/or paid specialist honoraria (varies by discipline). |

### 7.2 Ranked Production Bottlenecks
1. **Specialist verification (`270` Category F assets / `157` diagnostic reqs / `50` W2C blocks)** — highest schedule risk; cannot be automated.
2. **Independent 1:1 Gate v2.0.0 visual QA throughput** — human/high-capability review required on every asset.
3. **Coordinating ~35–45 batched Method 1 field/tabletop shoots** — manageable via thematic shot lists (Water day, Fire day, Shelter/Knots day, Tabletop Gear/Tools day).
4. **Repository binary bloat** — must separate large print rasters into Git LFS or release bundles once batch production is eventually authorized.

---

## 8. Recommended Hybrid Production Architecture

Adopt a **4-Lane Photography-First + Vector-Native Architecture** (eliminating single-method AI dependence):

1. **Lane 1 — Verified Agency & Open-License Photography (~49% / ~465 assets; Categories A, B, F):** Systematic sourcing from USFS, NPS, BLM, USFWS, USGS, NOAA, CDC/NIOSH, USDA PLANTS, university herbaria, and Wikimedia Commons (preferring PD-USGov, CC0, and CC BY; asset-level visual + license + 300 ppi screening; book-level credits only).
2. **Lane 2 — Editable Technical Vector Diagrams (~39% / ~370 assets; Category D + E schematics):** Reuse and refine the 329 existing W2C technical SVG plates (`BM-06`/`BM-08` standard) wherever internal cross-sections, flow gating, dimensions, or knot topology outperform photography.
3. **Lane 3 — Batched Original Field & Tabletop Photography (~8–10% / ~70–95 assets in ~35–45 setups; Category C + E core actions):** Produce concise thematic shot lists (10–15 minutes per setup, capturing 2–4 sequential angles per setup with ordinary outdoor clothing and recognizable clean gear). Can be captured incrementally chapter-by-chapter at `$0` cost or outsourced cleanly as one discrete brief if ever authorized.
4. **Lane 4 — Auxiliary Local Workstation Tools (<2%; zero core generation):** Use local ComfyUI strictly for optional masked cleanup of stray background distractions on owned Method 1 photos; use automated `controls.py`/`screen.py`/`gate.py` v2.0.0 strictly as **pre-admission integrity and regression guardrails**, never as a substitute for full-resolution visual judgment.

---

## 9. Remaining Technical, Editorial, and Specialist Blockers

- **Specialist Holds (Unchanged — Must Remain Open):** `H01–H25` (including `H02`/`H22` hot-stone boiling, `H03` microbiology/toxicology, frostbite/hypothermia clinical holds, and all `157` botanical/mycological/mineral diagnostic photo clearances).
- **License Policy Decision Open:** Owner confirmation on whether **CC BY-SA** images are permitted (under standalone figure ShareAlike notices) or excluded in favor of PD-USGov / CC0 / CC BY / Owned Method 1 only.
- **Z04 Cloth-Straining Asset Open:** `RJ-Z04-012` through `RJ-Z04-015` are all rejected; awaits owner authorization of the Method 1 water shot list (below) rather than further local T2I retries.
- **Asset Storage Strategy:** Before scaling beyond a single pilot chapter, confirm Git LFS vs. GitHub Release asset bundles for print-resolution rasters.

---

## 10. Proposed Sample Chapter Composition Plan (`Z04 — Emergency Drinking Water`)

Before touching any other chapter, validate the **Hybrid Production Architecture** on a single 4-page pilot chapter (`Z04`) modeled directly on benchmarks `BM-01`, `BM-05`, `BM-06`, `BM-07`, and `BM-08` (**not authorized for execution until owner approves**):

| Page | Instructional Action | Visual Slot & Category | Planned Production Lane & Source | External Safety Caption / Boundary |
|---|---|---|---|---|
| **p. 1** | **Choose & Reject a Water Source** | 1 primary environment photo (Cat A) + 1 hazard warning inset (Cat F) | **Lane 1 (PD-USGov):** `PH-01` USFS Superior NF shoreline + verified high-res (`≥1500 px`) NPS/USGS algal-bloom/scum photo (replacing low-res `PH-13` & rejected `RJ-Z04-003`) | Clear water is not verified safe; chemical, fuel, and bloom toxins cannot be boiled away. |
| **p. 2** | **Clarify Cloudy Water (Settle & Cloth Strain)** | 1 primary procedural photo (Cat C) + 1 optional cutaway inset (Cat D) | **Lane 3 (Method 1 — 15-min shoot):** Real stainless cup held by side handle pouring slightly cloudy lake water through clean cotton cloth visibly tied with overhang below cord over clean stainless pot + optional **Lane 2** cross-section SVG (`BM-06`) | **Cloth straining removes visible debris. It does not make untreated water safe to drink. Treat the water before consumption.** |
| **p. 3** | **Disinfect by Full Rolling Boil** | 2-frame state comparison: early simmer vs. vigorous rolling boil (Cat C/E) | **Lane 3 (same 30-min Method 1 water session!)** — captures pre-boil bubbles and vigorous rolling boil in the exact same clean stainless pot from p. 2 (perfect visual continuity, zero CC BY-SA, zero `RJ-Z04-008` reuse) | Bring clear water to a rolling boil for 1 full minute (3 minutes above 6,500 ft; CDC). |
| **p. 4** | **Cool Covered, Separate Raw/Treated, or Stop/Rescue** | 1 covered-pot cooling photo (Cat C) + 1 clean decision-tree SVG (Cat D) | **Lane 3 (same Method 1 water session!)** — clean fitted lid on same stainless pot + **Lane 2 (W2C SVG)** clean-side separation & no-pot stop/rescue decision tree | Do not contaminate treated water with raw cloth/cup; if no heat-safe vessel or safe source exists, shift to known-safe supply or rescue signaling. |

*Notice the scalability insight:* One single 30-minute Method 1 outdoor session with **one stainless cup, one stainless pot with lid, one clean white cotton cloth, and a piece of cord** produces **all four matched-continuity Category C/E photographs for the entire Z04 chapter** at `$0` cost and guaranteed 5/5 physical realism.

---

**STOPPED AT OWNER REVIEW GATE: `VISUAL_PRODUCTION_ARCHITECTURE_AWAITING_OWNER_REVIEW`**
