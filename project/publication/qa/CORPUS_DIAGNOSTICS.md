# Seasonal corpus diagnostic pass

**Standards version** · 1.0.0  
**Role** · Independent diagnostic agent  
**Scope** · Preserved Three-Season and Winter Neon Final PDFs. Diagnostic discovery only.  
**Output** · [Prioritized publication backlog](../PUBLICATION_BACKLOG.csv)

## Inputs and method

| Edition | Pages | Verified PDF SHA-256 |
| --- | ---: | --- |
| Three-Season | 1,468 | `8affd82a2056d27343c7aa5eb828bceb32a27669e7f0ec6ad9a66e65812ba50c` |
| Winter | 1,130 | `ba0c2edde14d5dbc03e9f7f8d122a5781ce5bfd6afec3dd9832b248ed4db5755` |

Matched both PDFs and folio indexes to their recorded delivery digests. Used the existing Neon source-origin register, earlier disposition and replacement inventories, and the preserved comparison evidence. Extracted visible raster placements and decoded pixel hashes from page display lists. Use the publisher folios and stable source keys to locate issues. Raster metrics exclude vector-only relationships. Image sample placement rectangles are approximate under clipping and effect layers. [Procedure plate origins](../../../master/neon/procedure-plate-origins.json) · [Prior comparison and findings](https://github.com/Davisjxxxx/Survival_Guide/releases/download/three-season-neon-owner-review-20261205/Seasonal-Visual-Acceptance-Package.zip)

- **Exact reuse.** Of 1,485 raster placements, 1,473 have both sides at least 54 pt. Those placements yielded 851 unique decoded-image hashes. A total of 574 hashes appear on more than one folio and 553 span both editions. Within-edition page reuse includes 39 hash groups covering 69 Three-Season folios and 21 groups covering 38 Winter folios. A placement rect can change independently of its decoded pixels.
- **Near-duplicate and crop screening.** Compared 534 distinct images from pages with an unambiguous single raster. Used 128-bit horizontal and vertical difference hashes with centered frame insets at 8% and 14%. There were zero pairs at distance 10 or below in the first screen and one pair at 25 or below in the expanded screen. Visual inspection rejected that pair (Three-Season 1050/1076), which shares montage structure but depicts different actions. The screen misses some rotations, detail crops and multi-image pages. Require originating photo ID, crop and provenance before calling those repeat uses.
- **Resolution and scale.** There are 26 short placements on 18 Three-Season pages and 28 on 19 Winter pages (short edge 18–108 pt). Effective two-axis resolution below 150 pixels/inch on placements of at least 54 pt flagged 34 placements on 27 Three-Season pages and 28 on 21 Winter pages. The thresholds are triage aids. A rasterized diagram fragment and a narrow printed core photo need different evaluation.
- **Layout and illustration gaps.** Body text and visible raster ends occur above 560 pt on 467 illustrated Three-Season and 336 illustrated Winter folios. These counts include intentional sparse formats and omit vector bounds. Another 775 Three-Season and 593 Winter folios contain no visible raster. That group includes intentional text and diagrams, so only visual review of the instruction can establish an absent visual.
- **Synthetic provenance.** The existing origin registry explicitly classifies 265 of its 280 plate entries as generated. Parent-key linkage yielded 267 Three-Season and 232 Winter view or sequence folios for provenance checks. Parent-key linkage can include variant slots or replaced media, so it is a queue count rather than verified image identity. Do not infer synthetic origin from appearance.
- **Shared instructional content.** The two receipts share 1,093 folio IDs. Conservative normalization of extracted text (whitespace, edition footer, page-only lines and `· p.` numbering) plus raster-hash multiset matching produced 303 identical pairs under the screen, including 285 with rasters. It did not compare vector art or classify substantive paraphrases. Retain seasonal overlays such as the Winter clarification page's frozen-cloth warning. Evaluate shared core content before consolidating. 

## Targeted confirmation

Reinspected 19 actual full-page renders in three contact sheets, in addition to reviewing the existing comparison records. Current Three-Season selection was pp. 2, 25, 29, 33, 38, 491, 495, 503, 692, 737, 932, 965, 933 and 968. Current Winter selection was pp. 49, 129, 625, 692 and 784. The corpus PDF and files remain unchanged.

- The strongest new repeat-use risks were the actual same photos for bark layer selection and cordage abrasion (Three-Season pp. 692/737), and for map orientation and baseplate inspection (pp. 932/965). The separate map-to-field and reciprocal direction pages (pp. 933/968) repeat the annotated same view. A photo that works on one side of a comparison can leave the other side's cue missing.
- On the Galerina pages, the same documented hazard photo legitimately serves as the fixed comparator in more than one spread. The visible matched and differentiated roles matter more than the raw duplication count. Preserve the specialist gate. The current plate's presence cannot authorize consumption.
- The tarp title claims a visual comparison that the sole A-frame photo cannot provide. The whiteout and casualty composites and the exhaust and ice pages need qualified review of how the stop cue is shown. The Three-Season water clarification route combines a staged pour, geometry, materials and multiple pages. The new chapter should test the actual visible action and keep treatment status apparent.
- A photographic context worth keeping has a recognizable decision or object. Replacing decorative space with another generic picture leaves the cue gap intact. Keep the documented photographic occupational-health sequence as a useful format example within its source scope.

## Boundaries and cost

The PDF sweep completed in 47.90 s wall time with 509,376 KiB peak RSS. The expanded similarity pass ran in 13.09 s wall time with 358,512 KiB peak RSS. The sampled render compositor took about 0.3 s. The run used local MuPDF, Python and Pillow, with $0 additional expenditure and no generation. No full-corpus visual adjudication, specialist approval, or new publication was performed. Prioritize P0 in later authorized chapter work and keep this backlog open until each confirmed issue is independently revalidated.
