# Publication standard 1.2.0

**Authority** · Owner directives [OD-2026-12-05-A and OD-2026-12-05-B](OWNER_DIRECTIVES.md), Visual Production Enforcement v1.2. Supersedes 1.1.0. These requirements govern chapter development. The owner retains final acceptance and publication authority. Where an older record conflicts with this standard, this standard governs publication chapters.

- Preserve evidence, grants, baseline files, specialist holds and release history. Record exact candidate bytes and scope. Keep approval and technical gates in existing governance. Review delivery and production activation are distinct states.
- Structure each chapter around complete actions and decisions. Size the chapter to the instruction. Keep stop conditions next to the relevant action. Retain a compact versioned brief and traceable operative claims.
- **Original photorealistic instructional imagery is the default production method.** Produce it through the [asset pipeline](pipeline/README.md) under the [visual standard](VISUAL_STANDARD.md). Use existing photographs and technical references to understand a procedure, never as a composition to copy. A retained third-party photograph is a recorded exception that keeps its legally required attribution. Use a technical diagram only for a relationship a photograph cannot show.
- Teach under the [survival resource doctrine](RESOURCE_DOCTRINE.md): the reader has no commercially manufactured survival equipment. Record each method's actual prerequisites, the lowest resource tier that meets them, and the limitation and alternative when none does.
- Keep research and validation separate from the reader publication. Technical sources, image provenance, generation prompts, asset records and QA evidence live in repository records. Reader chapters contain instruction only and carry no rights or source pages for original assets.
- Run the executable controls first, then have an independent reviewer inspect the actual images under the [visual QA protocol](qa/VISUAL_QA_PROTOCOL.md). Automated success never overrides a visual rejection. Route consequential safety claims through separately scoped technical review. Agent technical review does not grant a human qualification.
- Record defects with root cause, corrective action, regression rule and affected chapters. Re-render and verify changes. Count corrective iterations per underlying owner requirement across versions; after three unsuccessful iterations, escalate the requirement instead of patching the candidate.
- Preserve rendered references, sources, rights and receipts by version. Freeze a candidate only after owner acceptance. Changes to an accepted chapter require a new review.
- Work at zero additional cost. Generate images with the registered local capability only; never activate a paid service or assume an unavailable tool. Delegate routine production to lower-cost agents and keep briefs compact.

## Prohibited defect resolutions

Each is an automatic failure ([OD-2026-12-05-B §2](OWNER_DIRECTIVES.md)). The [rejected-asset registry](rejected/REJECTED_ASSETS.json) records every rejected asset by source identifier, SHA-256 and perceptual and feature fingerprints, and `pipeline/screen.py` checks each candidate against it.

| ID | Prohibited resolution | Enforcement |
| --- | --- | --- |
| PR01 | Cropping an explicitly rejected photograph and presenting it as a replacement. | Registry feature match (crop-robust) · visual QA Q1 |
| PR02 | Enlarging an explicitly rejected photograph. | Registry feature and perceptual match · Q1 |
| PR03 | Adding annotations to compensate for poor visual composition. | Annotation needs a recorded essential-detail reason in the scene brief · Q4, Q7 |
| PR04 | Reintroducing rejected assets under different filenames. | Registry byte, pixel and perceptual match · Q1 |
| PR05 | Substituting one modern consumer product for another without resolving the underlying equipment dependency. | Scene-brief resource inventory and tiers · Q5 |
| PR06 | Moving unwanted publication material to additional reader-facing pages instead of resolving the underlying requirement. | No rights, source or audit pages in reader chapters · HF01 screen and rendered review |

## Owner acceptance hard failures

1. **HF01 · Editorial material in the reader publication.** Reader pages and figures carry instructional language only. Citations, provider names, image credits, grants, rights notices and audit notes stay in repository records. Legally required attribution for retained third-party material goes to the book-level credits, never to an added chapter page.
2. **HF02 · Unauthorized consumer or branded equipment.** Favor the environment, constructed tools and salvaged everyday objects. Any T4 item needs a chapter-specific exception recorded before production. A logo, recognizable consumer convenience item, camping product or visually prominent lifestyle prop without an exception fails the gate.
3. **HF03 · Visually mismatched people.** Use hands, point of view or an identity-neutral detail for a physical action by default. A full person needs a recorded reason and a plausibility check for the setting and audience.
4. **HF04 · Decorative or inexact imagery.** Every visual shows its assigned action, condition, result or technical relationship. Reject generic filler, substitutes that show the wrong action, and repeat use without a recorded instructional reason.
5. **HF05 · Conflict with survival-first doctrine.** The core sequence works with the lowest supported resource tier and signals when those means are inadequate. Imagery that implies retail gear, resupply convenience or unsafe improvisation fails the gate.

A single hard failure or prohibited resolution blocks owner handoff. Record specific rendered evidence and a disposition for each.

## Role assignments

The orchestrator controls sequence, review boundaries, gates and cost. The asset producer writes the scene brief, generates candidates through the pipeline and runs the executable controls; production of routine images uses a lower-cost agent. The independent visual reviewer did not produce the candidate and follows the visual QA protocol. The technical reviewer checks claim-to-source traceability and maintains specialist holds. Each role uses the mandatory startup at the repository root and records the standards version and exact scope.

## Reconciliation with retained controls

The [historical review status](../REVIEW_STATUS.md), [V01 visual standard](../../foundations/visual/V01_VISUAL_QUALITY_STANDARD.md), [legacy illustration backlog](../../foundations/visual/ILLUSTRATION_REPLACEMENT_BACKLOG.csv), [Neon diagnostics](../../master/neon/plate-visual-checks.csv) and specialist packets remain source records. For publication chapters, V01 dispositions 4 and 5 are read through this standard: an original photorealistic scene is the default; documentary photography is optional where it is available and compliant. Earlier rules requiring genuine photography, forbidding new generated imagery without authorization, or requiring leader annotations on photographs are withdrawn. Diagnostic specimen imagery and clinical depictions keep their specialist holds: no generated image may stand in for an identified specimen or a clinical presentation. The Gate A governance and research ledgers continue to define formal authority and independently qualified review.


## Binding life-safety visual supplement (2026-12-13)

The [Life-safety visual accuracy standard 1.0.0](LIFE_SAFETY_VISUAL_STANDARD.md) is mandatory for every new or revised instructional page. It adds non-compensatory requirements for accuracy, documentary origin, pediatric technique, true specimen identity, measurements, resources, human qualification and absence of mock/fallback art. A missing or invalid visual blocks its required instructional page and release. The stricter applicable requirement governs. This supplement does not change historical approvals or authorize production/merging.
