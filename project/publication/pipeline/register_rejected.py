"""Add or update rejected-asset registry entries from a JSON spec (idempotent by asset_id).

    python register_rejected.py SPEC.json [--registry REJECTED_ASSETS.json] [--root REPO] [--force] [--dry-run]

SPEC is one entry object, a list of entries, or {"entries": [...]}. An entry carries the registry
fields (asset_id, status, rejection_scope, chapter, decision_ref, rejected_on, reason, reason_basis,
source_identifiers) and ``files``. Each file spec has ``path`` (repo-relative or absolute; for release
assets a locator such as '<release URL>#page=2'), ``custody``, ``role`` and ``credit``
({"creator", "licence", "source_url"}: the thumbnails are redistributed, so every file keeps its original
attribution; an entry-level ``credit`` is the default for its files) and optionally

  sha256       expected file sha256, verified before fingerprinting (a mismatch stops the run)
  label        stem for the fingerprint / thumbnail names (default: the file stem)
  extract_pdf  {"pdf": ..., "page": N (1-based), "image": 0, "expect_sha256_prefix": ...,
                "expect_pdf_sha256": ...}: fingerprint an image embedded in a release PDF
               (needs PyMuPDF; only fingerprints and a 512 px thumbnail enter the repository)

Per file the registry records sha256, pixel_sha256, dHash/pHash (+ mirrored) and size, a SIFT .npz
under rejected/fingerprints/ and a 512 px JPEG under rejected/thumbs/. Updates never drop information:
files merge by path, source identifiers are unioned, and a file record whose sha256 changed is refused
unless --force. Nothing is written when any entry fails. Re-running an unchanged spec is a no-op.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import controls

ENTRY_KEYS = ("asset_id", "status", "rejection_scope", "chapter", "decision_ref", "rejected_on",
              "reason", "reason_basis", "source_identifiers")
DESCRIPTION = (
    "Rejected visual assets recorded by source identifier, cryptographic hash and perceptual fingerprint. "
    "pipeline/screen.py and controls.check_candidate fail any candidate that matches a registered file by "
    "exact bytes, decoded pixels, source identifier, perceptual hash (including the mirrored image) or a "
    "SIFT crop/edit match, using only the stored hashes and fingerprints. thumbs/ holds 512 px negative "
    "references and fingerprints/ the SIFT features; because thumbs/ is redistributed, every file record "
    "carries its original credit (creator, licence, source_url); see README.md. Full-size third-party "
    "originals are not stored in the repository (see each file's custody)."
)


class SpecError(Exception):
    """A spec is malformed, a hash differs from what was declared, or an update would overwrite a record."""


def extract_pdf_image(spec, workdir):
    import fitz                                   # PyMuPDF: needed only for images embedded in release PDFs
    pdf = Path(spec["pdf"])
    if spec.get("expect_pdf_sha256") and controls.sha256_file(pdf) != spec["expect_pdf_sha256"]:
        raise SpecError(f"{pdf}: pdf sha256 differs from expect_pdf_sha256")
    with fitz.open(pdf) as document:
        images = document[spec["page"] - 1].get_images(full=True)
        info = document.extract_image(images[spec.get("image", 0)][0])
    digest = hashlib.sha256(info["image"]).hexdigest()
    if not digest.startswith(spec.get("expect_sha256_prefix", "")):
        raise SpecError(f"{pdf} page {spec['page']}: embedded image sha256 {digest[:16]} != {spec['expect_sha256_prefix']}")
    out = Path(workdir) / f"embedded-p{spec['page']}.{info['ext']}"
    out.write_bytes(info["image"])
    return out


def stage_file(entry_id, spec, root, out_dir, existing, force, workdir):
    """Fingerprint one file spec. Returns the record plus what must be written (nothing is written here)."""
    for key in ("path", "custody", "role", "credit"):
        if not spec.get(key):
            raise SpecError(f"{entry_id}: file spec lacks '{key}'")
    locator = spec["path"]
    if "extract_pdf" in spec:
        path = extract_pdf_image(spec["extract_pdf"], workdir)
    else:
        path = Path(locator) if os.path.isabs(locator) else root / locator
        if not path.is_file():
            if existing and spec.get("sha256", existing["sha256"]) == existing["sha256"]:
                kept = {**existing, "custody": spec["custody"], "role": spec["role"], "credit": spec["credit"]}
                return {"record": kept, "note": "kept (file not present on this machine)"
                        + ("" if kept == existing else "; metadata updated")}
            raise SpecError(f"{entry_id}: {locator}: file not found")
    rgb = controls.load_rgb(path)
    fp = controls.fingerprint(path)
    if spec.get("sha256") and spec["sha256"] != fp["sha256"]:
        raise SpecError(f"{entry_id}: {locator}: sha256 {fp['sha256']} differs from the declared {spec['sha256']}")
    if existing and existing["sha256"] != fp["sha256"] and not force:
        raise SpecError(f"{entry_id}: {locator}: sha256 changed ({existing['sha256'][:16]} -> {fp['sha256'][:16]}); "
                        "refusing to overwrite the record without --force")
    stem = f"{entry_id}_{spec.get('label') or Path(locator).stem}"
    features, thumb = out_dir / "fingerprints" / f"{stem}.npz", out_dir / "thumbs" / f"{stem}.jpg"

    def rel(p):
        return Path(os.path.relpath(p, root)).as_posix()

    stored = locator
    if "extract_pdf" not in spec and os.path.isabs(locator):
        try:
            stored = Path(locator).resolve().relative_to(Path(root).resolve()).as_posix()
        except ValueError:
            stored = Path(locator).name   # outside the checkout: the sha256 is the identity; never publish local paths
    record = {"path": stored, "custody": spec["custody"], "role": spec["role"], "credit": spec["credit"], **fp,
              "features": rel(features), "thumb": rel(thumb)}
    note = "added" if not existing else "unchanged" if existing == record else "updated"
    return {"record": record, "rgb": rgb, "features_path": features, "thumb_path": thumb, "note": note}


def merge_entry(old, spec, records):
    """Spec fields override, source identifiers union, files merge by path (nothing is dropped)."""
    entry = dict(old or {})
    entry.update({k: spec[k] for k in ENTRY_KEYS if k in spec and k != "source_identifiers"})
    identifiers = list(entry.get("source_identifiers", []))
    entry["source_identifiers"] = identifiers + [i for i in spec.get("source_identifiers", []) if i not in identifiers]
    files = list(entry.get("files", []))
    for record in records:
        slot = next((i for i, f in enumerate(files) if f["path"] == record["path"]), None)
        if slot is None:
            files.append(record)
        else:
            files[slot] = record
    entry["files"] = files
    return {k: entry[k] for k in (*ENTRY_KEYS, "files") if k in entry}


def dump(registry):
    text = json.dumps(registry, indent=2, ensure_ascii=False)
    return re.sub(r"\[\s+(\d+),\s+(\d+)\s+\]", r"[\1, \2]", text) + "\n"      # keep size pairs on one line


def load_specs(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict) and "entries" in data:
        data = data["entries"]
    return [data] if isinstance(data, dict) else list(data)


def register(spec_path, registry_path, root, force=False, dry_run=False):
    """Apply a spec; returns report lines. Raises SpecError (and writes nothing) on any problem."""
    registry_path, root = Path(registry_path), Path(root)
    registry = (json.loads(registry_path.read_text(encoding="utf-8")) if registry_path.exists()
                else {"registry_version": "1.0.0", "description": DESCRIPTION, "entries": []})
    entries = {e["asset_id"]: e for e in registry["entries"]}
    out_dir, report, writes = registry_path.parent, [], []
    with tempfile.TemporaryDirectory() as workdir:
        for spec in load_specs(spec_path):
            asset_id = spec.get("asset_id")
            if not asset_id or not re.fullmatch(r"[A-Za-z0-9._-]+", asset_id):
                raise SpecError(f"asset_id missing or invalid: {asset_id!r}")
            old = entries.get(asset_id)
            existing = {f["path"]: f for f in (old or {}).get("files", [])}
            staged = [stage_file(asset_id, {"credit": spec.get("credit"), **f}, root, out_dir,
                                 existing.get(f.get("path")), force, workdir) for f in spec.get("files", [])]
            entries[asset_id] = merge_entry(old, spec, [s["record"] for s in staged])
            writes += [s for s in staged if "rgb" in s]
            report += [f"{asset_id}  {s['record']['path']}  {s['note']}" for s in staged]
            if not staged and not old:
                raise SpecError(f"{asset_id}: new entry needs at least one file")
        registry["entries"] = [entries[k] for k in sorted(entries)]
        problems = controls.validate_registry(registry)
        if problems:
            raise SpecError("resulting registry is invalid: " + "; ".join(problems[:8]))
        if dry_run:
            return report + ["dry run: nothing written"]
        for s in writes:                           # all checks passed: now touch the disk
            controls._write_npz(s["features_path"], controls.extract_features(s["rgb"]))
            controls.save_thumbnail(s["rgb"], s["thumb_path"])
    text = dump(registry)
    if not registry_path.exists() or registry_path.read_text(encoding="utf-8") != text:
        registry_path.parent.mkdir(parents=True, exist_ok=True)
        registry_path.write_text(text, encoding="utf-8")
        report.append(f"registry written: {registry_path}")
    else:
        report.append("registry unchanged")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("spec", type=Path)
    parser.add_argument("--registry", type=Path, default=controls.DEFAULT_REGISTRY)
    parser.add_argument("--root", type=Path, default=controls.REPO_ROOT, help="resolves repo-relative paths")
    parser.add_argument("--force", action="store_true", help="allow a changed sha256 to replace a file record")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    try:
        for line in register(args.spec, args.registry, args.root, args.force, args.dry_run):
            print(line)
    except (SpecError, OSError, ValueError, KeyError) as exc:
        print(f"REFUSED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
