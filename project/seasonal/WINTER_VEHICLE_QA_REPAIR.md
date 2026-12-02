# Targeted winter vehicle QA repair — candidate, not a release

Owner: Winter workstream; Z12-P09 and Z15-P13 appear in both editions.
Parent: 53223fdce62305c4b6ab29185874c54a27342f98
Publication: HOLD. Qualified winter-response and carbon monoxide review remains pending.

Three source files corrected on an isolated candidate branch:
- Z12-P09: separate reporting when signal works from independent exhaust check.
- Z15-P13: immediate protection, contact when possible, safe-access exhaust verification, no implied certainty, and immediate fresh-air escape for suspected CO.
- Z15-P13 original V02 source SVG: move snowbank stroke below right-hand text; clarify guard text and alt description. Remove categorical timing and stay-inside wording that could conflict with escape.

Existing project claims E14, D19, E61, T06, C07 and ED bound these changes. Rechecked 2026-12-02 against https://www.weather.gov/safety/winter-during and https://www.cdc.gov/winter-weather/safety/stay-safe-during-after-a-winter-storm-safety.html . The original NWS brief emergency heating procedure remains bounded by safe access and no blocked exhaust; no new heat source is authorized.

Validation performed before commit: exact source matches; one and only one manuscript block changed per source file; all page headers preserved; SVG substitutions matched exactly. Geometry and phrasing are editorial candidates. No browser render, PDF regeneration, independent qualified review, or full runtime checks were performed in this session.

All old generated reader files, PDFs, source receipts and frozen M22 artifacts remain at their original paths and bytes. They do NOT represent this candidate. Do not publish, use old proof hashes as new receipts, or treat the frozen baseline checker as a validation of intentional source edits. The final repair requires controlled derived-output generation in a separate directory, affected-card visual inspection at Letter/A4, reader file inventory, dependency/accessibility checks and owner-coordinated sync to Three-Season after verification.

No final merge or release authorized. No new unrelated development scope.
