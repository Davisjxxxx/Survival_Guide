# Seasonal edition allocation: verified handoff (2026-12-01)

**Status: planning checkpoint only.** This commit records the agreed seasonal design and the integrity of the separately prepared allocation package. It does **not** import that package, transfer historical source files, move pages, rebuild binaries, initialize either seasonal repository, or approve publication.

## Source of truth and preservation

- Preserved source: `Davisjxxxx/Survival_Guide`.
- This branch started at PR #11 head `a4d44d04963aab87c594ddfa7f81b53f49c0dc89`; PR #11 remains draft/unmerged.
- M22 work was recorded as staged locally, not committed to GitHub. Do **not** treat this branch as the M22 source tree.
- Original 1,016 manuscript pages, source IDs, page IDs, claims, specialist approvals, review evidence and all release holds must survive the transfer intact.
- Publication stays **HOLD**.

## Agreed working editions

1. **Three-Season** (spring, summer and fall): also includes **winter preparation before winter**, for supplies, heating readiness, water systems, vehicles, equipment and rehearsals.
2. **Winter**: cold, ice and snow response/use.
3. **Shared core**: one editing authority, proposed in Three-Season, and included as needed in both standalone offline editions.
4. Preserve the existing master as the final integration target; both working repositories must derive from **one identical verified commit with shared Git ancestry**. Preserve source paths and stable identifiers.
5. A page can be present in both reader editions but has only one primary editing owner; shared evidence and new IDs need coordinated revisions.

## Prepared allocation (not yet imported)

- Total page IDs assigned: **1,016**.
- Primary editors: **767 shared core**, **186 Three-Season**, **63 Winter**; **0 unassigned**.
- Fall readiness: **12 dedicated winter-preparation cards** and **17 additional Winter-owned response cards** also selected in the Three-Season preparation reader.
- Conservative proposed reader membership: **983 Three-Season**, **850 Winter** (these are not built reader PDFs).
- Allocation preflight: **2,285 baseline file hashes** and all 1,016 page blocks matched, seven invalid mutation cases rejected; the separate report states PASS.
- Existing recorded work: **329 provisional editorial candidates**, **53 blocked tasks** (50 specialist, 2 imagery, 1 source), plus **25 project-wide specialist assignments**. The Z08-P45 measured comparison remains blocked.
- These are the *prepared package's* reported results, not validations rerun against this GitHub branch.

### Exact prepared-package verification hashes (SHA-256)

- `survival-guide-seasonal-allocation.json`: `38abd36422aa678c51cbd590270f688cd1924acc8c3bc0d896881a87c57c478d`
- `survival-guide-seasonal-allocation.html`: `384b6d43ebb8fa46d93ca7c1ca5379cffb80bb877779ed43f9d1406b8d6c3dd4`

The **seasonal setup ZIP, its internal files, the allocation JSON, HTML report and validation JSON remain external to this commit**. Do not claim they are present in this repository. Their full original bytes must be transferred unchanged and independently verified before subsequent commits.

## Hard constraints

- Do not modify, recompress, omit, split into chunks, reconstruct or silently replace any existing source or finished artifact merely to accommodate transport/tool limits.
- A new repository does not remove the GitHub connector's per-request limit.
- No unauthorized merge to main, release, asset regeneration, specialist signoff or publication.
- Request explicit owner authorization **before** changes required solely due to a tool or system constraint.

## Blockers and resume condition

- `Davisjxxxx/winter-survival-guide` exists, private and empty on last check.
- `Davisjxxxx/three-season-survival-guide` was not accessible by GitHub lookup (404).
- Connected GitHub operations did not support a byte-preserving import of the existing large files with shared history; authenticated Git transport was unavailable in the current container.
- When access is available, preserve and verify the *complete local M22 checkpoint*, establish **one common ancestral commit**, then seed the two seasonal work repositories and validate every transferred file and reference. Do not use this planning-only commit as a substitute for M22.
