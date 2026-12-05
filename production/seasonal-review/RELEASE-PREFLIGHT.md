# Three-Season owner-review prerelease preflight

The original source branch is preserved at `5384aa9206d00dfa5e311dadf4a2aada68b6f645`. The public review branch preserves the existing GitHub ancestry through `785490ec838edce26d2a219af7a344e3790599a0`. All 31 branch-exclusive source commits were checked for original messages and mapped parent order. Each paired tree differs only where the earlier generated PDF is omitted from the standard-Git review history. The original PDF remains archived locally and is attached as a separate release asset.

The complete review source ancestry contains zero regular Git blobs at or above 100 MiB. The review tree contains zero LFS pointers. Existing workflow definitions do not select this review branch, tag or release event. The delivery uses standard Git and GitHub release assets. [GitHub release asset limits](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases#storage-and-bandwidth-quotas)

| Asset | Bytes | Pages | Local SHA-256 |
| --- | ---: | ---: | --- |
| Three-Season-Survival-Guide-Neon-Final.pdf | 352,210,622 | 1,468 | `8affd82a2056d27343c7aa5eb828bceb32a27669e7f0ec6ad9a66e65812ba50c` |
| Three-Season-Survival-Guide-Corrected.pdf | 136,377,625 | 1,176 | `4c78d4535bbb1a727eb00d2c44b3eaeb1f5cf34af1877704e4686b51c294552a` |

The final PDF matches its December 4 delivery checksum. The corrected PDF matches the original oversized Git blob in the preserved source checkout. Both assets are the original PDFs and are ready for visual review.
