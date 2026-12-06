# Original photorealistic asset pipeline 1.0.0

Produces original instructional images for publication chapters under [publication standard 1.2.0](../PUBLICATION_STANDARD.md), the [visual standard](../VISUAL_STANDARD.md), the [resource doctrine](../RESOURCE_DOCTRINE.md) and the [visual QA protocol](../qa/VISUAL_QA_PROTOCOL.md). Local inference only, at no additional cost.

| File | Role |
| --- | --- |
| [backend.json](backend.json) | Registered local backend, production model, licences, file hashes, launch command, GPU etiquette |
| [identity/](identity/) | Regional visual identity profiles; every scene names one by version |
| [scenes/](scenes/) | Scene briefs: one observable action, acceptance cues, declared objects with tiers, prohibited items, placement, prompt variants |
| [generate.py](generate.py) | Renders a brief's prompt variant on ComfyUI and writes the image, exact workflow JSON and provenance record |
| [controls.py](controls.py) · [screen.py](screen.py) | Fingerprints and automated screen: rejected-asset match (bytes, pixels, source identifier, perceptual hash, crop-robust features), embedded text, resolution |
| [register_rejected.py](register_rejected.py) | Adds owner- or QA-rejected assets to the [rejected-asset registry](../rejected/REJECTED_ASSETS.json) |
| [gate.py](gate.py) | Admits an asset only when provenance, automated screen and an independent visual QA record all pass |
| [verify_assets.py](verify_assets.py) | Re-runs the gate and a fresh registry screen for every promoted asset (CI) |
| [test_controls.py](test_controls.py) | Negative controls, including a replay of the rejected v2 crop, gate tampering and public-record privacy |

## Run sequence

1. **Preflight.** Follow the repository `AGENTS.md` startup. Check the GPU (`nvidia-smi`); do not render while another session benchmarks or renders. Start ComfyUI with the command in `backend.json` if it is not already running. Never borrow another project's token to force a GPU release.
2. **Brief.** Write or extend a scene brief before generating: instructional purpose, acceptance cues, `blind_description_target`, every visible object with its tier and limits, prerequisites, limitations, alternatives, prohibited items, placement and prompt variants. State every requirement positively: the production model ignores negative prompts.
3. **Generate (routine, lower-cost agent).** `python3 generate.py --scene scenes/<id>.json --variant A --seeds <n…> --out <scratch dir> --producer-id <id>`. Release VRAM after each batch: `curl -X POST http://127.0.0.1:8188/free -H 'Content-Type: application/json' -d '{"unload_models": true, "free_memory": true}'`.
4. **Producer screen.** Build contact sheets, discard obvious failures and record each discard's id, SHA-256, brief version, seed and reason in `../qa/<scene-id>-discards.csv`. Revise the brief (new `brief_version`) when a defect recurs across seeds; commit the old brief first so its discards stay reproducible. The quality authority then checks the leading candidates at 1:1, including the mechanism (NR-08), and a context-free low-cost agent describes a metadata-free copy blind.
5. **Automated screen.** `python3 screen.py <image> --registry ../rejected/REJECTED_ASSETS.json --provenance <provenance.json> --min-width 1500 --min-height 1000 --out automated.json`.
6. **Independent visual QA.** A reviewer who did not produce the candidate follows the [protocol](../qa/VISUAL_QA_PROTOCOL.md) and writes `visual_qa.json`.
7. **Gate.** `python3 gate.py --image <image> --provenance <provenance.json> --automated automated.json --visual-qa visual_qa.json` must exit 0. The gate also enforces the brief's `placement.min_pixels` and re-screens the registry itself. If QA fails, register the candidate as `QA_REJECTED` with `register_rejected.py` (a spec naming the file, `custody`, `role` and `credit`; paths outside the checkout are recorded by file name only), apply the corrective direction to the brief and return to step 3.
8. **Promote.** Copy the passing master (unchanged bytes), provenance, workflow JSON and QA records to `../assets/<scene-id>/` with an `ASSET.json` manifest and a short README of the QA findings; `verify_assets.py` must pass. The asset waits there for owner acceptance; it enters a chapter only through an authorized chapter build, with metadata stripped from the reader derivative.
9. **Close.** Free VRAM and stop the ComfyUI process you started.

## Evidence separation

Prompts, seeds, model hashes, provenance, QA records and rejected-asset fingerprints stay in the repository. Reader chapters show the instruction only: no credits or rights pages for original assets. Legally required attribution for any retained third-party item belongs in the book-level credits.

## Scaling notes

One brief per distinct procedural stage; batch briefs by chapter. Keep one identity profile version per edition so photographic quality stays consistent. Generation is fast (about 10 s per 1536 × 1024 candidate after a 20 s model load on the shared GPU) and bit-reproducible from the recorded brief, seed and model files; independent visual QA is the throughput limit, so screen hard before QA. Capability limits are recorded in the [Z04-S02 qualification record](../qa/VISUAL_PRODUCTION_QUALIFICATION_Z04-S02.md).
