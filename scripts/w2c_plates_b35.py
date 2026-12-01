"""Preparedness equipment, trail group accountability and warning reception."""

from argparse import ArgumentParser
from pathlib import Path

from w2c_svg import Plate, person, jug

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def lamp(p, x, y, beam=True):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M0 0h61l17 -12h18v45H78L61 21H0Z" fill="#647c70" stroke="#29443d" stroke-width="3"/><path d="M91 -9v38" stroke="#dee4bf" stroke-width="6"/><path d="M18 -2h14" stroke="#243b31" stroke-width="5"/></g>'
    )
    if beam:
        p.add(
            f'<path d="M{x+99} {y-5}l29 -9m-29 22h37m-37 13 29 10" stroke="#947a42" fill="none" stroke-width="3"/>'
        )


def paper_map(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M0 7 39 0 75 9 114 1v78l-39 9 -36 -10L0 86Z" fill="#e5e4c9" stroke="#53665a" stroke-width="3"/><path d="M39 1v76m36 -68v78" fill="none" stroke="#8b967a"/><path d="M5 65q34 -49 54 -30t50 -11" fill="none" stroke="#739bad" stroke-width="4"/><path d="M11 26q16 13 35 -1t57 -4" fill="none" stroke="#967746" stroke-width="3" stroke-dasharray="6 3"/></g>'
    )


def gear_check():
    p = Plate(
        "Z01-P14",
        "Test equipment before packing it",
        "A lit flashlight shows the result of a power test. An open first-aid pouch holds a wrapped item with an expiry field. A water bottle is shown with its cap removed for inspection. These checks illustrate separate items in a pre-trip inspection. Conceptual, not to scale.",
    )
    for x, title in [
        (24, "Test on battery power"),
        (315, "Read the package date"),
        (603, "Inspect the closure"),
    ]:
        p.panel(x, 50, 272, 272, "neutral", title)
    lamp(p, 68, 169)
    p.add(
        '<rect x="354" y="148" width="183" height="75" rx="13" fill="#8b9f8f" stroke="#456454" stroke-width="3"/><path d="M360 151q11 -58 49 -48h99q17 0 26 49" fill="#d4ddc9" stroke="#456454" stroke-width="3"/><rect x="379" y="144" width="127" height="52" rx="4" fill="#fcf9ea" stroke="#657263"/>'
    )
    p.text(442, 177, "EXP _____", "tiny", "middle")
    p.add(
        jug(683, 144, 90, label=""),
        '<rect x="690" y="123" width="29" height="13" rx="2" stroke="#456454" fill="#798f84"/>',
    )
    p.lines(40, 273, ["Confirm the lamp lights."]).lines(
        332, 273, ["Replace expired supplies."]
    ).lines(620, 273, ["Check cap and seal."])
    p.band("Repair or replace critical equipment before departure.")
    return p


def group():
    p = Plate(
        "Z01-P15",
        "Keep the group together before a junction",
        "A side view shows a sweep behind the group and a lead stopped before a trail junction sign. Everyone has yet to pass the junction. A direction arrow shows the intended direction of travel. Use a pace everyone can sustain and account for everyone before proceeding. Conceptual, not to scale.",
    )
    p.panel(24, 50, 852, 272, "neutral", "Regroup before the fork")
    p.add(
        '<path d="M57 233Q323 224 604 231t232 -16" stroke="#b89c72" fill="none" stroke-width="12"/><path d="M710 229q61 -8 126 -68" fill="none" stroke="#b89c72" stroke-width="9"/>'
    )
    for x in [149, 299, 399, 536]:
        p.add(person(x, 225, 74))
    p.add(
        '<path d="M694 222V121" stroke="#6a583f" stroke-width="8"/><path d="M675 130h59l14 10 -14 10h-59Z" fill="#ae976e" stroke="#655b48" stroke-width="2"/>'
    )
    p.text(149, 263, "Sweep", "small", "middle").text(
        536, 263, "Lead", "small", "middle"
    )
    p.arrow("M291 126h106", "ink", 3)
    p.text(344, 108, "Travel", "tiny", "middle").text(
        613, 288, "Wait and count everyone."
    )
    p.band("If contact is lost or the pace is too fast, halt and regroup.")
    return p


def radio(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M15 0l30 -42" stroke="#596963" stroke-width="4"/><rect width="111" height="75" rx="7" fill="#81958b" stroke="#365446" stroke-width="3"/><rect x="12" y="12" width="84" height="17" fill="#dbe7d0"/><path d="M12 43h53m-53 8h53m-53 8h53" fill="none" stroke="#384e43" stroke-width="3"/><circle cx="87" cy="52" r="8" fill="#e6e8d9" stroke="#496253"/></g>'
    )


def phone(p, x, y, on=True):
    p.add(
        f'<g transform="translate({x} {y})"><rect width="62" height="105" rx="8" stroke="#253e35" fill="#52655a" stroke-width="3"/><rect x="6" y="10" width="50" height="78" fill="{("#d9e4d1" if on else "#3c433e")}"/><circle cx="31" cy="96" r="3" fill="#d5d8cd"/></g>'
    )


def receivers():
    p = Plate(
        "Z01-P16",
        "Distinguish a broadcast receiver from a message sender",
        "A radio mast transmits a one-way broadcast toward a weather radio. A separate phone and contact card show the equipment for a family check-in. The weather radio receives warnings and cannot send a request for help. A sent text alone does not confirm receipt. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 272, "neutral", "Inbound weather broadcast").panel(
        451, 50, 425, 272, "neutral", "Family check-in"
    )
    p.add(
        '<path d="M74 230l25 -109 26 109m-40 -46h28m-34 24h40m-32 -27 27 27m-28 0 23 -26" fill="none" stroke="#455b50" stroke-width="4"/><circle cx="99" cy="115" r="6" fill="#455b50"/>'
    )
    p.arrow("M129 146h86", "flow", 4)
    radio(p, 260, 175)
    phone(p, 496, 118)
    p.add(
        '<rect x="608" y="136" width="212" height="90" rx="3" fill="#fcfaed" stroke="#6c786d" stroke-width="2"/>'
    )
    p.text(623, 164, "Contact").text(623, 194, "Meeting place").text(
        45, 284, "Radio receives only."
    ).text(471, 284, "Check for a reply when possible.")
    p.band("An unacknowledged message is no assurance that help is on its way.")
    return p


def watches():
    p = Plate(
        "Z01-P17",
        "Read the affected area and the warning instructions",
        "Two schematic alert maps show an example severe thunderstorm watch covering several counties and a smaller warning polygon intersecting the marked town. The maps illustrate alert types independently. A warning can arrive without a prior watch. For a severe thunderstorm warning, take shelter in a substantial building. Conceptual, not to scale.",
    )
    for x, title, kind in [
        (24, "Watch • storms possible", "neutral"),
        (451, "Warning • take action", "bad"),
    ]:
        p.panel(x, 50, 416, 272, kind, title)
        for j in range(4):
            for k in range(2):
                p.add(
                    f'<rect x="{x+45+j*78}" y="{106+k*55}" width="78" height="55" fill="#efefdc" stroke="#9aa094"/>'
                )
        path = (
            f"M{x+55} 118h273v85H{x+55}Z"
            if x == 24
            else f"M{x+154} 143l92 -15 36 51 -91 19Z"
        )
        p.add(
            f'<path d="{path}" fill="{("#d9c788" if x==24 else "#ca967e")}" fill-opacity=".50" stroke="#795e41" stroke-dasharray="{("9 4" if x==24 else "none")}" stroke-width="3"/><circle cx="{x+218}" cy="163" r="6" fill="#243c32"/>'
        )
        p.text(x + 203, 242, "•  Town", "tiny", "middle")
    p.text(42, 286, "Review plans and monitor alerts.").text(
        467, 286, "Seek a substantial building now."
    )
    p.band(
        "Read the hazard and protective action in the actual alert. A watch need not come first."
    )
    return p


def access():
    p = Plate(
        "Z01-P18",
        "Carry the information needed to coordinate accessible transport",
        "A folded personal plan is paired with an accessible vehicle whose lift platform is shown at its side doorway. The plan records a trusted contact, device needs and a confirmed transport provider. The drawing illustrates coordination only and supplies no dimensions or loading procedure. Conceptual, not to scale.",
    )
    p.panel(24, 50, 355, 272, "neutral", "Personal plan")
    p.add(
        '<path d="M62 108h233l33 32v141H62Z" fill="#faf8e9" stroke="#778475" stroke-width="2"/><path d="M295 108v32h33" fill="#d6ddce" stroke="#778475"/>'
    )
    p.lines(
        79,
        158,
        [
            "Trusted contact",
            "Device and power needs",
            "Accessible transport",
            "Backup contact",
        ],
        pitch=33,
    )
    p.panel(394, 50, 482, 272, "neutral", "Confirm transport ahead of time")
    p.add(
        '<path d="M438 220v-79q0 -17 16 -17h229l50 54h56q16 0 16 18v31H438Z" fill="#a4b8ad" stroke="#39594a" stroke-width="3"/><path d="M666 136h15l35 38h-50Zm-199 -1h52v36h-52Z" fill="#d5e6e8" stroke="#51695b"/><path d="M542 221v-90h84v90" fill="#e7eddf" stroke="#4d6556" stroke-width="3"/><path d="M543 220h83l24 22h-87Z" fill="#c6c6ab" stroke="#495e51" stroke-width="2"/>'
    )
    for x in [492, 749]:
        p.add(
            f'<circle cx="{x}" cy="226" r="24" fill="#49574e"/><circle cx="{x}" cy="226" r="11" fill="#c7cec1"/>'
        )
    p.text(413, 292, "Ask whether the vehicle meets your needs.")
    p.band(
        "Seek assistance early if an accessible route or essential device power is threatened."
    )
    return p


def overnight():
    p = Plate(
        "Z01-P19",
        "Keep insulation beneath the sleeper and the exit clear",
        "A cutaway shows a sleeping bag on an insulating pad under a tent roof. The opening and ground immediately outside are clear. Water and a light sit on the storage side, away from the exit. This is a placement diagram, not shelter construction or a guarantee of protection. Conceptual, not to scale.",
    )
    p.panel(
        24, 50, 852, 272, "neutral", "Dry layers, ground insulation and a clear exit"
    )
    p.add(
        '<path d="M44 265h808" stroke="#8c7958" stroke-width="6"/><path d="M110 261 382 103 560 202" stroke="#526e61" stroke-width="8" fill="none"/><path d="M123 259 379 112 555 207" stroke="#8c9f91" stroke-width="3" fill="none"/>'
    )
    p.add(
        '<rect x="252" y="243" width="247" height="15" rx="4" fill="#d7be86" stroke="#725e42" stroke-width="2"/><path d="M258 239q-8 -25 20 -28l169 3q36 0 43 24Z" fill="#7e9b8f" stroke="#3e594d" stroke-width="2"/>'
    )
    p.add(jug(210, 211, 44, label=""))
    p.add(
        '<path d="M166 246h16l9 -5h8v19h-8l-9 -4h-26Z" fill="#596e5e" stroke="#334737"/>'
    )
    p.lead((366, 255), (397, 280)).text(403, 293, "Insulating pad")
    p.arrow("M544 247h145", "ink", 3).text(679, 216, "Clear exit")
    p.band(
        "Move if the site becomes dangerous. Signal or call for help as conditions require."
    )
    return p


def backup():
    p = Plate(
        "Z01-P22",
        "Check what still works when a device loses power",
        "A dark phone and an unlit lamp represent two possible failures. A physical map with compass and a separately powered working flashlight illustrate independent backups. Reassess the trip after a critical system fails. Conceptual, not to scale.",
    )
    p.panel(24, 50, 415, 272, "neutral", "Navigation").panel(
        451, 50, 425, 272, "neutral", "Illumination"
    )
    phone(p, 60, 125, False)
    paper_map(p, 252, 134)
    p.add(
        '<circle cx="370" cy="224" r="23" fill="#e7e3ca" stroke="#435b53" stroke-width="3"/><path d="M362 239l18 -32 -6 21Z" fill="#914e3a"/>'
    )
    lamp(p, 470, 166, False)
    lamp(p, 690, 166, True)
    p.arrow("M145 180h69", "ink", 3).arrow("M584 180h71", "ink", 3)
    p.text(45, 281, "Use a map you can read.").text(
        470, 281, "Test the backup under its own power."
    )
    p.band("Reassess the route. Halt onward travel if critical protection is lost.")
    return p


PLATES = (gear_check, group, receivers, watches, access, overnight, backup)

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
