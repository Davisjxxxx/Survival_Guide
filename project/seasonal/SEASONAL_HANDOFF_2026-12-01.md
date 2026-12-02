# Seasonal edition handoff — two-repository architecture (2026-12-01)

**State: coordination commit, not a content transfer or publication approval.**

## Owner-approved structure

Exactly TWO repositories:

1. **`Davisjxxxx/Survival_Guide`** is the **Three-Season Survival Guide** workstream (spring, summer and fall), the authoritative shared-content coordinator, and the eventual combined master. **Do not rename it or create a third repository.**
2. **`Davisjxxxx/winter-survival-guide`** is the Winter Survival Guide workstream and should receive winter-specific material by a byte-identical, provenance-preserving transfer.

The original source repository, existing draft PR #11 and all source artifacts stay preserved. This coordination branch is separate from PR #11 and does not merge or publish anything.

## Content ownership and completeness

The prepared 1,016-page seasonal allocation has these PRIMARY editing-owner groups:
- Shared core: **767** (coordinated in `Survival_Guide`).
- Three-Season: **186** (in `Survival_Guide`).
- Winter: **63** (in `winter-survival-guide`).
- Unassigned: **0**.

These are primary editing responsibilities, **not physical delete/move commands**. The proposed conservative reader sets include 983 pages for Three-Season and 850 for Winter; these are planning selections, not published artifacts.

**Winter preparation must appear in Three-Season before winter:** 12 primarily preparatory cards and 17 additional Winter-owned cards needed for advance readiness. Cold-weather response remains available in Winter. Keep all necessary shared emergency controls and instructions in each offline reader, not merely remote links.

Preserve all page IDs, source IDs, claim IDs, figure IDs, source/evidence associations, audit status, and specialist holds. Give each page one primary editor and synchronise shared corrections from that owner. Prioritize reproducible edition builds; never physically delete existing master pages to produce a seasonal edition.

## Merge-back rule

Both repositories should share the same **actual verified ancestor** (common Git history) when populated. Preserve original relative paths and recorded file hashes so editorial changes can be reconciled without changing source identity. The existing `Survival_Guide` is the integration destination, not a separate third repository.

## Prepared external package — not committed here

- `survival-guide-seasonal-allocation.json`: SHA-256 `38abd36422aa678c51cbd590270f688cd1924acc8c3bc0d896881a87c57c478d`
- `survival-guide-seasonal-allocation.html`: SHA-256 `384b6d43ebb8fa46d93ca7c1ca5379cffb80bb877779ed43f9d1406b8d6c3dd4`
- `survival-guide-seasonal-setup.zip`: SHA-256 `c3f347372090ba2ff43f2ddff51b6a9b0490cd1b52c146a28a30eb0c4040fadb`
- `survival-guide-seasonal-validation.json`: SHA-256 `0a50bc9c03165ce31d25331589257a3d5319eba14a9d73a5ee23b20491401863`

The package's existing Three-Season manifest references a prospective edition workstream; interpret it as `Survival_Guide` under this approved decision. **Do not edit its original bytes silently.** A separately approved future manifest revision may express the revised repository name.

Existing prepared-package validation report: 1,016 page blocks checked, 2,285 baseline file hashes matched, seven negative cases rejected. Those are the recorded local results, not a new GitHub-side run.

## Current source checkpoint and holds

- This planning branch is based on PR #11's verified remote head `a4d44d04963aab87c594ddfa7f81b53f49c0dc89`.
- The subsequent M22 corrections were reported staged locally but **not pushed**; do NOT mistake this planning branch for M22.
- 329 provisional editorial candidates; 53 production blockers (50 specialist, 2 imagery, 1 missing source); 25 other specialist assignments. Publication remains **HOLD**.
- Winter GitHub repo was last checked private and empty; no content-transfer success is asserted.

## Transfer hard stops

- Do **not** reconstruct, chunk, recompress, re-export, omit, replace, or alter finished files or source history merely because a connector imposed a 16 MiB request limit.
- Need a verified path to transfer the **exact source history and binary content** into the winter repo; a connector's repo read/write access is not in itself a Git history import.
- Before moving edition content, verify the preserved M22 correction commit and identify the exact common ancestor. The local session here contains the prepared allocation files but not the full local source checkout.
- Keep original PR #11 draft/unmerged. No force push, unapproved merge, release or change of published content.

**This document corrects the earlier three-repository proposal to the owner's explicit two-repository decision.**
