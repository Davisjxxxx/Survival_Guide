# B14.5 — Grid-down instruction safety review (M5 continuation)

**Status: EDITORIAL CORRECTION CANDIDATES ONLY; NOT MERGED INTO THE 1,016 LIVE CARDS. Publication HOLD.**

**Provenance:** M5 `34c75e89f29dc1e4cbae61cd8b962777d06e5140`, draft PR #11. Historical RT01 review in draft PR #12 and its already-implemented outcomes in `foundations/audit/w2c/RT01_IMPLEMENTATION.md` remain untouched. This is an additive safety decision register, not a claim of specialist approval.

## Scope and evidence limitations

The M5 inventory contains 1,016 cards in 16 zones. Source card text was screened across relevant utilities, disaster, medical, environmental, navigation and atlas domains; selected live HTML and SVGs were inspected. This register supplies precise page-level correction proposals. It **does not claim** exhaustive semantic review of all 1,016 figure-only paths, 37 printed proofs, packaged ZIPs, screen readers, or an actual field trial. Those must be regenerated, inspected and documented when the Opus production environment is available. **Do not circulate the draft review edition as emergency instructions.**

Preserve the existing delivered edition until text, diagram, SVG labels and desc, reader alt/caption, atlas references, offline packages and zone/consolidated printed proofs can be rebuilt together and their input fingerprints verified. `scripts/check_foundations.py` / `PROOF-CURRENCY.json` must remain authoritative; packaged zone proofs may **never** be withheld as a substitute for reprinting. B15 visual concepts are separate and unpromoted.

## Decision order for every hazardous situation

1. **Immediate protection:** Get onto safe ground, move away from the hazard, protect people; do not delay lifesaving action for documentation or a phone.
2. **Emergency activation:** Dial 911 or relevant utility/authority promptly **when communications work and it is safe to call**; for ice rescue, **Minnesota DNR specifically says CALL 911 FIRST from solid shore**.
3. **No-communications fallback:** Stay outside exclusion zones, warn others from safety, use battery radio/established safe shelter or safely reachable staffed help; do not presume a route is safe.
4. **Prohibited actions:** No wet/damaged panel operation, gas piping work, improvised electric repairs, energizing backfed circuits, indoor generator use, re-entry into an uncleared hazard, or untrained ice/water rescue.
5. **Escalation:** Withdraw/evacuate when the scene cannot be verified safe, CO/gas/electrical hazards arise, a casualty worsens, or medical power/shelter becomes unsafe.

No universal switch/valve procedure. A dry, intact, positively identified, accessible **routine** control may sometimes be operated per owner/manufacturer guidance; flooding, fire, damaged gear, arcing, suspected gas release or uncertainty means **do not approach/touch** it.

## Page-level findings and decisions

| Page | M5 instruction-surface issue | B14.5 editorial correction / hold |
|---|---|---|
| **Z13-P04** | First-hour outage first action combines immediate lighting with calling utility; unplugging is unqualified. | Lead with LED lighting, people/CO safety and closed cold-storage doors. Report outages if service works. Never reach/operate wet, hot, arcing or damaged plugs/panels. No-phone: conserve power, printed plan, battery radio, shelter or safe exit. |
| **Z13-P05** | Power-restoration unplug/reset guidance can be read during sparking or partial faults. | Inspect only from a safe dry location; unplug intact accessible loads only. If heat, arcing, smoke or unstable partial power, leave and keep others away; no resetting damaged equipment. |
| **Z13-P16** | “Feel cords periodically” and “unplug NOW” can invite touching a hot/wet/damaged cord. | Do not handle a damaged or energized cord, plug or connection. Withdraw and deenergize only at an intact, dry, safely accessible upstream control; otherwise isolate access and seek qualified response when possible. |
| **Z13-P17** | Single-trip reset is a routine allowance but a reader may apply it after flood/fire/heat. Figure ladder lacks explicit no-contact fallback. | Permit a single reset only for a known overload with intact dry equipment and safe footing; wet, arcing, hot, damaged or uncertain panel = no contact, exit, call as possible, remain out if offline. |
| **Z13-P28** | “If a pipe bursts, shut off ... well pump breaker ... heater power” is too broad where water touches electricity. | Operate the already-known main water valve only when dry, undamaged, safely reachable. Never enter floodwater, touch wet switches, breakers or heaters. Leave contaminated/energized area; seek qualified isolation when reachable. |
| **Z13-P29** | Unconditional water-heater/pump switching and winterization during heat loss. | If safe and equipment normal, use known water shutoff per manual; no damaged/flooded/gas equipment or hydronic/boiler draining. Relocate before unsafe cold. With no comms, do not turn uncertainty into DIY repair. |
| **Z13-P54** | Delivered SVG says “Confirm power & gas OFF before entry” and illustrates “clear hazards,” which may imply self-isolation and later entry. | **Do not enter floodwater or operate wet panels.** Maintain exclusion; request qualified electrical/gas/structural clearance when available. No service: keep out; do not enter simply because water appears shallow or power is out. Caption, desc and figure-only route require repair. |
| **Z13-P63** | Diagram says “wall hiss or floor backup → shut water/drain” without dry-location qualification. | With gas smell, CO alarm, fire/arcing or wires: evacuate and avoid controls. For water leak, only safely accessible dry undamaged valve; otherwise withdraw. No network: keep clear and warn from distance. |
| **Z13-P69** | “Switching off damaged circuits” in the homeowner-permitted list contradicts damaged-panel prohibition. | Homeowner routine operations only with intact dry controls. A damaged, flooded, hot or sparking circuit/panel is *not* homeowner operation; leave it and refer to qualified help when reachable. |
| **Z15-P43** | Blackout diagram gives generator and battery workflow but not explicit equipment-condition stop. | Prefer LED/no-cook alternatives; generator only outdoors, manufacturer-approved intact dry setup and active CO safeguards. If no safe setup, do not run. No communications does not authorize indoor generators or damaged wiring. |
| **Z15-P46** | First action “switch from voice calls to SMS immediately” could delay real emergency activation. | For life-threatening danger, attempt 911 voice/SOS promptly where service works, then supported text-to-911 if needed; SMS for routine coordination. With no service: protect life, use NOAA/AM/FM and safe relocation/staffed help only if route safe. |
| **Z13-P25, Z13-P26** | Existing gas-leak directions put evacuation before call and prohibit homeowner gas restoration; preserve. | Add no-phone fallback *outside the hazardous area*, not a reason to manipulate a gas valve or re-enter. Never treat “grid down” as gas repair authorization. |
| **Z12-P22** | Official Minnesota DNR ice witness rescue path must remain call-first. | **PRESERVE** “STOP ON SOLID SHORE AND CALL 911 FIRST”; reach/throw only from truly safe anchored land. With no phone, shout/reach/throw from shore if safe, signal; never enter ice/water. No alternate DIY water rescue. |
| **Z11-P63** | RT01-01 already corrected early activation and report-aid language. | **PRESERVE** immediate call/SOS with best-known location; never make a six-item report a gate. If no comms, continue within-training aid, signal and avoid hazardous travel. |
| **Z10-P26** | RT01-03 already carried chemical-specific and qualified-isolation limits into graphics. | **PRESERVE** those substance-specific and energized-scene protections; do not create a universal chemical rinse or DIY electrical-isolation route. |
| **Z16-P10, P12, P26** | Atlas reference cards point to Z13-P54 and gas/chemical hazard cards; an excerpt can conceal a stop condition. | When upstream corrections are promoted, re-check atlas text, cross-links, applicability and emergency limits; summaries must never authorize a step prohibited by the source. |

Page-specific proposed five-stage corrections and exact source references are in `B145_CANDIDATES.json`. These are **not live guidance**.

## RT01 reconciliation

All 11 RT01 findings are recorded as implemented *AI editorial candidates* at M5; the original Draft PR #12 stays intact. Preserve RT01-01 call-first Z11-P63, RT01-02 continuous patient observation, RT01-03 qualified chemical/electrical treatment, RT01-04 formula restrictions, RT01-05 hygiene soap/water limitations, RT01-06 proof currency, RT01-07 category-specific frozen food, RT01-08 pacing uncertainty, RT01-09 actual compass geometry, RT01-10 full-surface linter, and RT01-11 evidence assessment propagation. RT01-C01 clinician tick-bite and C02 offline enlargement/real-phone test remain OPEN. None may be silently closed.

**No new source approvals** or specialist signoffs: medical/EMS, fire, gas/electric, utility, ice rescue, toxicology, drinking water, food safety, navigation and other specialists remain pending. 157 diagnostic photo requirements and food/foraging consumption HOLD remain unchanged.

## Primary sources used for bounded safety decisions

- Minnesota DNR ice rescue — https://www.dnr.state.mn.us/safety/ice/saving.html — call 911 first; shore-based assistance; no unsafe entry.
- CDC flood electrical — https://www.cdc.gov/natural-disasters/response/what-to-do-protect-yourself-from-electrical-hazards.html/ — do not operate immersed equipment; only safe dry access.
- CDC flooded-home re-entry — https://www.cdc.gov/floods/safety/reentering-your-flooded-home-safety.html — qualified isolation if floodwater blocks safe control access.
- PHMSA emergency natural gas — https://primis.phmsa.dot.gov/stakeholder-comms/emergencyresponse/ — leave, avoid ignition sources, contact from safety.
- CPSC generator safety — https://www.cpsc.gov/Safety-Education/Safety-Guides/Carbon-Monoxide-Home/Generators-and-Engine-Driven-Tools — outside, far from openings, protect against CO.
- OSHA generator grounding/backfeed — https://www.osha.gov/sites/default/files/publications/GROUNDING_PORT_GENERATOR.pdf — never backfeed building outlets.
- OSHA cord safety — https://www.osha.gov/sites/default/files/publications/OSHA4495.pdf — inspect and remove damaged cords from service.
- CDC ammonia exposure — https://www.cdc.gov/chemical-emergencies/chemical-fact-sheets/ammonia.html — no incompatible chemical mixing; fresh air.
- Anoka County cleaning chemistry — https://www.anokacountymn.gov/3871/Safe-Cleaning — avoid bleach mixing with incompatible products.

Specific claims require specialist/source signoff against current editions before publication.

## Eight scenario gates — no keyword-based pass

For each affected **card, diagram-only path, atlas summary, and offline/printed representation**, independently inspect action ordering under (1) grid down, (2) no cell/phone, (3) responders delayed, (4) no trained staff, (5) darkness, (6) flooded/damaged electrics, (7) compounded hazards, and (8) figure-only reading. Fail if a variant induces unsafe entry, repair, gas manipulation, wet equipment operation, delayed mandatory activation, or unsupported diagnosis. Presence of “call 911,” “warning,” “safe” or “do not” never proves safety.

**Checks completed in this remote-only continuation:** verified full M5 remote SHA and PR #11/#12 state; reviewed M5 run report and RT01 implementation, checked actual sampled canonical cards, reader HTML, SVG labels and descriptions, and proof-currency mechanism. No local Opus uncommitted work can be inspected via GitHub.

**Checks NOT completed:** local build; figure raster QA; reader and atlas propagation; 37 current proof reprints after any future promotion; ZIP rebuild; offline real-browser/assistive-device checks; source licensing/specialist approvals; physical print/field. Thus **B14.5 is NOT PROMOTED** and **B15 drawings are unpromoted candidates**, with publication HOLD.
