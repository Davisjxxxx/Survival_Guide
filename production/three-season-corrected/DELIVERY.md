# Three-Season corrected field guide

The input was the 795-page master at Git checkpoint `27a05b55080636c81af1adc9287ddb55b7fd7696`. The original PDF digest is `fe3aed80c32a1c9e309b2e98f9f902fd7f4f77c120650df776cce40b51919bb7`. The corrected PDF digest is `4c78d4535bbb1a727eb00d2c44b3eaeb1f5cf34af1877704e4686b51c294552a`.

The field guide contains 1,176 pages covering 911 topics. The original field edition had 397 distinct figures in 453 positions. By original SHA-256, 35 are retained, 193 replaced and 169 removed. Placement-level decisions account for figures used in multiple topics. The correction introduces 388 distinct assets, bringing the total to 423 figures in 613 positions. There are 371 photographs, 36 realistic instructional illustrations, 15 manual illustrations and one map. The separate historical reference reading copy omits 983 conceptual vector plates and retains the Ely map. Previous editions still contain their original assets.

Of the corrected figures, 147 match corrected Winter figures byte for byte. For old placements, 412 matches used the stable topic identifier, exact title and original image digest. Other old placements were assessed against their Three-Season topic. The field edition includes regional species comparisons that previously appeared in the separate reference library. Generated reconstruction is labeled as instructional illustration. Four equipment topics now emphasize secure storage, transport, visibility and injury prevention.

## Coverage and validation

All 1,176 PDF pages were rendered. The two offline viewport checks loaded all 1,176 field-reader HTML pages, and 34,293 link targets were checked across 2,180 HTML files. Checks covered text boundaries, overlaps and image/caption pairing. The original 797 action sheets were compared for numbered-step retention. The proof contains seven USDA home-canning guides as attachments and offline reader resources.

Direct figures appear on 256 topics. A further 396 point to illustrated details or an offline manual. There are 259 topics with no verified illustrated procedure link. These include regulatory and planning material as well as practical skills. Equipment-specific filter backflushing, tarp patching, field dressings and garden mulching are examples of physical tasks that still need adequate illustrations. A single figure or cross-reference can also leave steps uncovered. The 50 source technical holds remain. Local species records do not establish edibility. The evidence does not establish individual readable-size editorial acceptance of every asset and placement. Publication remains on hold.

The chapter review opens with the eight regression pages supplied by the owner. It links each original visual to the corrected page, and gives the reason, source and remaining limitations. The coverage register includes every topic. The individual-review table records specific rendered-page observations on 21 distinct figures. Additional source-gallery and proof checks were performed without individual signoff.

## Reproduce locally

Use the original Three-Season reference library, the committed `pilot/`, `master/`, manuscript sources and `editions/three-season/visuals/`. The builder uses the existing Python publishing environment with BeautifulSoup, PyMuPDF, Pillow, CairoSVG and Playwright. Direct the build to a fresh directory. The edition's reference-library input is a private working copy.

```sh
baseline="$HOME/Downloads/Survival-Field-Guides-Final/three-season"
work=$(mktemp -d)
mkdir -p "$work/build/three-season" "$work/delivery"
cp -a "$baseline/reference-library" "$work/build/three-season/"
python scripts/build_primitive_masters.py --output "$work/build" --edition three-season --corrected
python scripts/review_three_season_visuals.py "$baseline" "$work/build/three-season" "$work/review"
python scripts/verify_three_season_visuals.py "$work/build/three-season" "$work/qa" --baseline "$baseline"
python scripts/package_corrected_three_season.py "$work/build/three-season" "$work/review" "$work/qa" "$work/delivery"
```

The PDF renderer can generate new internal PDF identifiers on a fresh build. The manifest in this directory identifies the actual delivered bytes. From the Downloads directory, run `sha256sum --check --quiet Three-Season-SHA256SUMS.txt` to verify those files.
