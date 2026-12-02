"""Check the actual reader pages changed by M22, including open evidence panels.

The baseline is retained in Git so this check can be repeated after committing.
Browser and accessibility checks do not constitute specialist or field approval.
Optional captures are review intermediates; the durable receipt records exact
input hashes and observed automated results.
"""
import argparse
import json
from pathlib import Path
import re
from shutil import which
import subprocess

from playwright.sync_api import sync_playwright

from build_foundations import FOUND, ROOT, require
from verify_foundations import run_axe
from verify_w2c_visual import card_capture, render_svg, sheet
from w2c_register import rendered_inputs

BASELINE = 'a4d44d04963aab87c594ddfa7f81b53f49c0dc89'
RECEIPT = FOUND / 'audit/w2c/M22_SURFACE_QA.json'


def changed_pages(base, suffix):
    prefix = 'foundations/reader/' + ('visuals/' if suffix == 'svg' else '')
    paths = subprocess.check_output(
        ['git', 'diff', '--name-only', base, '--', prefix], cwd=ROOT,
    ).decode().splitlines()
    pattern = re.compile(re.escape(prefix) + r'(Z\d{2}-[PR]\d{2})\.' + suffix)
    return sorted(match.group(1) for path in paths if (match := pattern.fullmatch(path)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base', default=BASELINE)
    parser.add_argument('--axe', required=True, type=Path)
    parser.add_argument('--captures', type=Path)
    args = parser.parse_args()
    html_pages, figures = changed_pages(args.base, 'html'), changed_pages(args.base, 'svg')
    pages = sorted(set(html_pages) | set(figures))
    require(pages, 'No changed reader pages relative to M22 baseline')
    receipt = dict(baseline=args.base, publication='HOLD', pages=pages, html_pages=html_pages,
                   figure_pages=figures, widths=[390, 1280],
                   rendered_inputs={pid: rendered_inputs(pid) for pid in pages},
                   network_requests=[], javascript_errors=[], axe_violations={},
                   axe_incomplete={}, open_evidence_overflow=[], broken_images=[])
    captures = {'Z02-P24', 'Z06-P23', 'Z12-P54', 'Z13-P14', 'Z13-P24', 'Z13-P34', 'Z14-P29'}
    if args.captures:
        args.captures.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('google-chrome') or which('chromium'))
        receipt['chromium'] = browser.version
        for width in receipt['widths']:
            context = browser.new_context(offline=True, viewport={'width': width, 'height': 1000})
            page = context.new_page()
            page.on('pageerror', lambda error: receipt['javascript_errors'].append(str(error)))
            page.on('request', lambda request: receipt['network_requests'].append(request.url)
                    if request.url.startswith(('http:', 'https:')) else None)
            for pid in pages:
                page.goto((FOUND / 'reader' / f'{pid}.html').as_uri())
                require(page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),
                        f'Collapsed reader overflow: {pid} at {width}')
                if not page.locator('img').evaluate_all('images => images.every(i => i.complete && i.naturalWidth)'):
                    receipt['broken_images'].append([pid, width])
                if args.captures and pid in captures:
                    card_capture(page).save(args.captures / f'{pid}-{width}.jpg', quality=86)
                page.locator('#evidence').evaluate('element => element.open = true')
                if not page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'):
                    receipt['open_evidence_overflow'].append([pid, width])
                if width == 1280:
                    result = run_axe(page, args.axe)
                    receipt['axe_violations'][pid] = [v['id'] for v in result['violations']]
                    receipt['axe_incomplete'][pid] = [v['id'] for v in result['incomplete']]
            context.close()
        if args.captures:
            page = browser.new_page(offline=True, viewport={'width': 1000, 'height': 900})
            tiles = []
            for pid in figures:
                picture = render_svg(page, FOUND / 'reader/visuals' / f'{pid}.svg', 720)
                picture.save(args.captures / f'{pid}-figure.png')
                tiles.append((pid, picture))
            for start in range(0, len(tiles), 9):
                sheet(tiles[start:start + 9], 3).save(
                    args.captures / f'changed-figures-{start // 9 + 1}.jpg', quality=86)
        browser.close()
    require(not receipt['network_requests'] and not receipt['javascript_errors']
            and not receipt['open_evidence_overflow'] and not receipt['broken_images']
            and not any(receipt['axe_violations'].values()), 'M22 surface QA failed')
    require(receipt['rendered_inputs'] == {pid: rendered_inputs(pid) for pid in pages},
            'Reader inputs changed during M22 inspection')
    RECEIPT.write_text(json.dumps(receipt, indent=2) + '\n')
    print(f'PASS: {len(pages)} changed reader pages at 390/1280 px, {len(pages)} axe scans, '
          f'open evidence panels checked, {len(figures)} changed figures captured; publication HOLD')


if __name__ == '__main__':
    main()
