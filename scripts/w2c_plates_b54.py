"""Name records, site jurisdiction, wildlife observation and wood moisture."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def path(p, d, fill="none", edge="#59695b", width=3):
    p.add(
        f'<path d="{d}" fill="{fill}" stroke="{edge}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"/>'
    )


def paper(p, x, y, w, h, fill="#efe7d2"):
    path(p, f"M{x} {y}h{w}v{h}h-{w}Z", fill, "#a19982", 2)


def names():
    p = Plate(
        "Z05-P02",
        "Read the accepted name and synonym within a named taxonomic treatment",
        "A specimen-independent name record displays the accepted name and its author under the ITIS treatment for TSN 530811. The synonym is paired with its own author. A separate voucher label leaves the specimen determination blank. A name crosswalk alone provides no identification or consumption clearance. Conceptual, not to scale.",
    )
    p.panel(24, 50, 511, 278, "neutral", "ITIS • TSN 530811").panel(
        548, 50, 328, 278, "neutral", "Voucher • example"
    )
    paper(p, 48, 102, 464, 188)
    p.text(65, 131, "Accepted name in this treatment", "tiny")
    p.text(65, 160, "Viburnum opulus var. americanum Aiton", "small")
    p.text(65, 213, "Synonym in this treatment", "tiny")
    p.text(65, 244, "Viburnum trilobum Marshall", "small")
    paper(p, 574, 103, 273, 185)
    p.lines(
        592, 141, ["Collection ID", "Determination", "Reviewer and date"], "tiny", 48
    )
    for y in (154, 202, 249):
        path(p, f"M592 {y}h231", "none", "#a69d87", 1.5)
    return p.band(
        "Record the source and treatment. A name or synonym does not authenticate a specimen."
    )


def myth():
    p = Plate(
        "Z05-P12",
        "Exclude unidentified wild material from food",
        "A lidded food pot and an independently sourced meal stand apart from an unverified item represented by a closed sample envelope with a question mark. A cooking lid cannot establish the contents or safety of that sample. No edible or poisonous species or testing procedure is depicted. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 278, "neutral", "Unidentified material").panel(
        452, 50, 424, 278, "neutral", "Food preparation"
    )
    path(p, "M76 143h285v112H76Z", "#d9ccac")
    path(p, "M76 143l145 71 140 -71", "none", "#9a9077", 2)
    p.text(217, 235, "?", "head", "middle")
    path(p, "M489 182h157v54q-72 24 -151 0Z", "#b0bcb1")
    path(p, "M482 178q85 -32 168 0Z", "#c1cbbf")
    path(p, "M548 167v-11h35v11", "none", "#6f8072", 4)
    path(p, "M697 141h119v97H697Z", "#d6c8a7")
    p.lines(756, 186, ["Known", "food"], "tiny", 23, "middle")
    p.text(71, 292, "Keep out of the meal.", "tiny")
    p.text(486, 292, "Cooking cannot establish edibility.", "tiny")
    return p.band(
        "Do not taste. For suspected ingestion, call Poison Control or emergency services."
    )


def archive():
    p = Plate(
        "Z05-P16",
        "Read the historical atlas lead and the evidence still missing",
        "A B011 archive slip records a research lead and zero acquired diagnostic plates. Beside it, the current review record has separate boxes for the named taxon, authenticated photographic view and qualified review. The photo space is empty and the decision remains on hold. No specimen is invented. Conceptual, not to scale.",
    )
    p.panel(24, 50, 405, 278, "neutral", "Historical B011 crosswalk").panel(
        443, 50, 433, 278, "neutral", "Current review record"
    )
    paper(p, 49, 105, 353, 176)
    p.lines(
        67,
        145,
        [
            "B011 • lead register",
            "Research leads only",
            "Diagnostic plates acquired: 0",
        ],
        "small",
        45,
    )
    paper(p, 466, 105, 384, 176)
    path(p, "M484 127h87v88h-87Z", "#f4f1e8", "#a39e8b", 2)
    p.lines(
        594,
        148,
        ["Taxon record", "Photo and rights pending", "Qualified review pending"],
        "tiny",
        29,
    )
    p.text(482, 259, "Consumption HOLD", "small")
    return p.band(
        "Keep the lead and its provenance. Only authenticated evidence can fill the missing view."
    )


def jurisdiction():
    p = Plate(
        "Z06-P06",
        "Check the water jurisdiction and access parcel independently",
        "A schematic shoreline has public access on one parcel and private land on another. A dashed jurisdiction boundary crosses the water away from the parcel edge. A separate map-key panel names the authorities to check, including the relevant tribal authority. No actual treaty line or entitlement is mapped. Conceptual, not to scale.",
    )
    p.panel(24, 50, 485, 278, "neutral", "Teaching map • no real boundary").panel(
        523, 50, 353, 278, "neutral", "Verify with the authorities"
    )
    path(p, "M50 112h432v162H50Z", "#b3d0d2")
    path(p, "M50 193q83 -23 171 3t261 -1v80H50Z", "#c4c9a8")
    path(p, "M284 207v69", "none", "#7e7966", 3)
    p.add(
        '<path d="M278 113l-31 77" stroke="#775e59" stroke-width="3" fill="none" stroke-dasharray="8 5"/>'
    )
    p.text(55, 135, "Water boundary", "tiny")
    p.lead((193, 139), (260, 145))
    p.text(63, 258, "Public access", "tiny")
    p.text(316, 257, "Private parcel", "tiny")
    p.arrow("M106 232v-46", "ink", 3)
    p.lines(
        543,
        143,
        [
            "Exact water and date",
            "State or border-water rules",
            "Applicable tribal authority",
            "Lawful access point",
        ],
        "small",
        39,
    )
    return p.band(
        "Public water does not grant passage across private land. Resolve authority and access before entry."
    )


def trout():
    p = Plate(
        "Z06-P11",
        "Verify regulations for the exact trout-water reach",
        "A schematic stream passes two labeled reference crossings. A dark patterned segment marks only the example reach between them. A separate lookup record has fields for the water, reach, date, license or stamp exception and special rules. The map is fictitious and cannot determine legal access or fish identity. Conceptual, not to scale.",
    )
    p.panel(24, 50, 476, 278, "neutral", "Teaching stream • example reach").panel(
        512, 50, 364, 278, "neutral", "Check the current entry"
    )
    path(p, "M54 232q69 -71 154 -40t140 -29q45 -40 119 -28", "none", "#8ab4bd", 17)
    path(p, "M161 185q24 -1 47 7 67 25 111 -6", "none", "#456b73", 7)
    p.add('<path d="M161 185q24 -1 47 7 67 25 111 -6" fill="none" stroke="#f4eed8" stroke-width="2.5" stroke-dasharray="7 6"/>')
    for x, y, l in ((162, 185, "A"), (318, 186, "B")):
        path(p, f"M{x-4} {y-18}l9 36", "none", "#7d7661", 5)
        p.text(x, y - 25, l, "tiny", "middle")
    p.text(66, 282, "Compare both endpoints with the listing.", "tiny")
    paper(p, 537, 110, 309, 175)
    p.lines(
        552,
        141,
        [
            "Waterbody and reach",
            "Effective date and season",
            "Stamp and exceptions",
            "Gear and retention rules",
        ],
        "tiny",
        36,
    )
    return p.band(
        "If reach, species or current conditions are uncertain, stop. The teaching map grants no permission."
    )


def habitat():
    p = Plate(
        "Z06-P21",
        "Compare summer forage and winter cover without disturbing deer",
        "Two side views contrast leafy plants along an opening with a group of conifers above snow. Winter snow is shown shallower under the crowns in this example. The panels describe habitat use by white-tailed deer, without marking an occupied bed or identifying an animal from sign. Conceptual, not to scale.",
    )
    p.panel(24, 50, 417, 278, "neutral", "Growing season • opening").panel(
        452, 50, 424, 278, "neutral", "Winter • conifer cover"
    )
    path(p, "M50 242q136 -24 365 -2v24H50Z", "#bac6a6")
    for x, y in ((84, 235), (134, 229), (224, 228), (287, 232), (344, 232)):
        path(
            p,
            f"M{x} {y}v-50m0 35q-36 -5 -31 -26 23 0 31 26m0 -12q23 -1 29 -25 -21 0 -29 25",
            "#91a982",
            "#728d74",
            2,
        )
    path(p, "M478 214q48 -9 90 8t130 12 150 -20v53H478Z", "#e7edf0", "#a4b3af", 2)
    for x, h in ((586, 90), (651, 116), (721, 92)):
        path(p, f"M{x} 236v-{h}", "none", "#89775f", 6)
        path(p, f"M{x-36} 199l22 -29h-10l24 -{h-40} 23 {h-40}h-10l25 29Z", "#91a58b")
    p.text(58, 298, "Leafy forage at an edge", "tiny")
    p.text(475, 298, "Do not enter occupied winter cover.", "tiny")
    return p.band(
        "Observe from a distance. Habitat or sign alone cannot establish species identity or occupancy."
    )


def hygiene():
    p = Plate(
        "Z06-P27",
        "Observe animal sign without contact",
        "A plan view keeps the observer’s camera on a path while a separate patch of ground contains an unidentified dropping and a bent twig. The sight line crosses open space. No ruler or hand touches the material, and the drawing supplies no species or parasite diagnosis. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 278, "neutral", "Observation site • top view")
    path(p, "M56 114h208l43 161H56Z", "#cbb994")
    path(p, "M269 114h569v161H310Z", "#d5dbbd")
    path(p, "M96 177h78l14 -15h27v60H96Z", "#abc0b3")
    p.add(
        '<circle cx="144" cy="199" r="14" fill="#748c83" stroke="#53675a" stroke-width="3"/>'
    )
    p.add(
        '<path d="M228 193l399 -19" fill="none" stroke="#658277" stroke-width="3" stroke-dasharray="8 7"/>'
    )
    path(p, "M645 172q11 -15 30 -9 20 -10 36 9 1 15 -26 12 -26 11 -40 -12Z", "#91836a")
    path(p, "M691 237l72 -26 16 4m-46 8 18 -26", "none", "#a38c68", 5)
    p.text(63, 304, "Stay on the path.", "tiny")
    p.text(511, 304, "Leave sign and suspected feces undisturbed.", "tiny")
    return p.band(
        "Avoid contact with wildlife feces. Wash hands after outdoor activity and before handling food."
    )


def moisture():
    p = Plate(
        "Z08-P42",
        "Separate tree identity from moisture in an individual piece of wood",
        "An enlarged trunk section distinguishes an outer sapwood band from inner heartwood. Beside it, a measurement record has separate entries for sample identity, initial mass and oven-dry mass. No measurements or species identification are asserted. A published species average cannot clear a field sample. Conceptual, not to scale.",
    )
    p.panel(24, 50, 408, 278, "neutral", "Wood • schematic section").panel(
        447, 50, 429, 278, "neutral", "Moisture evidence • sample record"
    )
    for r, fill in ((75, "#a99072"), (65, "#d6c49f"), (41, "#b79a77")):
        p.add(
            f'<circle cx="146" cy="194" r="{r}" fill="{fill}" stroke="#948365" stroke-width="2"/>'
        )
    p.text(248, 155, "Sapwood", "tiny")
    p.lead((238, 159), (201, 170))
    p.text(248, 219, "Heartwood", "tiny")
    p.lead((238, 214), (177, 201))
    paper(p, 473, 107, 371, 180)
    p.lines(
        492,
        143,
        [
            "Sample identity: unverified",
            "Initial mass: unmeasured",
            "Oven-dry mass: unmeasured",
        ],
        "small",
        43,
    )
    return p.band(
        "Cedar or cottonwood names do not establish moisture, decay, strength or permission to collect."
    )


PLATES = (names, myth, archive, jurisdiction, trout, habitat, hygiene, moisture)
if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for draw in PLATES:
        plate = draw()
        dest = OUT / (plate.page_id + ".svg")
        if args.write:
            dest.write_text(plate.svg())
        if args.check and dest.read_text() != plate.svg():
            raise SystemExit(str(dest))
