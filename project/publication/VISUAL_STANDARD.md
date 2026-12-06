# Visual standard 1.2.0

Extends V01 for chapter composition. Governed by [OD-2026-12-05-B](OWNER_DIRECTIVES.md). Supersedes 1.1.0.

1. **One instructional purpose per image.** Each image owns one observable action, condition, result or relationship, defined in a scene brief before generation. Show the relevant tool, material, contact, direction and state. Distinct procedural stages get distinct images.
2. **Original photorealistic scenes by default.** Generate through the [asset pipeline](pipeline/README.md) with the [regional identity profile](pipeline/identity/upper-midwest-woodland.json). Compose each scene independently around its instructional purpose. Use existing photographs and technical references to understand the procedure, never as a template: no third-party image as generator input, no photographer or artist names in prompts, and no copied distinctive composition. Record the full provenance described in the pipeline. Retained third-party photographs are recorded exceptions with their original attribution and limits.
3. **Accurate physical action.** Materials, contact, flow, scale and posture must be physically correct for the procedure and for the declared resources. Reject anatomical errors, fused or floating objects, impossible water behavior and painterly, CGI or studio looks.
4. **Resource-consistent props.** Every visible object is declared in the scene brief with its [resource tier](RESOURCE_DOCTRINE.md). Core images show T1–T3 objects only. No brand, logo, retail packaging, camping-product design or modern convenience item.
5. **Self-explanatory, unannotated scenes.** Do not put arrows, callout boxes, labels or text inside or over an image. The only exception is an essential technical detail that cannot otherwise be communicated; the scene brief records the detail and why composition cannot show it. Annotation never compensates for composition (PR03).
6. **Regional identity and consistent quality.** Use Minnesota and Upper Midwest woodland settings where appropriate, as defined by the identity profile: regional flora, rock and water, natural daylight, documentary photographic quality and close-up framing on the action.
7. **People.** Hands and forearms or point of view by default. A full person needs a recorded reason and a plausibility check for the setting and audience.
8. **Rejected assets stay rejected.** A candidate derived from a rejected asset by crop, enlargement, recolor, mirroring, annotation or renaming fails (PR01, PR02, PR04). Screen every candidate against the [rejected-asset registry](rejected/REJECTED_ASSETS.json) and visually compare it with the [negative references](references/INDEX.md).
9. **Diagrams and diagnostics.** Use a technical diagram for a hidden relationship, process gating or comparison a photograph cannot show. Diagnostic specimen imagery and clinical depictions keep their specialist holds; a generated image never stands in for an identified specimen or a clinical presentation.
10. **Placement and inspection.** Keep critical imagery and actionable copy adjacent. Generate at a resolution that reaches 300 ppi at the planned placement. Inspect the image at its actual placement, in color and grayscale. Keep text and figure descriptions usable without color.

## Rendered preflight · HF01–HF05 and PR01–PR06

- Inspect visible and embedded text on each reader page for references, institutional names, credits, URLs and rights statements. Inspect image pixels for lettering, signatures, logos and watermarks. Reader chapters contain no rights or source pages for original assets.
- Compare every visible object with the scene brief's declared objects and tiers. An undeclared object, a T4 item in a core image, or a product swapped for another product without a resolved prerequisite fails.
- Check each image against its acceptance cues without the caption. A reviewer who has not read the brief must be able to describe the intended action from the image alone.
- Run `pipeline/screen.py` for registry matches, embedded text and resolution, then complete the visual QA record. `pipeline/gate.py` admits an asset only when both pass.
- Verify that imagery and sequence model survival-first decisions and the safe stop or rescue route. Distinguish an observable end state from treatment, sanitation, timing or equipment performance outside the frame.
