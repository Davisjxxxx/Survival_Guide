# Opus Wave 2C+ run report

**Publication: HOLD. No qualified human approval was added; every acceptance below is an AI-checked editorial candidate.**

Branch `review/opus-wave-2c-production-20261125` (draft PR #11), stacked on A04 checkpoint `500f11e` (PR #10). Astra's RT01 adversarial review (PR #12) was implemented on this branch. Reported at milestone M3 (2026-11-28), when all 37 tagged proofs were reprinted and none is withheld.

## 1. Returned reconstructions

The three plates A04 returned (Z09-P14 bowline, Z09-P15 figure-eight, Z11-R05 compass orientation) were rebuilt from checked rope and angular models in W2C-B01. RT01-09 then tightened the compass check: bearings are measured from the drawn needle and orienting-arrow polygons after all transforms, and a 90-degree visible-needle mutation fails. The cold-water posture plate (Z12-P66) stays in the instructor-approved staged-photography queue; no synthetic rescue scene was substituted.

## 2. Additional technical plates

48 plates are provisional editorial candidates across ten batches:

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

Computed plates are checked numerically by their builders: rope topology, compass angles, gauge needle and dial, time bars, temperature scales, refill intervals, jug counts against people x days, nitrate concentration after boiling, and every point of the NWS wind-chill curves against the published formula. Every plate passed `scripts/w2c_label_audit.py` (720 px; clipping, collisions, panel edges) and was inspected by eye at 900 px, in the reader at 390 and 1280 px and in Letter and A4 (grayscale) proofs. The label audit also found and fixed panel-edge defects in the accepted B02 plates Z13-P44 and Z13-P41.

## 3. Accepted, rejected and held

48 provisional editorial candidates; 0 rejected; 0 held in the ledger. The RT01-03 repair item Z10-P26 (chemical and electrical burns) had its generated figure, labels, caption and alt text corrected, but its physical reconstruction stays queued for the burn-care and toxicology reviewer. Z10-P06 likewise had its instruction surfaces corrected while its reconstruction waits in the clinical family.

## 4. Remaining technical queue

330 of 378 register items are queued (375 A04 items plus 3 W2C repair items): 139 P1 and 191 P2. Largest families: environmental risk 41, food and garden 34, mechanics and tools 34, map, weather and communications 33, geological specimens 30, shelter 27, disasters 21, combustion 20, wildlife and equipment 19, clinical hold or anatomy 16, utilities 16, water 14.

## 5. Realistic illustrations

None produced. The two A04 ImageGen pilots, their prompts, annotations and manifest are preserved byte-identical. 68 non-diagnostic briefs remain and the 12 clinical or diagnostic briefs stay on hold.

## 6. Image-generation blockers

This environment has no built-in image-generation capability, and calling an external image service would incur charges the owner has not authorized. The historical Gemini endpoint was not retried. Owner decision needed: authorize a zero-cost capability or a budget.

## 7. Authentic photographs

14 W2C acquisitions in addition to the 40 preserved A04 media: W2C-P01 (8 toxic lookalikes) and W2C-P02 (Omphalotus illudens underside; Bell Museum chanterelle voucher MIN 925404 with ridges and scale; Cantharellus phasmatis; voucher label MIN 958407 as a regional lead only; Podophyllum peltatum; Aesculus glabra). Media licences were read per photograph; CC BY-SA and CC BY-NC candidates were rejected. Provider bytes are unmodified, display derivatives are separate, and each record states what is visible and which diagnostic views are missing. The Bell Museum imaging card reads "copyright reserved" while its records state CC0; this is flagged for confirmation.

## 8. Diagnostic requirements remaining

157 photography requirements: 118 open and 39 with partial archival evidence; zero diagnostic approvals. GBIF holds no Minnesota record of Veratrum viride (W2C-E017) or Cortinarius rubellus (W2C-E050); both lookalike pairings are escalated to the botanist or mycologist. All consumption statuses remain WITHHELD_HOLD.

## 9. Evidence

55 W2C evidence decisions: 27 new bounded primary supports, 10 unsupported card clauses flagged (removed or not drawn), 2 scope narrowings (U13 by CDC hand-hygiene pages; B07 by the CDPH amatoxin alert, which does not support survival of freezing), 2 partial claims (W13, P17), 2 recorded source conflicts (CDC versus EPA bleach drops for 8.25 percent bleach; 6,500 versus 5,000 ft for the three-minute boil), 1 citation correction and the earlier escalations. Every reader evidence panel now shows the latest A04 or W2C assessment of each cited claim (`evidence/assessments.tsv`; 129 assessments over 116 claims, 56 open, partial, narrowed or not re-verified). Of A04's 29 open or reopened items, B07 is now bounded; N03 was checked against the USGS symbols booklet and stays open; the rest remain open with their A04 limits displayed. Several government pages refuse automated access; their captures are cited with Internet Archive timestamps.

## 10. Atlas

The 75 original atlas SVGs and all 342 upstream references are preserved. `scripts/w2c_atlas_compact.py` prepared compact candidates for all 75 entries (`visual/w2c_atlas_compact/`, packaged separately), each keeping the card's objective, applicability, equipment and stop text and routing every reference to a bundled copy of the exact source card; offline browser, axe, keyboard-focus and Letter/A4 checks pass. The candidates are unpromoted: the authoritative edition is unchanged pending an explicit owner decision.

## 11. Astra escalation queue

- RT01-C01: early clinician consultation after a high-risk tick bite (Z10-P58).
- RT01-C02: an offline figure-enlargement route and a real-phone diagram-reading test.
- Source conflicts W2C-E046 and W2C-E047; regional gaps W2C-E017 and W2C-E050.
- Unsupported clauses kept in card text pending sources: W2C-E041 (snowbank storage), W2C-E042 (weekly thermometer check), W2C-E053 (frostbite "under 10 minutes").
- Re-point remaining citations of P17 and W13 to their corrected claims.

## 12. Specialist and owner dependencies

Clinical, food-safety, drinking-water, navigation, rigging, mycology, botany and emergency-dispatch reviews remain pending for every plate and correction. Owner decisions: atlas layout promotion, image-generation authorization, the CDC/EPA edition defaults, and the Bell Museum image rights.

## 13. Regression and verification

At M3: 52 control tests (including RT01 linter fixtures, compass mutation, proof-currency and assessment tests), `audit_foundation_vectors.py --fail-layout` (1,016 SVGs, 0 clipped, 0 intersecting), `verify_a04_visual.py` (73 cards at three widths, 79 axe scans), batch visual QA receipts for all ten batches (0 axe violations, offline), gallery QA, `check_foundations.py` with the proof-currency gate (all packages at or under 45 MB), `check_a04.py`, `check_w2c.py` and `check_rt01.py` (11 receipts) pass. The production browser is the system Chrome 155.0.8059.79; the Python environment and axe-core 4.14.1 were rebuilt after a reboot cleared `/tmp`. Field, physical-print, PDF/UA and assistive-device validation remain separate.

## 14. Commits

Branch commits after `500f11e`: `ab35bb3` B01, `b75d196` B02, `98c4022` B03 (M1), `8db113d` P01, `d67f320` B04, `84967d7` B05, `0231896` R1 and B06, `ac4bcf2` RT01-06/09 and M2, `05f5c60` B07, `b1884e5` B08, `25ca55c` P02, `a7de61f` B09, `f2b7fd8` atlas candidates, `5cebd05` B07 evidence, then this milestone. Draft PR #11; do not merge.
