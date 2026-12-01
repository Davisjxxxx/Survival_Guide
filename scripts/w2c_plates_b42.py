"""Example land boundaries, observation records and site exclusions."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, person

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def sign(p, x, y, label, w=170):
    p.add(
        f'<path d="M{x+w/2} {y+36}v58" stroke="#806e54" stroke-width="6"/><rect x="{x}" y="{y}" width="{w}" height="46" rx="3" fill="#d9d2b8" stroke="#81785e" stroke-width="2"/>'
    )
    p.text(x + w / 2, y + 29, label, "tiny", "middle")


def stone(p, x, y, s=1, fill="#9c9a85"):
    p.add(
        f'<g transform="translate({x} {y}) scale({s})"><path d="M0 28 16 8 52 0 78 17 69 36 30 41Z" fill="{fill}" stroke="#6d6e60" stroke-width="2"/><path d="M16 8l21 17 41 -8m-41 8 -7 16" stroke="#838572" fill="none" stroke-width="2"/></g>'
    )


def corridor():
    p = Plate(
        "Z05-P11",
        "Recognize a corridor with an uncertain contamination history",
        "A plan view shows rail tracks, a roadside ditch and plants bordering a cultivated field. A marked observation point lies at the edge of the ditch. It is excluded from gathering; no neighboring ground is marked safe. The drawing gives no safe setback or edible identification. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 275, "neutral", "Illustrative location • no cleared gathering area"
    )
    p.add('<path d="M75 117h328m-328 17h328" stroke="#6f6c60" stroke-width="4"/>')
    for x in range(79, 404, 20):
        p.add(f'<path d="M{x} 110v32" stroke="#887c67" stroke-width="4"/>')
    p.add(
        '<path d="M64 204l478 -28" stroke="#8f958c" stroke-width="24"/><path d="M65 204l472 -28" stroke="#e5dfc9" stroke-width="2" stroke-dasharray="10 7"/><path d="M64 235l478 -28" stroke="#a2b7a2" stroke-width="8"/><rect x="589" y="108" width="218" height="127" fill="#c5c8a6" stroke="#929977"/>'
    )
    for i in range(8):
        p.add(f'<path d="M{597+26*i} 115v113" stroke="#9aab85" stroke-width="4"/>')
    p.add(
        '<circle cx="350" cy="218" r="10" fill="none" stroke="#984e37" stroke-width="3"/><path d="M343 211l14 14m-14 0 14 -14" stroke="#984e37" stroke-width="2"/>'
    )
    p.text(424, 129, "Rail").text(69, 281, "Roadside ditch • exclude").text(
        603, 276, "Cultivated field"
    )
    p.band(
        "Unknown exposure history stays unresolved. A location or photograph cannot clear a plant for food."
    )
    return p


def advisory():
    p = Plate(
        "Z06-P15",
        "Read the advisory for the exact waterbody and audience",
        "A schematic lake and river inlet sit beside a blank advisory lookup sheet. Its fields are waterbody or river segment, species and size if listed, population group and current guidance. No actual lake, species identification, serving rate or consumption approval is given. Conceptual, not to scale.",
    )
    p.panel(24, 50, 379, 275, "neutral", "Identify the exact water").panel(
        415, 50, 460, 275, "neutral", "Use the current MDH guide"
    )
    p.add(
        '<path d="M111 103q42 16 49 49" stroke="#789fa9" stroke-width="8" fill="none"/><path d="M150 149q32 -27 59 -3 23 12 47 3 45 -8 51 20 -3 22 -48 32 -30 11 -48 38 -32 18 -51 -10 -16 -24 -43 -18 -42 -5 -30 -32 7 -20 63 -30Z" fill="#afccd1" stroke="#6d949f" stroke-width="3"/>'
    )
    p.text(53, 285, "Lake or named river segment")
    p.add(
        '<rect x="443" y="98" width="399" height="191" fill="#faf7e9" stroke="#8a957f"/>'
    )
    for i, t in enumerate(
        [
            "Waterbody / segment",
            "Species and size where listed",
            "Population group",
            "Guidance and check date",
        ]
    ):
        y = 131 + i * 40
        p.text(462, y, t)
        p.add(f'<path d="M462 {y+9}h354" stroke="#b2b69f"/>')
    p.band(
        "Use the applicable current advice. An unlisted waterbody is not a contaminant-free finding."
    )
    return p


def jurisdiction():
    p = Plate(
        "Z08-P05",
        "Identify the land manager before considering collection",
        "A fictional parcel map places an observation point beside a boundary between a park unit and a private parcel. A separate note lists the exact location, land manager and applicable rule or permission to verify. The boundary is not an actual cadastral map and gives no access permission. Conceptual, not to scale.",
    )
    p.panel(24, 50, 442, 275, "neutral", "Example parcels").panel(
        476, 50, 399, 275, "neutral", "Verify before disturbing anything"
    )
    p.add(
        '<rect x="61" y="112" width="368" height="142" fill="#dcdfcc" stroke="#8b947d"/><path d="M259 112l-24 62 24 80h170V112Z" fill="#d6c7aa"/><path d="M259 112l-24 62 24 80" stroke="#6f7562" stroke-width="3" fill="none" stroke-dasharray="6 3"/><circle cx="223" cy="182" r="8" fill="#426b60"/>'
    )
    p.text(79, 147, "Park unit").text(278, 204, "Private parcel", "tiny").text(
        55, 286, "A nearby boundary requires checking."
    )
    p.lines(
        504,
        132,
        [
            "Exact location",
            "Managing authority",
            "Current rule or written permission",
            "Access and terrain conditions",
        ],
        cls="tiny",
        pitch=39,
    )
    p.band(
        "If the location, authority or permission is uncertain, leave the material in place."
    )
    return p


def observation():
    p = Plate(
        "Z08-P55",
        "Document a rock in place on National Park Service land",
        "An outcrop remains in the ground while a field notebook records its visible outline and location. The book is labeled observation only. The notebook is not a collection permit. Specific authorizations and park rules must be checked separately. Conceptual, not to scale.",
    )
    p.panel(24, 50, 404, 275, "neutral", "Observe in place").panel(
        440, 50, 435, 275, "neutral", "Field notebook"
    )
    stone(p, 105, 144, 2.4)
    p.add('<path d="M60 244h335" stroke="#a18d66" stroke-width="5"/>')
    p.add(
        '<rect x="477" y="107" width="354" height="161" rx="4" fill="#fbf6e7" stroke="#87917a" stroke-width="2"/><path d="M505 108v159" stroke="#a7a287" stroke-width="2"/><path d="M531 187l15 -21 39 -9 29 19 -11 21 -47 4Z" stroke="#767d70" stroke-width="2" fill="none"/>'
    )
    p.lines(645, 150, ["Location", "Visible features", "Date"], cls="tiny", pitch=33)
    p.text(493, 297, "Observation only • no removal")
    p.band(
        "Ordinary visitor observation does not authorize removing park minerals or fossils."
    )
    return p


def state_land():
    p = Plate(
        "Z08-P56",
        "Distinguish Minnesota State Park and Scientific and Natural Area rules",
        "Two separately signed locations show a rock remaining on the ground in each. The signs identify different land designations. Minnesota state park rules and Scientific and Natural Area rules must be consulted for the exact site and activity. The drawings give no permit or harvesting approval. Conceptual, not to scale.",
    )
    for x, label in [(24, "State park"), (451, "Scientific and Natural Area")]:
        p.panel(x, 50, 425, 275, "neutral", label)
        sign(p, x + 37, 110, "State park" if x == 24 else "SNA boundary", 170)
        stone(p, x + 239, 197, 1.3)
        p.add(f'<path d="M{x+28} 251h359" stroke="#a7916e" stroke-width="5"/>')
        p.text(x + 27, 291, "Leave rock in place.")
    p.band(
        "Check current site rules, exceptions and permits with the managing authority."
    )
    return p


def quarry():
    p = Plate(
        "Z08-P57",
        "Distinguish property permission from physical access to a quarry",
        "An overview shows a public road, a gated private entry, a haul road and an excavation with a highwall. The observer remains outside the gate and clear of traffic. Property permission and safe access are separate questions. No route into the quarry is provided. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 275, "neutral", "Example site • no entry to the working pit")
    p.add(
        '<path d="M85 105v171" stroke="#8a9089" stroke-width="34"/><path d="M85 108v166" stroke="#e7e2ce" stroke-dasharray="9 6" stroke-width="2"/><path d="M106 192h268l153 34" fill="none" stroke="#ae9c7e" stroke-width="13"/><path d="M268 111v169" stroke="#8c806a" stroke-width="2" stroke-dasharray="5 4"/><path d="M247 173l43 36m-43 -36v41m43 -39v39" fill="none" stroke="#7d674d" stroke-width="4"/><path d="M566 134l173 -24 82 32 -7 94 -174 21 -85 -41Z" fill="#c5af89" stroke="#897456" stroke-width="3"/><path d="M589 156l137 -22 62 19m-190 24 119 -19 72 17m-179 24 102 -18 63 14" fill="none" stroke="#a18a66" stroke-width="3"/>'
    )
    p.add(person(179, 161, 47))
    p.text(128, 289, "Outside the gate").text(334, 166, "Haul road").text(
        644, 285, "Highwall and pit"
    )
    p.band(
        "Stay outside restricted areas and away from highwalls, unstable edges and moving equipment."
    )
    return p


PLATES = (corridor, advisory, jurisdiction, observation, state_land, quarry)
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
