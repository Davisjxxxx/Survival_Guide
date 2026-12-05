"""Place all four historical and two candidate folios on two tabloid review sheets."""

import argparse
from pathlib import Path

import fitz
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

INK = colors.HexColor("#193a31")
MUTED = colors.HexColor("#4b645b")
PAPER = colors.HexColor("#f1f3ef")
WHITE = colors.white
SHEETS = (
    ("Source selection and clarification",
     "A visible source rejection cue and an annotated real cloth pour replace the scenic opener and synthetic demonstration."),
    ("Boil timing and protected storage",
     "The rolling-boil image stays. Paired surface states, a contact-free fill photo and a cap diagram clarify when to act."),
)
PLACEMENTS = (
    fitz.Rect(38, 196, 357, 609),
    fitz.Rect(386, 196, 705, 609),
    fitz.Rect(757, 161, 1182, 711),
)


def compose_background():
    pdfmetrics.registerFont(TTFont("Lato", "/usr/share/fonts/truetype/lato/Lato-Regular.ttf"))
    pdfmetrics.registerFont(TTFont("LatoBold", "/usr/share/fonts/truetype/lato/Lato-Bold.ttf"))
    pdfmetrics.registerFont(TTFont("Noto", "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"))
    from io import BytesIO

    buffer = BytesIO()
    proof = Canvas(buffer, pagesize=(1224, 792), invariant=True)
    proof.setTitle("Backcountry drinking water | rendered before and after")
    for index, (heading, summary) in enumerate(SHEETS):
        proof.setFillColor(PAPER)
        proof.rect(0, 0, 1224, 792, fill=1, stroke=0)
        proof.setFillColor(INK)
        proof.setFont("LatoBold", 11)
        proof.drawString(38, 752, "SURVIVAL FIELD GUIDE / WATER")
        proof.setFont("Noto", 33)
        proof.drawString(38, 705, heading)
        proof.setFillColor(MUTED)
        proof.setFont("Lato", 13)
        proof.drawString(38, 676, summary)
        for box in PLACEMENTS:
            proof.setFillColor(WHITE)
            proof.setStrokeColor(colors.HexColor("#aebdb3"))
            proof.rect(box.x0, 792 - box.y1, box.width, box.height, fill=1, stroke=1)
        proof.setFillColor(INK)
        proof.setFont("LatoBold", 12)
        proof.drawString(38, 610, f"BEFORE / FOUR-PAGE PILOT / P{2 * index + 1:02}")
        proof.drawString(386, 610, f"BEFORE / FOUR-PAGE PILOT / P{2 * index + 2:02}")
        proof.drawString(757, 645, f"AFTER / OWNER REVIEW CANDIDATE / P{index + 1:02}")
        proof.setFillColor(MUTED)
        proof.setFont("Lato", 11)
        proof.drawString(38, 131, "Historical and revised proofs show complete folios at different scales.")
        proof.drawString(38, 111, "Use the standalone candidate at 100% to assess print detail.")
        proof.drawRightString(1182, 40, f"PROOF SHEET {index + 1} / 2")
        proof.showPage()
    proof.save()
    return fitz.open(stream=buffer.getvalue(), filetype="pdf")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("before", "after", "comparison"):
        parser.add_argument(name, type=Path)
    names = parser.parse_args()
    with fitz.open(names.before) as historical, fitz.open(names.after) as candidate:
        if len(historical) != 4 or len(candidate) != 2:
            raise SystemExit("Expected a four-page historical pilot and a two-page candidate.")
        with compose_background() as comparison:
            for index, sheet in enumerate(comparison):
                sheet.show_pdf_page(PLACEMENTS[0], historical, 2 * index)
                sheet.show_pdf_page(PLACEMENTS[1], historical, 2 * index + 1)
                sheet.show_pdf_page(PLACEMENTS[2], candidate, index)
            comparison.save(names.comparison, garbage=4, deflate=True)


if __name__ == "__main__":
    main()
