# Three-Season prerelease verification

The [owner-review prerelease](https://github.com/Davisjxxxx/Survival_Guide/releases/tag/three-season-neon-owner-review-20261205) is release ID `470420212`. GitHub reported it as a published prerelease at `2026-12-05T15:16:56Z`. The annotated tag peels to `d4d1bacae7b46e16e42bee03d5af48a863c7e3b8`.

| Release asset | GitHub asset ID | Bytes | Pages | SHA-256 after clean download |
| --- | ---: | ---: | ---: | --- |
| [Three-Season-Survival-Guide-Corrected.pdf](https://github.com/Davisjxxxx/Survival_Guide/releases/download/three-season-neon-owner-review-20261205/Three-Season-Survival-Guide-Corrected.pdf) | 837136553 | 136,377,625 | 1,176 | `4c78d4535bbb1a727eb00d2c44b3eaeb1f5cf34af1877704e4686b51c294552a` |
| [Three-Season-Survival-Guide-Neon-Final.pdf](https://github.com/Davisjxxxx/Survival_Guide/releases/download/three-season-neon-owner-review-20261205/Three-Season-Survival-Guide-Neon-Final.pdf) | 837136685 | 352,210,622 | 1,468 | `8affd82a2056d27343c7aa5eb828bceb32a27669e7f0ec6ad9a66e65812ba50c` |

Both files were downloaded from their version-specific public links into an empty directory. SHA-256 matched the original files and GitHub's recorded digests. Direct byte comparison and PDF page counts also passed. The originals in the source checkout and December 4 delivery were preserved.

The Three-Season source review branch was pushed using standard Git, and the PDF files were uploaded as release assets. The existing public Three-Season and private Winter repository settings were preserved. The Winter source review branch was verified at `afc7325a4af0edb644ddf9990e1839a9b2a5e481`. Its local PDF is recorded in the [seasonal reference manifest](REFERENCE-MANIFEST.md).

This delivery stops at owner visual review.
