# Neon consolidated correction candidate

**Status: partial production. Independent instructional acceptance and publication are on hold.**

The preserved baseline PDFs are the exact corrected files named by Neon. Three-Season starts at `18d891ff464f8f7af9298b5c392660990e9af3aa`. Winter starts at `fd3b9627ffd5588bb038068048d51665f4d42ef3`. The correction reads the hash-verified corrected offline editions as inputs, applies common manuscript and image corrections, then uses the existing Chromium tagged-print pipeline. The baseline PDF, register and edition-specific records stay available unchanged.

The operational reader distinguishes natural and salvaged actions from equipped processes, and maintains source and licensing records under the References entry. The correction carries the specialist hold files from the input delivery. All staged images are instructional illustrations. Photo-critical identification uses documentary plate records. The corrected reader does not authorize Z05 consumption or held wildlife, structural, trauma and thermal procedures.

Run the production builder for each edition in a fresh output directory. Use the full corrected offline directories for both arguments, since the Winter builder uses authenticated documentary images and resource manuals from the Three-Season baseline.

```sh
python scripts/build_neon_correction.py \
  --three-season /path/to/Three-Season-Corrected-Offline \
  --winter /path/to/Winter-Visual-Remediation/winter \
  --edition three-season \
  --output /path/to/new-output
```

Use `--edition winter` on the second run. The evidence builder takes the same baseline paths, the shared output directory, an empty destination directory for full-resolution PNGs, and the inventories from Neon's scratch review. It appends implementation, open limitations and verified folios to a copy of the controlling register. The original register and its instruction and acceptance fields are retained byte-for-byte in source.

```sh
python scripts/verify_neon_correction.py \
  --three-season /path/to/Three-Season-Corrected-Offline \
  --winter /path/to/Winter-Visual-Remediation/winter \
  --delivery /path/to/new-output \
  --evidence /path/to/full-resolution-evidence \
  --compact /path/to/compact-evidence.zip \
  --cross-links /path/to/ts_cross_linked_206.json \
  --unillustrated /path/to/ts_259_unlinked_classified.json
```

The renderer checks one Letter sheet per expected folio, tagged structure, alternative text, bookmarks and page text bounds. The evidence pass checks internal destinations, reader file links, named prohibited placements, image repetition, print-only references and unchanged hold files. The publication hold also depends on physical, specialist, and text-hidden instructional tests. Engineering results do not establish these outcomes.
