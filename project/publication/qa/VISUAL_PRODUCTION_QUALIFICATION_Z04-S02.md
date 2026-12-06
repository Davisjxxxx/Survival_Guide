# Visual production qualification · Z04-S02 cloth straining

| Field | Value |
| --- | --- |
| Standards | 1.2.0 |
| Record | Quality-authority qualification record for the visual production acceptance gate |
| Authority | [OD-2026-12-05-B](../OWNER_DIRECTIVES.md) section 7: one original cloth-straining demonstration, then stop at the gate |
| Scene brief | [`pipeline/scenes/Z04-S02-cloth-straining.json`](../pipeline/scenes/Z04-S02-cloth-straining.json) 1.2.0, sha256 `fa48f4c72ab9665bae5e7c28a72673fc2bf702d361225ed3e37a4e6cc20ff0ca`; brief 1.1.0 (sha256 `229b130f…`) is preserved in commit `a8a4e9c` |
| Identity profile | `upper-midwest-woodland` 1.0.0, sha256 `a461e465f1ba1a99927232a6ceea0fc2991ffec82ec2038b17ae610834eb5560` |
| Backend | ComfyUI 0.46.0; FLUX.2 [klein] 4B Q5_K_M, Qwen3-4B encoder and FLUX.2 VAE (all Apache-2.0); euler, 4 steps, 1536 × 1024; local 8 GB laptop GPU; no paid service ([backend.json](../pipeline/backend.json)) |
| Roles | Producer: lower-cost production agent (`sonnet-production-operator`). Blind viewers: context-free lower-cost agents. Independent visual QA: `visual-qa-independent-01`. Quality authority: principal architect (this record) |
| Result | Gate PASS and `verify_assets.py` PASS on 2026-12-06. **Awaiting owner acceptance.** |

## Outcome

Qualified asset: [`assets/Z04-S02-cloth-straining/`](../assets/Z04-S02-cloth-straining/README.md), candidate `Z04-S02-cloth-straining-b1.2.0-E-s2506-n4`, sha256 `9a32a9571992596aab62dc964ef4463dbcc7f310f5c80f99a3fb563093eb866b`. The asset README carries the concise QA findings; `visual_qa.json` carries the reviewer's full evidence with pixel locations.

## Workflow as run

1. Brief: one observable action, eight acceptance cues, every visible object with its tier and limits, prohibitions, placement and prompt variants.
2. Generation on the registered local backend by the lower-cost producer, with contact sheets and a written per-candidate screen.
3. Quality-authority inspection of the leading candidates at 1:1.
4. Context-free blind reads of metadata-free copies (A-s2104, C-s2305, E-s2506).
5. Automated screen: rejected-asset registry, OCR text, resolution.
6. Independent visual QA, blind first and automated results last.
7. Gate, promotion, `verify_assets.py` and a reproduction check.

## Iterations

| Stage | Brief | Candidates | Outcome | Correction that followed |
| --- | --- | --- | --- | --- |
| Smoke | 1.0.0 | 1 | Discarded by the quality authority | Three hands, printed-looking bark, gravy-like water, riveted can, twine. Requirements were restated explicitly and positively, with three controlled variants (1.1.0). |
| Sweep 1 | 1.1.0: A, B, C × 6 seeds | 18 | None accepted | The receiving can rendered as a tall smooth cylinder that two blind viewers read as a pot; water in the bark box read milky; the variant C tie secured nothing; some seeds added hands, a watch or a tattoo; labels appeared on the B pour can. Brief 1.2.0 added variants D and E: a ribbed food can, translucent water, the bark's orange-tan inner face, and no words that summon unwanted objects. |
| Sweep 2 | 1.2.0: D, E × 6 seeds | 12 | E-s2506 selected; 11 discarded | None needed. |

All 30 discards are listed with SHA-256, seed, decider and reason in [Z04-S02-discards.csv](Z04-S02-discards.csv). E-s2505 passed the producer's 15-check screen but failed quality-authority inspection at 1:1: the cloth wrapped the can rim instead of spanning the mouth, so the water bypassed it. It is now negative reference [NR-08](../references/INDEX.md), and the [QA protocol](VISUAL_QA_PROTOCOL.md) requires tracing the mechanism at 1:1.

## QA findings

- **Blind read:** a context-free agent, given only the image, described "pouring murky, brownish liquid from a birch-bark scoop through a blue cloth into a metal cylinder, and sediment is caught on the cloth … straining sediment and debris out of outdoor water". That meets the brief's target without annotation.
- **Automated screen:** PASS. No registry match (closest 4 SIFT inliers against a threshold of 12; closest perceptual distance 20 against 8 or less), no text found by OCR, 1536 × 1024 against a 1500 × 1000 minimum.
- **Independent visual QA:** PASS on all nine criteria (Q1–Q9). The reviewer traced the stream into the cloth-held pool at 1:1, counted fingers on both hands, inventoried every object against the doctrine tiers and confirmed native pixels at 307 ppi.
- **Watch items (non-blocking):**
  - A neutral-grey defocused area above the left hand, against a black right cuff.
  - Darker water in the shaded part of the bark box.
  - A can finish closer to galvanized steel than dull tinplate. The chapter's technical review should settle any guidance on galvanized containers for the heating step.
  - The cloth reads as a single, saturated blue layer.

## Controls verified in this run

| Control | Result |
| --- | --- |
| `pipeline/test_controls.py` | 73 tests OK, 1 skip (release PDF not on the machine). Covers real replays of the rejected v2 crop (`cloth-hands.jpg` against the v1 frame and against the stored CDC source fingerprint alone), crop, enlarge, annotate, mirror and recolor negatives, gate tampering and public-record privacy |
| False-positive check | All 19 smoke and sweep-1 originals of the same subject cleared the registry (closest perceptual distance 15 against a threshold of 8; most SIFT inliers 6 against 12). The weakest real replay of the v2 crop scores 56 inliers. |
| `test_editorial_controls.py` | 4 tests OK |
| `pipeline/gate.py` | PASS, exit 0, no reasons |
| `pipeline/verify_assets.py` | PASS |
| Reproduction | Re-rendering brief 1.2.0, variant E, seed 2506 produced a byte-identical file |

## Capability findings

- **Suitable at no additional cost.** The registered local backend produces original photorealistic instructional images. Each 1536 × 1024 candidate takes about 10 s after a 20 s model load on the shared GPU. Outputs reproduce bit for bit from the brief, seed and model files.
- **Yield.** One of 31 candidates was accepted. After the brief was corrected, 1 of 12 passed every check and 3 more failed on a single doubt. Plan for 10–20 seeds per scene once its brief is tuned. Independent visual QA, not rendering, limits throughput.
- **Recurring generator failures.** The distilled model ignores negative prompts, so every requirement must be stated positively. Seen in this run:
  - wrong, extra or floating hands (14 of 30 sweep candidates);
  - wrist accessories;
  - hardware on cans (ears, bails);
  - labels or embossing when the prompt names labels;
  - ties or cords that secure nothing;
  - paper-like or faceted bark;
  - milky water;
  - cloth wrapping the rim when the prompt emphasizes the rim.
- **Mechanisms need 1:1 inspection.** A mechanism error can survive an object-level screen (NR-08). The model guarantees neither counts nor mechanisms, so QA must count hands, trace the action and inventory objects every time.
- **Limits this pipeline cannot remove.**
  - An image depicts a method but does not validate it in the field.
  - Specialist holds H02 and H03 remain open, and hot-stone boiling remains blocked (H02, H22).
  - The 9B model is excluded by its non-commercial licence.
  - The GPU is shared, so renders yield to benchmarks and the local LLM gateway.
- **Owner decision left open.** Provenance records the medium of each image. Whether the book discloses generated imagery is the owner's decision.

## Reproduction

```
cd project/publication/pipeline
python3 generate.py --scene scenes/Z04-S02-cloth-straining.json --variant E --seeds 2506 --out <scratch> --producer-id <id>
python3 screen.py <png> --registry ../rejected/REJECTED_ASSETS.json --provenance <provenance.json> --min-width 1500 --min-height 1000 --out automated.json
python3 gate.py --image <png> --provenance <provenance.json> --automated automated.json --visual-qa visual_qa.json
python3 verify_assets.py
```

## Owner decision requested

Accept or reject Z04-S02 at the visual production acceptance gate.
- **If accepted:** it becomes positive reference PR-01, and the chapter rebuild can be authorized separately.
- **If rejected:** record the owner's words verbatim in [OWNER_DIRECTIVES.md](../OWNER_DIRECTIVES.md) and register the asset in the rejected-asset registry.
