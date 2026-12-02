SURVIVAL GUIDE: M22 SEASONAL SETUP METADATA REVISION

Status: READY FOR EXACT-CHECKPOINT PREFLIGHT; NOT APPLIED TO A REPOSITORY.

This new package updates setup metadata and the read-only preflight. It preserves
all source hashes, page ownership, edition membership, dependencies, task records,
and publication holds. It contains no replacement manuscript pages, proof PDFs,
images, or reconstructed copies of the guide. It automates no Git, copy, upload,
or build action. The original setup package remains separate and unchanged.

TWO REPOSITORIES
Davisjxxxx/Survival_Guide: Three-Season, authoritative shared core, and final
integration repository. Three-Season covers spring, summer, fall, and preparation
before winter.
Davisjxxxx/winter-survival-guide: Winter operations and response for cold, snow,
and ice. Both workstreams retain common history and existing source paths.
Whole pages retain all original identifiers. Both editions include required
shared pages and complete-page dependencies. All publication holds continue.

EXACT COMMON CHECKPOINT
Commit: eeeb79e5e1655808b4b5fe2443b9abccd8fb08c6
Tree: 1283e3314cbf3c1349751a71f430a74e044a65c1
Sole parent: a4d44d04963aab87c594ddfa7f81b53f49c0dc89
The checkpoint was created on a new ref without changing the original staged
checkout. baseline.json and both edition manifests record the approved common
commit. The original status and index hashes remain historical staged-state
checks; the content hashes are unchanged. No remote repository has been seeded.

VERIFIED INCREMENTAL TRANSFER
Bundle: survival-guide-M22.bundle
Bytes: 81957977
SHA-256: 64b6d1c67caf1b7d1eeadfd126c76ca29035724ba49665648b7686880feb74ad
This native incremental Git bundle requires the recorded parent commit and its
baseline objects at the destination. It is not a self-contained full-history
bundle. Import it into an existing repository with that prerequisite and verify
the exact commit, tree, and sole parent. Local import and authenticated GitHub
transfer remain pending. Keep all original artifact bytes unchanged.

PREFLIGHT BEFORE INSTALLING METADATA
Keep this kit outside the source worktree. After import, create a new clean
worktree and review branch at the exact checkpoint. Before copying any kit files
into that worktree, run:
  python3 /absolute/path/seasonal-setup-m22/scripts/check_seasonal_allocation.py --source /absolute/path/clean-M22-worktree
The script defaults --kit to its own package root. It reads source files and Git
state with optional locks and lazy fetching disabled. It verifies the approved
commit, exact tree, sole parent, both edition common-commit fields, source file
hashes, manuscript blocks, publication holds, ownership, and edition dependencies.
It accepts exactly two source states:
  - The original staged M22 checkout, with HEAD at the recorded parent and the
    original status and index hashes unchanged.
  - A clean checkout with HEAD at the approved M22 commit and the exact M22 index.
The approved checkpoint object must be present for either mode. A different HEAD,
including a later metadata or editorial commit, is outside this preflight.

INSTALL ONLY AFTER PREFLIGHT PASSES
Use the new clean checkpoint worktree and review branch. Copy only the exact files
supplied beneath this package's editions/, project/, and scripts/ directories to
their matching relative paths. Merge these new files into the existing directory
structure; do not replace whole repository directories. Confirm that target files
do not conflict with existing content. Review and commit only those setup files
as a new metadata commit. Do not add this README or historical VALIDATION.json to
the source tree as part of that installation.
The resulting commit must preserve every existing M22 source and asset byte.
Do not rerun the exact-checkpoint preflight after installing or committing the
metadata and treat its state-guard failure as a source failure. Instead, review
the metadata-only diff against the verified checkpoint and confirm that the
existing source hashes and holds are unchanged. This preflight deliberately does
not approve later worktree states.
Seed or continue both workstreams with the same approved M22 ancestry. Share
approved setup and shared-core changes through ordinary Git commits. GitHub
seeding and pushes have not been performed by preparing this package.

FILES AND HISTORICAL EVIDENCE
project/seasonal/baseline.json: checkpoint identity and preserved source hashes.
project/seasonal/page-ownership.json: unchanged page ownership and source blocks.
project/seasonal/page-dependencies.json: unchanged complete-page dependencies.
project/seasonal/coordination.json: two repository roles, merge rules, holds, and
  the verified bundle route with remaining import and transport work.
project/seasonal/remaining-work.json: all 382 unchanged task records and updated
  setup sequence; no review state has been promoted.
project/seasonal/source-blocker-review.json: unchanged bounded primary-source
  review; the Z08-P45 resin/friction comparison remains source-blocked.
editions/three-season/manifest.json and editions/winter/manifest.json: unchanged
  edition membership with the same approved common commit; no edition was built.
scripts/check_seasonal_allocation.py: read-only preflight for the two states above.
VALIDATION.json: the original package's validation receipt, preserved byte for
  byte. Its file hashes and preflight describe the original package before this
  metadata revision. It is historical evidence, not a validation receipt for the
  revised files. Use the separate current verification receipts for this revision.

FINAL INTEGRATION
Coordinate shared evidence and identifier allocation through Survival_Guide.
Review mixed source files by page ID as well as path. Trial-integrate at approved
milestones in an isolated branch in Survival_Guide, then obtain approval for the
final merge and any publication. Specialist, diagnostic, image-rights, atlas,
clinical, accessibility, and proof holds continue. Review edition navigation and
full offline dependencies before authorizing new seasonal reader/proof outputs.
