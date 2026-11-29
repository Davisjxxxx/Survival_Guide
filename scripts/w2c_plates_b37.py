"""Source-to-vessel contamination boundaries, raw water and emergency supplies."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, jug, bucket, cross, check

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def sealed(p, x, y, h=94):
    p.add(jug(x, y, h, label=""))
    p.add(
        f'<rect x="{x+.19*h:.1f}" y="{y-5}" width="{.21*h:.1f}" height="8" rx="1" fill="#596f68" stroke="#394e45"/>'
    )


def runoff():
    p = Plate(
        "Z04-P24",
        "Follow runoff from a contaminated leaf surface",
        "Rain meets a sloping leaf bearing visible specks. A runoff arrow follows the midrib downhill to the tip. A droplet falls toward a raw collection cup. A clear drop can carry contaminants that are invisible at this scale. Do not drink foliage runoff on the strength of its appearance. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 273, "neutral", "Surface contact comes before collection")
    p.add(
        '<path d="M63 107l46 16q140 -47 281 68 -138 26 -281 -68" fill="#a8b89a" stroke="#637959" stroke-width="3"/><path d="M108 123q123 7 283 68" fill="none" stroke="#657a5b" stroke-width="3"/>'
    )
    for x, y in [
        (133, 114),
        (176, 112),
        (187, 120),
        (223, 130),
        (253, 139),
        (298, 160),
    ]:
        p.add(f'<circle cx="{x}" cy="{y}" r="3" fill="#775e48"/>')
    p.arrow("M167 135Q272 151 363 184", "flow", 3)
    p.add(
        '<path d="M391 204q-13 17 -2 20 14 -1 2 -20Z" fill="#91bac6" stroke="#4c7d88"/>',
        bucket(349, 238, 89, 57, liquid="#bfd7db", level=0.25),
    )
    p.text(486, 144, "Dust and debris on the surface").lines(
        486, 209, ["Clear-looking runoff", "still belongs on the raw side."]
    )
    p.band("Choose another safe supply if chemical contamination is possible.")
    return p


def snow():
    p = Plate(
        "Z04-P26",
        "A white snow layer cannot clear a contaminated site",
        "A roadside snowbank is shown in cross section beside a road with tire tracks. Dirt lies on the surface and at the base, with a visually white band between. A bracket spans all layers at this suspect site. No middle layer is approved for drinking. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 273, "neutral", "Roadside snowbank • reject a suspect site")
    p.add(
        '<path d="M61 250h782v39H61Z" fill="#b8a384" stroke="#84705b"/><path d="M62 220h192l37 33H62Z" fill="#858b86"/><path d="M75 231h132m-118 9h133" fill="none" stroke="#555e58" stroke-width="3" stroke-dasharray="12 4"/>'
    )
    p.add(
        '<path d="M247 250q80 -150 164 -98 49 -55 116 -21 79 3 117 64l39 55Z" fill="#edf3f0" stroke="#8cabae" stroke-width="3"/><path d="M252 245q90 -145 160 -88 58 -54 112 -23 89 9 116 67" fill="none" stroke="#b9b8a2" stroke-width="5"/><path d="M261 243q66 -12 123 -6t139 -2 142 8" fill="none" stroke="#c9bfa4" stroke-width="6"/>'
    )
    p.add(
        '<path d="M697 130h13v117h-13" fill="none" stroke="#916449" stroke-width="3"/>'
    )
    p.text(726, 179, "All").text(726, 203, "layers").text(75, 200, "Road")
    p.band(
        "Snow depth or color cannot rule out fuel or chemicals. Choose a different supply."
    )
    return p


def vessel():
    p = Plate(
        "Z04-P46",
        "Separate drinking-water storage from chemical storage and cookware",
        "Three purpose-specific objects are shown: a capped drinking-water container, a jug labeled pesticide with a rejection mark, and a handled cooking pot. A clean-looking former chemical jug stays excluded. A container intended for storage may have no rating for direct heat. Conceptual, not to scale.",
    )
    for x, t in [
        (24, "Drinking-water storage"),
        (315, "Former chemical jug"),
        (604, "Heating water"),
    ]:
        p.panel(x, 50, 272, 273, "neutral", t)
    sealed(p, 111, 114, 116)
    p.text(148, 203, "Water", "tiny", "middle")
    sealed(p, 403, 119, 108)
    p.text(435, 196, "Pesticide", "tiny", "middle").add(cross(532, 218, 15))
    p.add(
        '<path d="M658 163h128l-7 63H669Z" fill="#b9c4bf" stroke="#4a5a53" stroke-width="3"/><path d="M785 173h57v10h-58" fill="#69776f" stroke="#4a5a53" stroke-width="3"/><ellipse cx="722" cy="163" rx="64" ry="8" fill="#e6ebe4" stroke="#4a5a53" stroke-width="2"/>'
    )
    p.lines(41, 269, ["Known history.", "Food-grade container."]).lines(
        333, 269, ["Exclude even after", "rinsing."]
    ).lines(621, 269, ["Use cookware rated", "for the heat source."])
    p.band(
        "Switch to sealed potable water if no suitable storage or heating vessel is available."
    )
    return p


def sheen():
    p = Plate(
        "Z04-P53",
        "Recognize why two different-looking waters may both be unsafe",
        "One water surface shows a visible slick near a leaking fuel can. A second surface appears clear beneath a posted do-not-drink notice. The warning applies even without visible discoloration. Neither water is sampled or tasted. Conceptual, not to scale.",
    )
    for x, title in [(24, "Visible spill cue"), (452, "Clear water under advisory")]:
        p.panel(x, 50, 421, 273, "neutral", title)
        p.add(
            f'<path d="M{x+23} 219q50 -8 110 0t112 0 140 0v58H{x+23}Z" fill="#b7d1d5" stroke="#688f97" stroke-width="2"/>'
        )
    p.add(
        '<path d="M83 186l36 -52 55 34 -35 53Z" fill="#ac8f72" stroke="#735d45" stroke-width="3"/><path d="M144 207l12 8" stroke="#6d5944" stroke-width="6"/><path d="M150 227q54 -20 107 0 -43 17 -107 0Z" fill="#af987b" stroke="#776d59"/>'
    )
    p.text(192, 158, "Fuel can").lead((191, 166), (154, 178))
    p.add(
        '<path d="M560 218V127" stroke="#75694f" stroke-width="7"/><rect x="493" y="110" width="214" height="62" rx="3" fill="#f4dfcf" stroke="#965e49" stroke-width="3"/>'
    )
    p.text(600, 148, "DO NOT DRINK", "small", "middle").text(
        476, 301, "Follow the official notice."
    )
    p.band(
        "Never taste suspect water. Boiling or disinfection cannot remove fuel or toxic chemicals."
    )
    return p


def alternative():
    p = Plate(
        "Z04-P54",
        "Keep a sealed reserve while confirming a potable refill",
        "A sealed bottle and dated inventory card represent the reserve on hand. A separate local distribution notice lists the site, hours and potable status to verify before travel. The notice is blank and does not designate a real open location. Conceptual, not to scale.",
    )
    p.panel(24, 50, 414, 273, "neutral", "Inventory the reserve").panel(
        452, 50, 423, 273, "neutral", "Confirm an official refill"
    )
    sealed(p, 67, 124, 118)
    p.add(
        '<rect x="179" y="129" width="218" height="117" rx="3" fill="#fbf7e9" stroke="#7e8b78" stroke-width="2"/>'
    )
    p.lines(194, 160, ["Amount on hand", "People and needs", "Time checked"], pitch=32)
    p.add(
        '<path d="M488 264v-151h353v151Z" fill="#e3e8db" stroke="#7c8d7b" stroke-width="4"/><rect x="514" y="124" width="301" height="125" fill="#fbf8e9" stroke="#89937e"/>'
    )
    p.text(530, 150, "Water distribution").lines(
        530, 182, ["Site / hours __________", "Potable status ________"], "tiny", 30
    )
    p.band("Relocate or seek assistance early if a safe supply cannot be maintained.")
    return p


def food_contact():
    p = Plate(
        "Z08-P53",
        "Appearance does not establish suitability for food contact",
        "A smooth decorative ceramic bowl is shown beside its ornamental-use label. A second, similar-looking bowl has manufacturer information verifying food use. Both surfaces look clean. The label and intended use distinguish the two examples; neither drawing is a chemical test. Conceptual, not to scale.",
    )
    for x, heading, fill, tag in [
        (24, "Decorative pottery", "#bc9f80", "Ornamental use only"),
        (452, "Documented food use", "#98aba0", "Made for food use"),
    ]:
        p.panel(x, 50, 420, 273, "neutral", heading)
        p.add(
            f'<path d="M{x+82} 145q12 76 127 82 113 -4 127 -82Z" fill="{fill}" stroke="#665f4e" stroke-width="3"/><ellipse cx="{x+209}" cy="145" rx="127" ry="18" fill="#ddcfb8" stroke="#665f4e" stroke-width="3"/>'
        )
        p.add(
            f'<rect x="{x+87}" y="253" width="250" height="42" fill="#fdf8e9" stroke="#8b907d"/>'
        )
        p.text(x + 212, 280, tag, "small", "middle")
    p.band(
        "Keep suspect pottery and materials of unknown history out of food and drinking water."
    )
    return p


def utility():
    p = Plate(
        "Z09-P39",
        "Keep dry-tool storage apart from drinking-water containers",
        "A cloth roll holds three tent stakes in separate pockets. The adjacent shelf holds a capped, labeled drinking-water container. Solid boundaries show physically separate storage. An unknown or former chemical container does not become suitable for food or water by being rinsed. Conceptual, not to scale.",
    )
    p.panel(24, 50, 416, 273, "neutral", "Dry equipment").panel(
        452, 50, 424, 273, "neutral", "Drinking water"
    )
    p.add(
        '<rect x="73" y="151" width="304" height="91" rx="7" fill="#a6ae91" stroke="#63735e" stroke-width="3"/>'
    )
    for x in [139, 218, 298]:
        p.add(
            f'<path d="M{x} 213v-97l14 -8 8 8 -12 7v90Z" fill="#b4bdb9" stroke="#4f5d58" stroke-width="2"/>'
        )
    p.add(
        '<path d="M78 200q145 7 294 0v37H78Z" fill="#889778" stroke="#63735e" stroke-width="2"/><path d="M173 203v34m88 -34v34" stroke="#54654e" fill="none" stroke-width="2" stroke-dasharray="4 2"/>'
    )
    sealed(p, 621, 110, 134)
    p.text(661, 205, "Water", "tiny", "middle")
    p.add('<path d="M530 248h273v9H530Z" fill="#9b8c71" stroke="#6d6859"/>')
    p.text(43, 290, "Stakes in a cloth tool roll.").text(
        472, 290, "Clean and dedicated to potable water."
    )
    p.band(
        "Use known food-grade vessels for water. Reserve utility pouches for non-food items."
    )
    return p


PLATES = (runoff, snow, vessel, sheen, alternative, food_contact, utility)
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
