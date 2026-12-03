import argparse, asyncio, hashlib, json, re
from pathlib import Path
from collections import Counter
from urllib.parse import urlsplit, unquote
from bs4 import BeautifulSoup as B
from playwright.async_api import async_playwright
import pymupdf as f

parser = argparse.ArgumentParser()
parser.add_argument("root", type=Path)
parser.add_argument("qa", type=Path)
parser.add_argument("--baseline", type=Path, required=True)
args = parser.parse_args()
root = args.root.resolve()
qa = args.qa.resolve()
qa.mkdir(exist_ok=True, parents=True)
reader = root / "reader"
pages = sorted(reader.glob("*.html"))
errors = []
targets = {}
links = []
images = Counter()
old = args.baseline.resolve()
base = json.loads((old / "MASTER-RECEIPT.json").read_text())
receipt = json.loads((root / "MASTER-RECEIPT.json").read_text())
catalog = json.loads((root / "records/visual-credits.json").read_text())


def sh(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


for p in root.rglob("*.html"):
    soup = B(p.read_text(), "html.parser")
    targets[p] = set(x["id"] for x in soup.select("[id]"))
    links.extend((p, x["href"]) for x in soup.select("[href]"))
    for x in soup.select("img,svg,canvas,video,picture,object,embed"):
        if x.name != "img":
            errors.append([p.name, "unexpected visual type", x.name])
            continue
        ip = p.parent / x["src"]
        if not ip.is_file():
            errors.append([p.name, "missing img", x["src"]])
            continue
        if ip.suffix == ".svg":
            errors.append([p.name, "retired SVG", x["src"]])
        if p.parent == reader:
            n = ip.name
            images[n] += 1
            fig = x.find_parent("figure")
            if (
                n not in catalog
                or not fig
                or not fig.figcaption
                or not x.get("alt")
                or catalog[n]["medium"] not in fig.figcaption.get_text(" ", strip=True)
            ):
                errors.append([p.name, "missing classification or alternative", n])
for p, l in links:
    u = urlsplit(l)
    if u.scheme or u.netloc:
        continue
    t = (p.parent / unquote(u.path)).resolve() if u.path else p
    if not t.exists() or (
        u.fragment and t in targets and unquote(u.fragment) not in targets[t]
    ):
        errors.append([str(p.relative_to(root)), "broken link", l])
for n in images:
    if sh(reader / "assets" / n) != catalog[n]["sha256"]:
        errors.append(["asset checksum", n])
if set(images) != set(catalog):
    errors.append(["catalog membership", sorted(set(images) ^ set(catalog))])
if set(base["folios"]) - set(receipt["folios"]):
    errors.append(
        ["lost original subjects", list(set(base["folios"]) - set(receipt["folios"]))]
    )
if (root / "records/technical-holds.json").read_bytes() != (
    old / "records/technical-holds.json"
).read_bytes():
    errors.append(["technical hold register changed"])
action_counts = {}
for key in base["folios"]:
    original = B((old / "reader" / (key + ".html")).read_text(), "html.parser")
    corrected = B((reader / (key + ".html")).read_text(), "html.parser")
    before = len(original.select(".procedure li, .panel figcaption h3"))
    after = len(corrected.select(".procedure li, .panel figcaption h3"))
    if before:
        action_counts[key] = [before, after]
    if before > after and key not in {"Z06-P31", "Z06-P32", "Z06-P33", "Z06-P34"}:
        errors.append([key, "lost numbered actions", before, after])
pdf = root / "survival-field-guide-three-season.pdf"
with f.open(pdf) as d:
    embedded = d.embfile_names()
    if len(embedded) < 9:
        errors.append(["PDF offline attachments missing", embedded])
    toc = d.get_toc()
    pdf_n = len(d)
    raster = 0
    linechecks = 0
    for i, p in enumerate(d):
        pix = p.get_pixmap(dpi=96, alpha=False)
        if max(pix.samples) == min(pix.samples):
            errors.append([i + 1, "blank PDF page"])
        words = p.get_text("words")
        ims = [f.Rect(v["bbox"]) for v in p.get_image_info()]
        raster += len(ims)
        for v in words:
            box = f.Rect(v[:4])
            if not p.rect.contains(box):
                errors.append([i + 1, "clipped text", v[4]])
            if any((ri & box).get_area() > 0.50 * box.get_area() for ri in ims):
                errors.append([i + 1, "image covers text", v[4]])
        for a, ra in enumerate(ims):
            if any(
                (ra & rb).get_area() > 0.01 * min(ra.get_area(), rb.get_area())
                for rb in ims[a + 1 :]
            ):
                errors.append([i + 1, "overlapping images"])
        lines = [
            (f.Rect(l["bbox"]), "".join(s["text"] for s in l["spans"]))
            for b in p.get_text(
                "dict", flags=f.TEXTFLAGS_DICT & ~f.TEXT_PRESERVE_IMAGES
            )["blocks"]
            if "lines" in b
            for l in b["lines"]
        ]
        for a, (ra, ta) in enumerate(lines):
            for rb, tb in lines[a + 1 :]:
                r = ra & rb
                linechecks += 1
                if r.width > max(
                    6, 0.10 * min(ra.width, rb.width)
                ) and r.height > 0.50 * min(ra.height, rb.height):
                    errors.append([i + 1, "PDF overlapping text", ta[:40], tb[:40]])
(qa / "geometry.json").write_text(
    json.dumps(dict(errors=errors, pdf_pages=pdf_n, raster=raster), indent=2)
)
print("Geometry", len(errors), errors[:5], flush=True)
script = """() => {
 let issues=[]; if(document.documentElement.scrollWidth>innerWidth+1)issues.push('horizontal overflow');
 for(let im of document.images){let b=im.getBoundingClientRect(), c=im.closest('figure')?.querySelector('figcaption')?.getBoundingClientRect();if(!im.complete||!im.naturalWidth||!b.height)issues.push('unreadable image '+im.src);if(b.left< -1||b.right>innerWidth+1)issues.push('clipped image');if(c&&c.top<b.bottom-2&&c.right>b.left+2&&c.left<b.right-2)issues.push('caption overlaps figure');}
 const els=[...document.querySelectorAll('article > *, figure > *, .panel-grid > *')].filter(e=>e.getBoundingClientRect().height>0);
 for (let i=0;i<els.length;i++)for(let j=i+1;j<els.length;j++){let a=els[i],b=els[j];if(a.parentNode!==b.parentNode)continue;let r=a.getBoundingClientRect(),s=b.getBoundingClientRect();if(Math.min(r.bottom,s.bottom)-Math.max(r.top,s.top)>2&&Math.min(r.right,s.right)-Math.max(r.left,s.left)>2)issues.push('overlap '+a.tagName+'/'+b.tagName)}
 return issues
}"""
sample = [
    "shelter",
    "exhaust",
    "water",
    "Z02-P49",
    "Z03-P21",
    "Z10-P39",
    "Z13-P31",
    "Z09-P15",
]


async def browse():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            executable_path="/usr/bin/google-chrome", args=["--disable-dev-shm-usage"]
        )
        for width in [390, 1280]:
            ctx = await browser.new_context(
                offline=True, viewport={"width": width, "height": 900}
            )
            queue = asyncio.Queue()
            for p in pages:
                queue.put_nowait(p)

            async def worker():
                tab = await ctx.new_page()
                while not queue.empty():
                    p = queue.get_nowait()
                    await tab.goto(p.as_uri(), wait_until="load")
                    for reason in await tab.evaluate(script):
                        errors.append([p.name, width, reason])
                    if p.stem in sample or p.stem in [
                        "Z05-P42-views",
                        "Z09-P12-views",
                        "Z14-P54-views",
                        "Z08-P26-views",
                    ]:
                        await tab.screenshot(
                            path=qa / (p.stem + "-" + str(width) + ".jpg"),
                            type="jpeg",
                            quality=72,
                            full_page=True,
                        )

            await asyncio.gather(*(worker() for _ in range(6)))
            await ctx.close()
            print("HTML width", width, len(pages), flush=True)
        await browser.close()


asyncio.run(browse())
result = dict(
    original_pdf_sha256=base["PDF"]["sha256"],
    corrected_pdf_sha256=sh(pdf),
    pdf_pages_rendered=pdf_n,
    pdf_bookmarks=len(toc),
    embedded_documents=embedded,
    original_action_sheets_compared=len(action_counts),
    pdf_raster_placements=raster,
    pdf_text_line_pair_checks=linechecks,
    html_field_pages=len(pages),
    html_documents=len(targets),
    reader_placements=sum(images.values()),
    reader_asset_names=len(images),
    viewport_widths=[390, 1280],
    offline_field_loads=2 * len(pages),
    link_targets_checked=len(links),
    unresolved=errors,
)
(qa / "results.json").write_text(json.dumps(result, indent=2))
print("Final results", len(errors), errors[:8], flush=True)

if errors:
    raise SystemExit(1)
