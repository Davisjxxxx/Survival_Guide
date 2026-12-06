# Rejected-asset registry

`REJECTED_ASSETS.json` records every image the owner or QA has rejected, by source identifier, cryptographic hash and perceptual fingerprint. `pipeline/screen.py`, `pipeline/gate.py` and `pipeline/verify_assets.py` check each candidate against it with `controls.check_candidate`. A candidate fails when it matches a registered file by exact bytes, decoded pixels, source identifier, perceptual hash (dHash/pHash, also mirrored; at most 8 of 64 bits differ) or SIFT features (RANSAC homography, at least 12 inliers and ratio 0.30), which catches crops, enlargements, annotations, mirroring, recoloring and renames.

Matching uses only what is stored here, so it works in a checkout that lacks the untracked originals (`custody: local_untracked`) and the release PDF (`custody: release_asset`).

| Folder | Content |
| --- | --- |
| `fingerprints/` | One `.npz` per registered file: up to 1,500 SIFT keypoints (coordinates, size, angle, descriptors). Numerical data only, no pixels. |
| `thumbs/` | One JPEG per registered file, long side at most 512 px. Visible negative references for reviewers and visual QA. |

Add or update entries with `pipeline/register_rejected.py SPEC.json`. It is idempotent by `asset_id`, never drops files or source identifiers, and refuses to overwrite a file record whose sha256 changed unless `--force`. Do not edit the JSON by hand.

## Thumbnails and credits

The images in `thumbs/` are reduced negative-reference copies of rejected assets, retained with their original attribution. They are not used on any reader page and do not stand in for the originals. The repository is public, so every file record carries a `credit` object (`creator`, `licence`, `source_url`). Full-size third-party originals are not stored here.

| Entries | Work | Creator | Licence | Source |
| --- | --- | --- | --- | --- |
| RJ-Z04-001, 002 | CDC PHIL 17431, cloth pour | CDC / Dr. Roger Broderson | Public domain (US Government) | <https://wwwn.cdc.gov/phil/Details.aspx?pid=17431> |
| RJ-Z04-003, 004 | NPS algal bloom photograph | National Park Service | Public domain (US Government) | <https://npgallery.nps.gov/AssetDetail/30064b5a-a102-406a-a51c-689ae715a82a> |
| RJ-Z04-005 | DVIDS image 8560199 | Cpl. Christopher Lape / U.S. Marine Corps via DVIDS | Public domain (US Government); DVIDS attribution requested | <https://www.dvidshub.net/image/8560199/clb-31-sets-up-combat-support-service-area> |
| RJ-Z04-006 | `File:Dutch_Oven.jpg` | Redneck | CC BY-SA 3.0 | <https://commons.wikimedia.org/wiki/File:Dutch_Oven.jpg> |
| RJ-Z04-007 | Pexels photo 7251842 | Anna Tarazevich | Pexels License | <https://www.pexels.com/photo/cooking-pot-with-water-7251842/> |
| RJ-Z04-008 | `File:Water_at_Boil.jpg` | Angelsharum | CC BY-SA 3.0 | <https://commons.wikimedia.org/wiki/File:Water_at_Boil.jpg> |
| RJ-Z04-009, 010 | Generated water-pilot images | Project-generated (earlier production run; generator not recorded) | Project original | Release PDF page 2 and page 1 (see the registry) |
| RJ-Z04-011 | Generated ten-page pilot image | Project-generated (built-in OpenAI ImageGen, per `pilot/ASSET_INVENTORY.md`) | Project original | `pilot/assets/water-cloth.jpg` |

### CC BY-SA 3.0 credits

- `File:Dutch_Oven.jpg` by Redneck, <https://commons.wikimedia.org/wiki/File:Dutch_Oven.jpg>, licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changed: the thumbnails `RJ-Z04-006_dutch-oven.jpg` and `RJ-Z04-006_covered-pot.jpg` are reduced (the second is also a crop).
- `File:Water_at_Boil.jpg` by Angelsharum, <https://commons.wikimedia.org/wiki/File:Water_at_Boil.jpg>, licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changed: the thumbnails `RJ-Z04-008_water-at-boil.jpg` and `RJ-Z04-008_rolling.jpg` are reduced (the second is also a crop).

The thumbnails derived from these two works are adaptations and are shared under the same licence, CC BY-SA 3.0. The fingerprint files contain no image pixels.
