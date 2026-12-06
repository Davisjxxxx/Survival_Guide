# Z04-S02 · Cloth straining · original photorealistic demonstration

![Hands pour cloudy lake water from a folded birch-bark container through torn blue shirt cotton into a ribbed steel food can on lichen-covered granite](Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.png)

**Status:** passed the visual production acceptance gate on 2026-12-06: independent visual QA 9 of 9 PASS, automated screen PASS, gate exit 0. **Awaiting owner acceptance.** The image is not placed in any chapter.

**What it shows.** Emergency drinking water, step 02 "Remove visible grit". Raw lake water (T1) is poured from a folded birch-bark container (T2, raw cold water only) through cotton torn from a work shirt (T3) into a salvaged steel food can (T3) that later becomes the boiling vessel. The grit stays on the cloth, and the water must still be boiled.

| Fact | Value |
| --- | --- |
| Medium | Original generated photorealistic image: no input images, no text, no annotation, no third-party material |
| Generator | Local ComfyUI 0.46.0 · FLUX.2 [klein] 4B Q5_K_M (Apache-2.0) · seed 2506 · 4 steps · 1536 × 1024 · no paid service |
| Scene brief | [Z04-S02 1.2.0](../../pipeline/scenes/Z04-S02-cloth-straining.json), variant E |
| Print | 5.0 in at 307 ppi; do not crop or place wider than 5.12 in |
| Reproducible | Re-rendering brief 1.2.0, variant E, seed 2506 produced a byte-identical file |
| SHA-256 | `9a32a9571992596aab62dc964ef4463dbcc7f310f5c80f99a3fb563093eb866b` |

## QA findings

| Check | Result | Evidence |
| --- | --- | --- |
| Blind read (context-free agent, image only) | Target met | "A person is pouring murky, brownish liquid from a birch-bark scoop through a blue cloth into a metal cylinder, and sediment is caught on the cloth. The likely purpose is straining sediment and debris out of outdoor water." [Full answer](blind_test.md) |
| Automated screen | PASS | Rejected-asset registry: no match (closest 4 SIFT inliers against a threshold of 12; closest perceptual distance 20 against a threshold of 8 or less). OCR: no text. Resolution 1536 × 1024 against 1500 × 1000. [automated.json](automated.json) |
| Q1 Distinct from rejected | PASS | New generation; shares no content with the 17 rejected files or the negative references. |
| Q2 Photographic realism | PASS | Holds at 1:1, at print size and in grayscale: bark layers, skin, knit cuff, lichen, stream. |
| Q3 Physical accuracy | PASS | The stream lands in a pool held by the cloth sag inside the can mouth; no bare rim shows inside the cloth, so the water cannot bypass it ([NR-08](../../references/INDEX.md)). |
| Q4 Clear without annotation | PASS | The reviewer's blind description matched the brief's target before the brief was read. |
| Q5 Resource doctrine | PASS | Only declared T1–T3 objects; no label, handle, lug, rivet, twine, jewelry or watch. |
| Q6 Regional identity | PASS | Paper birch, conifer shoreline, glacial granite with lichen, overcast lake. |
| Q7 No text or marks | PASS | Clean at 1:1 in every tile, corner and edge band; OCR agrees. |
| Q8 People and hands | PASS | Exactly two hands with plausible grips; no third limb or jewelry. |
| Q9 Print scale | PASS | Native pixels with no upscaling; 307 ppi at 5.0 in. |
| Gate | PASS | `gate.py` exit 0 with no reasons; CI re-verifies with `verify_assets.py`. |

The independent reviewer (`visual-qa-independent-01`) did not produce the image. Its full evidence, with pixel locations, is in [visual_qa.json](visual_qa.json).

## Watch items (non-blocking)

- The defocused area above the left hand is neutral grey while the right cuff is black. The reviewer read it as the forearm or a grey cuff, not a third limb.
- Water in the shaded part of the bark container is darker than light brown. It is not milky or opaque.
- The can's finish looks bright, closer to galvanized steel than dull tinplate. The chapter text should name a food can, and the chapter's technical review should settle any guidance on galvanized containers for the heating step.
- The cloth reads as a single, fairly saturated blue layer. The chapter text should still say to fold it double.

## Limits

- The image depicts the step. It does not validate the method in the field: straining removes visible grit only, and boiling follows.
- It is a generated image and is recorded as such in its provenance. Whether the book discloses generated imagery is an owner decision.
- Qualification history and capability limits are in the [qualification record](../../qa/VISUAL_PRODUCTION_QUALIFICATION_Z04-S02.md). The 30 discarded candidates are listed with hashes and reasons in [the discard record](../../qa/Z04-S02-discards.csv).

Files: the master PNG, [provenance](Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.provenance.json), [workflow](Z04-S02-cloth-straining-b1.2.0-E-s2506-n4.workflow.json), [automated screen](automated.json), [visual QA](visual_qa.json), [blind test](blind_test.md) and [manifest](ASSET.json).
