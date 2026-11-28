"""B14.5 editorial-candidate consistency checks. Does NOT certify field or print safety.

Run from the repository root. Canonical M5 cards and published reader/proofs stay unchanged.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILE = ROOT / "foundations/audit/w2c/B145_CANDIDATES.json"
REQUIRED = ("immediate_protection", "emergency_activation", "no_communications", "prohibited", "escalation")
SCENARIOS = {
    "grid_unavailable", "cellular_unavailable", "responders_delayed",
    "untrained_reader", "darkness", "flood_or_damage",
    "simultaneous_hazards", "illustration_without_prose",
}

def main():
    data = json.loads(FILE.read_text(encoding="utf-8"))
    assert data["status"] == "UNPROMOTED_REVIEW_CANDIDATE"
    assert data["publication"] == "HOLD"
    assert set(data["scenarios"]) == SCENARIOS
    seen = set()
    source = {}
    for row in data["entries"]:
        page = row["id"]
        assert re.fullmatch(r"Z\d{2}-[PR]\d{2}", page)
        assert page not in seen, f"duplicate {page}"
        seen.add(page)
        for key in REQUIRED:
            assert isinstance(row.get(key), str) and len(row[key]) > 20, (page, key)
        assert row.get("source", "").startswith("https://")
        assert row.get("qualified_review") == "PENDING"
        assert {"manuscript", "svg", "alt_caption", "offline_reader", "atlas", "proofs"} <= set(row["surfaces"])
        path = ROOT / row["path"]
        assert path.is_file(), path
        text = source.setdefault(str(path), path.read_text(encoding="utf-8"))
        head = re.search(r"^" + re.escape(page) + r" \|", text, flags=re.MULTILINE)
        assert head, f"{page} absent in original manuscript"
        block = text[head.start():].split("\n\n", 1)[0]
        assert row["baseline_quote"] in block, f"baseline changed, do not apply blindly: {page}"
        assert block.count("\naction:") >= 1 and "\nstop:" in block
    # Hard safety gates: editorial proposals must NOT silently rewrite the DNR/RT01 order.
    assert "Z12-P22" in seen and "Z11-P63" in seen
    dnr = next(r for r in data["entries"] if r["id"] == "Z12-P22")
    assert "CALL 911 FIRST" in dnr["baseline_quote"]
    assert "CALL 911 FIRST" in dnr["emergency_activation"]
    print(f"PASS: {len(seen)} B14.5 proposal records, source anchors and 8 scenario categories defined.")
    print("NOT RUN: hazard simulations, full 1,016-page semantic audit, SVG/reader/proof/package rebuilding, physical and specialist review.")
    print("RESULT: UNPROMOTED CANDIDATE ONLY; publication HOLD.")

if __name__ == "__main__":
    main()
