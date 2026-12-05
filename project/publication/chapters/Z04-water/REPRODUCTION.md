# Z04 · Review package reproduction

Standards version 1.0.0. The HTML, stylesheet, registered cropped photos and inline diagram are the production sources. The released candidate R3 PDF is the exact reviewed artifact. Fresh Chrome export can change metadata and the byte digest.

Use Google Chrome with local Lato and Noto Serif Display fonts, then open the PDF separately for visual review.

```sh
google-chrome --headless --disable-gpu --no-pdf-header-footer --export-tagged-pdf \
  --generate-pdf-document-outline --print-to-pdf="$PWD/candidate.pdf" \
  "file://$PWD/project/publication/chapters/Z04-water/chapter.html"
python project/publication/chapters/Z04-water/verify.py Backcountry-Drinking-Water-Review-v1.pdf \
  --expected-sha256 bff6ab84b6dab67bd029136ad921f0b12df6a3c90c43673732c4034a273d057a
```

The verification script needs Python 3.11 and PyMuPDF. Original source files stay in local custody. The asset registry records upstream downloads and hashes. Add exact sources in `assets/originals/` and use `--require-originals` to replay source-byte checking. The five registered cropped files are in this package. The rolling-boil photo derivative retains its CC BY-SA 3.0 grant. The PDF supplies visible credits and the asset registry resolves source records and rights.

The comparison tool also uses ReportLab and the two fonts from the Debian font packages. Provide the preserved four-page pilot and exact reviewed candidate as its first two arguments, then the requested comparison output path. The [visual reference index](../../references/INDEX.md) links the preserved pilot. Reproduction references to historical source ledgers resolve in the full project checkout.

The independent review records document visual and technical limits. The output remains at the owner-review gate.
