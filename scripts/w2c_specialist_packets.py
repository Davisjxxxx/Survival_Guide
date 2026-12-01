"""Build the specialist review sections included in the core offline archive."""

import argparse
from html import escape
import json
from pathlib import Path

from w2c_register import AUDIT, FOUND, rows

OUT = AUDIT / "specialist-review"


def link(path, label):
    return f'<a href="{escape(path, quote=True)}">{escape(label)}</a>'


def document(title, body):
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{escape(title)}</title><main><h1>{escape(title)}</h1>{body}</main></html>\n"
    )


def build():
    holds = rows(FOUND / "audit/a03/SPECIALIST_REVIEW_REGISTER.csv")
    photos = rows(FOUND / "visual/DIAGNOSTIC_PHOTOGRAPHY_ACQUISITION_REGISTER.csv")
    briefs = rows(FOUND / "audit/a04/REALISTIC_ILLUSTRATION_QUALIFICATION.csv")
    register = rows(AUDIT / "W2C_PRODUCTION_REGISTER.csv")
    latest = {
        e["page"]: e for e in json.loads((AUDIT / "W2C_WORK_EVENTS.json").read_text())
    }
    for plate in register:
        event = latest.get(plate["page_id"], {})
        if plate["w2c_status"] == "QUEUED" and event.get("state", "").endswith(
            "_blocked"
        ):
            plate["w2c_status"] = event["state"] + " · " + event["basis"]
    cards = json.loads((FOUND / "reader/page-manifest.json").read_text())
    zones = sorted({c["zone"] for c in cards})
    files = {}
    contents = []
    for hold in holds:
        title = hold["id"] + " · " + hold["required_specialist"]
        name = hold["id"] + ".html"
        contents.append("<li>" + link(name, title) + "</li>")
        group = zones if hold["zones"] == "All" else hold["zones"].split("/")
        body = [
            link("index.html", "All review assignments"),
            "<p>Specialist review pending. Publication HOLD.</p>",
        ]
        for field, label in [
            ("scope", "Scope"),
            ("required_receipt", "Evidence required"),
            ("a03_receipt_required", "Additional review criteria"),
        ]:
            body.append(f"<h2>{label}</h2><p>{escape(hold[field])}</p>")
        body.append("<h2>Reader and supporting records</h2><ul>")
        for zone in group:
            body.append(
                "<li>"
                + link(
                    "../../../reader/zones/" + zone + "/index.html", zone + " reader"
                )
                + "</li>"
            )
        for path, label in [
            ("../W2C_PRODUCTION_REGISTER.csv", "Plate register and asset hashes"),
            ("../W2C_COMPLETION.json", "Production states and blockers"),
            ("../W2C_EVIDENCE_DECISIONS.csv", "Source decisions and exact locators"),
            (
                "../../../visual/DIAGNOSTIC_PHOTOGRAPHY_ACQUISITION_REGISTER.csv",
                "Required views, custody and rights",
            ),
            (
                "../../a04/REALISTIC_ILLUSTRATION_QUALIFICATION.csv",
                "Realistic briefs and clinical holds",
            ),
        ]:
            body.append("<li>" + link(path, label) + "</li>")
        body.append(
            "</ul><h2>Pages in the assigned zones</h2><p>Use the scope above to select the relevant pages. "
            "Record findings against page ID, figure hash, source section and required correction.</p>"
        )
        for zone in group:
            body.append(f"<details><summary>{zone} production materials</summary><ul>")
            for card in (c for c in cards if c["zone"] == zone):
                pid = card["id"]
                body.append(
                    "<li>"
                    + link(
                        "../../../reader/" + pid + ".html", pid + " · " + card["title"]
                    )
                )
                for records, key in [
                    (register, "w2c_status"),
                    (photos, "status"),
                    (briefs, "a04_status"),
                ]:
                    for r in records:
                        if r["page_id"] == pid:
                            body.append(" · " + escape(r[key]))
                body.append("</li>")
            body.append("</ul></details>")
        files[name] = document(title, "".join(body))
    files["index.html"] = document(
        "Specialist review packets",
        "<p>Publication HOLD. Open an assignment for its scope, required receipt, sources and reader pages.</p><ul>"
        + "".join(contents)
        + "</ul>",
    )
    return files


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for name, content in build().items():
        path = OUT / name
        if args.write:
            OUT.mkdir(exist_ok=True)
            path.write_text(content)
        elif path.read_text() != content:
            raise SystemExit(f"Stale review section: {path}")
    print("Specialist packets current")
