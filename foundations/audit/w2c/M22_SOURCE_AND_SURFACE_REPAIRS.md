# M22 source and instruction-surface repairs

**Status: verified editorial checkpoint. Publication HOLD.**

This audit compares the current integration inputs with recovered commit `a4d44d04963aab87c594ddfa7f81b53f49c0dc89`. The earlier reported unpushed pass of 45 cards and 21 claims was unavailable. It is not counted as recovered or completed work. The changes below are newly verified repairs made during this continuation. The final input hashes, review receipts and controller accounting are recorded below.

The exact before/after manuscript fields, evidence rows, source locators, proposal hashes, diagram specifications and snapshot hashes are in [M22_CHANGESET.json](M22_CHANGESET.json). The JSON preserves source text as audit data. This report explains the scope and the limits without repeating that full record.

## Verified scope

- 239 changed manuscript fields on 46 existing cards in 8 files.
- 19 changed diagram specifications, repairs to existing plate builders, and one formal new W2C supersession: `Z02-P49` in `W2C-R3`.
- 14 new source rows, 18 new bounded claim rows, and 27 decisions, `W2C-E136` through `W2C-E162`.
- All 1,016 manuscript page IDs and all 16 zones are retained. No manuscript page is added or removed.
- The Z16 atlas manuscript remains byte-identical to the recovered baseline. Owner acceptance and all specialist signoffs remain pending.

| Manuscript | Changed cards | Changed fields |
| --- | ---: | ---: |
| `07-f06-z04-water.cards` | 1 | 2 |
| `08-f07-z02-shelter.cards` | 10 | 53 |
| `10-p09-z09-tools.cards` | 1 | 2 |
| `11-p10-z11-navigation.cards` | 3 | 7 |
| `12-p11-z12-environments.cards` | 13 | 59 |
| `14-p13-z13-utilities.cards` | 3 | 34 |
| `15-p14-z14-preservation.cards` | 13 | 76 |
| `16-p15-z15-disasters.cards` | 2 | 6 |

## What the repair changes

**Winter exposure and shelter.** E25 was being used for claims beyond its verified scope. The repairs replace its operational citations with bounded CDC, NWS, NPS and manufacturer support. They remove universal vent arrangements, unsupported snow-roof or snowbridge assurances, fixed temperature or timing triggers, and guaranteed snowshoe performance. Equipment instructions remain model-specific. Avalanche warning signs do not establish stability or travel qualification. The Ready.gov winter-weather fetch returned HTTP 403; this pass does not claim live re-verification of E25.

**Carbon monoxide and stranded vehicles.** The vehicle figure no longer uses a smell as a CO detector. Late actual-image and instruction-surface review then found residual “carbon-monoxide-safe” wording in the Z12-P09 objective, “zero CO sleep” in its diagram stages, and an action that put shutdown before CO escape. Four additional field corrections address the objective, third action, stop rule and diagram. The current card retains the bounded NWS emergency heating interval, safe exhaust access, staying awake and no garage operation. It states that these precautions do not certify safe air and requires immediate fresh-air escape for suspected CO without delay for equipment checks or shutdown. The charging card separately uses an engine-off editorial boundary. These restrictions do not validate equipment or guarantee safe air.

**Marine travel and tides.** Opposing current and wind, fog, and route-specific coast restrictions receive separate source support. Falling tide alone does not clear a route; prior wave wash and dry sand do not establish a safe boundary. The warning-tier plate names NWS Grand Rapids, with the actual local forecast product governing. No boat-specific safe operating threshold is supplied.

**Produce, storage and freezing.** Harvest and storage rules are narrowed to their stated crop and process. Unsupported universal morning-harvest, stem-length, packing-medium and mulch-depth prescriptions are removed. Rotten produce follows a discard route and remains out of food; trimming minor damage applies only to otherwise sound produce. Freezer loading concerns freezing rate and quality, while outage discard decisions retain their per-food guidance.

**Water containers.** W46 addresses food-grade status, vessel history and physical suitability. W35 keeps washing and its rinse before the sanitizer step; the sanitizer is emptied and the vessel air-dries before filling. A resin code or cleaning process does not qualify a former toxic-chemical container.

**Restoration and adjacent figure defects.** Z15-P42 replaces a universal restoration ladder with Xcel Energy's utility-specific Minnesota priorities and no household deadline. The bird comparison on Z06-P23 uses a protection/exclusion label rather than a toxicity label. The P29 hazard was shortened to “Discard rotten produce” after vector inspection found clipping/overlap; the condensation warning remains in stage 3.

**Caption-to-figure alignment.** Final actual-image review of all 27 changed figures found five captions that needed a more exact description of their generic schematics. Z12-P57 describes shoreline-hazard labels without inventing a moving-log scene or site-specific escape route. Z12-P74 describes the decision tree without a universal percentage threshold. Z14-P20 separates mesh size from fence height. Z14-P29 describes a storage sequence without inventing actual carrots or a thermometer, and Z14-P34 describes crop-specific harvest instructions without inventing literal crop rows. These corrections add two new baseline field differences on P20 and P74 and refine three already changed captions; the changed-card count remains 46.

The repairs above update independent instruction surfaces where required: manuscript actions and stop rules, stage labels, captions, diagram specs, SVG title/description and drawn labels. An edit to a card does not by itself update a hard-coded figure or frozen artwork.

## Bounded evidence additions

Each row below identifies the exact claim locator and its main limit. The JSON contains all 14 new source rows, all 18 claim rows, their complete conditions and limitations, and the primary retrieval receipts. W46, E64 and C29 reuse existing source records. The source record's historical checked date is distinct from this pass's retrieval date.

| Claim | Primary source and locator | Main limit |
| --- | --- | --- |
| `D36` | [Xcel Energy](https://newsroom.xcelenergy.com/news/xcel-energy-working-to-restore-power-to-customers-after-severe-storms-hit-minnesota): Minnesota storm update; crew priorities and Prepare and stay safe | This incident report sets no guaranteed household restoration time and does not authorize customer repairs. |
| `X38` | [NOAA National Weather Service](https://www.weather.gov/media/ffc/SafeBoatingPamphlet.pdf): Page 2: While on the Water, Stay Alert | No safe crossing threshold, boat-specific limit or generalized shallow-water calculation is given. The pamphlet's regional warning thresholds are not imported. |
| `X39` | [NOAA National Weather Service](https://www.weather.gov/safety/fog-boating): Boating in Fog: navigation and safety tips | Holding position is conditional on safety; a shoreline or a stopped vessel is not automatically safe. Craft-specific navigation and signaling rules still apply. |
| `X40` | [National Park Service, Olympic National Park](https://www.nps.gov/olym/planyourvisit/wilderness-coast.htm): General Information; Hike by the Tide; How to Use a Tide Chart; Headland Trails | Site-specific Pacific coast guidance, not clearance for another shoreline. No universal tide stage, dry line or bluff route establishes safe passage. |
| `P44` | [University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-carrots-and-parsnips): Harvest and storage: Carrots; Parsnips | No 10–12-inch winter-mulch prescription or guaranteed midwinter access. Do not generalize parsnip guidance to every root crop. |
| `P45` | [National Center for Home Food Preservation](https://nchfp.uga.edu/how/freeze/freeze-general-information/freezing-pointers/): Freezing Pointers | This is freezing-rate and quality guidance, not a per-food safety/discard rule. Apply the outage charts when temperature control is lost. |
| `P46` | [US Food and Drug Administration](https://www.fda.gov/food/buy-store-serve-safe-food/selecting-and-serving-produce-safely): Prepare Safely | No instruction authorizes cooking, canning or preserving rotten produce. Crop-specific storage and preservation suitability remain separate decisions. |
| `W46` | [CDC](https://www.cdc.gov/water-emergency/about/how-to-create-and-store-an-emergency-water-supply.html): Choosing a container; Don't use unsafe containers | A recycling resin code is not the source's acceptance test. Container selection is separate from cleaning and sanitizing under W35. |
| `E60` | [Centers for Disease Control and Prevention](https://www.cdc.gov/winter-weather/safety/stay-safe-during-after-a-winter-storm-safety.html): Outdoors: dress warmly and stay dry; be careful while traveling | Does not supply tent, snow-roof, avalanche, universal temperature or turnaround specifications. |
| `E61` | [Centers for Disease Control and Prevention](https://www.cdc.gov/winter-weather/safety/stay-safe-during-after-a-winter-storm-safety.html): Be careful while traveling; If you get stranded | These precautions reduce risk; none proves safe air. Immediate traffic, fire, flood or CO hazards require their own escape response. |
| `E62` | [Cascade Designs / MSR](https://support.cascadedesigns.com/hc/en-us/articles/35376984957459-How-do-I-prevent-or-reduce-tent-condensation): Sources of condensation; designed vents; rainfly spacing | Manufacturer-specific guidance. No universal vent size, air-quality guarantee, CO protection or snow-clearing interval. |
| `E63` | [NOAA National Weather Service](https://www.weather.gov/safety/winter-lake-effect-snow): First two content paragraphs | No universal onset time, visibility distance or safe travel threshold. |
| `E64` | [National Park Service](https://www.nps.gov/yose/planyourvisit/wildwinter.htm): What's Different about Backpacking in Yosemite during Winter?; Safety | Park-specific context; no universal sunset clock time, pace or guarantee that old tracks are safe. |
| `E65` | [NOAA National Weather Service](https://www.weather.gov/safety/winter-avalanche): How to Stay Safe; Avalanche Warning Signs | Signs are warnings, not a complete stability assessment. This guide supplies no avalanche-entry or rescue qualification. |
| `E66` | [National Park Service, Lassen Volcanic National Park](https://www.nps.gov/thingstodo/snowshoe-lavo.htm): Snowshoe construction paragraph; Snowshoeing Tips | No universal flotation, sinking depth, speed or energy saving; performance varies with snow, gear and traveler. |
| `E67` | [National Park Service, Mount Rainier National Park](https://www.nps.gov/thingstodo/beginner-s-guide-to-snowshoeing.htm): Safety: unseen hazards and snowbridges | A smooth surface, visible tracks or absent warning signs do not certify support. No bridge-crossing test is supplied. |
| `E68` | [Centers for Disease Control and Prevention](https://www.cdc.gov/winter-weather/safety/): Furnace and vent check; Get your car ready; Create an emergency car kit | Does not provide vent-installation dimensions, snow removal, roof access, repair or appliance-restart procedures. |
| `C29` | [CDC](https://www.cdc.gov/carbon-monoxide/about/index.html): Automobile | The source does not prescribe a vehicle-moving procedure, routine charging setup or electrical load rating. Engine-off outdoor charging is this guide’s stricter editorial boundary. |

Source retrievals were recorded on 2026-12-01. The Xcel report is dated 2026-06-10; its Minnesota incident context is retained. The audit does not adopt unrelated regional warning bands, medical procedures, survival-time claims or older treatment instructions found on the retrieved pages.

## Legacy claims and the frozen atlas

No current operational card cites the six targeted legacy claims. Historical claims and findings remain in the evidence layer. The four atlas citations below remain visible because Z16 is owner-frozen.

| Legacy claim | Baseline operational cards | Current operational cards | Retained Z16 citation |
| --- | ---: | ---: | --- |
| `E25` | 21 | 0 | Z16-P31 |
| `X06` | 7 | 0 | Z16-P25 |
| `P04` | 9 | 0 | None |
| `P05` | 6 | 0 | Z16-P18 |
| `P17` | 2 | 0 | Z16-P67 |
| `W13` | 4 | 0 | None |

Frozen atlas manuscript SHA-256: `a4bb3a156dd04e2e1d315b0dc69621ea441bc49e41087431507e3aba189d6836`. The snapshot matches the recovered baseline. Final A04 checks also confirm the atlas reader body and artwork custody. Separate compact comparison candidates remain unpromoted.

## R3 supersession and custody

`Z02-P49` was an A04 candidate accepted with correction. Its retained snow-cavity cutaway now conflicts with the guide-level exclusion of roofed snow excavation construction and occupancy. `W2C-E162` records the finding, and `W2C-R3` provides the one formal supersession. The new drawing depicts a manufactured surface tent, actual open doorway, model-defined vent and drifting snow. It supplies no snow-load rating, clearance dimension, safe-air test, clearing interval or escape guarantee. No combustion inside is an explicit boundary.

The preserved A04 candidate and recovered active figure share SHA-256 `5bcb274e9d7f4c077e29db03ddf78fc79e88f0277cc7b859296e342bd9cd069f`. The W2C original must remain byte-identical to that candidate. The W2C revised figure and active reader figure must share the new revision hash, and the manifest must record the supersession basis. Frozen V02/A04 assets are retained. The revised and active R3 SHA-256 is `53a56f94856176108ec77a21d582687ba4f88801faed4284a2bc0306d2eec4eb`. The current R3 visual receipt, label audit and A04/W2C custody checks pass.

## Verified production accounting

| Measure | Verified value | Meaning |
| --- | ---: | --- |
| Registered tasks | 382 | 375 frozen A04 queue items plus seven repair items |
| Provisional editorial candidates | 329 | 328 prior candidates plus the R3 supersession |
| Blocked production tasks | 53 | 50 specialist, two authenticated-image, one source/material comparison dependency |
| Project-wide specialist assignments | 25 | Separate signoff register; no approvals supplied by this pass |
| Workable queued tasks | 0 | Controller state after the completed checkpoint |

These counts agree across the final queue, register, manifest and controller checkpoint. The production CSV retains 53 `QUEUED` historical dispositions; controller work events classify those items as blocked. The W2C ledger and technical manifest contain the 329 candidate records, while the queue/register and completion report cover 382 tasks. Do not report 382 completed technical plates or treat blocked tasks as approved.

## Current ledger metadata sweep

The final metadata sweep examined the 21 current W2C ledger records among the 46 changed manuscript cards. It proposed 16 field corrections across 10 records. The changes remove obsolete physical descriptions, attach the current bounded sources, and record the P09 propagation fixes. They address the Grand Rapids warning example, the rotten-produce discard route, incident-specific restoration, legacy P04/W13 mappings and two incorrect source-to-claim URL mappings. Inspection fields and historical evidence decisions are excluded. The exact replacements and their current application state are preserved in the JSON.

The current ledger matches all 16 proposed new values. Final register and package validation remains pending.

## Proposal provenance

| Working input | SHA-256 |
| --- | --- |
| `exposure/exposure_proposal.json` | `65aed801e888279811cb9b999d43ef0f4d163fa355503395a84acdbd66730f8f` |
| `exposure/figure_corrections.json` | `0f35b1ac1bb11703341ae123ecdf706c53136c31d294b2d986bc058ee69b7c81` |
| `exposure/r3_caption_replacement.json` | `3cbbe0f78db2ee99c867fce2646c98a852894ef00090c2903011ecb342a5b341` |
| `remaining_claims/proposal.json` | `4c5269f9765d1f619ec1c959721d78929270d3369ee55d30bf2425e2739b06dc` |
| `remaining_claims/ledger_corrections.json` | `eff3efbd988564eb640f9747f82bfe451d05e5bb7d7dd75184c3fa12638749d6` |

These hashes identify the proposals actually available during this continuation. The integrated field differences in the JSON also include later adjustments, including the R3 caption, P29 label correction, P09 propagation fixes, final five caption alignments and scoped current-ledger metadata corrections. No hash attests to the unavailable earlier pass.

## Final validation

| Check | Verified result |
| --- | --- |
| Regression suites | 100 tests pass: 52 foundation, 23 grid-down, 13 M8 and 12 M22 |
| Changed reader surfaces | 52 pages at 390 and 1280 px, including 51 changed HTML pages and the SVG-only bird correction; open evidence panels checked |
| Accessibility and offline behavior | 52 targeted axe scans plus 75 batch scans; zero recorded violations, network requests or JavaScript errors |
| Batch review | 14 batches and 75 candidates recaptured; phone, desktop, color/grayscale comparison and Letter/A4 contact sheets inspected; changed candidate pages inspected at readable print resolution |
| Label and vector checks | 75 recaptured technical plates pass the label audit; all 1,016 SVGs have zero out-of-bounds labels and zero intersecting text boxes |
| Custody and reproducibility | 329 W2C records, 58 batch receipts and 439 preserved checkpoint assets pass; A04 checks cover 73 plate comparisons and 40 photographic assets |
| RT01 | All 11 acceptance receipts pass |
| Main print proofs | All 37 tagged proofs are current; 22 changed files rebuilt; no proof withheld; both encyclopedia formats contain 1,016 pages |
| Compact atlas | 75 separate candidates, 342 routes and 224 exact bundled source cards verified; unpromoted |
| Specialist packets and controller | 25 packets current; 382 tasks reconciled to 329 candidates and 53 blocked tasks; no workable queued task |
| Packaging | Deterministic member inventories, member SHA-256 values, local references and repository volume limits pass; current archive hashes are in the package manifest |

The final receipts and their SHA-256 values are listed in `M22_CHANGESET.json`. Package hashes are maintained separately in `proofs/packages/PACKAGE-MANIFEST-SHA256.txt` so an archive does not contain a hash of itself.

Actual rendering found and resolved a clipped P29 discard warning, the P42 footer spill, residual P09 CO-safe wording and escape precedence, and five generic captions that described objects or routes not drawn. The final captions describe the actual schematics. The 14 refreshed receipts also caused fresh review events to be recorded for all 75 candidates in those batches, including unchanged companions.

CI now covers the active W2C branch and the grid-down, M8, M22, custody, RT01 and specialist-packet gates. Current mapped batch receipts are checked against the current reader inputs. An explicit reviewed event may refresh a completed candidate only after the existing rendered-input check succeeds. The frozen A04 comparison check accepts an exact historical reader figure after a later generic correction; a corruption mutation is rejected without modifying frozen files.

These are automated checks and AI editorial image inspections. They do not supply qualified human, field, physical-print, assistive-device, PDF/UA, clinical, image-rights or publication approval. The 53 blocked production tasks and 25 project-wide specialist assignments remain open. Publication remains HOLD.
