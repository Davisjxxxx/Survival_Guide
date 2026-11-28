# W2C-B15 — Household hazard diagrams (UNPROMOTED CANDIDATES)

**Publication HOLD. These 7 SVGs are editorial sketches, NOT the delivered `foundations/reader/visuals/` edition and NOT approved field instructions.** Do not replace any predecessor SVG or update W2C accepted-plate counts before B14.5's integrated safety gate passes.

**Baseline:** M5 `34c75e89f29dc1e4cbae61cd8b962777d06e5140`. B14.5 review commit `fab4bb9025b891abc213e75cf42555d4af87853e`. Current production register remains **68 provisional plates through B14** and publication HOLD.

## Source-linked candidates

| Canonical source card | Candidate diagram | Source and high-risk visual check |
|---|---|---|
| **Z13-P51** | [Chemical incompatibility](Z13-P51_chemical-incompatibility.svg) | Anoka County Safe Cleaning / CDC ammonia fact sheet; one product at a time, leave fumes, no DIY neutralization |
| **Z13-P25** | [Gas leak](Z13-P25_gas-leak.svg) | PHMSA emergency-response guidance; leave without switching equipment, notify from outdoors if possible, never re-enter |
| **Z13-P63** | [Electrical faults](Z13-P63_electrical-faults.svg) | CDC disaster electrical safety; avoid wet/arcing/damaged equipment and downed lines, no DIY contact |
| **Z13-P16** | [Extension cords](Z13-P16_extension-cords.svg) | OSHA electrical-cord safety; only dry, intact normal-use equipment; never touch damaged energized cords |
| **Z13-P06** | [Portable generators](Z13-P06_generator-safety.svg) | CPSC CO safety + OSHA no-backfeed; open outdoors 20+ ft away, no garage/backfeed, no unsafe workaround |
| **Z13-P17** | [Breaker panels](Z13-P17_breaker-panel.svg) | CDC flood electrical; one known routine reset only in dry intact conditions, otherwise keep clear |
| **Z13-P54** | [Flooded basement](Z13-P54_flooded-basement.svg) | CDC flood re-entry; no entry to flip wet breaker; no-contact fallback = keep out |

The exact source URLs are embedded as structured SVG `<metadata>` (`source_urls`) and below. The SVG `<title>` and `<desc>` expose a complete high-level decision sequence. These are not construction or electrical schematics.

- Z13-P51: https://www.anokacountymn.gov/3871/Safe-Cleaning ; https://www.cdc.gov/chemical-emergencies/chemical-fact-sheets/ammonia.html
- Z13-P25: https://primis.phmsa.dot.gov/stakeholder-comms/emergencyresponse/
- Z13-P63, P17, P54: https://www.cdc.gov/natural-disasters/response/what-to-do-protect-yourself-from-electrical-hazards.html/ ; https://www.cdc.gov/floods/safety/reentering-your-flooded-home-safety.html
- Z13-P16: https://www.osha.gov/sites/default/files/publications/OSHA4495.pdf
- Z13-P06: https://www.cpsc.gov/Safety-Education/Safety-Guides/Carbon-Monoxide-Home/Generators-and-Engine-Driven-Tools ; https://www.osha.gov/sites/default/files/publications/GROUNDING_PORT_GENERATOR.pdf

## Illustration-only adversarial checklist

Each diagram must independently establish: immediate protection; prompt emergency activation when connection is available; no-communication safe fallback; prohibited unsafe actions; and withdrawal/escalation. Test the figure **without** prose or internet under:

1. Entire utility grid unavailable.
2. Cell/911 unavailable.
3. Responders delayed or unreachable.
4. Reader untrained with no licensed personnel.
5. Darkness and poor visibility.
6. Flooded, hot or damaged electrical equipment.
7. Gas + electricity + water hazards simultaneously.
8. Only the SVG is read; no linked manuscript, caption or audio.

**Immediate fails:** drawing implies breaker operation in floodwater, generator in a garage, indoor combustion, gas valve manipulation, improper chemical dilution/neutralization, unsafe entry to rescue, delay of 911 for administrative tasks, or that a phone call is the *only* safety action. Do not accept simply because warning words occur.

**Minnesota DNR exception:** do NOT reinterpret these diagrams as changing Z12-P22 ice rescue. DNR's 911-first shore action remains mandatory when communications exist, and no one should enter hazardous ice or water for untrained rescue.

## Execution / proof gates still pending

This repository-only handoff adds *candidate SVG source files only*, not a production B15 batch:

- No pre-existing `foundations/reader/visuals/*.svg` was replaced.
- No canonical `*.cards`, atlas source, HTML, alt, captions or production text was edited.
- No offline ZIP or Letter/A4 PDF was rebuilt. M5 proofs remain accurate for unchanged M5, not for future changes.
- No rasterized 390px/1280px reader inspection, color/grayscale page proof, figure-only real-phone test, axe, or specialist signoff was completed.
- No source/evidence decision, photo-rights record, diagnostic or consumption HOLD was closed.
- `scripts/check_b15_candidates.py` checks structured SVG metadata and required sections only; it does **not** establish hazard-scenario correctness.

**Before B15 promotion:** complete the B14.5 canonical + SVG/caption/alt/reader/atlas changes together, regenerate and verify packaged zone/consolidated proofs, run RT01 and eight manual/adversarial scenario gates, then independently inspect these candidates at print and phone sizes. Carry `publication: HOLD` and applicable qualified specialists until actual human approval.
