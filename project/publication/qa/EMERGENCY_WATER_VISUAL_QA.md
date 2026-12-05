# Independent visual QA · Emergency drinking water

| Field | Record |
| --- | --- |
| Date and role | 2026-12-05 · independent visual review |
| Chapter and standards | Z04-water · 1.1.0 |
| Exact candidate | `emergency-r2.pdf` · SHA-256 `46e723400d5eb4740cf815745f69adedd70b33749eaeca1529340f8ef7e44ee3` |
| Disposition | **PASS for owner visual review** |

Loaded the repository startup instructions, publication and visual standards, acceptance criteria, discovery and regression registers, Z04 brief and status, and the visual reference index. Reviewed all three final color pages at 120 dpi, independently rendered three grayscale pages from the exact PDF, and inspected critical regions at 300 dpi. Checked the embedded text, URL annotations, image placements and image bytes. The reviewer did not produce the chapter. This review leaves the earlier candidate and QA records intact.

| Gate | Rendered finding |
| --- | --- |
| HF01 · Field-page editorial separation | Pages 1 and 2 contain the reader sequence, safety decisions and field captions. Source names, links, image attributions, license notices, review status and standards version appear on the separate A1 appendix. All 14 document URL annotations are on A1. The field pages independently carry `01 / 02` and `02 / 02`. |
| HF02 · Equipment | The cloth photo shows an ordinary pitcher, cloth and receiving vessel. The boil frames show the water surface and generic cookware. The cooling frame shows a plain cast-iron pot and its fitted lid. No visible logos, retail equipment, branded container, filter or dispenser appears. The fire and stove sentence covers outdoor safety if a stove is available. |
| HF03 · People and setting | The archival crop shows the action hand, with a small amount of unobtrusive context. The frame contains no face or full person. The former context around the bloom is cropped to the water surface. |
| HF04 · Instructional purpose | Each of the five photos shows a distinct cue. Paint-like streaks identify a reason to reject the source. The cloth leaders attach to the actual falling stream and stretched cloth. The two boil photos clearly distinguish isolated bubbles from surface-wide agitation. The last frame shows a lid seated on a pot rim. The same cues remain visible in grayscale. |
| HF05 · Minimum supported means | The images and copy support safe freshwater selection, optional clarification, boiling in suitable cookware and keeping that vessel covered for prompt use. The images show no additional purification product or separate treated-water container. The procedure gives a stop decision and known-safe water or rescue route when boiling is unavailable. |

## Print-scale checks

The Letter pages rasterized to 2,550 × 3,300 pixels at 300 dpi. Bounds are given from the top-left in `(left, top, right, bottom)` order.

| Cue | Crop | Observation |
| --- | --- | --- |
| Paint-like streaks, p. 1 | `(165, 952, 1168, 1340)` | Bands and swirls remain clear in grayscale. The adjacent decision says to switch sources. |
| Stream and cloth labels, p. 1 | `(165, 2165, 1020, 2482)` | Leader endpoints at approximately `(637, 2235)` and `(660, 2426)` land on the observable features. The bright cloth and soft archival stream remain discernible. |
| Boil stages, p. 2 | `(165, 760, 2382, 1225)` | The paired states have equal panel width and a distinct visible texture. Labels mark when to wait or start timing. The high-contrast timing bar is directly below. |
| Lid seated, p. 2 | `(165, 1892, 940, 2308)` | The lid handle, lid profile and continuous front seating line are legible on the dark pot, including in grayscale. |

The effective placements range from 205 to 388 ppi. `pdfimages -j` extracted five distinct JPEGs, each byte-identical to its chapter derivative in page order: `bloom-detail.jpg`, `cloth-hands.jpg`, `preboil.jpg`, `rolling.jpg`, `covered-pot.jpg`. Both instructional pages have readable margins, separate decision boxes and clear footer space. The appendix keeps its technical sources and photograph rights separate and readable.

The archival image demonstrates the stream and cloth rather than sediment composition. The boil frames are independent photographs showing different visible states. The covered pot demonstrates the seated lid and cannot establish the contents, cleanliness or treatment of the water. The visual pass applies to the exact PDF above. Physical print and field validation, qualified specialist review and owner acceptance are separate gates.
