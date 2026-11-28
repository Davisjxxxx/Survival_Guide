"""Structural receipt only for seven unpromoted B15 hazard SVGs.

NOT a semantic hazard-scenario, accessibility, print, specialist or field approval.
"""
import json
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "foundations/visual/w2c_b15_candidates"
EXPECTED = {
    "Z13-P51_chemical-incompatibility.svg",
    "Z13-P25_gas-leak.svg",
    "Z13-P63_electrical-faults.svg",
    "Z13-P16_extension-cords.svg",
    "Z13-P06_generator-safety.svg",
    "Z13-P17_breaker-panel.svg",
    "Z13-P54_flooded-basement.svg",
}
NS = "{http://www.w3.org/2000/svg}"

def main():
    actual = {p.name for p in FOLDER.glob("*.svg")}
    assert actual == EXPECTED, f"missing or unexpected candidates: {actual ^ EXPECTED}"
    for name in sorted(EXPECTED):
        root = ET.parse(FOLDER / name).getroot()
        assert root.tag == NS + "svg" and root.get("viewBox") == "0 0 900 440"
        title = root.find(NS + "title")
        desc = root.find(NS + "desc")
        metadata = root.find(NS + "metadata")
        assert title is not None and "unpromoted" in (title.text or "").lower()
        assert desc is not None and "not approved field advice" in (desc.text or "").lower()
        assert metadata is not None and metadata.text
        meta = json.loads(metadata.text)
        assert meta["id"] == name.split("_")[0]
        assert meta["publication"] == "HOLD"
        assert meta["review_status"] == "UNPROMOTED_B15_CANDIDATE"
        assert meta["source_urls"] and all(x.startswith("https://") for x in meta["source_urls"])
        visible = " ".join((e.text or "") for e in root.iter(NS + "text"))
        for stage in ("IMMEDIATE PROTECTION", "EMERGENCY IF AVAILABLE", "NO COMMUNICATIONS", "PROHIBITED"):
            assert stage in visible, (name, stage)
        assert "REVIEW ONLY" in visible
    print("PASS: seven structurally complete, source-linked, unpromoted B15 SVGs.")
    print("NOT VERIFIED: visual clipping, figure-only hazard safety, printed proofs, offline packages, specialist approvals.")
    print("PUBLICATION HOLD.")

if __name__ == "__main__":
    main()
