"""Snow-travel equipment sections for W2C-B25."""

from pathlib import Path
import argparse
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def boot():
    p = Plate(
        "Z12-P04",
        "Leave space in winter boots",
        "A side cutaway shows the socked foot inside the insulated boot, with room ahead of and above the toes. A spare pair of dry socks is sealed separately. Tight layers that squeeze the foot defeat the fit check. Conceptual, not to scale.",
    )
    p.panel(24, 48, 513, 278, "ok", "Check fit with the socks you will wear")
    p.panel(551, 48, 325, 278, "neutral", "Keep a dry change")
    p.add(
        '<path d="M91 108H216L229 180Q255 203 339 206Q409 207 423 234L419 258H88Q75 229 90 196Z" fill="#c5ab80" stroke="#5b5039" stroke-width="3"/>'
        '<path d="M105 109H199L210 191Q249 218 336 220Q380 220 397 240H99Q93 222 103 196Z" fill="#fffbed" stroke="#9a8666" stroke-width="2"/>'
        '<path d="M120 109H182L192 192Q209 213 299 222Q337 225 345 238H120Q108 232 118 208Z" fill="#a4bcc8" stroke="#415e6c" stroke-width="3"/>'
        '<path d="M86 258H423V271H86Z" fill="#57645b"/>'
    )
    p.text(283, 148, "Toe room").lead((345, 155), (379, 228))
    p.text(95, 298, "Sock").lead((137, 291), (162, 240))
    p.text(279, 299, "Insulated shell").lead((407, 284), (414, 255))
    p.add(
        '<rect x="609" y="113" width="202" height="146" rx="11" fill="#e4eeee" stroke="#4b6b70" stroke-width="3"/>'
        '<path d="M618 128H803" stroke="#527a7c" stroke-width="5"/>'
    )
    for x in (645, 718):
        p.add(
            f'<path d="M{x} 148h33v49l16 9q10 12 -2 20q-7 4 -18 -1l-30 -15Z" fill="#9eb5c0" stroke="#4e6875" stroke-width="2"/>'
        )
    p.text(623, 293, "Sealed spare socks")
    p.band(
        "If numbness persists, stop, shelter and seek care. Keep numb skin away from direct heat."
    )
    return p


def flotation():
    p = Plate(
        "Z12-P07",
        "Spread the same load across more snow",
        "Two side sections compare the same traveler in loose snow over land. A bare boot sinks into a narrow hole. A boot attached to a longer snowshoe deck spreads the weight over a broader area and can reduce sinking. Depths are illustrative, not a flotation or speed guarantee. Snowshoe travel can still be tiring. Conceptual, not to scale.",
    )
    for x, title in [(25, "Boot alone"), (460, "Boot on a snowshoe deck")]:
        p.panel(x, 48, 414, 278, "neutral", title)
        wide = x == 460
        y = 183 if wide else 243
        contact = y + 9 if wide else y
        p.add(
            f'<path d="M{x+16} 170H{x+65 if wide else x+140}Q{x+100 if wide else x+146} {contact} {x+130 if wide else x+151} {contact}H{x+300 if wide else x+264}Q{x+350 if wide else x+280} {contact} {x+374 if wide else x+283} 170H{x+396}V277H{x+16}Z" fill="#dceaf0" stroke="#6d94a2" stroke-width="2"/>'
        )
        p.add(
            f'<path d="M{x+155} {y-52}h44l6 28 44 5q12 1 15 19H{x+151}Z" fill="#baa07c" stroke="#574b38" stroke-width="3"/>'
        )
        if wide:
            p.add(
                f'<path d="M{x+71} {y-9}q12 10 39 10h200q24 0 53 -12q-11 19 -49 20H{x+112}q-26 -1 -41 -18Z" fill="#90a397" stroke="#425d50" stroke-width="3"/>'
                f'<path d="M{x+162} {y}l10 -34 37 34" fill="none" stroke="#53675c" stroke-width="4"/>'
            )
        p.arrow(f"M{x+181} {y-99}v38", "load", 3)
        p.text(
            x + 23,
            305,
            "Narrow contact • deeper hole"
            if not wide
            else "Broader support area",
        )
    p.band(
        "Allow for slower travel in loose snow. Turn back before exhaustion or loss of daylight."
    )
    return p


def glare():
    p = Plate(
        "Z12-P08",
        "Snow reflects ultraviolet light toward the eyes",
        "One ray travels directly from sunlight toward the eye. Another reaches the snow first and is reflected upward toward the eye from below. UV-blocking glasses or snow goggles shield the eyes. Symptoms may be delayed. Conceptual, not to scale.",
    )
    p.panel(
        24, 48, 852, 278, "neutral", "Exposure comes from above and from snow below"
    )
    p.add(
        '<circle cx="121" cy="112" r="26" fill="#eac777" stroke="#866b38" stroke-width="3"/>'
        '<path d="M75 264H655V292H75Z" fill="#dcebf1" stroke="#6993a3" stroke-width="2"/>'
        '<path d="M650 164q37 -34 75 0q-37 32 -75 0Z" fill="white" stroke="#495c51" stroke-width="3"/>'
        '<circle cx="686" cy="164" r="12" fill="#516d67"/>'
        '<path d="M636 135q-8 27 4 59" stroke="#416a7b" fill="none" stroke-width="8"/>'
    )
    p.arrow("M154 112L627 157", "flow", 3)
    p.arrow("M151 130L354 264", "flow", 3)
    p.arrow("M355 264L627 172", "flow", 3)
    p.text(357, 108, "Direct UV").text(359, 204, "Reflected UV", "tiny")
    p.text(601, 235, "UV-blocking lens").lead((655, 216), (640, 194))
    p.text(85, 312, "Snow surface")
    p.band(
        "Use goggles designed to block UV or sunglasses blocking at least 99% of UV."
    )
    return p


PLATES = [boot, flotation, glare]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for fn in PLATES:
        p = fn()
        target = OUT / (p.page_id + ".svg")
        if args.check and target.read_text() != p.svg():
            raise SystemExit(str(target))
        if args.write:
            target.write_text(p.svg())
