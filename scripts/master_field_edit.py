"""Reader-facing selection and captions shared by both seasonal books."""
from html import escape
from pathlib import Path
import re
from zipfile import ZipFile

# These originals describe the production process or index other sheets. Their
# complete text stays in the separate evidence reader and the allocation table.
REFERENCE_ONLY = {
    "Z03-P45", "Z05-P16", "Z08-P46", "Z10-P80", "Z12-P75", "Z13-P70", "Z14-P80", "Z15-P65",
}
def reference_only(card):
    if card["zone"] == "Z05":
        # The species catalogue and its evidence workflow do not provide an
        # authenticated key to an edible specimen. Keep the poison response in print.
        return card["id"] not in {"Z05-P01", "Z05-P11", "Z05-P12", "Z05-P133", "Z05-P134", "Z05-P135"}
    return card["zone"] == "Z16" or card["id"] in REFERENCE_ONLY

def print_label(value):
    replacements = {
        "Zone Scope: Law, Welfare and Zero Actionable Trap Construction": "Avoid injury around wildlife equipment",
        "Mycological Voucher Submission and Qualified Expert Review Gate": "Document a mushroom for expert identification",
        "Unidentified Material Hold and Escalation Workflow": "Leave an unknown material in place",
        "The photo shows": "The illustration shows", "the photo shows": "the illustration shows",
    }
    for old, new in replacements.items():
        value = value.replace(old, new)
    return value

def clean_plate(path):
    """Edit only a derivative. Retain operational warnings and original geometry."""
    text = path.read_text()
    text = re.sub(r'<text\b[^>]*>\s*Z\d\d-[PR]\d+\s*·[^<]*</text>', '', text)
    text = text.replace("valve: Z13-P26 rule only", "Valve: follow utility directions")
    text = text.replace("valves only per Z13-P26", "follow utility instructions")
    text = text.replace("follow CDC steps (Z14-P74)", "follow CDC formula guidance")
    path.write_text(text)

APPROVED_TYPES = {"w2c_artwork", "v01_artwork", "v02_artwork", "cross_section_hand"}

ARCHIVE_IMAGES = {
    "fire1": "Dry bow, spindle, hearth, bearing and tinder laid out separately.",
    "fire3": "One foot steadies the hearth while the bearing holds the spindle upright.",
    "fire4": "Fine dark dust collects at the board edge on a separate catch.",
    "fire5": "A glowing spot sits in the loose dust on the catch.",
    "cord1": "Loose pale inner-bark strips beside a twisted length of cord.",
    "cord5": "A separate dark lace lies beside the bow. Check grip and wear before using a salvaged lace.",
}
def archive_images(root, folder):
    with ZipFile(root / "imports/track-b-history/Survival_Track_B_010_COMPLETE.zip") as archive:
        for key in ARCHIVE_IMAGES:
            (folder / (key + ".jpg")).write_bytes(archive.read("assets/" + key + ".jpg"))

# Original practical views can illustrate multiple closely related procedures.
# Keys are explicit to avoid treating a whole chapter as one equipment problem.
VIEWS = {
    "fire1": ("Set out all five parts before fitting them together. The cord must grip the spindle.", "Z03-P12 Z03-P44"),
    "fire4": ("The notch opens into the working socket. Keep the bark catch under the opening so the dust stays in one pile.", "Z03-P27 Z03-P37"),
    "fire-materials": ("Fine, loose tinder comes first. Lay the thinnest dry twigs next to it before collecting larger sticks.", "Z03-P02 Z03-P15 Z03-P16 Z03-P17"),
    "fire-lay": ("Leave a gap at ground level for the tinder and incoming air.", "Z03-P13 Z03-P18"),
    "fire-smother": ("Thick sticks pressed into the tinder restrict airflow. Restage the fine fuel before trying again.", "Z03-P36"),
    "fire-drown": ("Pour water into the spent bed, stir it through, and check again for heat.", "Z03-P04 Z03-P07"),
    "bed-material": ("Lift the loose top layer. Choose dry material from shelter and discard damp, rotting fill.", "Z02-P03 Z03-P03 Z10-P41"),
    "bed-check": ("Shoulders and hips compress loose insulation. Check the bed under your own weight.", "Z02-P23 Z02-P26"),
    "tarp-pitch": ("With a sound salvaged sheet or tarp, slope the cover so its low edge drains outside the bed.", "Z02-P04 Z02-P18 Z02-P32"),
    "tarp-runoff": ("A protruding groundsheet collects water running off the roof. Tuck its edge inside the drip line.", "Z02-P10 Z02-P25 Z02-P48"),
    "windbreak-cover": ("Light brush fills gaps beside the sleeper. The top and the exit stay open.", "Z02-P02 Z02-P38"),
    "water-bark": ("The loose bark directs runoff toward the raw-water side. Water touching bark still needs treatment.", "Z04-P01 Z04-P24 Z09-P40"),
    "water-settle": ("Solids settle at the bottom. Transfer the upper layer carefully, then treat it.", "Z04-P10 Z04-P15 Z04-P32"),
    "water-cloth": ("Strain visible sediment before disinfection. Keep untreated drips away from clean storage.", "Z04-P33"),
    "water-boil": ("Time the treatment only once large bubbles keep breaking across the surface.", "Z04-P05 Z04-P47"),
    "water-store": ("Keep the clean opening away from hands and raw collection equipment while transferring cooled water.", "Z04-P07 Z04-P43 Z04-P49"),
    "cord1": ("Separate sound long fibers from the brittle outer material and align two bundles before twisting.", "Z08-P36 Z08-P44 Z09-P11 Z09-P12"),
    "cold-warm": ("Wrap the torso and head, leave the face clear, and protect the person from cold ground.", "Z10-P42 Z10-P43 Z12-P05 Z12-P23"),
    "winter-clear": ("Check the entire outlet from safe footing with the engine off. Drifting snow can cover it again.", "Z02-P51 Z12-P09 Z15-P13"),
    "cold-exit": ("If exhaust exposure is suspected, get everyone into fresh air immediately.", "Z10-P73"),
}
CARD_VIEW = {key: (pic + ".jpg", caption) for pic, (caption, ids) in VIEWS.items() for key in ids.split()}

def illustrated_sequence(lesson, header, advice, folio, sheet, number, name):
    if "panels" not in lesson:
        return None
    panels = []
    for index, ((title, body), (src, alt)) in enumerate(zip(lesson["steps"], lesson["panels"], strict=True), 1):
        panels.append(f'<figure class="panel"><img src="assets/{escape(src)}" alt="{escape(alt)}"><figcaption>'
                      f'<h3><span class="step">{index}.</span>{escape(title)}</h3><p>{escape(body)}</p></figcaption></figure>')
    key = lesson["id"]
    return sheet(key, lesson["style"] + " field-sequence",
                 header(lesson["topic"], lesson["title"], lesson["lede"], key)
                 + '<div class="layout">' + "".join(panels) + '</div>'
                 + advice("Check before continuing", lesson["check"]) + folio(number, name))

def source_pointer(cid, folios, titles):
    if cid in folios:
        return f'<a href="{cid}.html">p. {folios[cid]}</a>'
    return escape(titles.get(cid, "the companion reference resource"))
