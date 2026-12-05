# Independent visual QA · Z04 Water

| Run | Standards | Role | Disposition |
| --- | --- | --- | --- |
| r1 · 2026-12-05 | 1.0.0 | Independent agent visual review | **HOLD** for incomplete visual instruction on treated-water handling |
| r2 · 2026-12-05 | 1.0.0 | Independent correction review | **HOLD** until the cloth and stream leaders reach their targets |
| r3 · 2026-12-05 | 1.0.0 | Independent final visual review | **PASS for owner review** |

## Inputs and method

Loaded the publication and visual standards, acceptance criteria, Z04 chapter brief and status, discovery and regression registers, visual reference index, and asset records. The reviewer did not compose or render the candidate for production. Inspected both Letter pages in color and grayscale at 140 pixels per inch, reviewed actual-size cue crops at 300 pixels per inch, and checked placement dimensions with `pdfimages`. Compared all four historical pilot pages, sheet 3 of its side-by-side proof, and sheets 4–7 of the seasonal comparisons. Recomputed the three historical file hashes against their existing manifests and all five original/derivative pairs against the asset register.

| Exact input | SHA-256 |
| --- | --- |
| `candidate-r1.pdf` | `eafd37096cc7a4e96157376cdaac857c55d89e1cebcf7c23416cf05f9f963259` |
| `candidate-r2.pdf` | `5381052402a7d4299612356ee0dbaa789906bd4e03948712a9ff207714213e1a` |
| `candidate-r3.pdf` | `bff6ab84b6dab67bd029136ad921f0b12df6a3c90c43673732c4034a273d057a` |
| `Backcountry-Drinking-Water-Pilot.pdf` | `337b7aec845b34a13d81b7bada064eba4bcf87badb51b6c75ee4c6d9be8d0786` |
| `Backcountry-Water-Side-by-Side.pdf` | `de3d81cc0e251682b8be24269eec9f598e2c6abc33848832edf464f72cf12c95` |
| `Seasonal-Visual-Acceptance-Comparisons.pdf` | `3891e59559b4f190c171fdeb1d4f6f5bcb39d189d54d2cf51f3d08fd4acc3f12` |

## r1 observations

| Page or asset | Observation | Disposition |
| --- | --- | --- |
| p. 1 · W-A01 source choice | Paint-like surface streaks remain visible in grayscale. The adjacent stop box gives the correct decision context and the text requires treatment even for clear-looking water. The photo carries the rejection cue and supports no inference that an unpictured source is safe. | Pass |
| p. 1 · W-A02 clarification | The jug, real falling stream, cloth and receiving vessel share one frame. This repairs the prior synthetic depiction and the Corrected page’s unrelated boiling-pot photo. The archival stream is soft and occupies a small fraction of the frame. Its contact point is easily lost against the pale cloth in grayscale. The framed vessel illustrates the straining relationship. It cannot show that it is the pot to be heated. | Improve with a short callout outside the core action identifying the visible stream and cloth or a tighter production crop that preserves the vessel. Keep the adjacent still-raw warning. |
| p. 2 · W-A03 and W-A04 timing | The small-bubble and rolling-surface views have equal visual weight, distinct textures, and imperative captions. The larger boil texture makes the start state easier to identify than in the seasonal pages. Timer thresholds remain distinct in grayscale. These are two separate source photos. The labels identify observable states. | Pass |
| p. 2 · W-A05 fill and handling | The visible nozzle-to-rim gap and uninterrupted stream teach the no-contact fill at a usable size. The photograph depicts a clean-side dispenser and bottle. The tightly closed end state and the separation of dirty equipment are absent from the visual sequence. The prior pilot’s diagram preserved this relationship, although it lacked a real physical fill view. | **Hold**. Pair the physical transfer photo with a documented genuine capped result or a compact, clearly labeled equipment-separation diagram showing a tight cap and the raw gear outside the drinking-bottle side. |
| pp. 1–2 · composition | Two procedure groups replace four oversized title treatments. Typography, scan order, callouts and the running footer survive grayscale. Page 1 has roughly 2.2 inches of clear vertical depth between the main content and its footer rule. The spread can absorb a stronger clarification cue without disrupting the source and clarification grouping. Page 2 has 1.80 inches of measured credit-to-footer clearance. | Preserve the split and recheck p. 2 clearance after adding the cap cue. |

## Actual-print pixel map

The 300-dpi Letter raster measures 2,550 × 3,300 pixels. Coordinates are top-left based. Effective photo resolution from the embedded-image placement was 272–273 ppi for the bloom, 358 ppi for cloth straining, 531 ppi for both boil frames, and 525–526 ppi for transfer.

| Cue | Page | 300-dpi crop bounds (x₀, y₀, x₁, y₁) | Visible at the placed scale |
| --- | --- | --- | --- |
| Cloth, falling water and contact point | 1 | 456, 1982, 660, 2059 | Short bright stream near the cropped left edge. Contact point fades into bright textile. |
| Surface at rolling boil | 2 | 969, 679, 1761, 1104 | Churning texture throughout the panel, over a displayed frame approximately 2.64 × 1.42 inches. |
| Transfer nozzle, stream and rim | 2 | 559, 1830, 840, 2068 | Air gap and real water stream read in both color and grayscale. |

## Correction revalidation

Recomputed both corrected PDFs’ hashes and inspected the actual color pages and 300-dpi grayscale cue crops. For r3, also inspected full-page grayscale renders and measured the footer with a 300-dpi scan. The documentary photographs retain their recorded origination and derivative identities. The cap illustration is an original inline technical diagram in chapter source with a visible medium label. Its role is limited to the cap and final bottle state.

| Defect | r2 result | r3 result |
| --- | --- | --- |
| Clarification cue · D02/R02 | The photo was enlarged from about 2.93 inches to 3.36 inches wide. At 300 dpi the leader for cloth stopped on a leg about 40 pixels short at 125 dpi. The pour leader touched the jug lip just above the falling stream. | The stream leader terminates on the actual stream, the cloth leader on the white textile. The faint historical source remains sufficiently readable with both pointers. The labels and adjacent still-raw callout survive grayscale. **Resolved**. |
| Treated-water handling · D03/R03 | Documentary no-contact transfer and a separate labeled diagram of tightening the cap now form a sequence. The adjacent instruction keeps raw gear and fingers away from the opening and cap interior. | Both cues remain visually distinct in grayscale. The photo shows physical fill and a visible air gap. The diagram carries the capped end state, and the adjacent copy states raw-device separation. **Resolved**. |
| Page grouping and footer · D04/R04 | Larger source and clarification figures use more of page 1. Guidance and provenance remain grouped under the treatment and storage sequence. | Both pages are fully visible and use the same header and footer. The last page 2 credit ink is at y2517 and the rule starts at y3131 of the 300-dpi raster, leaving 2.04 inches. The split lets the facing procedures remain legible and self-contained. **Pass**. |

At print size, the r3 cloth photo is 311 ppi. Its two leader endpoints sit near `(525, 2149)` and `(711, 2235)` in the 2,550 × 3,300 raster. The handling detail fits in `(144, 1790, 1159, 2366)` with a transfer photo of 553–556 ppi and a separate vector cap diagram. The small-bubble and rolling-boil panels still render at 531 ppi and remain distinct in grayscale. The bloom photo is 238 ppi and its paint-like streaks are clear at placement.

For future chapters, include an observable completion cue when a procedure depends on a protected end state. Check leader endpoints on the final export in color and grayscale. Distinguish adjacent source images when the examples show stages from different sessions. These checks apply to water, hygiene and any tightly framed procedural demo.

The visual disposition applies to the exact r3 bytes. The cloth photo remains archival and soft. The fill photograph illustrates only the water stream and rim clearance. Physical printing, qualified specialist review and owner acceptance are separate gates and remain outside this review.
