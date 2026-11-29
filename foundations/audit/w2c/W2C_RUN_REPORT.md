# Wave 2C+ run report

**Publication: HOLD. No qualified human approval was added; every acceptance below is an AI-checked editorial candidate.**

Branch `review/opus-wave-2c-production-20261125` (draft PR #11), stacked on A04 checkpoint `500f11e` (PR #10). Astra's RT01 adversarial review (PR #12) was implemented on this branch. Reported at milestone M7 (2026-11-28, following the Z13-P63/Z13-P16 targeted safety refinements, batch W2C-B16 residential utility resilience, and batch W2C-B17 food safety and pantry resilience), when all 37 tagged proofs are current and none is withheld.

## 1. Returned reconstructions

The three plates A04 returned (Z09-P14 bowline, Z09-P15 figure-eight, Z11-R05 compass orientation) were rebuilt from checked rope and angular models in W2C-B01. RT01-09 then tightened the compass check: bearings are measured from the drawn needle and orienting-arrow polygons after all transforms, and a 90-degree visible-needle mutation fails. The cold-water posture plate (Z12-P66) stays in the instructor-approved staged-photography queue; no synthetic rescue scene was substituted.

## 2. Additional technical plates

88 plates are provisional editorial candidates across eighteen batches (plus the B14.5 grid-down safety cleanup across 29 cards and 11 Z16 atlas entries):

| Batch | Plates | Relationship |
|---|---|---|
| W2C-B01 | Z09-P14, Z09-P15, Z11-R05 | Returned A04 reconstructions |
| W2C-B02 | Z13-P44, P37, P48, P41, P53 | Household water and wastewater flow paths |
| W2C-B03 | Z13-P20, P56, P60, P57, Z15-P43 | Combustion products and fuel vapour |
| W2C-B04 | Z15-P18, P22, P02, P23 | Severe-weather warning geometry and shelter |
| W2C-B05 | Z14-P55, P56, P57, P53, P48 | Home canning heat and pressure |
| W2C-R1 | Z11-P63, Z04-P51, Z13-P49, Z13-P50, Z11-P32 | RT01 instruction-surface corrections |
| W2C-B06 | Z14-P37, P39, P40, P41, P65 | Food temperature and the cold chain |
| W2C-B07 | Z04-P42, P39, P40, P35, P45, P49 | Water-treatment chain |
| W2C-B08 | Z13-P33, Z04-P50, Z13-P36, Z13-P43, Z04-P19 | Household water supply |
| W2C-B09 | Z12-P02, Z15-P11, Z12-P03, Z12-P09, Z12-P10 | Cold, wind and winter storms |
| W2C-B10 | Z15-P32, Z12-P32, Z12-P33 | Smoke, vehicle heat and dust storms |
| W2C-B11 | Z12-P17, P18, P19, P22, P24 | Ice safety from the shore |
| W2C-B12 | Z12-P26, P27, P28 | Desert heat planning, sun and ground heat, hydration |
| W2C-B13 | Z12-P62, P63, P64, P67 | Life jackets, float plans and radio, marine warnings, distress signals |
| W2C-B14 | Z14-P23, P24, P25, P26, P27 | Home storage: sorting, curing, storage conditions, monitoring, ethylene |
| W2C-B14.5 | 29 cards (19 revised W2C plates across B02, B03, B08-B12, R1 + 10 non-W2C cards) & 11 Z16 atlas entries | Grid-down safety cleanup: immediate protection, concurrent emergency activation, no-comms fallbacks, prohibited actions, escalation (`B14_5_GRID_DOWN_CLEANUP.md`) |
| W2C-B15 | Z13-P51, P25, P63, P16, P07, P66, P17, P69 | Household hazards: chemical incompatibility, gas leaks, utility failure cues (35-ft minimum only; wet-ground greater-distance uncertainty), equipment-rated extension cords, generator isolation & apartments, breaker panels, normal-dry vs do-not-touch/licensed-trade boundaries |
| W2C-B16 | Z13-P01, P09, P15, P32, P52, P64 | Residential utility resilience: daylight shutoff map & gas/panel limits, portable battery low-draw essentials vs thermal faults, NOAA/AM-FM & SMS outage comms, passive heat retention & stone-cold damper, extended-outage waste containment, habitability & daylight/immediate evacuation thresholds |
| W2C-B17 | Z14-P36, P42, P43, P75, P76, P77 | Food safety, kitchen hygiene & pantry resilience: running-water produce washing, rejecting smell/taste test, lowest-shelf raw meat separation, dry-staple storage & rancidity/pest cues, commercial can defect screening, infant-formula Use-By hard stop vs quality dates |

Computed plates are checked numerically by their builders: rope topology, compass angles, gauge needle and dial, time bars, temperature scales, refill intervals, jug counts against people x days, nitrate concentration after boiling, every point of the NWS wind-chill curves against the published formula, AQI band ranges and proportional widths, a parked car's heating curve at 30 and 60 minutes, an ice-thickness profile against the 4-inch walking line, a 10 a.m. to 4 p.m. shade block and a half-supply water turnaround, NIOSH's hourly drinking band and ceiling, the Great Lakes wind-tier edges, the three UMN storage conditions at their temperatures and humidities, and curing bars proportional to days. Every plate passed `scripts/w2c_label_audit.py` (720 px; clipping, collisions, panel edges) and was inspected by eye at 900 px, in the reader at 390 and 1280 px and in Letter and A4 (grayscale) proofs. The label audit also found and fixed panel-edge defects in the accepted B02 plates Z13-P44 and Z13-P41.

## 3. Accepted, rejected and held

88 provisional editorial candidates; 0 rejected; 0 held in the ledger. The RT01-03 repair item Z10-P26 (chemical and electrical burns) had its generated figure, labels, caption and alt text corrected, plus B14.5 no-comms fallback wording added, while its physical reconstruction stays queued for the burn-care and toxicology reviewer. Z10-P06 likewise had its instruction surfaces corrected while its reconstruction waits in the clinical family. Cards whose plates would cross into clinical, structural-engineering or cold-water physiology judgement were deliberately not drawn in this run: heat-illness recognition and cooling (Z12-P29, Z12-P30), cold-water phases (Z12-P20), staying with a swamped hull (Z12-P65) and roof snow-load structural failure cues (Z13-P31).

## 4. Remaining technical queue

292 of 380 register items are queued (375 A04 items plus 5 W2C repair/B15 items: RT01 `Z10-P26`, `Z13-P50`, `Z11-P32` and B15 `Z13-P07`, `Z13-P25`): 101 P1 and 191 P2 (down from 113 P1 at M6, a 12-item P1 reduction across B16 and B17). Largest families: mechanics and tools 34, map, weather and communications 33, geological specimens 30, environmental risk 27, shelter 27, food and garden 23, disasters 20, combustion 20, wildlife and equipment 19, clinical hold or anatomy 16, water 14, avoidance and site rules 11, diagnostic evidence boundary 7, equipment-layout 7, utilities 4.

## 5. Realistic illustrations

None produced. The two A04 ImageGen pilots, their prompts, annotations and manifest are preserved byte-identical. 68 non-diagnostic briefs remain and the 12 clinical or diagnostic briefs stay on hold.

## 6. Image-generation blockers

This environment has no built-in image-generation capability, and calling an external image service would incur charges the owner has not authorized. The historical Gemini endpoint was not retried. Owner decision needed: authorize a zero-cost capability or a budget.

## 7. Authentic photographs

14 W2C acquisitions in addition to the 40 preserved A04 media: W2C-P01 (8 toxic lookalikes) and W2C-P02 (Omphalotus illudens underside; Bell Museum chanterelle voucher MIN 925404 with ridges and scale; Cantharellus phasmatis; voucher label MIN 958407 as a regional lead only; Podophyllum peltatum; Aesculus glabra). Media licences were read per photograph; CC BY-SA and CC BY-NC candidates were rejected. Provider bytes are unmodified, display derivatives are separate, and each record states what is visible and which diagnostic views are missing. The Bell Museum imaging card reads "copyright reserved" while its records state CC0; this is flagged for confirmation.

## 8. Diagnostic requirements remaining

157 photography requirements: 118 open and 39 with partial archival evidence; zero diagnostic approvals. GBIF holds no Minnesota record of Veratrum viride (W2C-E017) or Cortinarius rubellus (W2C-E050); both lookalike pairings are escalated to the botanist or mycologist. All consumption statuses remain WITHHELD_HOLD.

## 9. Evidence

86 W2C evidence decisions: 38 new bounded primary supports (including ESFI flooded electrical, extension cords, and downed power lines U28-U30 plus CDC bleach mixing U31 in W2C-B15, and USDA FSIS Food Product Dating P42 and Shelf-Stable Food Safety P43 in W2C-B17), 20 unsupported card clauses flagged (removed, corrected or not drawn), 8 card scopes flagged against their sources (including W2C-E083 removing unsourced 1,000-1,800+ W / 35-minute battery arithmetic on Z13-P09 and W2C-E084 removing an unsourced 0 F 3-to-4-day egg-kill protocol on Z14-P75), 4 claims recorded as partially supported (W13, P17, and the storage claims P04 and P05), 3 partial-support card records (including W2C-E078 surfacing B14.5 grid-down fallbacks on the 11 frozen Z16 emergency atlas panels), 2 scope narrowings (U13 by CDC hand-hygiene pages; B07 by the CDPH amatoxin alert), 2 recorded source conflicts (CDC versus EPA bleach drops for 8.25 percent bleach; 6,500 versus 5,000 ft for the three-minute boil), 2 cited locators not found (including X06, whose NWS marine portal page carries none of the advisory, sea-state or wind-against-tide text attributed to it), 2 regional occurrence gaps and the earlier escalations and corrections. Since M3 the batches replaced several overstatements with the primary sources' own figures: everyone moving indoors from AQI 151 (EPA's table scales activity by group), cabins passing 140 F within minutes (about 40 F in an hour), 10 inches of ice dropping to 2 inches fifty feet out (a foot to an inch or two a few feet away), double fatalities that "routinely" follow rescues (DNR: most likely two in the water), dark ground at 140-160 F (sand that may reach 150 F), drinking to thirst (NIOSH: drink before thirst, never over 48 oz an hour), universal 10-12 AWG extension-cord gauge prescriptions on Z13-P16 (replaced with load/length/environment/grounding/manufacturer-rated selection) and 35-foot downed-line safety on Z13-P63 (minimum baseline only; wet/flooded ground and higher voltage require greater clearance). In B14 the cited University of Minnesota Extension page (reviewed 2026) gave three storage conditions rather than the cards' four zones, said winter squash needs no curing and stored potatoes cold and moist unless for frying; USDA Agriculture Handbook 66 corrected the ethylene effects (potatoes are not very sensitive; dark-green squash discolours rather than softening). Every reader evidence panel shows the latest A04 or W2C assessment of each cited claim (`evidence/assessments.tsv`; 182 assessments over 160 claims, 76 open, partial, narrowed or not re-verified). Of A04's 29 open or reopened items, B07 is now bounded; N03 was checked against the USGS symbols booklet and stays open; the rest remain open with their A04 limits displayed. Several government pages refuse automated access; they were read in a browser or from Internet Archive captures, which the claims record.

## 10. Atlas

The 75 original atlas SVGs and all 342 upstream references are preserved. `scripts/w2c_atlas_compact.py` prepared compact candidates for all 75 entries (`visual/w2c_atlas_compact/`, packaged separately), each keeping the card's objective, applicability, equipment and stop text and routing every reference to a bundled copy of the exact source card; offline browser, axe, keyboard-focus and Letter/A4 checks pass. The candidates are unpromoted: the authoritative edition is unchanged pending an explicit owner decision.

## 11. Astra escalation queue

- RT01-C01: early clinician consultation after a high-risk tick bite (Z10-P58).
- RT01-C02: an offline figure-enlargement route and a real-phone diagram-reading test.
- Source conflicts W2C-E046 and W2C-E047; regional gaps W2C-E017 and W2C-E050.
- X06 locator not found (W2C-E070): re-point its remaining citations (Z11-P40, Z11-P41, Z12-P54, Z12-P57, Z12-P60, Z12-P68, Z12-P74, Z16-P25) and source or remove wind-against-tide steepening (Z12-P64).
- Unsupported clauses kept in card text pending sources: W2C-E041 (snowbank storage), W2C-E042 (weekly thermometer check), W2C-E053 (frostbite "under 10 minutes"), W2C-E058 (seat belts while waiting out a dust storm), W2C-E061 (rock test on ice), W2C-E064 (pick cord placement, pea-less whistle), W2C-E067 (desert plant juices, closed-mouth breathing), W2C-E071 (whistle and strobe clipped to the PFD).
- Scope choices for specialists: Z12-P22 keeps untrained witnesses on shore, stricter than DNR's Row and Go steps; Z12-P27 shows rather than resolves light colours for heat versus darker weaves for UV.
- Re-point remaining citations of P17, W13, P04 (to P40) and P05 (to P39 or P41) to their corrected claims; P04 and P05 are still cited by other Z14 cards and atlas card Z16-P18.
- Unsupported storage clauses kept pending sources: W2C-E075 (brush rather than wash before storage), W2C-E076 (damp sand or sawdust for bin humidity).

## 12. Specialist and owner dependencies

Clinical, food-safety, drinking-water, navigation, rigging, mycology, botany, emergency-dispatch, air-quality, heat-illness, ice-rescue, boating-safety and post-harvest horticulture reviews remain pending for every plate and correction. Owner decisions: atlas layout promotion, image-generation authorization, the CDC/EPA edition defaults, and the Bell Museum image rights.

Owner direction recorded 2026-11-28 (grid-down practicality, refined and applied in B14.5 and B15): cards follow the five-step grid-down decision structure (immediate protection, prompt/concurrent emergency activation when communication is available without unnecessary preliminary tasks, explicit no-communications fallback, prohibited actions, and escalation). Official emergency activation priorities (including MN DNR Reach-Throw-Don't-Go ice rescue and AHA/RT01-01 location-first call) are preserved, and grid-down independence never authorizes electrical repair, gas-system work, touching flooded or damaged panels, unsafe rescues, or unverified medical treatment.

## 13. Regression and verification

At M7: 52 control tests (including RT01 linter fixtures, compass mutation, proof-currency and assessment tests), 16 focused grid-down, household-hazard, utility-resilience and food-safety adversarial scenario tests (`scripts/test_grid_down_adversarial.py`, including Z13-P63/Z13-P16 safety refinements, figure-alone checks and negative mutation probes), `audit_foundation_vectors.py --fail-layout` (1,016 SVGs, 0 out of bounds, 0 intersecting text boxes), `w2c_label_audit.py` across all 88 revised W2C SVGs (0 defects), `verify_a04_visual.py` (73 cards at three widths, 79 axe scans), batch visual QA receipts for all eighteen batches (0 axe violations, offline), the P02 gallery QA receipt (gallery unchanged since), compact-atlas QA rerun, `check_foundations.py` with the proof-currency gate (all 37 tagged proofs current, nothing withheld; all packages at or under 45 MB), `check_a04.py`, `check_w2c.py` and `check_rt01.py` (11 receipts) pass. Field, physical-print, PDF/UA and assistive-device validation remain separate.

## 14. Commits

Branch commits after `500f11e`: `ab35bb3` B01, `b75d196` B02, `98c4022` B03 (M1), `8db113d` P01, `d67f320` B04, `84967d7` B05, `0231896` R1 and B06, `ac4bcf2` RT01-06/09 and M2, `05f5c60` B07, `b1884e5` B08, `25ca55c` P02, `a7de61f` B09, `f2b7fd8` atlas candidates, `5cebd05` B07 evidence, `bc8cf61` M3, `deb3833` B10, `5972922` B11, `8aa5bb0` B12, `a1be468` B13, `2ae01fb` M4, `777791f` B14, `34c75e8` M5, `1f135bf` B14.5 grid-down safety cleanup, `9aad4f4` B15 household hazards, `15803fd` M6, `f46f6dd` & `e78a162` Z13-P63/Z13-P16 targeted safety refinements and U29/U30 claim sync, `1aa54aa` B16 residential utility resilience, `83c3c63` B17 food safety and pantry resilience, then this milestone M7. Draft PR #11; do not merge.
