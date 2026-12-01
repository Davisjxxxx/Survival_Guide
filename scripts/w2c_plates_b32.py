"""Observation records, individual kit custody and limits of field protection."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def handoff():
    p = Plate(
        "Z10-P06",
        "Pass timed observations to responders",
        "A continuous observation line extends to EMS handoff. Marks on the line show opportunities to record on a paper log with time, observed change and action columns. The marks are examples without a fixed time interval. Documentation must never interrupt watching breathing and responsiveness. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Record what was observed while care and monitoring continue",
    )
    p.text(70, 114, "Watch breathing and responsiveness throughout")
    p.arrow("M68 141H783", "ink", 4)
    for x in [120, 283, 524]:
        p.add(
            f'<circle cx="{x}" cy="141" r="6" fill="#d8b789" stroke="#526a59" stroke-width="2"/>'
        )
    p.add(
        '<rect x="76" y="173" width="536" height="120" rx="3" fill="#f0eddb" stroke="#83816d" stroke-width="2"/>'
        '<path d="M88 209h509m-509 32h509m-509 31h509m-409 -77v87m205 -87v87" fill="none" stroke="#9a9a81" stroke-width="2"/>'
    )
    p.text(92, 199, "Time").text(207, 199, "Observed change").text(
        414, 199, "Action taken"
    )
    p.lines(653, 213, ["Give the log", "to EMS."], pitch=27)
    p.band(
        "Stay with the person when safe. Report deterioration promptly and follow dispatcher instructions."
    )
    return p


def ownplan():
    p = Plate(
        "Z10-P66",
        "Keep the personal plan with the person’s supplies",
        "A small pouch contains a labeled personal medicine package. A separate card names whose plan it is, where supplies are carried and whom to contact. The card represents that person’s own plan and gives no medication directions. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        278,
        "neutral",
        "Before departure • discuss emergency needs privately and with permission",
    )
    p.add(
        '<path d="M100 245l11 -67q8 -20 31 -25h170q23 3 30 25l9 67Z" fill="#9bb6a7" stroke="#597468" stroke-width="3"/>'
        '<path d="M117 180q114 -26 218 0" fill="none" stroke="#597468" stroke-width="3"/>'
        '<path d="M154 158v-43h113v46Z" fill="#e0c499" stroke="#887459" stroke-width="2"/>'
        '<rect x="163" y="125" width="92" height="26" fill="#f6efd9"/>'
        '<rect x="433" y="109" width="377" height="144" rx="6" fill="#eeedda" stroke="#83856e" stroke-width="2"/>'
        '<path d="M450 156h344m-344 39h344m-344 38h344" stroke="#afb29a" stroke-width="2"/>'
    )
    p.text(166, 144, "My label", "tiny").text(450, 140, "Personal emergency plan").text(
        450, 183, "Whose plan • contact"
    ).text(450, 221, "Where I keep my supplies")
    p.text(101, 284, "Keep supplies accessible.").text(
        444, 284, "Share with a trusted companion."
    )
    p.band(
        "Follow the personal plan. Seek help for serious symptoms. Never share prescriptions."
    )
    return p


def smoke():
    p = Plate(
        "Z10-P74",
        "A particulate respirator has a limited role in smoke",
        "A cup-shaped respirator with two head straps is paired with a conceptual cutaway of its filter. Particles meet the filter; a separate dashed arrow shows that a particulate filter does not protect against gases. It supplies no oxygen. Proper fit and cleaner air remain important. Conceptual, not to scale.",
    )
    p.panel(25, 48, 390, 278, "neutral", "Filtering facepiece • example").panel(
        429, 48, 446, 278, "neutral", "What the filter can do"
    )
    p.add(
        '<path d="M143 140q-88 -57 -83 4q6 42 94 44m24 14q-90 56 -112 21q-21 -35 77 -62" fill="none" stroke="#b09155" stroke-width="6"/>'
        '<path d="M126 159q22 -50 69 -53q72 18 114 98q-48 39 -113 45q-46 -32 -70 -90Z" fill="#dbe5da" stroke="#6d8279" stroke-width="3"/>'
        '<path d="M160 132q18 -19 36 -20l31 11" fill="none" stroke="#788c83" stroke-width="5"/>'
        '<rect x="626" y="109" width="37" height="141" fill="#c2d1bc" stroke="#64765e" stroke-width="2"/>'
    )
    for y in (124, 147, 170, 193, 216, 239):
        p.add(
            f'<path d="M627 {y}l34 9m-1 -17l-31 4" stroke="#8fa180" stroke-width="2"/>'
        )
    for x, y in (
        (489, 143),
        (516, 133),
        (539, 148),
        (564, 140),
        (584, 153),
        (613, 145),
        (631, 149),
        (637, 155),
    ):
        p.add(f'<circle cx="{x}" cy="{y}" r="4" fill="#615d51"/>')
    p.arrow("M481 216H826", "ink", 2, "7 6")
    p.text(64, 284, "Use a model that seals to the face.", "tiny").text(
        474, 184, "Particles"
    ).text(694, 244, "Gas can pass.")
    p.band(
        "Get to cleaner air. An N95 does not supply oxygen or protect against carbon monoxide."
    )
    return p


def cold():
    p = Plate(
        "Z12-P20",
        "Cold-water dangers do not follow a clock",
        "A person wearing a fastened life jacket is annotated at the chest, hand and torso. Sudden immersion can disrupt breathing; grip and movement can deteriorate quickly; cooling varies with the person and conditions. The labels show possible effects, not a sequence or a rescue technique. Conceptual, not to scale.",
    )
    p.panel(
        25, 48, 850, 278, "neutral", "Sudden immersion • possible effects can overlap"
    )
    p.add(
        '<circle cx="299" cy="119" r="24" fill="#d5b396" stroke="#796b59" stroke-width="2"/>'
        '<path d="M267 155q31 -15 64 0l35 18 39 52 -13 13 -43 -42 -15 -4 4 68h-82l3 -72 -10 4 -44 46 -14 -15 46 -57Z" fill="#a3b9ad" stroke="#607969" stroke-width="3"/>'
        '<path d="M263 155l18 -6 18 24 20 -24 20 6 -3 43 3 37h-81l4 -37Z" fill="#d6ae72" stroke="#786748" stroke-width="3"/>'
        '<path d="M299 173v62m-37 -37h74m-75 21h76" stroke="#59635b" stroke-width="5"/>'
        '<rect x="291" y="192" width="16" height="11" fill="#c2cbbb" stroke="#566159" stroke-width="2"/>'
        '<ellipse cx="399" cy="237" rx="12" ry="8" fill="#d5b396" stroke="#796b59" stroke-width="2"/>'
        '<path d="M256 260l-5 30h34l13 -26 12 26h34l-6 -30Z" fill="#96a79d" stroke="#65786e" stroke-width="2"/>'
    )
    p.lines(62, 128, ["Breathing can", "change at entry."]).lead((210, 145), (281, 169))
    p.text(462, 168, "Grip and movement can fail early.").lead((467, 179), (405, 229))
    p.text(50, 284, "Core cooling varies.").lead((228, 274), (281, 223))
    p.band(
        "Wear flotation and signal for help promptly. No fixed time predicts swimming ability or survival."
    )
    return p


PLATES = [handoff, ownplan, smoke, cold]
if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for draw in PLATES:
        p = draw()
        target = OUT / (p.page_id + ".svg")
        if args.check and p.svg() != target.read_text():
            raise SystemExit(str(target))
        if args.write:
            target.write_text(p.svg())
