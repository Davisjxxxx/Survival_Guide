# Survival Field Guide pilot

One 10-page pilot for both seasonal workstreams. Open [the offline reader](index.html) in a browser or [the tagged US Letter PDF](survival-field-guide-pilot.pdf). Keep the reader, stylesheet and `assets/` together. The PDF has bookmarks for every page. Image custody and generation prompts are in the [asset inventory](ASSET_INVENTORY.md).

## Pages built

| Pages | Topic | What the reader can see and do |
| --- | --- | --- |
| 1–3 | Shelter | Set the supports for a low brush windbreak, inspect the connection, fill wind gaps, build and check a dry bed, pitch a tarp, secure an edge, and spot runoff from a sagging cover. |
| 4–5 | Fire | Sort dry fuel, build an airy lay, light at the tinder, add fuel gradually, recognize a smothered fire and extinguish the coals. |
| 6–7 | Water | Collect from stable ground or improvise a rain collector, settle or strain cloudy water, distinguish first bubbles from a rolling boil, and store treated water. |
| 8–10 | Winter vehicle and cold emergency | Insulate the cabin occupant, mark the vehicle, recognize whiteout, check exhaust from safe access, use the limited emergency heat procedure, and leave immediately for fresh air if carbon monoxide is suspected. |

## Editorial sources

- **Shelter, pages 1–3.** Adapted the ground-insulation and shelter guidance in `foundations/manuscripts/01-pilot.cards`, `02-core.cards` and `08-f07-z02-shelter.cards` (including Z02-P32, Z02-P39 and Z02-P40). The branch frame functions as a low directional windbreak. Its connection illustration establishes placement only. [NPS campsite selection](https://www.nps.gov/subjects/camping/finding-and-setting-up-a-campsite.htm), [NPS camping equipment](https://home.nps.gov/subjects/camping/what-to-bring.htm).
- **Fire, pages 4–5.** Adapted the tinder and fire-through-extinction sequence in `foundations/manuscripts/01-pilot.cards` and `09-f08-z03-fire.cards`. Water and an attendant are prerequisites. [Smokey Bear campfire safety](https://smokeybear.com/campfire-safety).
- **Water, pages 6–7.** Adapted the collection and clarification sequence from Track B 009 and foundations Z04-P01, Z04-P10, and Z04-P13 through Z04-P16. CDC guidance supplies treatment timing, contaminated-source exclusions and storage. [CDC emergency drinking water](https://www.cdc.gov/water-emergency/about/index.html).
- **Winter, pages 8–10.** Compared against corrected Z12-P09 and Z15-P13 from repair `a9a1ae9de1ed110f87835a8199bc6fb362bcb9a7` and `project/seasonal/WINTER_VEHICLE_QA_REPAIR.md`. Protection starts even without signal. Safe exhaust verification is a separate requirement before engine use. The engine stays off if the outlet cannot be safely verified or kept clear. Brief outdoor use is for emergency heat with a slightly open window and an awake occupant. Those precautions give no guarantee of safe cabin air. Suspected carbon monoxide requires immediate fresh air before any shutdown or call. [NWS winter storm guidance](https://www.weather.gov/safety/winter-during), [CDC winter storm guidance](https://www.cdc.gov/winter-weather/safety/stay-safe-during-after-a-winter-storm-safety.html), [CDC carbon monoxide guidance](https://www.cdc.gov/niosh/carbon-monoxide/about/index.html), [CDC hypothermia guidance](https://www.cdc.gov/winter-weather/prevention/index.html).

## Verification

- Opened the HTML over `file://` in Chrome at 320, 390, 768 and 1440 CSS pixels. All 34 images decoded with descriptive alt text, the four topic links worked at each width, and there were zero external runtime requests. Checked section boundaries and label intersections at every width. Reviewed the phone layout and rendered all 10 PDF pages for visual comparison.
- Verified 10 US Letter sheets, one topic page per sheet, tagged structure, one top-level bookmark per page, matching extracted HTML and PDF text, and in-bounds text on every print page. Scanned the reader and print text for legacy evidence codes, claim IDs and review or publication headers.
- Compared against the rendered revised Winter card Z15-P13. The pilot uses large sequential images and short captions immediately below them. The blocked and clear outlets appear together. Instructions and labels sit outside the image area. The evidence record is here, with source and image custody in Markdown.
- Reprint from Chrome at Letter size. Enable background graphics and disable browser headers and footers. The supplied PDF was exported from the same index and stylesheet with tagged output and outline enabled.

## Known gaps and limits

- Staged visuals depict hand placement, material arrangement and contrasts. The pilot contains one documentary photograph. The staged scenes have not been replicated or measured in the field. No shelter load ratings, snow-roof construction, friction-fire procedure, chemical dosing table or complete medical protocol is included.
- Qualified winter response and carbon monoxide review remains pending, along with independent field, accessibility and image-rights review. This pilot is for owner review of the format. Its print checks cover US Letter and inspection via software.

## Branch custody

The same pilot package is installed on both local review branches for review in either checkout. Only the `pilot/` tree was added on each branch.

| Workstream | Local review branch | Verified base |
| --- | --- | --- |
| Three-Season | `review/pilot-three-season-20261203` | `785490ec838edce26d2a219af7a344e3790599a0` |
| Winter | `review/pilot-winter-20261203` | `ebfe040f96637110fcbf100e9dfd4d089b34ffcf` |
