"""Compact atlas candidates for all 75 Z16 entries (Phase 7; unpromoted).

Extends the A04 eight-entry compact comparison (visual/a04_comparison/atlas, frozen) to the
whole atlas without touching the authoritative edition. For every Z16 card the candidate
keeps the card's objective, applicability, equipment and stop text and turns each upstream
page reference in its actions into a real offline link to a bundled copy of that source
card, labelled with the exact destination ID and full title. The preserved atlas SVG sits
beside it for comparison.

Output: foundations/visual/w2c_atlas_compact/ (index.html, ROUTES.json, original/, sources/,
Letter and A4 proofs). --write builds the files; --check confirms they match a fresh build
and that every route resolves to the right destination; --verify opens the package offline
at 390 and 1280 px (axe-core, keyboard focus, overflow), prints and inspects the proofs and
writes visual/w2c_technical/qa/ATLAS-COMPACT-QA.json. Owner design approval is still required
before any promotion; nothing here changes the reader.
"""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re
import shutil
import sys

from build_foundations import FOUND, require
from check_foundations import LocalAssetCheck, scope_zone_links

READER = FOUND / 'reader'
OUT = FOUND / 'visual/w2c_atlas_compact'
QA = FOUND / 'visual/w2c_technical/qa/ATLAS-COMPACT-QA.json'
REF = re.compile(r'\bZ(?:0[1-9]|1[0-5])-[PR]\d{2,3}\b')
GRID_DOWN_ATLAS = {
    'Z16-P03': 'Grid-down / no-comms fallback: start immediate airway/CPR care within training; call 911 concurrently whenever any phone works; stay off unsafe ice or water even if no help can be reached.',
    'Z16-P04': 'Grid-down / no-comms fallback: get everyone outside to fresh air immediately; call 911 from outside when phones work; if phones are down, stay outside and never re-enter or touch fuel equipment.',
    'Z16-P05': 'Grid-down / no-comms fallback: move gently out of wind into dry insulation to protect core warmth immediately; call 911 when phones work; if offline, continue gentle protection and never refreeze frostbite.',
    'Z16-P06': 'Grid-down / no-comms fallback: begin rapid active cooling in shade immediately alongside calling 911 when communication works; if offline, keep cooling continuously, never force fluids into a confused person and arrange safe transport.',
    'Z16-P08': 'Grid-down / no-comms fallback: stop exposure immediately and keep any label or sample safely; call 911 for collapse/breathing trouble or Poison Control when phones work; if offline, never induce vomiting or improvise antidotes—move safely to emergency care.',
    'Z16-P10': 'Grid-down / no-comms fallback: relocate early in daylight before heat, cold or flood hazards trap occupants; never touch flooded panels, run indoor combustion or re-enter after a CO/gas alarm even when utilities are unreachable.',
    'Z16-P12': 'Grid-down / no-comms fallback: when grid and cell networks fail, execute immediate protective actions on the full upstream card first, stay clear of electrical/gas/ice hazards, use battery NOAA/AM-FM radio or satellite/PLB if equipped, and relocate in daylight when safe.',
    'Z16-P14': 'Grid-down / no-comms fallback: keep everyone on solid shore; if someone falls through, preserve MN DNR priority (call 911 first when any phone works, then Shout, Reach, Throw from shore)—even without a phone, never go onto ice.',
    'Z16-P19': 'Grid-down / no-comms fallback: operate only dry, undamaged household shutoffs and listed cords; never touch flooded panels, attempt DIY electrical/gas repairs or turn gas valves back on when utilities cannot be contacted.',
    'Z16-P26': 'Grid-down / no-comms fallback: on suspected gas leak, CO alarm or chemical fumes, evacuate upwind immediately without touching switches, phones or flames; call 911/utility/Poison Control from safety when phones work; if offline, stay out and never re-enter or manipulate gas valves.',
    'Z16-P35': 'Grid-down / no-comms fallback: keep generators >=20 ft outdoors with exhaust away, never backfeed wall outlets, never touch wet or arcing panels/cords, and leave damaged equipment disconnected rather than improvising wiring when offline.',
}
STYLE = """<style>
body{font-family:system-ui,sans-serif;color:#183a30;background:#f4f6ed;margin:0;padding:1rem}
main{max-width:1100px;margin:0 auto}
.cover,.sheet{background:#fff;border:1px solid #b8c7ba;border-radius:10px;padding:1rem 1.2rem;margin-bottom:1rem;page-break-after:always}
.kicker{font-size:.82rem;text-transform:uppercase;letter-spacing:.06em;color:#365c50;margin:0 0 .2rem}
h1,h2,h3{margin:.2rem 0 .5rem}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:1rem;align-items:start}
@media(max-width:780px){.compare{grid-template-columns:1fr}}
.panel{border:1px solid #d4dfd5;border-radius:8px;padding:.75rem;background:#fafbf8}
.panel.after{border-color:#205b68;background:#f4fafb}
figure{margin:0}img{width:100%;height:auto;border:1px solid #d4dfd5;border-radius:6px}
figcaption,.note{font-size:.8rem;color:#365c50;margin:.35rem 0 0}
.obj{font-size:.9rem;margin:0 0 .4rem}.meta{font-size:.82rem;margin:0 0 .5rem}
.routes{padding-inline-start:1.3rem;font-size:.86rem}.routes li{margin:.5rem 0}
.routes a{overflow-wrap:anywhere;color:#114c58}
.routes a:focus-visible,.toc a:focus-visible{outline:3px solid #0b5768;outline-offset:2px}
.stop{background:#f7e4d8;border-left:4px solid #972f22;padding:.35rem .55rem;font-size:.82rem;color:#6d301f;margin:.4rem 0 0}
.fallback{background:#eef5f2;border-left:4px solid #205b68;padding:.35rem .55rem;font-size:.82rem;color:#183a30;margin:.4rem 0 0}
.hold{font-size:.8rem;font-weight:700;color:#8c281b;margin:.6rem 0 0}
.toc{columns:2;font-size:.85rem}@media(max-width:780px){.toc{columns:1}}
@media print{.compare{grid-template-columns:1fr 1fr}.sheet{break-inside:avoid}.sheet:last-child{page-break-after:auto}.toc{display:none}}
</style>"""


def cards():
    return json.loads((READER / 'page-manifest.json').read_text(encoding='utf-8'))


def routes(card):
    ids = []
    for row in card['action']:
        for ref in REF.findall(row['text']):
            if ref not in ids:
                ids.append(ref)
    return ids


def entry(card, by_id):
    links = ''.join(f'<li><a href="sources/{r}.html">{r} · {escape(by_id[r]["title"])}</a></li>' for r in routes(card))
    fb = GRID_DOWN_ATLAS.get(card['id'])
    fb_html = f'<p class="fallback"><strong>{escape(fb.split(":", 1)[0])}</strong> · {escape(fb.split(":", 1)[1].strip())}</p>' if fb else ''
    return (f'<section class="sheet" id="{card["id"]}"><header><p class="kicker">{card["id"]} · Z16 Field Reference Atlas · '
            f'Compact candidate (unpromoted)</p><h2>{escape(card["title"])}</h2></header><div class="compare">'
            f'<div class="panel before"><h3>Preserved atlas figure</h3><figure><img alt="Preserved atlas figure for '
            f'{card["id"]}: {escape(card["diagram"])}" src="original/{card["id"]}.svg"><figcaption>The authoritative '
            f'edition keeps this figure until the owner decides.</figcaption></figure></div>'
            f'<div class="panel after"><h3>Compact candidate</h3><p class="obj">{escape(card["objective"])}</p>'
            f'<p class="meta"><strong>Applies</strong> · {escape(card["applies"])}</p>'
            f'<p class="meta"><strong>Equipment</strong> · {escape(card["equipment"])}</p>'
            f'<ol class="routes">{links}</ol>'
            f'<p class="stop"><strong>Stop or change course</strong> · {escape(card["stop"]["text"])}</p>{fb_html}</div></div>'
            f'<p class="hold">Owner design decision pending · Authoritative edition unchanged · Publication HOLD</p></section>')


def page(atlas, by_id, toc=True):
    head = ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Compact atlas candidates · Publication HOLD</title>' + STYLE + '<main>')
    cover = ('<section class="cover"><h1>Compact atlas candidates: all 75 Z16 entries</h1><p>Each entry keeps the atlas card\'s '
             'objective, applicability, equipment and stop text and links every upstream page it names to a bundled copy of that '
             'card. The preserved figure stays beside it. This is an unpromoted design candidate: the authoritative edition is '
             'unchanged and owner acceptance must explicitly cover any layout change. Publication HOLD.</p>'
             + (('<nav aria-label="Atlas entries"><ul class="toc">' + ''.join(
                 f'<li><a href="#{c["id"]}">{c["id"]} · {escape(c["title"])}</a></li>' for c in atlas) + '</ul></nav>') if toc else '')
             + '</section>')
    return head + cover + ''.join(entry(c, by_id) for c in atlas) + '</main></html>'


def build():
    all_cards = cards()
    by_id = {c['id']: c for c in all_cards}
    atlas = [c for c in all_cards if c['zone'] == 'Z16']
    require(len(atlas) == 75, f'Expected 75 atlas cards, found {len(atlas)}')
    upstream = sorted({r for c in atlas for r in routes(c)})
    require(all(r in by_id for r in upstream), 'Atlas route to a missing card')
    files = {'index.html': page(atlas, by_id).encode('utf-8'),
             'print.html': page(atlas, by_id, toc=False).encode('utf-8'),
             'ROUTES.json': (json.dumps([dict(page_id=c['id'], upstream=' '.join(routes(c)), stop=c['stop']['text'])
                                         for c in atlas], indent=1, ensure_ascii=False) + '\n').encode('utf-8')}
    for c in atlas:
        files[f'original/{c["id"]}.svg'] = (READER / 'visuals' / f'{c["id"]}.svg').read_bytes()
    for css in ('library.css', 'edition.css'):
        files[f'sources/{css}'] = (READER / css).read_bytes()
    for r in upstream:
        files[f'sources/visuals/{r}.svg'] = (READER / 'visuals' / f'{r}.svg').read_bytes()
    available = set(files) | {f'sources/{r}.html' for r in upstream}
    for r in upstream:
        key = f'sources/{r}.html'
        html = scope_zone_links(key, (READER / f'{r}.html').read_text(encoding='utf-8'), available)
        files[key] = html.encode('utf-8')
    for key, data in files.items():
        if key.endswith('.html'):
            LocalAssetCheck(key, files).feed(data.decode('utf-8'))
    return atlas, by_id, upstream, files


def check_routes(atlas, by_id, files):
    index = files['index.html'].decode('utf-8')
    total = 0
    for c in atlas:
        section = index[index.index(f'<section class="sheet" id="{c["id"]}">'):]
        section = section[:section.index('</section>')]
        links = re.findall(r'<a href="sources/([^"]+)\.html">([^<]+)</a>', section)
        require([l[0] for l in links] == routes(c), f'{c["id"]}: routes differ from the card')
        for dest, label in links:
            require(label.split(' · ')[0] == dest, f'{c["id"]}: link label {label!r} does not name {dest}')
            target = files[f'sources/{dest}.html'].decode('utf-8')
            require(f'<h1>{escape(by_id[dest]["title"])}</h1>' in target, f'{c["id"]}: destination {dest} has the wrong card')
        require(escape(c['stop']['text']) in section and escape(c['applies']) in section, f'{c["id"]}: stop or applicability lost')
        require(files[f'original/{c["id"]}.svg'] == (READER / 'visuals' / f'{c["id"]}.svg').read_bytes(), 'Original figure changed')
        total += len(links)
    return total


def verify(axe_path):
    import pymupdf
    from shutil import which
    from playwright.sync_api import sync_playwright
    from print_foundations_tagged import normalize
    atlas, by_id, upstream, files = build()
    rec = dict(entries=len(atlas), references=check_routes(atlas, by_id, files), unique_destinations=len(upstream),
               widths=[390, 1280], network=[], errors=[], overflow=[], axe_violations=[], focus_outline=None, proofs={})
    axe = Path(axe_path).read_text(encoding='utf-8')
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=which('google-chrome') or which('chromium'))
        for w in (390, 1280):
            ctx = browser.new_context(viewport={'width': w, 'height': 900})
            pg = ctx.new_page()
            pg.on('request', lambda r: rec['network'].append(r.url) if not r.url.startswith(('file:', 'data:')) else None)
            pg.on('pageerror', lambda e: rec['errors'].append(str(e)))
            pg.goto((OUT / 'index.html').as_uri())
            pg.wait_for_load_state('load')
            if pg.evaluate('document.documentElement.scrollWidth > window.innerWidth + 1'):
                rec['overflow'].append(w)
            if w == 1280:
                pg.add_script_tag(content=axe)
                res = pg.evaluate('axe.run(document, {runOnly: {type: "tag", values: ["wcag2a","wcag2aa","wcag21a","wcag21aa"]}})')
                rec['axe_violations'] = [v['id'] for v in res['violations']]
                pg.locator('.routes a').first.focus()
                rec['focus_outline'] = pg.evaluate('getComputedStyle(document.activeElement).outlineStyle')
                pg.locator('.routes a').first.press('Enter')
                pg.wait_for_load_state('load')
                rec['first_route_opens'] = pg.locator('h1').inner_text()
            ctx.close()
        pg = browser.new_page()
        pg.goto((OUT / 'print.html').as_uri())
        for fmt in ('Letter', 'A4'):
            out = OUT / f'W2C-compact-atlas-{fmt.lower()}.pdf'
            pg.pdf(path=out, format=fmt, print_background=True, tagged=True)
            with pymupdf.open(out) as doc:
                text = re.sub(r'-\s+', '-', normalize(' '.join(p.get_text() for p in doc)))
                missing = [c['id'] for c in atlas
                           if normalize(c['id']) not in text or not all(r in text for r in routes(c))
                           or re.sub(r'-\s+', '-', normalize(c['stop']['text'])) not in text]
                rec['proofs'][out.name] = dict(sheets=len(doc), entries_with_all_ids_and_stop=len(atlas) - len(missing),
                                               missing=missing, sha256=sha256(out.read_bytes()).hexdigest())
        browser.close()
    require(not rec['network'] and not rec['errors'] and not rec['overflow'] and not rec['axe_violations'],
            f'Compact atlas browser QA failed: {rec}')
    require(rec['focus_outline'] not in (None, 'none'), 'No visible keyboard focus on routes')
    require(all(not p['missing'] for p in rec['proofs'].values()), f'Proof lost an ID or stop text: {rec["proofs"]}')
    QA.write_text(json.dumps(rec, indent=1) + '\n', encoding='utf-8')
    return rec


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true')
    parser.add_argument('--verify', metavar='AXE_JS')
    args = parser.parse_args()
    atlas, by_id, upstream, files = build()
    refs = check_routes(atlas, by_id, files)
    if args.write:
        if OUT.exists():
            for p in OUT.rglob('*'):
                if p.is_file() and not p.name.endswith('.pdf'):
                    p.unlink()
        for key, data in files.items():
            dest = OUT / key
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
    if args.check:
        on_disk = {p.relative_to(OUT).as_posix() for p in OUT.rglob('*') if p.is_file() and not p.name.endswith('.pdf')}
        require(on_disk == set(files), f'Compact atlas files differ: {sorted(on_disk ^ set(files))[:5]}')
        for key, data in files.items():
            require((OUT / key).read_bytes() == data, f'Compact atlas file is stale: {key}')
        if QA.is_file():
            rec = json.loads(QA.read_text(encoding='utf-8'))
            for name, info in rec['proofs'].items():
                require(sha256((OUT / name).read_bytes()).hexdigest() == info['sha256'], f'Proof changed after QA: {name}')
    if args.verify:
        verify(args.verify)
    print(f'{len(atlas)} compact atlas candidates; {refs} routes to {len(upstream)} bundled source cards; publication HOLD')


if __name__ == '__main__':
    sys.exit(main())
