# Z09 tools: six editable technical plate candidates

**Read-only staging on top of W2C checkpoint `0ba6d8ea88c6535aa48e2b7a9df689928d06d9d3`.**
**Publication HOLD. No specialist approval. Do not count these plates as production complete.**

This branch provides work on six cards that were `QUEUED` at the pinned checkpoint:

| Card | Technical illustration objective |
| --- | --- |
| Z09-P01 | Match saw, knife and trained swinging-tool work to actual tasks |
| Z09-P02 | Identify loose/cracked handle, unreliable lock and mushroomed striking face |
| Z09-P05 | Compare fixed blade/tang, folding pivot/lock, and multitool pliers |
| Z09-P06 | Distinguish folding saw, bow saw and swinging-tool hazard envelope |
| Z09-P08 | Show knife-pry lateral failure and a purpose-made lever/fulcrum relationship |
| Z09-P09 | Show protected blade, guarded handle-first handoff and visible tool storage |

**Source archive:** [w2c_z09_six_svg_source.tar.xz](w2c_z09_six_svg_source.tar.xz). It contains six standalone editable SVGs in `output/` and reproducible Python generation code in `scripts/w2c_plates_b44.py`. Archive SHA-256: `b721487537cd8411db2f5af97a668e7f38f996590fdcc5684102beafac8876d3`. Exact Git object SHA-1: `5dbdd6a5b7ed878f6666d1724e0a34eb34e0258c`.

**Primary-source checks performed:** [OSHA 1926.301](https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.301), [OSHA 3080](https://www.osha.gov/sites/default/files/publications/OSHA3080.pdf), and [USDA Forest Service *Handtools for Trail Work*](https://www.fs.usda.gov/t-d/pubs/pdfpubs/pdf05232810/pdf05232810dpi300.pdf), especially *Safe Trail Work*. The figures depict generic conceptual tools, no load certifications, no universal cutting diameters or clearance distances. Existing partial A04 claim limitations on K02 and K08 remain open.

**Local quality work:** Six deterministic SVG builds passed `--write --check` and parsed as XML, with `viewBox=0 0 900 395`, exactly one `title` and `desc` each, and rasterized as six 1350×593 outputs. A two-column color sheet was visually inspected; errors in the lever/fulcrum arrangement and handle-first handoff were corrected before packaging. This is a **local candidate review**, not a Chromium or repository acceptance.

**Intentionally not done:** No production `foundations/reader/visuals/` files, manuscripts, diagrams, W2C ledger, tests, print proofs, master packages or publication holds were modified. No claims of full repository `check_foundations`, `check_w2c`, axe, physical print or qualified safety review.

## Integration into the existing production system

1. Verify newest remote W2C head; if these cards have since been completed, compare work and preserve the newer candidate.
2. Extract archive in a scratch directory. **Do not extract directly into the worktree.**
3. Reuse the repository's existing `scripts/w2c_svg.py` helper and resolve any builder-name collision.
4. Re-check K01-K05 and K07/K08 source applicability; K02 and K08 have pending specialist boundaries. Improve any physical relationships that do not pass actual contextual review.
5. Integrate accepted SVGs using existing W2C custody: original A04 predecessor files, diagram specs, source-locators, captions, alternative text, ledger, and active reader files.
6. Run established W2C SVG, vector, Chromium 390/1280, grayscale, Letter/A4, evidence-assessment, and package regression gates.
7. Only then count accepted work as `PROVISIONAL_EDITORIAL_CANDIDATE`; no human specialist approval is implied.

**No new pipeline or orchestration system is required. No branch merge or publication is authorized.**
