# Survival Field Guide final review • 3 December 2026

Both editions pass engineering delivery. I recommend conditional editorial acceptance as offline field references. Public release and claims of independently demonstrated survival performance remain on hold.

| Edition | Final PDF pages | Shared opening lessons | Original entries assigned to field / references | Technical sheets with specialist holds |
| --- | ---: | ---: | ---: | ---: |
| Three-Season | 795 | 24 | 773 / 210 | 50 |
| Winter | 748 | 24 | 727 / 123 | 48 |

Each original PDF's page identifiers matched its seasonal allocation in order. Both editions were checked against the available manuscript corpus of 1,016 unique topics. The operational books have linked contents and chapter indexes. Adjacent short topics share printed pages. The allocation tables map original titles to the new folio or the separate reference library. The historical libraries retain superseded instructions and artwork for provenance. Use the current operational pages for field procedures.

## Corrections and limits

- Kept the ten-page pilot and its numbered procedural layout. Corrected the fork support, water sequence and friction-hearth captions. Added a visible cord splice, blunt wood bevel, fire-plow action, bow-drill assembly, direct-pressure training and heat-casualty cooling. Captions distinguish documentary training photographs from instructional illustrations.
- Added material selection, shaping and failure checks for shelter, bedding, cordage and friction fire. The bow-drill method requires dry compatible parts, a shaping edge, reliable cord and practiced motion. The fire plow still requires suitable dry wood. Wet or freezing bare-hand ignition remains unverified. No improvised shelter carries a structural load rating.
- Separated raw-water collection from disinfection. Corrected the bleach illustration to a single volume and formulation. Chemical contamination, algal toxins, missing vessels and unavailable heat or appropriate treatment remain explicit limits. First aid and rescue retain professional-care prerequisites.
- Preserved stranded-vehicle procedures. The revised field text covers shelter before engine use, repeated exhaust checks, immediate fresh air on suspected CO, and action when communications fail. The shore rescue procedure includes a natural reach aid and the instruction to let go if pulled toward the water.
- Withheld bird silhouette identification, dried-stalk lookalike identification and the resin comparison as field tests. Authenticated matched specimens or qualifying evidence remain unavailable. The separate libraries and hold registers preserve their history.
- Removed instructional filler and production headings from operational templates, enlarged main text and paired short entries. Some technical pages still have substantial lower-page whitespace. Many have text alone. The equipment index records a vocabulary-based screen of every operational topic. It cannot establish that every implied prerequisite or every illustrated motion was independently verified.
- Physical print and assistive-technology qualification, independent field trials, specialist clinical/rescue/structural review and full image-rights clearance remain outstanding. Earlier missing materials include ten B014 pages, three primer volumes and their compilation, the blueprint, and original B011 diagnostic photographs. The archived missing-artifact register also distinguishes uncertain Track B numbers from confirmed losses.

## Inspection and evidence

Compared the accepted pilot and the rendered masters. Reviewed all final pages in 19 contact sheets and examined 20 selected rendered pages at 1,102 by 1,426 pixels. The contact sheets establish broad layout coverage. Detailed inspection concentrated on hand positions, joints, material preparation, water dosing, cold injury, rescue and exhaust. Each edition's records contain the sources, illustration register, allocation table and specialist holds. Engineering checks cover all local links and fragments, archived HTML, print contents and bookmarks, page membership and selected offline browser journeys at 320, 390, 768 and 1440 pixels. The delivery verifier byte-compares every ZIP member. Both ZIPs also opened successfully after extraction in a separate temporary directory with browser networking disabled.

| Edition | PDF folios inspected in detail |
| --- | --- |
| Three-Season | 3, 6, 7, 9, 10, 14, 17, 19, 21, 26, 163, 308 |
| Winter | 15, 20, 24, 25, 135, 389, 505, 662 |

## Reproduce the checks

Use a fresh output directory. Seed its two edition directories with the matching prior reference-library folders from the preserved Sol master delivery. Keep the prior outputs intact. Use the repository scripts with Chrome or Chromium and Python with Playwright, Beautiful Soup, PyMuPDF and Pillow.

```sh
python scripts/build_primitive_masters.py --output "$output_dir" --edition three-season --edition winter
python scripts/check_primitive_masters.py --output "$output_dir"
python scripts/verify_master_delivery.py --output "$output_dir" --originals "$HOME/Downloads"
```

The final Downloads directory includes a source-commit record, SHA-256 manifests, both PDF and reader entry points, original-inventory receipts, contact sheets and detailed page renders. To use an offline ZIP, extract the entire archive and open the edition's reader/index.html. The companion references.html opens the archival material and sources.
