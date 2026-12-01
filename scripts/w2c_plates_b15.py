"""Wave 2C batch W2C-B15: household hazards with grid-down safety boundaries.

Eight source-linked conceptual plates covering chemical incompatibility (Z13-P51),
natural gas and propane leak evacuation (Z13-P25), residential utility failure cues
(Z13-P63), outdoor extension cords (Z13-P16), generator circuit isolation and
anti-backfeed (Z13-P07), apartment and rental outage/balcony-generator hazards
(Z13-P66), breaker panel dry-reset versus do-not-touch boundaries (Z13-P17), and
homeowner normal operation versus do-not-touch damaged/regulated trade limits (Z13-P69).

Every plate applies the five-step grid-down decision structure (immediate protection,
concurrent emergency activation when communication works, explicit no-communications
fallback, prohibited actions, and escalation) and clearly separates equipment safe to
operate when dry and undamaged from equipment that must not be touched after flooding,
fire, damage, suspected gas leakage, or electrical fault.

Sources: claims U01, U02, U04, U07, U08, U11, U14, U15, U19, U28-U31, C06, C07, C16,
D04, D05, M15, M16. Run with --out, --write or --check.
"""
import argparse
from pathlib import Path
from xml.etree import ElementTree

from w2c_svg import (FLOW, INK, REVERSE, STEEL, WATER, WATER_EDGE, Plate, alarm, bucket, check, cross,
                     flame, gas, jug, person, pipe)

OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def bottle(x, y, label, fill='#ffffff', cap='#5a6f78'):
    return (f'<rect x="{x}" y="{y + 12}" width="44" height="58" rx="6" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="{x + 12}" y="{y}" width="20" height="14" rx="3" fill="{cap}" stroke="{INK}" stroke-width="1.6"/>'
            f'<text x="{x + 22}" y="{y + 46}" class="tiny" text-anchor="middle" font-size="11">{label}</text>')


def spark(x, y, s=1.0):
    return (f'<path d="M{x} {y - 10 * s}l{3 * s} {7 * s} {7 * s} {-2 * s} {-5 * s} {6 * s} '
            f'{6 * s} {5 * s} {-8 * s} {-1 * s} {-3 * s} {8 * s} {-3 * s} {-8 * s} '
            f'{-8 * s} {1 * s} {6 * s} {-5 * s} {-5 * s} {-6 * s} {7 * s} {2 * s}z" '
            f'fill="#f2c94c" stroke="{REVERSE}" stroke-width="1.4"/>')


def breaker_box(x, y, w=74, h=96, tripped=False, wet=False, arcing=False):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{STEEL}" stroke="{INK}" stroke-width="2.2"/>',
           f'<rect x="{x + 8}" y="{y + 10}" width="{w - 16}" height="14" rx="2" fill="#2f3b40"/>']
    for row in range(4):
        ry = y + 32 + row * 14
        out.append(f'<rect x="{x + 10}" y="{ry}" width="22" height="9" rx="2" fill="#4a5459"/>')
        fill_r = REVERSE if (tripped and row == 1) else '#4a5459'
        out.append(f'<rect x="{x + w - 32}" y="{ry}" width="22" height="9" rx="2" fill="{fill_r}"/>')
    if wet:
        out.append(f'<rect x="{x - 16}" y="{y + h - 22}" width="{w + 32}" height="28" fill="{WATER}" fill-opacity=".75" stroke="{WATER_EDGE}" stroke-width="1.6"/>')
    if arcing:
        out.append(spark(x + w - 6, y + 40, 1.1) + spark(x + 14, y + 66, 0.9))
    return ''.join(out)


def generator_box(x, y, w=68, h=46):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#d9a441" stroke="{INK}" stroke-width="2.2"/>'
            f'<rect x="{x + 8}" y="{y + 8}" width="22" height="16" rx="2" fill="#4a5459"/>'
            f'<circle cx="{x + 14}" cy="{y + h + 4}" r="6" fill="#2f3b40"/>'
            f'<circle cx="{x + w - 14}" cy="{y + h + 4}" r="6" fill="#2f3b40"/>'
            f'<text x="{x + w / 2 + 12}" y="{y + 34}" class="tiny" text-anchor="middle" font-size="11">GEN</text>')


# ---------------------------------------------------------------- Z13-P51 chemical incompatibility
def z13_p51():
    p = Plate('Z13-P51', 'Dilute bleach only with plain water; never mix household cleaners',
              'Left: plain unscented bleach mixed only with room-temperature water in a ventilated room, using one '
              'product at a time per its label. Right: two deadly mixtures crossed out: bleach plus ammonia (glass '
              'cleaner or urine-soiled buckets) releases toxic chloramine gas, and bleach plus acids (vinegar, toilet '
              'or drain cleaners) releases toxic chlorine gas. If irritating fumes occur, evacuate immediately to fresh '
              'air, call 911 for breathing trouble or Poison Control if phones work, and if offline stay out rather '
              'than re-entering to ventilate or clean. Conceptual, not to scale.')
    p.panel(24, 46, 376, 290, 'ok', '✓ BLEACH + PLAIN WATER ONLY')
    p.panel(414, 46, 462, 290, 'bad', '✕ NEVER MIX CLEANERS')
    # left: safe plain-water dilution in ventilated space
    p.add('<rect x="306" y="88" width="76" height="58" fill="#dcecf3" stroke="#183a30" stroke-width="2"/>'
          '<path d="M344 88v58M306 117h76" stroke="#183a30" stroke-width="1.4"/>')
    p.arrow('M388 117H336', 'air', 2.8, dash='5 3')
    p.lines(276, 166, ['open window:', 'fresh airflow'], 'tiny ok')
    p.add(bottle(44, 96, 'BLEACH', '#f6f2df', '#205b68'))
    p.text(104, 144, '+', 'head ok', anchor='middle')
    p.add(jug(120, 106, 62, 'WATER'))
    p.arrow('M106 176L144 214', 'flow', 3.2)
    p.add(bucket(106, 210, 96, 72, liquid='#cde2ea', level=0.55))
    p.add(check(212, 222, 11))
    p.lines(40, 302, ['one cleaner at a time; room-temp', 'water only; follow product label'], 'tiny')
    # right: two deadly mixtures
    # row 1: bleach + ammonia -> chloramine gas
    p.add(bottle(434, 92, 'BLEACH', '#f6f2df', '#8b3825'))
    p.text(490, 138, '+', 'head warn', anchor='middle')
    p.add(bottle(504, 92, 'NH3', '#dce8ee', '#8b3825'))
    p.add(cross(490, 112, 10))
    p.arrow('M556 128H602', 'reverse', 3.2)
    p.add(gas(608, 92, 252, 68, fill='#c4472f', opacity=.20))
    p.lines(622, 118, ['CHLORAMINE GAS (toxic)'], 'tiny warn')
    p.lines(622, 142, ['ammonia, glass cleaner, urine'], 'tiny')
    # row 2: bleach + acid -> chlorine gas
    p.add(bottle(434, 184, 'BLEACH', '#f6f2df', '#8b3825'))
    p.text(490, 230, '+', 'head warn', anchor='middle')
    p.add(bottle(504, 184, 'ACID', '#f3dfc4', '#8b3825'))
    p.add(cross(490, 204, 10))
    p.arrow('M556 220H602', 'reverse', 3.2)
    p.add(gas(608, 184, 252, 68, fill='#c4472f', opacity=.20))
    p.lines(622, 210, ['CHLORINE GAS (toxic)'], 'tiny warn')
    p.lines(622, 234, ['vinegar, toilet or drain cleaner'], 'tiny')
    p.lines(430, 286, ['fumes present: leave to fresh air immediately;'], 'tiny warn')
    p.lines(430, 310, ['do not re-enter to ventilate or clean without clearance'], 'tiny')
    p.band('Choking fumes or burning eyes: exit to fresh air; call 911/Poison Control if able; stay out offline.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P25 gas leak evacuation
GAS_STEPS = [
    ('1 SPOT LEAK', ['rotten-egg odour,', 'hiss at pipe/meter,', 'bubbles or dirt']),
    ('2 ZERO SPARKS', ['NO switches, lights,', 'phones, engines', 'or flames inside']),
    ('3 EXIT UPWIND', ['leave on foot NOW;', '350 ft+ away,', 'upwind of home']),
    ('4 CALL OR STAY', ['call 911 & provider', 'from safety if able;', 'offline: stay out']),
]


def z13_p25():
    p = Plate('Z13-P25', 'Suspected gas leak: zero-spark immediate upwind evacuation',
              'Four steps for a suspected natural gas or propane leak after PHMSA, CenterPoint Energy, Ready.gov '
              'and PERC guidance: recognize leak cues (rotten-egg odour, hissing at a pipe, meter or appliance, '
              'bubbling water, blowing dirt); use zero switches, appliances, phones, vehicles or flames inside; '
              'leave immediately on foot at least 350 feet away and upwind; call 911 and the gas provider or propane '
              'retailer from a safe place when phones work, and if phones are down stay away without re-entering. An '
              'outside meter or tank valve is closed only under the provider rules on Z13-P26 and never by going '
              'back toward the leak. Conceptual, not to scale.')
    w = (852 - 24) / 4
    for i, (title, rows) in enumerate(GAS_STEPS):
        x0 = 24 + i * (w + 8)
        kind = 'bad' if i == 1 else 'ok' if i >= 2 else 'neutral'
        p.panel(x0, 46, w, 126, kind)
        p.text(x0 + 12, 72, title, 'head warn' if kind == 'bad' else 'head ok' if kind == 'ok' else 'head',
               extra=f' data-step="{i + 1}"')
        p.lines(x0 + 12, 98, rows, 'tiny')
        if i < 3:
            p.arrow(f'M{x0 + w - 2} 108h10', 'flow', 3)
    # lower evacuation scene
    p.panel(24, 182, 852, 154, 'neutral')
    # house with leak & crossed-out spark sources
    p.add('<path d="M44 226l68-32 68 32v76H44z" fill="#f5e9df" stroke="#8b3825" stroke-width="2.2"/>')
    p.add(gas(52, 228, 120, 68, fill='#c4472f', opacity=.22))
    # crossed switch and phone inside
    p.add('<rect x="66" y="246" width="16" height="24" rx="2" fill="#ffffff" stroke="#183a30" stroke-width="1.4"/>'
          '<rect x="72" y="254" width="4" height="8" fill="#183a30"/>')
    p.add(cross(74, 258, 10))
    p.add('<rect x="116" y="246" width="16" height="24" rx="3" fill="#2f3b40"/>')
    p.add(cross(124, 258, 10))
    # exterior meter: provider rule only (Z13-P26), never approached through the leak
    p.add('<rect x="184" y="264" width="24" height="24" rx="3" fill="#9aa59c" stroke="#183a30" stroke-width="1.6"/>')
    p.lines(44, 324, ['no switches, phones or flames inside'], 'tiny warn')
    p.lines(232, 304, ['valve: Z13-P26 rule only'], 'tiny mute')
    # upwind evacuation path
    p.arrow('M230 282H486', 'flow', 4)
    p.lines(286, 268, ['evacuate upwind on foot'], 'tiny ok')
    # wind arrow showing upwind direction
    p.arrow('M430 212H270', 'air', 2.8, dash='6 4')
    p.text(350, 206, 'wind direction', 'tiny mute', anchor='middle')
    # safe distance people
    p.add(person(524, 308, 60) + person(562, 308, 52))
    p.add(check(544, 230, 11))
    p.lines(598, 224, ['350 ft+ away, upwind:'], 'tiny ok')
    p.lines(598, 248, ['call 911 & provider if phones work;', 'offline: warn others & stay out'], 'tiny')
    p.arrow('M606 306H576', 'reverse', 2.6, dash='4 3')
    p.add(cross(614, 306, 9))
    p.lines(634, 310, ['no re-entry until cleared'], 'tiny warn')
    p.band('Gas smell or hiss: leave upwind, zero sparks; never re-enter even offline; valves only per Z13-P26.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P63 utility failure cues
def z13_p63():
    p = Plate('Z13-P63', 'Utility failure cues: immediate exit versus dry-only water shutoff',
              'Left: four residential failure cues that prohibit touching equipment and require immediate exit or '
              'standoff: gas odour or hissing pipe (exit upwind, zero sparks; any outside shutoff only under the '
              'provider rules on Z13-P26), CO alarm or fumes (fresh air, never '
              're-enter), burning plastic or fish odour or a hot, buzzing or sparking panel (do not touch, exit), and '
              'downed power lines (assume live; stay at least 35 feet back as a minimum only—35 feet is not universally '
              'safe, and wet ground, standing water, floodwater or higher-voltage lines require much greater distance '
              'from the wire and anything touching it). Right: pressurized water or sewer failure cues where homeowner '
              'isolation applies only when access is dry and clear of electrical outlets; if water reaches outlets or '
              'panels, stop and evacuate. Conceptual, not to scale.')
    p.panel(24, 46, 540, 290, 'bad', '✕ EVACUATE / STAND BACK — DO NOT TOUCH')
    p.panel(578, 46, 298, 290, 'ok', '✓ WATER CUE (ONLY IF DRY)')
    # four hazard rows on left
    rows = [
        ('gas', 'Gas odour / hissing pipe', 'exit upwind; no switches, phones or flames'),
        ('co', 'CO alarm / exhaust fumes', 'fresh air now; never re-enter even offline'),
        ('arc', 'Burning odour / hot, buzzing panel', 'do NOT touch panel; evacuate immediately'),
        ('line', 'Downed power line (≥35 ft min; farther if wet)', 'not universally safe; keep much farther in wet/flood'),
    ]
    for i, (kind, head, body) in enumerate(rows):
        y = 100 + i * 58
        if kind == 'gas':
            p.add(gas(40, y - 16, 40, 32, fill='#c4472f', opacity=.3))
            p.text(60, y + 6, 'GAS', 'tiny warn', anchor='middle')
        elif kind == 'co':
            p.add(alarm(60, y, 'co', 14))
        elif kind == 'arc':
            p.add(spark(60, y, 1.3))
        else:
            p.add(f'<path d="M42 {y - 12}v28M42 {y - 8}Q64 {y + 12} 78 {y + 12}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
            p.add(spark(74, y + 8, 0.8))
        p.text(98, y - 2, head, 'tiny warn', extra=f' data-cue="{kind}"')
        p.text(98, y + 20, body, 'tiny')
    # right panel: dry water/drain shutoff only
    p.add(pipe([(604, 126), (724, 126)], 9))
    p.add(f'<rect x="652" y="110" width="16" height="32" rx="3" fill="{FLOW}" stroke="{INK}" stroke-width="1.8"/>')
    p.add(check(744, 126, 11))
    p.lines(594, 174, ['wall hiss or ceiling bulge:', 'shut main water valve ONLY', 'if floor and access are dry'], 'tiny')
    p.lines(594, 246, ['gurgling basement drain:', 'stop indoor plumbing use'], 'tiny')
    p.lines(594, 296, ['water near live outlets or', 'panel: STOP and evacuate'], 'tiny warn')
    p.band('Gas, CO, arcing wiring, downed wire (≥35 ft min; farther if wet) or wet outlets: exit; call if able.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P16 extension cords
def z13_p16():
    p = Plate('Z13-P16', 'Equipment-rated outdoor grounded extension cords versus overheating failures',
              'Left: safe outdoor extension cord setup using an outdoor-rated three-prong grounded cord selected for '
              'the specific appliance load (watts and amps), cord length, wet or cold environment and equipment '
              'manufacturer instructions (no single gauge fits all loads), fully uncoiled, with dry elevated junctions, '
              'intact grounding pin, GFCI outlet and a cool-to-touch jacket. Right: four fire and shock failures '
              'crossed out: undersized indoor cord or daisy-chained cords, tightly coiled cord trapping heat under '
              'load, cord pinched in a door or hidden under a rug, and plug junctions in a puddle or missing the '
              'ground prong. Warm jacket, burnt odour, cut sheath, overload or GFCI trip requires unplugging safely '
              'and retiring the cord. Conceptual, not to scale.')
    p.panel(24, 46, 414, 290, 'ok', '✓ SAFE OUTDOOR CORD SETUP')
    p.panel(452, 46, 424, 290, 'bad', '✕ FIRE & SHOCK FAILURES')
    # left: equipment-rated uncoiled outdoor 3-prong cord on dry elevated block
    p.add('<rect x="44" y="120" width="40" height="58" rx="4" fill="#eef3f0" stroke="#183a30" stroke-width="2"/>'
          '<rect x="52" y="132" width="24" height="14" rx="2" fill="#205b68"/>'
          '<text x="64" y="166" class="tiny ok" text-anchor="middle" font-size="11">GFCI</text>')
    # thick straight uncoiled cord elevated on dry block
    p.add('<path d="M84 150H372" stroke="#d97a28" stroke-width="9" stroke-linecap="round"/>'
          '<path d="M84 150H372" stroke="#183a30" stroke-width="1.2" stroke-dasharray="14 10"/>')
    # elevated dry junction block
    p.add('<rect x="200" y="160" width="56" height="24" rx="3" fill="#c9b48a" stroke="#8a7350" stroke-width="1.6"/>'
          '<rect x="208" y="142" width="40" height="16" rx="4" fill="#2f3b40"/>')
    # 3-prong plug closeup
    p.add('<rect x="366" y="138" width="28" height="24" rx="4" fill="#2f3b40"/>'
          '<path d="M394 143h14M394 150h14" stroke="#7c8c95" stroke-width="3"/>'
          '<path d="M394 157h16" stroke="#205b68" stroke-width="3.6"/>')
    p.add(check(412, 124, 10))
    p.lines(40, 214, ['outdoor grounded cord rated for load,', 'length, environment & maker manual'], 'tiny ok')
    p.lines(40, 266, ['uncoiled full run; dry elevated plugs;', 'ground pin intact; jacket feels cool'], 'tiny')
    p.lines(40, 318, ['inspect before every use; replace if worn'], 'tiny mute')
    # right: 4 failure modes
    # 1 coiled cord overheating
    p.add('<ellipse cx="514" cy="126" rx="34" ry="16" fill="none" stroke="#c4472f" stroke-width="5"/>'
          '<ellipse cx="514" cy="126" rx="22" ry="10" fill="none" stroke="#c4472f" stroke-width="4"/>'
          + flame(514, 114, 0.55) + cross(552, 108, 9))
    p.lines(572, 114, ['coiled under load:', 'traps heat & melts sheath'], 'tiny')
    # 2 pinched in door / under rug
    p.add('<rect x="480" y="166" width="58" height="28" fill="#d7d0bd" stroke="#183a30" stroke-width="1.8"/>'
          '<path d="M466 190H552" stroke="#c4472f" stroke-width="4"/>' + cross(552, 174, 9))
    p.lines(572, 178, ['pinched in door/window', 'or hidden under rugs'], 'tiny')
    # 3 daisy-chained or undersized indoor cords
    p.add('<path d="M468 238h26m12 0h26" stroke="#8b3825" stroke-width="3"/>'
          '<rect x="494" y="232" width="12" height="12" fill="#2f3b40"/>'
          '<rect x="532" y="232" width="12" height="12" fill="#2f3b40"/>' + cross(552, 232, 9))
    p.lines(572, 234, ['undersized indoor cord', 'or daisy-chained strips'], 'tiny')
    # 4 wet puddle / missing ground pin
    p.add(f'<ellipse cx="510" cy="298" rx="38" ry="11" fill="{WATER}" stroke="{WATER_EDGE}" stroke-width="1.6"/>'
          '<rect x="494" y="286" width="32" height="14" rx="3" fill="#2f3b40"/>' + cross(552, 286, 9))
    p.lines(572, 290, ['plug in puddle/snowmelt', 'or missing ground pin'], 'tiny')
    p.band('Warm jacket, burnt odour, cut sheath, missing ground pin or overload: unplug safely & retire cord.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P07 generator isolation / anti-backfeed
def z13_p07():
    p = Plate('Z13-P07', 'Generator circuit isolation: direct cord or licensed transfer switch, never backfeed',
              'Left: safe portable generator connections, kept outdoors at least 20 feet from the home: appliances '
              'plugged directly into heavy outdoor grounded cords within rated watts, OR connected through a '
              'code-compliant transfer switch installed by a licensed electrician that physically isolates house '
              'circuits from the utility grid. Right: lethal backfeeding crossed out—plugging a generator into a wall '
              'or dryer outlet with a male-to-male cord exposes live prongs and sends high voltage backward into '
              'utility lines, electrocuting line workers and causing fires. Conceptual safety boundary only, not '
              'wiring instructions. Conceptual, not to scale.')
    p.panel(24, 46, 424, 290, 'ok', '✓ SAFE ISOLATION (OUTDOORS ≥20 FT)')
    p.panel(462, 46, 414, 290, 'bad', '✕ LETHAL WALL-OUTLET BACKFEED')
    # left top: Path A direct cord to fridge
    p.add(generator_box(42, 96))
    p.arrow('M112 118H216', 'flow', 3.4)
    p.add('<rect x="222" y="92" width="44" height="58" rx="4" fill="#eef3f0" stroke="#183a30" stroke-width="2"/>'
          '<path d="M222 114h44" stroke="#183a30" stroke-width="1.6"/>')
    p.add(check(276, 98, 10))
    p.lines(294, 106, ['direct outdoor', 'grounded cord', 'within rated watts'], 'tiny')
    # left bottom: Path B licensed transfer switch isolating utility pole
    p.add(generator_box(42, 206))
    p.arrow('M112 228H176', 'flow', 3.4)
    p.add('<rect x="182" y="202" width="76" height="54" rx="5" fill="#e7f0ea" stroke="#205b68" stroke-width="2.2"/>'
          '<path d="M196 230h16l16-14M230 230h14" fill="none" stroke="#183a30" stroke-width="2.4"/>')
    p.lines(180, 274, ['licensed transfer', 'switch'], 'tiny ok')
    # open gap to utility pole on left panel
    p.add('<path d="M262 228h22" stroke="#7c8c95" stroke-width="2" stroke-dasharray="4 4"/>')
    p.add('<path d="M312 194v64M298 202h28" stroke="#5b4630" stroke-width="5"/>')
    p.lines(336, 206, ['grid isolated', 'by licensed', 'electrician'], 'tiny')
    p.lines(40, 322, ['conceptual guide only; NEVER DIY panel wiring'], 'tiny mute')
    # right: illegal wall-outlet backfeed energizing pole
    p.add(generator_box(480, 198))
    p.arrow('M550 220H618', 'reverse', 3.6)
    p.add(cross(584, 196, 10))
    p.lines(480, 114, ['illegal male-to-male cord:', 'live exposed prongs'], 'tiny warn')
    p.lead((560, 146), (584, 216))
    # wall / dryer outlet + house panel
    p.add('<rect x="624" y="198" width="52" height="52" rx="4" fill="#f5e9df" stroke="#8b3825" stroke-width="2.2"/>'
          '<circle cx="650" cy="224" r="11" fill="#ffffff" stroke="#8b3825" stroke-width="2"/>')
    p.lines(604, 270, ['wall / dryer outlet'], 'tiny warn')
    # reverse surge arrow to utility pole
    p.arrow('M678 216Q748 164 818 156', 'reverse', 4)
    p.add('<path d="M842 114v140M822 126h40" stroke="#5b4630" stroke-width="6"/>')
    p.add(spark(832, 144, 1.1) + spark(852, 166, 0.9))
    p.lines(694, 112, ['backfeeds live', 'voltage to grid'], 'tiny warn')
    p.lines(696, 214, ['electrocutes', 'line workers'], 'tiny warn')
    p.lines(478, 304, ['offline: leave damaged gear disconnected;', 'never improvise wiring'], 'tiny')
    p.band('Never backfeed wall/dryer outlets or touch live/wet parts; stay clear, call electrician if able.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P66 apartment/rental outage hazards
def z13_p66():
    p = Plate('Z13-P66', 'Apartment outage hazards: no balcony generators; use stairs and UL batteries',
              'Left: cutaway three-storey apartment building showing two multi-storey hazards crossed out: a portable '
              'generator or grill on a balcony pushing odourless carbon monoxide into adjacent apartments and shared '
              'vent shafts, and an elevator shaft that fails immediately alongside upper-floor water booster pumps. '
              'Right: safe apartment outage plan using two walked enclosed stairwell exits, an indoor UL-listed '
              'battery power station for lights, phones, NOAA radio and CPAP, stored closet water and paper emergency '
              'contacts. Conceptual, not to scale.')
    p.panel(24, 46, 480, 290, 'bad', '✕ MULTI-STOREY HAZARDS')
    p.panel(518, 46, 358, 290, 'ok', '✓ SAFE APARTMENT PLAN')
    # 3-storey cutaway building
    p.add('<rect x="140" y="92" width="286" height="226" fill="#f5f2e8" stroke="#183a30" stroke-width="2.4"/>')
    for y in (166, 240):
        p.add(f'<path d="M140 {y}h286" stroke="#183a30" stroke-width="2"/>')
    # balcony on 3rd floor left with crossed-out generator
    p.add('<rect x="44" y="138" width="96" height="28" fill="#e5dfd0" stroke="#183a30" stroke-width="2"/>')
    p.add(generator_box(58, 108, 54, 34))
    p.add(cross(85, 110, 10))
    # CO drifting into neighboring windows and shaft
    p.add(gas(146, 98, 190, 62, fill='#c4472f', opacity=.24))
    p.arrow('M120 128H220', 'reverse', 3.4)
    p.arrow('M232 136V174', 'reverse', 3.0)
    p.lines(156, 198, ['CO seeps into'], 'tiny warn')
    p.lines(156, 220, ['neighboring units'], 'tiny warn')
    p.lines(38, 198, ['NEVER run', 'generator or', 'grill on', 'balcony'], 'tiny warn')
    # elevator shaft on right side of building
    p.add('<rect x="352" y="96" width="66" height="218" fill="#dde2e4" stroke="#183a30" stroke-width="1.8"/>'
          '<rect x="364" y="182" width="42" height="52" rx="3" fill="#9aa59c" stroke="#183a30" stroke-width="1.6"/>')
    p.add(cross(385, 208, 11))
    p.lines(156, 276, ['elevators & upper-floor', 'water booster pumps fail'], 'tiny')
    # right panel: stairs + UL battery + stored water
    p.add('<path d="M542 180h26v-18h26v-18h26v-18h26" fill="none" stroke="#205b68" stroke-width="4"/>')
    p.add(check(658, 122, 10))
    p.lines(680, 118, ['walk both enclosed', 'stairwell exits ahead;', 'mobility plan ready'], 'tiny')
    # UL indoor battery station
    p.add('<rect x="546" y="210" width="66" height="46" rx="6" fill="#2f3b40" stroke="#183a30" stroke-width="2"/>'
          '<rect x="556" y="220" width="24" height="14" rx="2" fill="#9cc3cf"/>'
          '<text x="579" y="250" class="tiny inv" text-anchor="middle" font-size="11">UL</text>')
    p.add(jug(626, 204, 52, 'H2O'))
    p.lines(680, 222, ['UL indoor battery', '(LEDs, comms, CPAP)', '& stored closet water'], 'tiny')
    p.lines(534, 304, ['paper landlord & emergency numbers ready'], 'tiny ok')
    p.band('Building fire/CO alarm, stair smoke or unsafe cold: exit via stairs; call 911 if able; stay out.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P17 breaker panel boundaries
def z13_p17():
    p = Plate('Z13-P17', 'Electrical panel safety: dry normal reset versus do-not-touch hazards',
              'Three clear conditions for a residential breaker panel. Left: under normal dry conditions with at least '
              '3 feet of dry clear floor space and dry hands, unplug excess loads and reset a single overloaded branch '
              'breaker once. Centre: if the breaker trips again right away, leave it off and do not keep forcing it '
              'back on; call a licensed electrician when phones work and keep it off if offline. Right: never touch '
              'the panel if floodwater or standing water is present, the floor or hands are wet, or the panel is hot, '
              'buzzing, crackling, sparking or smells of burning plastic; evacuate immediately, call 911 or the '
              'utility if phones work, and stay out without DIY repairs if offline. Conceptual, not to scale.')
    w = (852 - 16) / 3
    # Tier 1: normal dry single reset
    p.panel(24, 46, w, 290, 'ok', '✓ 1. NORMAL DRY PANEL')
    p.add(breaker_box(50, 96, tripped=True))
    p.add(check(136, 108, 10))
    # 3 ft clear floor marker
    p.add(f'<path data-clear-ft="3" d="M40 212H164" stroke="{FLOW}" stroke-width="2.4"/>'
          f'<path d="M40 206v12M164 206v12" stroke="{FLOW}" stroke-width="2"/>')
    p.lines(148, 134, ['dry hands,', 'dry floor,', 'clear access'], 'tiny')
    p.text(102, 232, '3 ft clear & dry', 'tiny ok', anchor='middle')
    p.lines(40, 264, ['single overload trip:', 'unplug excess load,', 'reset ONCE cleanly'], 'tiny', extra_unused=None) if False else p.lines(40, 264, ['single overload trip:', 'unplug excess load,', 'reset ONCE cleanly'], 'tiny')
    p.add('<g data-tier="1"/>')
    # Tier 2: repeated trip -> leave OFF
    x2 = 24 + w + 8
    p.panel(x2, 46, w, 290, 'neutral', '! 2. REPEATED TRIP')
    p.add(breaker_box(x2 + 26, 96, tripped=True))
    p.add(cross(x2 + 114, 138, 10))
    p.lines(x2 + 132, 128, ['trips again:', 'LEAVE OFF'], 'tiny warn')
    p.lines(x2 + 16, 224, ['do NOT force reset again'], 'tiny warn')
    p.lines(x2 + 16, 254, ['call licensed electrician', 'when phones work;', 'offline: leave circuit OFF'], 'tiny')
    p.add('<g data-tier="2"/>')
    # Tier 3: flooded / wet / arcing -> DO NOT TOUCH
    x3 = 24 + 2 * (w + 8)
    p.panel(x3, 46, w, 290, 'bad', '✕ 3. DO NOT TOUCH')
    p.add(breaker_box(x3 + 22, 96, wet=True, arcing=True))
    p.add(cross(x3 + 108, 100, 10))
    p.lines(x3 + 130, 126, ['floodwater,', 'wet concrete,', 'hot, buzzing', 'or sparks'], 'tiny warn')
    p.lines(x3 + 16, 240, ['do NOT wade in or touch', 'the breaker box'], 'tiny warn')
    p.lines(x3 + 16, 286, ['evacuate now; call 911 or', 'utility if able; stay out'], 'tiny')
    p.add('<g data-tier="3"/>')
    p.band('Wet, flooded, hot, buzzing or sparking panel: DO NOT TOUCH; evacuate now, call 911/utility if able.')
    return p.svg()


# ---------------------------------------------------------------- Z13-P69 homeowner vs do-not-touch / licensed trades
def z13_p69():
    p = Plate('Z13-P69', 'Safe normal homeowner actions versus do-not-touch and licensed-trade boundaries',
              'Left: non-invasive homeowner outage actions safe only when access and equipment are dry and undamaged: '
              'operating tagged main water shutoffs or dry breakers, testing smoke and CO alarms, using listed outdoor '
              'cords and indoor UL battery stations within ratings, and clearing snow gently from exterior vents. '
              'Right: equipment that must not be touched after flooding, fire, damage, suspected gas leakage or '
              'electrical fault, plus code-regulated work reserved strictly for licensed permitted trades: electrical '
              'panels and transfer switches, gas piping, relighting and turning gas back on, chimneys and flues, '
              '240-volt well wiring and '
              'flooded septic systems. Conceptual diagrams are never installation specifications. Conceptual, not to '
              'scale.')
    p.panel(24, 46, 404, 290, 'ok', '✓ SAFE NORMAL OPERATION (DRY)')
    p.panel(442, 46, 434, 290, 'bad', '✕ DO NOT TOUCH / LICENSED TRADES')
    ok_rows = [
        ('Tagged dry shutoffs', 'main water valve or dry undamaged breaker'),
        ('Alarms & snow vents', 'test smoke/CO alarms; clear snow off vents'),
        ('Listed outage gear', 'rated outdoor cords & indoor UL batteries'),
        ('Paper contacts', 'utility, emergency & contractor binder'),
    ]
    for i, (head, desc) in enumerate(ok_rows):
        y = 104 + i * 54
        p.add(check(48, y + 2, 10))
        p.text(68, y, head, 'tiny ok')
        p.text(68, y + 20, desc, 'tiny')
    p.lines(40, 322, ['only when dry, clear and undamaged'], 'tiny mute')
    bad_rows = [
        ('Flooded / fire / arcing gear', 'DO NOT TOUCH; exit & stay clear offline'),
        ('Suspected gas leak', 'leave upwind; only a pro turns gas back on'),
        ('Panels & transfer switches', 'licensed electrician & permit required'),
        ('Flues, 240 V wells & septic', 'licensed HVAC, well or septic trade only'),
    ]
    for i, (head, desc) in enumerate(bad_rows):
        y = 104 + i * 54
        p.add(cross(466, y + 2, 10))
        p.text(486, y, head, 'tiny warn')
        p.text(486, y + 20, desc, 'tiny')
    p.lines(458, 322, ['conceptual diagrams ≠ installation or repair specs'], 'tiny warn')
    p.band('Flooded, damaged, arcing or gas-leaking gear: DO NOT TOUCH; evacuate, stay clear offline, call pros.')
    return p.svg()


PLATES = {
    'Z13-P51': z13_p51,
    'Z13-P25': z13_p25,
    'Z13-P63': z13_p63,
    'Z13-P16': z13_p16,
    'Z13-P07': z13_p07,
    'Z13-P66': z13_p66,
    'Z13-P17': z13_p17,
    'Z13-P69': z13_p69,
}


def checks():
    ns = '{http://www.w3.org/2000/svg}'
    out = {}
    p51 = z13_p51()
    out['Z13-P51'] = dict(chloramine='CHLORAMINE GAS' in p51, chlorine='CHLORINE GAS' in p51,
                          accepted='CHLORAMINE GAS' in p51 and 'CHLORINE GAS' in p51 and 'fresh air' in p51)
    root25 = ElementTree.fromstring(z13_p25())
    steps = sorted((float(e.get('x')), e.get('data-step')) for e in root25.iter(ns + 'text') if e.get('data-step'))
    out['Z13-P25'] = dict(steps=[s for _, s in steps], accepted=[s for _, s in steps] == ['1', '2', '3', '4'])
    root63 = ElementTree.fromstring(z13_p63())
    cues = [e.get('data-cue') for e in root63.iter(ns + 'text') if e.get('data-cue')]
    p63 = z13_p63()
    out['Z13-P63'] = dict(cues=cues, accepted=cues == ['gas', 'co', 'arc', 'line'] and '≥35 ft min' in p63 and 'not universally safe' in p63)
    p16 = z13_p16()
    out['Z13-P16'] = dict(accepted='rated for load' in p16 and '10-12 AWG' not in p16 and '16 AWG' not in p16
                          and 'ground pin' in p16 and 'retire cord' in p16)
    p07 = z13_p07()
    out['Z13-P07'] = dict(accepted='licensed transfer' in p07 and 'backfeeds live' in p07 and 'NEVER DIY' in p07)
    p66 = z13_p66()
    out['Z13-P66'] = dict(accepted='balcony' in p66 and 'stairwell' in p66 and 'UL indoor battery' in p66)
    root17 = ElementTree.fromstring(z13_p17())
    tiers = [e.get('data-tier') for e in root17.iter(ns + 'g') if e.get('data-tier')]
    clear = [e.get('data-clear-ft') for e in root17.iter(ns + 'path') if e.get('data-clear-ft')]
    out['Z13-P17'] = dict(tiers=tiers, clear_ft=clear, accepted=tiers == ['1', '2', '3'] and clear == ['3'])
    p69 = z13_p69()
    out['Z13-P69'] = dict(accepted='DO NOT TOUCH' in p69 and 'installation or repair specs' in p69)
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
    print(f'{len(PLATES)} batch W2C-B15 plate(s) built; checks {result}')


if __name__ == '__main__':
    main()
