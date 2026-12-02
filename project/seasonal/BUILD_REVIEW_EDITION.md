# Seasonal review reader build (NOT FOR PUBLICATION)

Status: **CODE PREPARED; LOCAL EXECUTION AND PROOF QA PENDING.**
Publication and specialist review remain **HOLD**.

The original M22 reader/proofs/artwork must not be replaced. Each command
creates a NEW external output directory, separate from all Git worktrees.

Both repositories share the approved M22 and seasonal setup history. The
manifest controls *reader membership*, not deletion or physical movement of
shared manuscript pages. Three-Season includes fall winter preparation.

## Run in each existing clean worktree

Use the correct remote for each repository. For Three-Season:
```bash
THREE="$HOME/Survival_Guide_seasonal_three_season_20261201"
git -C "$THREE" fetch origin review/seasonal-three-season-20261201
git -C "$THREE" merge --ff-only origin/review/seasonal-three-season-20261201
PYTHONDONTWRITEBYTECODE=1 python3 "$THREE/scripts/check_seasonal_branch.py" --root "$THREE" --edition three_season
```
For Winter:
```bash
WINTER="$HOME/winter-survival-guide"
git -C "$WINTER" fetch winter-edition review/seasonal-winter-20261201
git -C "$WINTER" merge --ff-only winter-edition/review/seasonal-winter-20261201
PYTHONDONTWRITEBYTECODE=1 python3 "$WINTER/scripts/check_seasonal_branch.py" --root "$WINTER" --edition winter
```
**STOP unless both integrity checks return PASS.** Do not use reset,
force, stash, or checkout changes to overcome non-fast-forward or dirty state.

## Produce the selected HTML readers (new outputs only)

```bash
mkdir -p "$HOME/survival-seasonal-outputs"
THREE="$HOME/Survival_Guide_seasonal_three_season_20261201"
WINTER="$HOME/winter-survival-guide"
T_OUT="$HOME/survival-seasonal-outputs/three-season-review-20261202"
W_OUT="$HOME/survival-seasonal-outputs/winter-review-20261202"
test ! -e "$T_OUT" && test ! -e "$W_OUT" || { echo "STOP: output already exists"; exit 1; }
PYTHONDONTWRITEBYTECODE=1 python3 "$THREE/scripts/build_seasonal_reader.py" --edition three_season --output "$T_OUT"
PYTHONDONTWRITEBYTECODE=1 python3 "$THREE/scripts/check_seasonal_reader.py" --edition three_season --source "$THREE" --output "$T_OUT"
PYTHONDONTWRITEBYTECODE=1 python3 "$WINTER/scripts/build_seasonal_reader.py" --edition winter --output "$W_OUT"
PYTHONDONTWRITEBYTECODE=1 python3 "$WINTER/scripts/check_seasonal_reader.py" --edition winter --source "$WINTER" --output "$W_OUT"
```
**STOP unless both generated-reader audits return PASS.** The build driver
checks original artwork SHA-256 values before copying existing SVGs. It
does not regenerate art or use a historical-archive fallback.

## Letter + A4 tagged print proofs (only after HTML audits PASS)

Run these existing print tools only in the respective clean worktree,
and ONLY with output paths below the NEW external seasonal directories:
```bash
PYTHONDONTWRITEBYTECODE=1 python3 "$THREE/scripts/print_foundations_tagged.py" --reader "$T_OUT/reader" --proofs "$T_OUT/proofs" --editions encyclopedia
PYTHONDONTWRITEBYTECODE=1 python3 "$WINTER/scripts/print_foundations_tagged.py" --reader "$W_OUT/reader" --proofs "$W_OUT/proofs" --editions encyclopedia
```
This creates `encyclopedia-letter.pdf` and `encyclopedia-a4.pdf`
per edition with receipt metadata. Review the tagged print receipts.
The existing print proof validator does *not* by itself approve
independent subject-matter safety or specialist rights.

## Final gates (not claimed as completed by code commit)

- Check local hyperlinks, figures, CSS and JS, browser and accessibility
  behaviour in both HTML readers.
- Inspect Letter/A4 PDF structure, page counts, bookmarks, text extraction,
  figure alternative text, layout, and at least a representative human QA
  sample of safety-critical, fall preparation, and winter response pages.
- Confirm no writes to original M22 files or prior finished proofs.
- Record proof hashes and outstanding publication HOLDs.
- No main merge, branch rewrite, release, public publication, clinical,
  diagnostic-image or specialist signoff is authorized.

The original manuscripts and evidence remain authoritative; this builder
does NOT change them. No Astra run is necessary for deterministic compilation.
