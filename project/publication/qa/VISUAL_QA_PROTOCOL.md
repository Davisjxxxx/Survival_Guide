# Visual QA protocol 1.0.0

**Authority** · [OD-2026-12-05-B §6](../OWNER_DIRECTIVES.md). Applies to every instructional image before owner handoff. Replaces the v2 practice in which the reviewer checked producer-written standards and producer framing.

## Independence

- The reviewer did not produce the candidate, write its prompts or select it. Record `reviewer_id` and `producer_id`; `pipeline/gate.py` refuses a match.
- The reviewer does not receive the producer's self-assessment or selection notes.
- The reviewer judges whether the owner's underlying requirement is met, quoting the [verbatim directives](../OWNER_DIRECTIVES.md), not whether a standard's wording can be satisfied.

## Inputs, in this order

1. **Image only.** The exact candidate file, identified by SHA-256.
2. **Blind description.** Before reading anything else, write what action the image shows, every visible object and what it appears to be made of, and anything that looks wrong. Where practical a second agent that never sees the brief writes this description.
3. **Owner directives** (verbatim), the [negative references](../references/INDEX.md) and the [rejected-asset registry](../rejected/REJECTED_ASSETS.json) thumbnails.
4. **Scene brief.** Instructional purpose, acceptance cues, declared objects and tiers, prohibited items.
5. **Automated screen** (`pipeline/screen.py` output) — last, so it cannot anchor the visual judgment.

## Inspection

- View the full-resolution image, a 1:1 crop of the action area, a grayscale copy and the image at its planned placement size.
- Count hands and fingers. Check contact points, grip, water behavior, material texture and edges where generators fail.
- Inventory every visible object and compare it with the brief's declared objects and tiers.
- Verify the mechanism at 1:1, not only the objects: trace where the material goes and confirm the method physically works as shown (for straining, the cloth spans the opening and the water passes through it; see negative reference NR-08).
- Compare the candidate with each negative reference: confirm it is not derived from a rejected asset and that it resolves the defect class the owner rejected (people, props, setting, annotation, layout).

## Criteria

Record PASS or FAIL with specific visible evidence for each. Uncertainty is FAIL.

| Key | Requirement |
| --- | --- |
| Q1_distinct_from_rejected | Genuinely different from every rejected asset and negative reference; registry screen PASS; the rejected defect class is resolved, not moved. |
| Q2_photographic_realism | Reads as a real photograph: plausible light, depth, materials and texture; no generation artifacts. |
| Q3_physical_accuracy | The action is performed correctly and physically plausibly with the declared resources. |
| Q4_instructional_clarity_without_annotation | The blind description matches the brief's instructional purpose without caption or labels. |
| Q5_resource_doctrine | Every visible object is declared with an allowed tier; no T4 item, brand, camping product or consumer convenience item. |
| Q6_regional_identity | Setting, flora, rock, water and light fit Minnesota or Upper Midwest woodland as the brief requires. |
| Q7_no_text_marks_or_annotation | No text, numbers, labels, arrows, callouts, logos, watermarks or signatures. |
| Q8_people_and_hands | Hands or an identity-neutral view only, unless documented; correct anatomy. |
| Q9_print_scale | Detail stays legible at the planned placement and at least 300 ppi. |

Any FAIL makes the overall result FAIL and states the corrective direction for the producer. Do not accept a crop, enlargement, recolor, annotation, rename, product swap or page move as a correction. An automated PASS never overrides a visual FAIL.

## Output

`visual_qa.json` beside the candidate: `candidate_sha256`, `reviewer_id`, `producer_id`, `date`, `method`, `blind_description`, `criteria` (the nine keys, each with `result` and `evidence`), `overall` and `corrective_direction`. Add a short Markdown summary for the owner. A QA-rejected candidate is added to the rejected-asset registry with status `QA_REJECTED`.
