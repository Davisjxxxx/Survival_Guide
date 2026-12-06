# Z04 · Review package reproduction

> **Historical.** This file reproduces the owner-rejected v2 candidate under standards 1.1.0. Run it from a checkout of `6cc3fa2`. Standards 1.2.0 intentionally fail v2: `verify.py` reads the live standards version.

The HTML, stylesheet and five cropped photos are the source for standards 1.1.0. The released PDF is the exact reviewed artifact. A fresh Chrome export may have different metadata and a different byte digest.

Use Google Chrome with local Lato and Noto Serif Display fonts. From the package or repository root, run:

```sh
google-chrome --headless --disable-gpu --no-pdf-header-footer --export-tagged-pdf \
  --generate-pdf-document-outline --print-to-pdf="$PWD/candidate.pdf" \
  "file://$PWD/project/publication/chapters/Z04-water/chapter.html"
python project/publication/test_editorial_controls.py
python project/publication/chapters/Z04-water/verify.py Emergency-Drinking-Water-Review-v2.pdf \
  --expected-sha256 46e723400d5eb4740cf815745f69adedd70b33749eaeca1529340f8ef7e44ee3
```

The scripts use Python 3.11 and PyMuPDF. Original photography remains in local custody. To verify source bytes, fetch the five 1.1.0 sources from the asset registry, place them in `assets/originals/` under each recorded name and run with `--require-originals`. The five displayed derivatives are in the owner review ZIP. Their reuse terms appear in the appendix and registry.

The visual and technical records document independent review. Print and assess only folios 01 and 02 for field reading. Keep the rights appendix with the distributed artifact. The archived v1 comparison tool documents a previous cut. The owner acceptance gate remains open.
