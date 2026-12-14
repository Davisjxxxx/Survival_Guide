# Life-safety visual accuracy standard 1.0.0

Status: **mandatory additional publication gate**, staged for review on the medical continuity branch; not a release authorization.
Authority: OD-2026-12-13-MED-VIS (owner directive); existing [publication standard](PUBLICATION_STANDARD.md), [visual standard](VISUAL_STANDARD.md), [resource doctrine](RESOURCE_DOCTRINE.md) and [visual QA protocol](qa/VISUAL_QA_PROTOCOL.md) remain in force. Where the medical standard is stricter, use the stricter rule. Do not remove prior specialist holds or owner approval gates.

## 1. Purpose and non-negotiable stop rule

This is a survival manual whose instructions can affect life, health and safety, including infants and children. Each image must correctly communicate a verified action, condition, object, relationship or decision. Visual realism does not establish truth. A missed image is a production blocker, not permission to fill the space with a convincing-looking false image.

**No default/mock imagery, placeholder art, generic stock, emoji pictograms replacing a required procedure, AI-generated clinical presentation or botanical identification specimen, fabricated product labels, fabricated test results, or unverified 3D model.** This applies to every new or revised instructional page across the guide, not only the medical section. Do not quietly change a scene's evidence requirement to fit the available generator. No stock or generated image may be passed off as documentary photography. Drafts may contain an explicit text-only production hold outside any released instructional page; never render a mock image as a stand-in. If an essential scene is missing or uncertain, block that page and the affected release; do not omit the safety decision, reuse a rejected image, or reduce the instruction to make the gate pass.

## 2. Visual classes and permitted production

| Class | Required medium | Automatic rejection |
|---|---|---|
| CLINICAL_FINDING | Authentic, provenance-verified clinical photograph of the actual documented finding, or qualified and sourced anatomical schematic when the objective is an internal relationship rather than diagnosing by appearance. Obtain consent or documented permitted reuse and protect identity. | Synthetic rash, lesion, pallor, jaundice, respiratory distress or staged patient presented as diagnosis; false reassurance from absent visual signs. |
| SPECIMEN_IDENTIFICATION | Authentic, rights-cleared specimen photographs or voucher-linked original field photos with verified scientific identity, location scope, season, diagnostic features and dangerous lookalikes. | Generated edible/medicinal plant, fungus, animal or toxic lookalike image; color-only identification; missing species verification. |
| CRITICAL_PROCEDURE | Original photographs of qualified practitioner demonstration on an appropriate training manikin/model, or authoritative rights-cleared training sequence. Use real equipment and correct age-specific positioning. | Generated/guessed grip, pressure, airway position, medical-device use, infant feeding or dosing; incorrectly used equipment; missing safety-critical step. |
| MEASUREMENT_AND_DEVICE | Real verified measuring vessel, calibrated scale/spoon, labeled approved medicine or training device and verified manual. Compose a separate typeset label outside the image only after checking value, unit, concentration and age restrictions. | Generated numerals, labels, doses, units, device readings, concentration, expiration date or interface; approximating an exact measurement from an AI image. |
| RESOURCE_OR_SETUP | Prefer authentic original photographs or verified rights-cleared photography. A registered photorealistic local-generation lane is eligible only for non-diagnostic, non-critical contextual depiction, never as proof of safe equipment, medicinal identity, quantity or method. Independent technical/visual approval still required. | Generic stock, decorative styling, impossible material/geometry, inconsistent objects or any synthetic asset used as evidence of a critical procedure. |
| TECHNICAL_RELATIONSHIP | Original or appropriately licensed source-traceable diagram created/reviewed by a qualified subject specialist for an otherwise unobservable relationship. Distinct from photography. | Generic cartoon or mockup substituting for a required practical photo; inaccurate anatomy; speculative mechanism portrayed as established; operational homemade pharmaceutical process. |

An identified specimen or clinical finding must remain documentary even if other panels on the same card can be safely photographed with a model. Technical diagrams cannot substitute for the diagnostic photo or the demonstrated physical action. Every scene has an explicitly assigned class, one learning objective and a defined visible success cue.

## 3. Required scene evidence before production

- Bind exact card/condition ID, version and SHA-256 of approved claim set, selected scene brief, source records and every reference asset. Record the actual source title, date/edition, section, relevant finding/step, access date and usage rights. Source URLs alone are not proof of an exact claim.
- List every visible material/device and actual resource tier (T1 natural, T2 constructed, T3 salvaged, T4 carried medical/survival equipment); identify essential prerequisites, availability and supported limits. Do not show an alternative that is not demonstrated safe. Clinical dependencies must be shown as such, not quietly replaced with consumer gear.
- Define subject age/size and context, body position, correct anatomy and contact points; separate infant, child and adult techniques where they differ. Do not expose identifiable or distressed children in staged training. Use suitable models/manikins and real equipment; protect patient privacy.
- List required steps in order, accurate units and measurement tolerances if applicable, safety warnings and stop/evacuation cues, and prohibited depictions. Distinguish prevention, symptom relief and causal treatment. Never imply home medicine manufacturing, raw-organ dosing or wild pharmaceutical equivalence.
- Select and document the actual eligible production lane under the existing five-method order. For each claimed alternative, record why it satisfies the class. A class is not interchangeable. If references or approved clinical claims are unavailable, mark BLOCKED, not ready-to-render.

## 4. Independent visual and clinical verification

The existing non-compensatory rubric and rejected-asset registry apply in addition to these requirements. The image producer, independent visual reviewer and qualified technical reviewer must be distinct people/roles; an AI agent may assist but may not claim human credentials, create a fake signature or grant clinical/botanical approval. Each approval must be tied to the exact asset bytes, brief, claim set and sources. Verify the reviewer's actual qualifications and authorization, not merely a role string or assertion.

At native resolution, then at printed size in color and grayscale, check every required success cue, hands, anatomical landmarks, equipment, scale, quantities, body position, physical mechanism, continuous sequence, resource tier, contraindications and stop conditions. Use an independent blind description of the scene by someone who did not produce it. Test readability with low-literacy readers or appropriate proxy testing under safe conditions; keep plain-language captions, age markers and emergency instructions immediately next to the scene. Never rely on color or text embedded by a generator. No single photograph proves a diagnosis, that a plant is safe to eat, or that a medical procedure is safe to perform.

A single critical technical, procedural, identity, label, age, resource or provenance error is a **hard failure**. No averaging or "close enough" exception. Record exact failure, corrective action and affected scene. Limit repeated failed generation attempts under the existing standards; route to authentic practitioner photography or a documented specialist blocker. Reject by source, bytes and perceptual identity; changing filenames or cropping is not remediation.

## 5. Release enforcement

Every required visual must have a scene-level record, non-rejected verified image, complete source and rights records, immutable file hash, matching claim/brief hashes, independent visual assessment, human qualified technical decision, and explicit owner acceptance. Re-run the existing production and editorial gates on the final rendered candidate (not just asset metadata). A newly edited asset, caption, age indication, scene brief or clinical claim invalidates linked approval until re-reviewed. Keep source/rights/QA material in the repository; the final reader carries clear instruction, necessary safety notices and appropriately honest labels, not extra audit pages. Authentic third-party credits follow existing book-level credit rules.

The [medical visual register](../research/medical-continuity/life_safety_visual_plan.json) lists coverage units requiring scene decomposition and actual approval. Its current assets are all blocked. [Medical visual guard](../research/medical-continuity/visual_guard.cjs) enforces draft-only rendering and checks visual plans against the actual current canonical card/atlas text. It is not a production admission gate and cannot assess pixels or confer specialist approval. Do not use a draft generator to release images. Future asset admission must run the existing pipeline plus these mandatory medical checks; release remains blocked until both checks and the actual rendered guide pass. No paid external service and no bypass of the owner visual gate.

## 6. Examples of acceptance criteria (not clinical protocols)

- ORS: actual measured water volume and level calibrated spoons; exactly match the verified source; no household spoon guess, ambiguous scale or image-generated number.
- Infant choking: different age-specific training manikins and real instructor-approved hand placement; distinguish responsive obstruction from CPR; no generated technique, no depiction of a real distressed child.
- Diabetes: actual compatible insulin label, monitoring and storage equipment; pharmacist verifies formulation, concentration and temperature limits. Do not display an arbitrary dose, fictional label or crude pancreas injection.
- Poison ivy and wild medicinal plants: verify real species, diagnostic structures, stage/habitat and dangerous lookalikes. Never let a photorealistic generator manufacture a specimen.
- Wounds and respiratory signs: genuine verified reference if a clinical presentation is shown; a training model demonstrates care, never the appearance of actual disease.

**A blocked but honest page is preferable to a polished, dangerous instruction.**
