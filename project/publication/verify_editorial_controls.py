"""Screen field folios for detectable hard failures before rendered visual QA."""

import re

import fitz

AUDIT_MARKER = re.compile(
    r"https?\s*:\s*[/∕]{2}|www\.|©|\bCC\s+BY(?:-\w+)?\b|"
    r"\b(?:CDC|CPSC|DVIDS|NPS|PHIL)\b|"
    r"\b(?:photo(?:graph)?\s+(?:by|credit)|image\s+(?:credit|rights)|"
    r"editorial appendix|owner review candidate|(?:technical|primary) sources|"
    r"courtesy of|creative commons|public domain|all rights reserved|provenance)\b|"
    r"\[\d{1,3}(?:[,–-]\s*\d{1,3})*\]|\([A-Z][a-z]+(?:\s+et\s+al\.)?,\s*(?:19|20)\d{2}\)",
    re.IGNORECASE,
)


def field_issues(page):
    """Find explicit audit markers and outbound links on a reader folio."""
    for match in AUDIT_MARKER.finditer(page.get_text()):
        yield f"HF01 audit marker {match.group()!r}"
    for link in page.get_links():
        if link["kind"] not in (fitz.LINK_GOTO, fitz.LINK_NONE):
            yield "HF01 outbound annotation"


def repeated_images(images):
    """Return repeated decoded-image identities for intentional-reuse review."""
    seen = set()
    repeated = set()
    for image in images:
        identity = image["digest"]
        if identity in seen:
            repeated.add(identity.hex())
        seen.add(identity)
    return repeated
