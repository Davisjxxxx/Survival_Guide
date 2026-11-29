"""Household preparedness inventory, access and coordination plates."""

from argparse import ArgumentParser
from pathlib import Path
from w2c_svg import Plate

OUT = Path(__file__).resolve().parents[1] / "foundations/visual/w2c_technical/revised"


def kit():
    p = Plate(
        "Z10-P75",
        "Inspect the contents of a first-aid pouch",
        "An opened pouch holds wrapped gauze, gloves and a folded emergency blanket. A roll of tape, a closed personal supply packet and a contact card lie alongside. Check wrappers, dates and contents before repacking. Conceptual, not to scale.",
    )
    p.panel(
        25, 48, 850, 277, "neutral", "Lay out the kit where each item can be inspected"
    )
    p.add(
        '<path d="M81 190q-20 -96 10 -98h301q25 0 15 98l9 66q0 17 -21 18H86q-22 0 -18 -19Z" fill="#a7bdab" stroke="#536657" stroke-width="3"/>'
        '<path d="M81 186h326M80 197h327" stroke="#556252" stroke-width="3"/>'
        '<rect x="94" y="114" width="107" height="57" rx="3" fill="#f6f4df" stroke="#767765" stroke-width="2"/>'
        '<rect x="104" y="122" width="87" height="40" fill="none" stroke="#8d927f" stroke-dasharray="3 3"/>'
        '<path d="M237 165l-12 -26q-3 -10 5 -9l10 13 -4 -26q0 -7 5 -6l8 24 -1 -29q2 -6 7 -2l4 30 3 -26q2 -5 6 -1l1 29 5 -16q4 -5 7 0l-4 29 -12 19Z" fill="#bddee1" stroke="#52767a" stroke-width="2"/>'
        '<path d="M305 119l51 -9 34 17 -3 40 -60 7 -22 -14Z" fill="#d2d7d5" stroke="#6c7772" stroke-width="2"/>'
        '<path d="M305 119l27 17 58 -9m-58 9l-5 38" fill="none" stroke="#778680"/>'
        '<ellipse cx="487" cy="153" rx="40" ry="19" fill="#e7d7ae" stroke="#736951" stroke-width="2"/>'
        '<path d="M447 152v24c2 26 78 26 80 0v-24c-6 25 -76 24 -80 0Z" fill="#c8b78c" stroke="#736951" stroke-width="2"/>'
        '<ellipse cx="487" cy="152" rx="20" ry="8" fill="#788572"/>'
        '<rect x="585" y="117" width="98" height="75" rx="6" fill="#e3c7a0" stroke="#76634b" stroke-width="2"/>'
        '<path d="M591 130h86" stroke="#89745a" stroke-dasharray="3 2"/>'
        '<rect x="729" y="122" width="105" height="64" rx="3" fill="#e7ece2" stroke="#69796e" stroke-width="2"/>'
        '<path d="M743 149h76m-76 12h53" stroke="#89978d" stroke-width="2"/>'
    )
    p.text(98, 240, "Gauze • gloves • folded blanket", "tiny").text(
        465, 220, "Tape"
    ).lines(578, 220, ["Personal", "supplies"]).lines(730, 220, ["Contact", "card"])
    p.band(
        "Replace used or expired items. Select supplies that fit your trip and training."
    )
    return p


def shelter():
    p = Plate(
        "Z15-P53",
        "Keep the handler and service animal together at check-in",
        "A handler and service dog stand together at the shelter desk. A separate carrier beside a sign represents household pets. Shelter staff can explain arrangements for pets at that location. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Red Cross shelter • ask staff about access and individual needs",
    )
    p.add(
        '<circle cx="119" cy="130" r="17" fill="#d7b196" stroke="#6b6356" stroke-width="2"/>'
        '<path d="M103 154q15 -11 32 0l7 45h-44Z" fill="#79998d" stroke="#4c665b" stroke-width="3"/>'
        '<path d="M105 200l-6 48m29 -48 9 48m-7 -80 20 19 14 -5" fill="none" stroke="#53685d" stroke-linecap="round" stroke-width="7"/>'
        '<path d="M164 182q30 36 52 24" fill="none" stroke="#61594a" stroke-width="3"/>'
        '<path d="M165 215l21 -8 25 1 6 -15 10 3 1 7 15 5 -4 6 -15 2 -6 27h-6l1 -19 -27 2 -7 17h-6l4 -26 -16 -10Z" fill="#a58b65" stroke="#65553e" stroke-width="2"/>'
        '<rect x="331" y="166" width="172" height="12" fill="#c6ae87" stroke="#76634a" stroke-width="2"/>'
        '<path d="M344 178v76m145 -76v76" stroke="#78674d" stroke-width="7"/>'
        '<path d="M373 155l11 -33h57l12 33Z" fill="#e9e4d4" stroke="#6b705e" stroke-width="2"/>'
        '<path d="M644 189q0 -15 21 -19h86q17 1 17 20v45H642Z" fill="#c9c1a3" stroke="#73694b" stroke-width="3"/>'
        '<path d="M679 170q0 -25 23 -25t25 25" fill="none" stroke="#756c53" stroke-width="5"/>'
        '<rect x="717" y="186" width="42" height="40" rx="3" fill="#eee5ca" stroke="#716b57"/>'
        '<path d="M727 187v38m10 -38v38m11 -38v38" stroke="#817965" stroke-width="3"/>'
    )
    p.text(60, 286, "Handler + service animal").text(337, 286, "Check-in desk").text(
        603, 286, "Pet arrangements vary"
    )
    p.band(
        "Evacuate promptly. Ask shelter staff about access, personal supplies and care needs."
    )
    return p


def aid():
    p = Plate(
        "Z15-P61",
        "Use the announced distribution site",
        "A posted local notice lists a site, its operating hours and available supplies. A staffed table holds sealed boxes and water containers. Confirm the announcement before traveling; use organized channels to volunteer. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Local relief • verify where help is available before setting out",
    )
    p.add(
        '<rect x="66" y="98" width="280" height="177" fill="#e1d1ad" stroke="#897857" stroke-width="4"/>'
        '<rect x="82" y="111" width="248" height="148" fill="#f8f6e9" stroke="#a6a18a"/>'
        '<path d="M422 193h399v13H422Z" fill="#c9b38c" stroke="#73644f" stroke-width="2"/><path d="M443 206v69m354 -69v69" stroke="#786a55" stroke-width="7"/>'
        '<path d="M443 161l22 -18h69l12 16v33H443Z" fill="#ccb08a" stroke="#785f45" stroke-width="2"/>'
        '<path d="M443 160h103m-52 -16v48" fill="none" stroke="#886f53" stroke-width="2"/>'
        '<path d="M590 190v-48q1 -10 12 -11v-9h22v9q12 2 12 12v47Z" fill="#bbdadd" stroke="#50767a" stroke-width="2"/><path d="M599 120h27v7h-27Z" fill="#648a91"/>'
        '<circle cx="739" cy="117" r="15" fill="#d5ae8b" stroke="#776958" stroke-width="2"/>'
        '<path d="M722 141q17 -11 34 0l7 51h-53Z" fill="#8ba996" stroke="#586f60" stroke-width="2"/>'
    )
    p.text(96, 142, "County notice").lines(
        96, 174, ["Site and date", "Open hours", "Supplies offered"], pitch=27
    )
    p.text(466, 300, "Staffed distribution point")
    p.band(
        "Keep clear of active rescue scenes. Volunteer through an established organization."
    )
    return p


def drill():
    p = Plate(
        "Z15-P63",
        "Practice with the plan you actually carry",
        "A contact card names a meeting place and an out-of-area contact. A household kit sits beside it. A practice record has spaces for the date and a change the household needs to make. Conceptual, not to scale.",
    )
    p.panel(
        25,
        48,
        850,
        277,
        "neutral",
        "Prepare the card • gather the kit • walk through a household drill",
    )
    p.add(
        '<rect x="50" y="122" width="252" height="135" rx="6" fill="#f4f1dc" stroke="#767963" stroke-width="2"/>'
        '<path d="M64 169h219m-219 44h219" stroke="#a2a18e"/>'
        '<rect x="360" y="143" width="156" height="108" rx="17" fill="#97b6a0" stroke="#58715e" stroke-width="3"/>'
        '<path d="M402 143v-16q1 -10 13 -10h46q13 0 13 11v15m-114 25h155" fill="none" stroke="#5a7261" stroke-width="4"/>'
        '<rect x="568" y="104" width="261" height="165" fill="#e6ece2" stroke="#778572" stroke-width="2"/>'
        '<path d="M601 184h196m-196 52h196" fill="none" stroke="#879380" stroke-width="2"/>'
    )
    p.lines(66, 154, ["Contact card", "Meeting place", "Out-of-area contact"], pitch=44)
    p.text(391, 204, "Supply kit").text(589, 135, "After the drill").text(
        589, 174, "Date"
    ).text(589, 222, "Change to make")
    p.band(
        "Update contacts when they change. Replace missing essentials before relying on the kit."
    )
    return p


PLATES = [kit, shelter, aid, drill]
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
