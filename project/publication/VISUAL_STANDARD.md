# Visual standard 2.0.0

Governed by [OD-2026-12-06-A](OWNER_DIRECTIVES.md) (Visual Production Corrective Action). Supersedes 1.2.0.

## Publication visual objective (recovered from the four retained original survival guide references)

All four retained original Track B survival guide references (`reader/B007A.pdf`, `reader/B008-original.pdf`, `reader/B009-original.pdf`, `reader/B010.pdf`) establish the visual benchmark this publication must match and improve upon—never degrade into contrived synthetic approximations:

1. **Authentic field photography first.** Prefer authentic field photography (original practitioner demonstrations or rights-cleared public-domain / appropriately licensed field photographs) over synthetic generation whenever instructional quality, resolution and usage rights permit. Do not assume AI generation is optimal.
2. **Practical demonstrations by real practitioners.** Show realistic, reproducible physical actions performed by experienced outdoor practitioners wearing ordinary functional outdoor clothing, with clean hand/body anatomy and clear contact surfaces.
3. **Recognizable equipment and materials.** Depict conventional, recognizable, physically sound equipment and natural materials appropriate to the procedure (e.g., clean stainless steel camping cup and pot, clean tightly woven cotton cloth secured around its entire perimeter). Reject artificially constructed birchbark props, corroded/galvanized-looking tin cans used as drinking/heating vessels, and contrived bushcraft styling.
4. **Physically accurate construction and operation.** Every container, fastener, cloth attachment, liquid stream, gravity trajectory, and grip must be physically feasible and mechanically sound at 1:1 inspection. Unsupported or floating cloth, water bypassing the filter, impossible vessel geometry, and inconsistent fluid turbidity are automatic failures.
5. **Clear instructional sequencing.** One observable action or decisive procedural stage per frame, readable without embedded arrows, labels, or text overlays. Required safety captions (such as CDC disinfection warnings) sit cleanly outside the image.
6. **Professional editorial composition and minimal visual distractions.** Natural outdoor daylight, neutral color balance, realistic textures, moderate depth of field (no excessive synthetic bokeh, cinematic HDR, or dramatic staging), no unnecessary survival props, and no distracting bystanders.
7. **Consistent presentation across chapters.** Maintain uniform documentary visual language, realistic scale, 300+ ppi print legibility (color and grayscale), and clean separation of reader content from provenance/evidence records.
8. **Strict intellectual-property boundaries.** Study the reference guides for visual and editorial standards only; never reproduce protected layouts or copyrighted imagery without explicit permission.

## Five-method production evaluation order

Before generating any synthetic image, evaluate and document all five production methods in priority order:

1. **Original photographic demonstrations** (real practitioner field photography — preferred gold standard for recurring physical procedures).
2. **Public-domain and appropriately licensed field photographs** (verified high-resolution, rights-cleared, instructionally exact).
3. **Reference-conditioned photographic generation on the existing local workstation** ($0 external API cost; Apache-2.0 / commercially usable local weights only).
4. **Controlled image-to-image generation** (using only non-rejected, rights-clean owned inputs; never rejected assets or third-party copyrighted templates).
5. **Technical illustrations** (only where diagrams provide a specific instructional advantage a photograph cannot, e.g., cross-sections, internal mechanisms, or process gating).

## Visual acceptance gate 2.0.0 (non-compensatory 0–5 rubric)

Every candidate is evaluated independently at full resolution on a 0–5 integer scale. A high aggregate score cannot compensate for a failed mandatory criterion:

| Criterion | Minimum score |
|---|---:|
| Photographic authenticity | 4 |
| Equipment authenticity | 5 |
| Physical feasibility | 5 |
| Procedural accuracy | 5 |
| Instructional clarity | 5 |
| Wilderness practicality | 4 |
| Composition and legibility | 4 |
| Publication readiness | 4 |

Acceptance additionally requires: zero unresolved critical technical or safety defects; written evidence supporting every score; full-resolution visual inspection; independent review using the strongest available visual reasoning capability; and explicit owner approval. Never represent automated visual reasoning as specialist verification or proof of physical feasibility.

## Rejected assets and resource controls

- Rejected assets stay rejected across all crops, enlargements, recolors, mirrors, annotations, and renames (`rejected/REJECTED_ASSETS.json`). Preserve owner-rejected assets in the repository for audit purposes without promoting them.
- Limit generation on the local workstation to at most 3 replacement candidates per corrective pass; stop immediately if the same structural defect persists instead of repeatedly tweaking stylistic adjectives. Maintain $0 paid API or external service costs.


## Life-safety accuracy supplement (2026-12-13)

Apply [Life-safety visual accuracy standard 1.0.0](LIFE_SAFETY_VISUAL_STANDARD.md) before choosing a production medium for new/revised instructional scenes. No default mock/placeholder imagery. Clinical presentation and specimen identification require authentic verified references; critical medical technique requires real, qualified training photography; measured quantities and labels require genuine verified equipment. Local generated photorealistic imagery is limited to the eligible contextual lane, with the stricter rule controlling. Missing scene-level evidence blocks production and release. Existing visual gate, five-method order and owner authorization remain in force.
