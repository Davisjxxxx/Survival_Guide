"""Wave 2C batch W2C-B11: ice safety from the shore.

Plates draw how ice thickness changes across one lake and why one test hole clears nothing;
six cues people trust, each with the Minnesota DNR reason it fails; leashes and shore
boundaries for pets and children; the shore-based Call, Shout, Reach and Throw sequence; and
the personal ice kit. Checks: the ice profile reads at least 4 in at the test hole and an
inch or two in the thin zones, every labelled hazard sits under the 4 in line, six cues
are drawn, and the rescue steps run in order.
Sources: claims E34-E38 (MN DNR ice safety pages read 2026-11-28), X01, X20, E12.
Run with --out, --write or --check.
"""
import argparse
from math import exp
from pathlib import Path

from w2c_svg import FLOW, INK, REVERSE, WATER, WATER_EDGE, SOIL, SOIL_EDGE, Plate, check, cross, person

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'
ICE = '#f4f8fa'
ICE_EDGE = '#5f8296'
SNOW = '#ffffff'

# ---------------------------------------------------------------- Z12-P17 ice profile
LAKE = dict(x0=84, x1=816, surface=156, px_per_in=6.0, base=8.0)
THIN = [('spring', 330, 6.5, 34), ('snow', 560, 5.0, 40), ('inlet', 782, 6.8, 30)]
HOLE_X = 132
WALK_MIN = 4.0


def thickness(x):
    """Schematic ice thickness (in) along the section: 8 in base with three thin zones."""
    return LAKE['base'] - sum(d * exp(-((x - c) / w) ** 2) for _, c, d, w in THIN)


def ice_y(t):
    return LAKE['surface'] + t * LAKE['px_per_in']


def z12_p17():
    lk = LAKE
    p = Plate('Z12-P17', 'Ice thickness changes across one lake; one test hole clears nothing',
              'A cross-section of one frozen lake with the ice thickness exaggerated. A test hole near the launch reads 8 '
              'inches, but the same sheet thins to an inch or two over a spring, under a drift of insulating snow and near '
              'an inlet current; a dashed line marks 4 inches, the least the Minnesota DNR advises for walking on new, '
              'clear ice. A walker who drills one hole and strides straight out crosses all three thin zones. Equipped '
              'users stab the ice ahead with a chisel at each step and stop often to measure with a tape; without that '
              'gear and training, stay on land. Conceptual, not to scale.')
    p.panel(24, 46, 852, 206, 'neutral', 'ONE LAKE, MANY THICKNESSES')
    p.text(860, 72, 'a foot thick in one place, an inch or two a few feet away (MN DNR)', 'tiny mute', anchor='end')
    # shores and water
    p.add(f'<path d="M24 {lk["surface"] - 6}H{lk["x0"]}L{lk["x0"] + 40} 246H24z" fill="{SOIL}" stroke="{SOIL_EDGE}" stroke-width="1.5"/>'
          f'<path d="M876 {lk["surface"] - 6}H{lk["x1"]}L{lk["x1"] - 40} 246H876z" fill="{SOIL}" stroke="{SOIL_EDGE}" stroke-width="1.5"/>')
    p.add(f'<path d="M{lk["x0"]} {lk["surface"]}H{lk["x1"]}L{lk["x1"] - 40} 246H{lk["x0"] + 40}z" fill="#7fb0c2"/>')
    xs = [lk['x0'] + i * 4 for i in range(int((lk['x1'] - lk['x0']) / 4) + 1)]
    top = ' '.join(f'{x:.0f} {lk["surface"]}' for x in xs)
    bottom = ' '.join(f'{x:.0f} {ice_y(thickness(x)):.2f}' for x in reversed(xs))
    p.add(f'<path id="ice-profile" d="M{top} L{bottom}Z" fill="{ICE}" stroke="{ICE_EDGE}" stroke-width="2"/>')
    p.add(f'<path d="M{lk["x0"]} {ice_y(WALK_MIN):.1f}H{lk["x1"]}" stroke="{REVERSE}" stroke-width="1.6" stroke-dasharray="7 6"/>')
    p.text(740, 240, '- - 4 in: least DNR advises on foot, new clear ice only', 'tiny', anchor='end')
    # test hole with tape
    p.add(f'<rect x="{HOLE_X - 5}" y="{lk["surface"]}" width="10" height="{thickness(HOLE_X) * lk["px_per_in"]:.1f}" fill="{WATER}"/>'
          f'<path data-hole-in="{thickness(HOLE_X):.3f}" d="M{HOLE_X + 8} {lk["surface"]}v{thickness(HOLE_X) * lk["px_per_in"]:.1f}" '
          f'stroke="#d9a441" stroke-width="5"/>')
    p.lines(40, 104, ['test hole: 8 in'], 'tiny')
    p.add(person(178, lk['surface'], 50))
    p.arrow(f'M200 {lk["surface"] - 30}H806', 'reverse', 3, dash='9 7')
    # thin-zone causes
    for name, c, _, _ in THIN:
        t = thickness(c)
        p.add(f'<circle data-zone="{name}" data-in="{t:.3f}" cx="{c}" cy="{ice_y(t) + 7:.1f}" r="3" fill="{REVERSE}"/>')
    for sx, top_y in ((320, 214), (330, 206), (340, 214)):
        p.arrow(f'M{sx} 240V{top_y}', 'flow', 2.4)
    p.add(f'<path d="M500 {lk["surface"]}q60-26 120 0z" fill="{SNOW}" stroke="#5f8296" stroke-width="1.8"/>')
    p.arrow('M788 198H750', 'flow', 2.4)
    p.arrow('M784 212H752', 'flow', 2.4)
    p.text(330, 104, 'spring below: thin', 'tiny warn', anchor='middle')
    p.text(560, 104, 'drifted snow insulates: thinner below', 'tiny warn', anchor='middle')
    p.text(860, 104, 'inlet current: thin', 'tiny warn', anchor='end')
    p.add(cross(330, 126, 10), cross(560, 126, 10), cross(782, 126, 10))
    p.panel(24, 260, 422, 78, 'bad', '✕ ONE HOLE, THEN STRAIGHT OUT')
    p.lines(40, 308, ['one hole says nothing about', 'the ice farther out'], 'tiny')
    p.panel(454, 260, 422, 78, 'ok', '✓ EQUIPPED: CHECK AS YOU GO')
    p.lines(470, 308, ['chisel-stab ahead each step; measure', 'often with a tape. No gear: stay on land'], 'tiny')
    p.band('No single hole or report clears a lake; without chisel, tape and training, stay on land.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P18 false cues
def icon_tracks(x, y):
    return ''.join(f'<ellipse cx="{x + 6 + i * 11}" cy="{y + 30 - (i % 2) * 8}" rx="3.5" ry="5" fill="#5a6f78"/>' for i in range(4)) + \
        f'<path d="M{x + 46} {y + 30}v-16l8-8 8 8v16z" fill="#c4472f" stroke="{INK}" stroke-width="1.4"/>'


def icon_thermo(x, y):
    return (f'<rect x="{x + 20}" y="{y + 2}" width="10" height="30" rx="5" fill="#fff" stroke="{INK}" stroke-width="2"/>'
            f'<circle cx="{x + 25}" cy="{y + 36}" r="8" fill="#5f8fa3" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{x + 25} {y + 30}v-16" stroke="#5f8fa3" stroke-width="4"/>')


def icon_snow(x, y):
    return (f'<rect x="{x}" y="{y + 28}" width="56" height="12" fill="{ICE}" stroke="{ICE_EDGE}" stroke-width="1.4"/>'
            f'<path d="M{x} {y + 28}q28-30 56 0z" fill="{SNOW}" stroke="#9fb3bc" stroke-width="1.4"/>')


def icon_old(x, y):
    cols = ''.join(f'<path d="M{x + 8 + i * 10} {y + 8}v32" stroke="{ICE_EDGE}" stroke-width="2"/>' for i in range(5))
    return f'<rect x="{x}" y="{y + 6}" width="56" height="36" fill="#d7dfe0" stroke="{INK}" stroke-width="1.6"/>' + cols


def icon_shore(x, y):
    return (f'<path d="M{x} {y + 26}h26l12 14H{x}z" fill="{SOIL}" stroke="{SOIL_EDGE}" stroke-width="1.4"/>'
            f'<rect x="{x + 38}" y="{y + 26}" width="6" height="14" fill="{WATER}"/>'
            f'<rect x="{x + 44}" y="{y + 26}" width="14" height="8" fill="{ICE}" stroke="{ICE_EDGE}" stroke-width="1.2"/>')


def icon_drill(x, y):
    return (f'<rect x="{x}" y="{y + 30}" width="56" height="12" fill="{ICE}" stroke="{ICE_EDGE}" stroke-width="1.4"/>'
            f'<path d="M{x + 28} {y + 40}V{y + 4}M{x + 16} {y + 4}h24" stroke="{INK}" stroke-width="3"/>')


CUES = [('Others were out here', icon_tracks, ['never assume it is safe because', 'someone was out before you']),
        ("It's been cold for days", icon_thermo, ["strength can't be judged by age,", 'temperature or looks']),
        ('A smooth snow cover', icon_snow, ['snow slows freezing, adds weight;', 'refrozen, it is half as strong']),
        ('A foot of old ice', icon_old, ['a foot of old, thawing ice may', 'not hold one person']),
        ('Shore ice must be safer', icon_shore, ['ice near shore can be weaker;', 'in spring it melts there first']),
        ('It was hard to drill', icon_drill, ["don't judge thickness by how", 'easily a chisel or drill cuts'])]


def z12_p18():
    p = Plate('Z12-P18', 'Six cues that do not show ice is safe',
              'Six cues people trust, each crossed out with the Minnesota DNR reason it fails: others were out here before '
              'you (never assume ice is safe because someone went first); it has been cold for days (strength cannot be '
              'judged by age, temperature or appearance); a smooth snow cover (snow slows freezing and adds weight, and '
              'refrozen snow forms white ice about half as strong); a foot of old ice (old, partly thawed ice may not hold '
              'one person); shore ice must be safer (ice near shore can be weaker and in spring melts there first); and it '
              'was hard to drill (do not judge thickness by how easily a chisel or drill cuts). There is no such thing as '
              '100 percent safe ice. Conceptual, not to scale.')
    w, h, gap = (852 - 16) / 3, 141, 8
    for i, (cue, icon, reason) in enumerate(CUES):
        x0, y0 = 24 + (i % 3) * (w + gap), 46 + (i // 3) * (h + gap)
        p.panel(x0, y0, w, h, 'neutral')
        p.add(f'<g data-cue="{i + 1}">' + icon(x0 + 14, y0 + 8) + '</g>')
        p.add(cross(x0 + w - 24, y0 + 26, 11))
        p.text(x0 + 14, y0 + 74, f'“{cue}”', 'small')
        p.lines(x0 + 14, y0 + 97, reason, 'tiny')
    p.band('There is no such thing as 100 percent safe ice: reject these cues and stay on shore.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P19 pets and children
def dog(x, y, s=1.0):
    return (f'<path d="M{x} {y - 14 * s}h{30 * s}l{6 * s}-{8 * s}h{6 * s}v{10 * s}l-{4 * s} {4 * s}v{8 * s}h-{5 * s}v-{6 * s}'
            f'h-{24 * s}v{6 * s}h-{5 * s}v-{12 * s}l-{6 * s}-{6 * s}z" fill="#8a6a4a"/>')


def z12_p19():
    p = Plate('Z12-P19', 'Leash pets, keep children back, never follow a pet onto ice',
              'Left: a family walking beside a frozen pond stays on land behind a marked boundary well back from the ice '
              'edge, with the dog on a short leash and an adult close to the child. Right: if a pet falls through, stay on '
              'shore, call 911 and call the dog from shore; never walk or crawl onto the ice after it, because the '
              'Minnesota DNR warns not to risk your life to save a pet or other animal. Conceptual, not to scale.')
    p.panel(24, 46, 422, 290, 'ok', '✓ LEASH AND A SHORE LINE')
    p.add(f'<path d="M40 120h150q20 70 0 200H40z" fill="{ICE}" stroke="{ICE_EDGE}" stroke-width="1.6"/>')
    p.add(f'<path d="M190 120q20 70 0 200h240V120z" fill="#dfe6d3"/>')
    for k in range(5):
        y = 132 + k * 42
        p.add(f'<path d="M246 {y + 24}v-26" stroke="{INK}" stroke-width="2"/><path d="M246 {y - 2}l16 5-16 5z" fill="#c4472f"/>')
    p.add('<path d="M246 154V310" stroke="#c4472f" stroke-width="2" stroke-dasharray="5 6"/>')
    p.add(person(330, 268, 70) + person(372, 268, 46))
    p.add(dog(280, 300, 1.0))
    p.add('<path d="M312 230Q300 268 290 286" fill="none" stroke="#183a30" stroke-width="1.8"/>')
    p.text(60, 106, 'frozen pond', 'tiny mute')
    p.lines(266, 106, ['boundary well back', 'from the edge'], 'tiny')
    p.lines(60, 330, ['short leash; an adult within reach of the child'], 'tiny')
    p.panel(454, 46, 422, 290, 'neutral', 'IF A PET FALLS THROUGH')
    p.add(f'<ellipse cx="560" cy="122" rx="40" ry="11" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="1.6"/>')
    p.add('<circle cx="560" cy="114" r="8" fill="#8a6a4a"/>')
    p.arrow('M600 136L650 176', 'flow', 3)
    p.arrow('M520 136L500 176', 'reverse', 3)
    p.add(check(690, 192, 12), cross(486, 192, 12))
    p.lines(624, 230, ['stay on shore', 'call 911 if able', 'call the dog from shore'], 'tiny ok')
    p.lines(470, 230, ['never walk or', 'crawl out after it'], 'tiny warn')
    p.lines(470, 300, ['MN DNR: do not risk your life', 'to save a pet or other animal'], 'tiny mute')
    p.band('Never walk onto ice after a pet even without signal: stay on shore; call 911 if able.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P22 shore rescue
STEPS = [('1 CALL 911', ['call 911 first if any', 'phone works; if none,', 'keep shore steps going']),
         ('2 SHOUT', ['encourage them;', 'help is on the way']),
         ('3 REACH', ['from shore: a rope,', 'ladder or jumper', 'cables; let go if it', 'pulls you in']),
         ('4 THROW', ['a rope or something', 'that floats; have', 'them tie the rope', 'around themselves'])]


def z12_p22():
    p = Plate('Z12-P22', 'Help from shore: call, shout, reach, throw; never walk out',
              'Four steps for a witness when someone falls through ice: call 911 first when any phone works (or have a '
              'bystander call concurrently), and if no phone or signal is available keep executing shore steps without '
              'going onto the ice; shout encouragement that help is on the way; reach from shore with a rope, ladder or '
              'jumper cables, letting go if it starts to pull you in; throw a rope or something that floats and have '
              'them tie the rope around themselves. Below, the rescuer stays on solid shore and throws a line to the '
              'person in the hole; a figure running out across the ice is crossed out, because running to the edge of '
              'the hole would most likely put two people in the water. Conceptual, not to scale.')
    w = (852 - 24) / 4
    for i, (title, rows) in enumerate(STEPS):
        x0 = 24 + i * (w + 8)
        p.panel(x0, 46, w, 140, 'ok')
        p.text(x0 + 14, 72, title, 'head ok', extra=f' data-step="{i + 1}"')
        p.lines(x0 + 14, 98, rows, 'tiny')
        if i < 3:
            p.arrow(f'M{x0 + w - 2} 116h10', 'flow', 3)
    p.panel(24, 194, 852, 142, 'neutral')
    p.add(f'<path d="M24 250H300l30 86H24z" fill="{SOIL}" stroke="{SOIL_EDGE}" stroke-width="1.5"/>')
    p.add(f'<path d="M300 250H876v86H330z" fill="{ICE}" stroke="{ICE_EDGE}" stroke-width="1.5"/>')
    p.add(f'<ellipse cx="700" cy="262" rx="46" ry="10" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="1.6"/>')
    p.add('<circle cx="700" cy="252" r="9" fill="#5a6f78"/><path d="M684 258l-10-14M716 258l10-14" stroke="#5a6f78" stroke-width="4"/>')
    p.add(person(250, 250, 62))
    p.add('<path d="M262 206Q480 150 690 244" fill="none" stroke="#d9a441" stroke-width="3"/>'
          '<circle cx="690" cy="244" r="7" fill="#c4472f" stroke="#183a30" stroke-width="1.5"/>')
    p.add(person(470, 250, 50, fill='#9aa59c'))
    p.add(cross(470, 182 + 46, 11))
    p.lines(40, 222, ['✓ stay on solid shore'], 'tiny ok')
    p.lines(360, 300, ['✕ running out to the edge: most likely', 'two people in the water'], 'tiny warn')
    p.band('Stay on shore even without a phone; let go of any reach aid that pulls you toward the hole.')
    return p.svg()


# ---------------------------------------------------------------- Z12-P24 personal kit
def icon_vest(x, y):
    return (f'<path d="M{x + 8} {y}h12l8 10 8-10h12l8 10v30h-56v-30z" fill="#e0703a" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{x + 28} {y + 10}v30" stroke="{INK}" stroke-width="1.4"/>')


def icon_picks(x, y):
    return (f'<rect x="{x + 4}" y="{y + 14}" width="20" height="12" rx="5" fill="#e8c547" stroke="{INK}" stroke-width="1.6"/>'
            f'<rect x="{x + 34}" y="{y + 14}" width="20" height="12" rx="5" fill="#e8c547" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x + 14} {y + 26}v8M{x + 44} {y + 26}v8" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M{x + 14} {y + 14}Q{x + 29} {y - 6} {x + 44} {y + 14}" fill="none" stroke="{INK}" stroke-width="1.4"/>')


def icon_whistle(x, y):
    return (f'<path d="M{x + 10} {y + 18}h30a10 10 0 1 1 -10 10h-20z" fill="#e0453a" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{x + 10} {y + 18}Q{x + 2} {y} {x + 22} {y + 2}" fill="none" stroke="{INK}" stroke-width="1.4"/>')


def icon_chisel(x, y):
    return (f'<path d="M{x + 14} {y}V{y + 36}" stroke="{INK}" stroke-width="3"/><path d="M{x + 9} {y + 36}h10l-5 8z" fill="{INK}"/>'
            f'<rect x="{x + 28}" y="{y + 16}" width="26" height="22" rx="4" fill="#e8c547" stroke="{INK}" stroke-width="1.6"/>'
            f'<path d="M{x + 41} {y + 27}h14v14" fill="none" stroke="#d9a441" stroke-width="2.4"/>')


def icon_note(x, y):
    return (f'<rect x="{x + 12}" y="{y}" width="30" height="40" rx="3" fill="#fff" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{x + 18} {y + 10}h18M{x + 18} {y + 18}h18M{x + 18} {y + 26}h12" stroke="{INK}" stroke-width="1.4"/>')


def icon_bag(x, y):
    return (f'<rect x="{x + 8}" y="{y + 6}" width="26" height="34" rx="8" fill="#e0703a" stroke="{INK}" stroke-width="1.8"/>'
            f'<path d="M{x + 34} {y + 20}q14 -10 22 6" fill="none" stroke="#d9a441" stroke-width="2.4"/>')


KIT = [('FLOTATION', icon_vest, ['foam jacket or float suit, worn:', 'most who fall through drown;',
                                 'inflatables may not inflate in', 'cold; never worn in a car on ice']),
       ('ICE PICKS', icon_picks, ['the best chance to pull yourself', 'out onto smooth, wet ice;',
                                  'always within reach, never', 'packed in a sled']),
       ('WHISTLE', icon_whistle, ['kept around the neck: yelling', 'drains energy and cold shock',
                                  'can stop you calling out']),
       ('CHISEL + TAPE', icon_chisel, ['stab the ice ahead as you walk;', 'measure often with the tape']),
       ('TELL SOMEONE', icon_note, ['where you are going and', 'when you expect to return']),
       ('THROW BAG', icon_bag, ['practise throwing it on dry', 'land before winter'])]


def z12_p24():
    p = Plate('Z12-P24', 'The personal ice kit, worn and within reach',
              'Six items for anyone permitted on the ice, after the Minnesota DNR: a foam life jacket or flotation suit, '
              'worn, because most people who fall through drown rather than die of hypothermia (inflatable jackets may '
              'not inflate in the cold, and flotation is never worn inside a vehicle on the ice); ice picks, the best '
              'chance of pulling out onto smooth wet ice, always within reach rather than packed in a sled; a whistle '
              'kept around the neck, since yelling drains energy and cold shock can stop you calling out; a chisel and '
              'tape measure to check the ice ahead and measure often; telling someone where you are going and when you '
              'will return; and a throw bag practised on dry land. Gear never makes thin or uncertain ice safe. '
              'Conceptual, not to scale.')
    w, h, gap = (852 - 16) / 3, 144, 4
    for i, (title, icon, rows) in enumerate(KIT):
        x0, y0 = 24 + (i % 3) * (w + 8), 46 + (i // 3) * (h + gap)
        p.panel(x0, y0, w, h, 'ok')
        p.add(f'<g data-kit="{i + 1}">' + icon(x0 + 12, y0 + 10) + '</g>')
        p.text(x0 + 80, y0 + 38, title, 'head ok')
        p.lines(x0 + 14, y0 + 72, rows, 'tiny')
    p.band('Gear helps after a fall; it never makes thin or uncertain ice safe.')
    return p.svg()


PLATES = {'Z12-P17': z12_p17, 'Z12-P18': z12_p18, 'Z12-P19': z12_p19, 'Z12-P22': z12_p22, 'Z12-P24': z12_p24}


def checks():
    from xml.etree import ElementTree
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    root = ElementTree.fromstring(z12_p17())
    hole = [float(e.get('data-hole-in')) for e in root.iter(ns + 'path') if e.get('data-hole-in')][0]
    zones = {e.get('data-zone'): float(e.get('data-in')) for e in root.iter(ns + 'circle') if e.get('data-zone')}
    route_min = min(thickness(x) for x in range(200, 821))
    out['Z12-P17'] = dict(hole_in=round(hole, 2), zones={k: round(v, 2) for k, v in zones.items()}, route_min=round(route_min, 2),
                          accepted=hole >= WALK_MIN and all(v < WALK_MIN for v in zones.values()) and 1.0 <= route_min <= 2.0)
    root = ElementTree.fromstring(z12_p18())
    cues = [e.get('data-cue') for e in root.iter(ns + 'g') if e.get('data-cue')]
    out['Z12-P18'] = dict(cues=len(cues), accepted=cues == [str(i) for i in range(1, 7)])
    p19 = z12_p19()
    out['Z12-P19'] = dict(accepted='call 911' in p19 and 'never walk or' in p19)
    root = ElementTree.fromstring(z12_p22())
    steps = sorted((float(e.get('x')), e.get('data-step')) for e in root.iter(ns + 'text') if e.get('data-step'))
    out['Z12-P22'] = dict(order=[s for _, s in steps], accepted=[s for _, s in steps] == ['1', '2', '3', '4'])
    root = ElementTree.fromstring(z12_p24())
    kit = [e.get('data-kit') for e in root.iter(ns + 'g') if e.get('data-kit')]
    out['Z12-P24'] = dict(items=len(kit), accepted=len(kit) == 6 and 'inflatables may not inflate' in z12_p24())
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--only')
    args = parser.parse_args()
    for page, make in PLATES.items():
        if args.only and page != args.only:
            continue
        svg = make()
        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            (args.out / f'{page}.svg').write_text(svg, encoding='utf-8')
        if args.write:
            (OUT / f'{page}.svg').write_text(svg, encoding='utf-8')
        if args.check and (OUT / f'{page}.svg').read_text(encoding='utf-8') != svg:
            raise SystemExit(f'{page} differs from a fresh build')
    result = checks()
    if not all(v['accepted'] for v in result.values()):
        raise SystemExit(f'Plate check failed: {result}')
    print(f'{len(PLATES)} batch W2C-B11 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
