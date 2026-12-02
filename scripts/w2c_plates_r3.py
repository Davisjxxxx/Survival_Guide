"""R3 safety repair: Z02-P49 manufactured-tent exit and vent access.

Replaces the active snow-cavity illustration through the recorded W2C custody
workflow. Frozen V02/A04 assets are never changed by this builder. The surface
tent and vent location are conceptual, not a construction plan, equipment
rating, clearance standard, air-quality test or guarantee of escape.

Bounded sources: E62 (MSR condensation and model-designed ventilation), E51
(actual model setup instructions), D33 (NWS wind can move settled snow), and
C07 (CPSC immediate fresh-air escape for suspected CO), and C16 (CDC no
combustion inside a tent). Safe-access and
leave-before-access-is-lost limits are conservative editorial exclusions.
Specialist review remains pending and publication remains HOLD.
"""

from argparse import ArgumentParser
from pathlib import Path

from w2c_svg import Plate


OUT = Path(__file__).resolve().parents[1] / 'foundations/visual/w2c_technical/revised'


def snow_exit():
    p = Plate(
        'Z02-P49',
        'Keep the actual doorway and designed vents accessible as snow drifts',
        'A conceptual manufactured tent stands on the ground surface. There is no excavation, snow roof or '
        'enclosed snow cavity. The tent perimeter stops at the two doorway sides, leaving an actual opening; '
        'an exit arrow passes through that opening onto clear ground. An illustrative vent is identified on '
        'the tent fabric, beside an external snowdrift. The vent position and shape are not installation or '
        'clearance instructions. Use the actual model instructions and check or clear the actual doorway and '
        'designed vents only from safe access. Leave before access is lost. The drawing gives no snow-depth '
        'limit, clearing interval, air-quality test or escape guarantee. Combustion inside is prohibited; '
        'no combustion equipment is shown. '
        'Suspected CO exposure requires immediate escape to fresh air and an emergency call when communication '
        'works; do not wait to clear snow. Conceptual, not to scale.',
    )
    p.panel(24, 50, 570, 278, 'neutral', 'Manufactured surface tent')
    p.panel(608, 50, 268, 278, 'neutral', 'Use the actual model')

    # Surface ground, not an excavation or a recessed entrance.
    p.add('<path d="M42 274H579V285H42Z" fill="#dce3d5"/>')
    p.add('<path d="M42 274H579" stroke="#87957e" stroke-width="2"/>')

    # The shell outline deliberately has no bottom edge across the doorway.
    p.add(
        '<path d="M86 270Q122 134 255 126Q433 127 550 270H328V218'
        'Q328 174 282 174Q235 174 235 218V270Z" '
        'fill="#c7d4bd" stroke="#536e54" stroke-width="3"/>'
    )
    # Pole/roof seam remains on the fabric and does not close the exit.
    p.add('<path d="M147 269Q182 135 260 129Q385 143 416 268" '
          'fill="none" stroke="#728a74" stroke-width="3"/>')
    p.add('<path d="M224 209l-10 38 15 17" fill="none" '
          'stroke="#8a9e7b" stroke-width="7" stroke-linecap="round"/>')

    # A product-defined vent example, with no air-flow arrow or dimensions.
    p.add('<path d="M427 204l24 3 12 20h-42Z" fill="#e1e7d5" '
          'stroke="#61765c" stroke-width="2"/>')
    p.add('<path d="M426 221h29" stroke="#536853" stroke-width="3"/>')
    p.lines(389, 104, ['Model-defined vent', '(location varies)'], 'tiny', pitch=23)
    p.lead((448, 138), (445, 204))

    # Drifting snow abuts the fabric at one side, away from the drawn exit.
    p.add('<path d="M449 273q18-42 48-33 23-24 45-1 18-10 37 6v38H449Z" '
          'fill="#e9f0f1" stroke="#92a8aa" stroke-width="2"/>')
    p.text(425, 310, 'Drifting snow', 'tiny')
    p.lead((493, 297), (526, 253))

    p.lines(43, 174, ['Actual doorway', 'Keep passage open'], 'tiny', pitch=20)
    p.lead((163, 189), (235, 224))
    p.arrow('M282 229v78', 'ink', 3.5)
    p.text(53, 310, 'Surface ground', 'tiny')

    p.lines(624, 109, ['Follow setup and', 'vent instructions.'], 'tiny', pitch=20)
    p.lines(624, 154, ['Check or clear only', 'from safe access.'], 'tiny', pitch=20)
    p.lines(624, 199, ['Leave before access', 'is lost.'], 'tiny', pitch=20)
    p.lines(624, 244, ['No air-quality or', 'escape guarantee.'], 'tiny', pitch=20)
    p.text(624, 309, 'No combustion inside.', 'tiny warn')
    p.band('CO suspected: fresh air immediately; call 911 if signal. Do not wait to clear snow.')
    return p


PLATES = (snow_exit,)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--out', type=Path, help='Write a review copy to this directory.')
    args = parser.parse_args()
    for draw in PLATES:
        plate = draw()
        data = plate.svg()
        dest = OUT / (plate.page_id + '.svg')
        if args.write:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(data, encoding='utf-8')
        if args.out:
            args.out.mkdir(parents=True, exist_ok=True)
            (args.out / dest.name).write_text(data, encoding='utf-8')
        if args.check and dest.read_text(encoding='utf-8') != data:
            raise SystemExit(f'{dest} differs from the R3 builder')
