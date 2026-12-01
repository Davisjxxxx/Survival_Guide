"""Field navigation continuity, trip-plan handoffs and low-risk signaling."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate, person
from w2c_plates_b35 import lamp, phone

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def plan():
    p = Plate(
        "Z11-R01",
        "Leave the route and the overdue instruction with a trusted contact",
        "Two copies of a trip plan show the same trailhead, route and expected return fields. The traveler carries one. An off-trip contact has the other, together with what to do if the traveler is overdue. A small schematic route connects trailhead and turnaround. No real itinerary is implied. Conceptual, not to scale.",
    )
    for x, heading in [
        (24, "Copy carried on the trip"),
        (449, "Copy left with trusted contact"),
    ]:
        p.panel(x, 50, 425, 275, "neutral", heading)
        p.add(
            f'<rect x="{x+27}" y="98" width="367" height="183" fill="#faf7e8" stroke="#929a88" stroke-width="2"/>'
        )
        p.lines(
            x + 43,
            131,
            ["Trailhead __________", "Route ______________", "Expected return _____"],
            "tiny",
            31,
        )
        p.add(
            f'<path d="M{x+283} 185q-41 -21 -8 -42l54 -15" fill="none" stroke="#797552" stroke-width="4"/><circle cx="{x+283}" cy="185" r="6" fill="#365b51"/><path d="M{x+329} 121l7 12h-14Z" fill="#825e46"/>'
        )
        p.text(
            x + 43,
            253,
            "On return: check in." if x == 24 else "Overdue: follow the agreed plan.",
            "tiny",
        )
    p.band("Confirm the contact received the plan and knows when and how to act.")
    return p


def whiteout():
    p = Plate(
        "Z11-P11",
        "A compass heading does not reveal a hidden drop",
        "A side section shows a hiker stopped on level ground. Fog bands reduce the visible scene ahead. A slope break is shown dashed inside the obscured region so the reader can see the hidden hazard. The hiker has no verified route across it. The bands do not represent a distance limit. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Side section • ground beyond the viewpoint is uncertain",
    )
    p.add(
        '<path d="M61 241h313" stroke="#746e57" stroke-width="5"/><path d="M374 241h106l31 44h305" fill="none" stroke="#837d69" stroke-width="4" stroke-dasharray="8 5"/>'
    )
    p.add(person(190, 239, 74))
    for i, w in enumerate([192, 283, 325]):
        p.add(
            f'<rect x="{356+i*13}" y="{110+i*24}" width="{w}" height="11" rx="5" fill="#b6c4c2"/>'
        )
    p.text(65, 283, "Stop on known ground.").text(
        589, 229, "Hidden slope break", "tiny"
    ).lead((581, 236), (546, 247), (504, 270))
    p.band(
        "When visibility removes reliable landmarks, stop and shelter on verified safe ground."
    )
    return p


def cold():
    p = Plate(
        "Z11-P15",
        "Carry the last confirmed map position through a device shutdown",
        "A phone with a dark screen is paired with a folded paper map. The map shows a bridge at a trail crossing and a ring around the last point confirmed in the field. The dashed trail is a map feature rather than a recorded onward track. Temperature-related shutdown is an example; no threshold or runtime is specified. Conceptual, not to scale.",
    )
    p.panel(24, 50, 330, 275, "neutral", "Device unavailable").panel(
        369, 50, 506, 275, "neutral", "Paper record at the last verified crossing"
    )
    phone(p, 145, 113, False)
    p.text(55, 281, "Screen off • cause unconfirmed.")
    p.add(
        '<path d="M411 118l122 -9 97 13 117 -11v120l-117 13 -97 -11 -122 9Z" fill="#e9e5ce" stroke="#777f67" stroke-width="2"/><path d="M533 109v123m97 -110v120" fill="none" stroke="#959a80"/><path d="M419 200q54 -50 137 -25t180 -23" fill="none" stroke="#82a9b3" stroke-width="9"/><path d="M476 224l129 -85" fill="none" stroke="#8b7352" stroke-dasharray="5 3" stroke-width="3"/><path d="M535 177l26 -17m-22 22 26 -17" stroke="#534d3b" stroke-width="3"/><circle cx="549" cy="170" r="25" fill="none" stroke="#365d4d" stroke-width="3"/>'
    )
    p.text(394, 280, "Marked before losing the electronic track.")
    p.band("Stop if you cannot verify position and safe travel on the ground.")
    return p


def whistle(p, x, y):
    p.add(
        f'<g transform="translate({x} {y})"><path d="M0 0h82l41 13v18l-37 -5q-8 28 -41 27Q6 51 0 25Z" fill="#9e9e79" stroke="#4b5848" stroke-width="3"/><path d="M43 5h23l-12 12H36Z" fill="#43594e"/><circle cx="11" cy="20" r="5" fill="#e0ddbc" stroke="#4b5848"/></g>'
    )


def visible():
    p = Plate(
        "Z11-P16",
        "Locate bright gear at a safe waiting position",
        "A plan view shows a bright rectangular marker on open ground near a sheltered waiting spot. Two people remain together at that spot, with a whistle and light accessible. Trees border the open ground. The panel is an example of contrast, with no promise of detection from the air. Conceptual, not to scale.",
    )
    p.panel(
        24,
        50,
        852,
        275,
        "neutral",
        "Overhead sketch • remain at the marked safe location",
    )
    for x, y, r in [
        (91, 127, 28),
        (142, 102, 22),
        (90, 208, 37),
        (148, 229, 36),
        (191, 267, 28),
        (215, 121, 29),
    ]:
        p.add(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a6b79d" stroke="#71876f" stroke-width="2"/>'
        )
    p.add(
        '<path d="M232 218l50 -67 51 67Z" fill="#d6d3ad" stroke="#70755b" stroke-width="3"/><circle cx="269" cy="238" r="8" fill="#435e54"/><circle cx="296" cy="238" r="8" fill="#435e54"/><rect x="400" y="153" width="111" height="71" transform="rotate(-8 455 188)" fill="#d79b57" stroke="#835b39" stroke-width="3"/><path d="M414 168l82 39m-81 6 78 -57" stroke="#f4e9ca" stroke-width="8"/>'
    )
    p.add(
        '<rect x="595" y="208" width="211" height="58" rx="5" fill="#faf8e9" stroke="#869680"/>'
    )
    p.lead((309, 243), (360, 254), (595, 254))
    p.add('<g transform="translate(610 224) scale(.48)">')
    whistle(p, 0, 0)
    p.add("</g>")
    p.add('<g transform="translate(697 222) scale(.60)">')
    lamp(p, 0, 0, False)
    p.add("</g>")
    p.lines(588, 141, ["High-contrast gear", "on open ground."]).text(
        236, 292, "Waiting spot • whistle and light within reach", "tiny"
    )
    p.band(
        "Stay clear of ice, cliff edges and other hazards when choosing where to signal."
    )
    return p


def mismatch():
    p = Plate(
        "Z11-P47",
        "Test a proposed location against the shape of the stream",
        "Two plan views have the same upward page reference. The proposed mapped crossing lies below the confluence of two streams. At the observed crossing, one stream is visible and no confluence has been verified. A question mark marks the missing confirmation, without assigning a new position. Conceptual, not to scale.",
    )
    for x, t in [(24, "Proposed map location"), (451, "Observed from the crossing")]:
        p.panel(x, 50, 425, 275, "neutral", t)
        p.add(
            f'<path d="M{x+123} 109q59 20 64 55t28 73" fill="none" stroke="#80aab5" stroke-width="9"/><path d="M{x+89} 219l219 -41" fill="none" stroke="#9c7f57" stroke-width="4" stroke-dasharray="5 3"/><path d="M{x+179} 198l35 -7m-34 13 35 -7" fill="none" stroke="#4f5142" stroke-width="3"/>'
        )
        if x == 24:
            p.add(
                f'<path d="M{x+285} 109q-43 7 -60 38t-37 18" fill="none" stroke="#80aab5" stroke-width="7"/>'
            )
        else:
            p.text(x + 252, 149, "?", "head")
    p.text(45, 281, "Two branches meet above the crossing.", "tiny").text(
        471, 281, "Second branch is unconfirmed.", "tiny"
    )
    p.band(
        "Stop when observations contradict the proposed position. Recheck from safe ground."
    )
    return p


def forks():
    p = Plate(
        "Z11-P53",
        "Locate the regroup point before either branch of a trail fork",
        "An overhead route sketch shows four group members approaching one fork, with everyone on the shared approach. A second sketch shows a separated party on three segments. The paths alone no longer tell the leader which branch a missing person took. No search route is proposed. Conceptual, not to scale.",
    )
    for x, t, separated in [
        (24, "Together on the approach", False),
        (451, "Separated at the junction", True),
    ]:
        p.panel(x, 50, 425, 275, "bad" if separated else "neutral", t)
        p.add(
            f'<path d="M{x+32} 203h180l146 -90m-146 90 146 39" fill="none" stroke="#bb9f73" stroke-width="12" stroke-linejoin="round"/>'
        )
        pts = (
            [(76, 203), (108, 203), (142, 203), (182, 203)]
            if not separated
            else [(76, 203), (202, 203), (291, 154), (323, 233)]
        )
        for xx, yy in pts:
            p.add(
                f'<circle cx="{x+xx}" cy="{yy}" r="8" fill="#405e53" stroke="#f4eada" stroke-width="2"/>'
            )
    p.text(43, 278, "Count before taking a branch.").text(
        469, 278, "Stop if the group loses contact."
    )
    p.band("Use a pace everyone can sustain and agree on regroup points before travel.")
    return p


def audible():
    p = Plate(
        "Z11-P60",
        "Pause after signaling so a reply can be heard",
        "A whistle is clipped within reach on a jacket. An illustrative time strip alternates sound marks and a quiet interval for listening. The strip has no time scale and does not prescribe a universal blast count or guarantee a reply. Stay at a safe, findable location. Conceptual, not to scale.",
    )
    p.panel(24, 50, 401, 275, "neutral", "Keep the whistle within reach").panel(
        439, 50, 436, 275, "neutral", "Signal and listen"
    )
    p.add(
        '<path d="M70 277l8 -130 70 -39 51 42 44 -41 82 42 12 126Z" fill="#acb8a5" stroke="#6a7b6c" stroke-width="3"/><path d="M199 151v124m-44 -154 19 155" fill="none" stroke="#536854" stroke-width="4"/>'
    )
    p.add(
        '<path d="M159 159q-8 -10 -15 0t4 14l16 -5" fill="none" stroke="#48554c" stroke-width="3"/>'
    )
    whistle(p, 145, 169)
    p.add(
        '<path d="M479 199h48l8 -33 11 64 10 -65 10 35h148" fill="none" stroke="#417178" stroke-width="3"/><path d="M728 199h73" fill="none" stroke="#417178" stroke-width="3" stroke-dasharray="4 5"/>'
    )
    p.text(481, 270, "Sound").text(637, 270, "Quiet • listen")
    p.band(
        "Use local or responder instructions when available. Move if the current spot is unsafe."
    )
    return p


def drill():
    p = Plate(
        "Z11-P67",
        "Bound a practice walk between visible landmarks",
        "A plan of a familiar park has a marked entrance, a pavilion and a surrounding walking loop. A short dotted exercise line stays inside the loop. A paper practice card shows a simulated call with no live transmission. The drawing gives no real route or location. Conceptual, not to scale.",
    )
    p.panel(24, 50, 460, 275, "neutral", "Familiar practice area").panel(
        497, 50, 378, 275, "neutral", "Practice card"
    )
    p.add(
        '<rect x="63" y="103" width="375" height="149" rx="41" fill="#dae4d0" stroke="#a28d71" stroke-width="8"/><path d="M101 213l216 -49" stroke="#456860" stroke-width="3" stroke-dasharray="6 4"/><circle cx="101" cy="213" r="7" fill="#425e54"/><path d="M303 159l25 -15 26 15Z" fill="#a07e55"/><path d="M309 160v22m38 -22v22" stroke="#64553f" stroke-width="4"/>'
    )
    p.add(
        '<path d="M48 239l53 -26" fill="none" stroke="#a28d71" stroke-width="7"/><circle cx="101" cy="213" r="7" fill="#425e54"/>'
    )
    p.text(89, 185, "Entrance", "tiny").lead((107, 191), (101, 204))
    p.text(81, 286, "Short route between known points.")
    p.add(
        '<rect x="527" y="106" width="318" height="159" fill="#faf7e7" stroke="#90957f"/>'
    )
    p.lines(
        550,
        146,
        [
            "Simulated call",
            "Give location and landmark.",
            "Describe the situation.",
            "No live SOS.",
        ],
        pitch=30,
    )
    p.band(
        "Keep practice separate from live calls and alerts. Use only authorized self-test modes."
    )
    return p


PLATES = (plan, whiteout, cold, visible, mismatch, forks, audible, drill)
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
