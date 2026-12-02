#!/usr/bin/env python3
"""Verify every seasonal page offline; bound axe memory by recycling contexts."""
import argparse, json, shutil, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from verify_foundations import check_contents, run_axe
p=argparse.ArgumentParser(); p.add_argument('--reader',type=Path,required=True); p.add_argument('--report',type=Path,required=True); p.add_argument('--axe',type=Path,required=True); a=p.parse_args()
r=a.reader.resolve(); cards=json.loads((r/'page-manifest.json').read_text()); by_id={c['id']:c for c in cards}; zones=sorted({c['zone'] for c in cards}); result={'widths':[390,1280], 'pages':len(cards), 'visited':{}, 'errors':[], 'requests':[], 'failures':[], 'axe_violations':{}, 'axe_incomplete':{}, 'axe_catalog_scope':'index and directory: exclude large catalog; zone catalogs and all cards scanned'}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium')); result['browser']=b.version
 def new_page(width):
  ctx=b.new_context(offline=True,viewport={'width':width,'height':920}); page=ctx.new_page(); page.on('pageerror',lambda e:result['errors'].append(str(e))); page.on('request',lambda q:result['requests'].append(q.url) if q.url.startswith(('http:','https:')) else None); return ctx,page
 for width in result['widths']:
  ctx,page=new_page(width); count=0
  try:
   check_contents(page,r,cards)
   page.goto((r/'directory.html').as_uri()); assert page.locator('main .catalog section').count()==len(zones); assert page.locator('main .catalog section li').count()==len(cards)
   for zone in zones:
    page.goto((r/'zones'/zone/'index.html').as_uri()); group=[c for c in cards if c['zone']==zone]; assert page.locator('.catalog li').count()==len(group); page.get_by_role('searchbox').fill(group[0]['id']); assert page.locator('.catalog li:not([hidden])').count()==1
  except Exception as e: result['failures'].append({'width':width,'page':'navigation','error':str(e)[:500]})
  targets=[('index',r/'index.html'),('directory',r/'directory.html')]+[(c['id'],r/(c['id']+'.html')) for c in cards]+[(z,r/'zones'/z/'index.html') for z in zones]
  for n,(name,path) in enumerate(targets):
   if n and n%50==0: ctx.close(); ctx,page=new_page(width); print('width',width,'visited',count,'/',len(cards),flush=True)
   try:
    page.goto(path.as_uri()); assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), 'overflow'
    if name in by_id:
     card=by_id[name]; assert page.locator('h1').inner_text()==card['title']; assert page.locator('figure img').evaluate_all('(a)=>a.length>0 && a.every(i=>i.complete && i.naturalWidth>0 && i.alt.trim())'); assert page.locator('[data-claims]').count()==len(card['action'])+2+('failure' in card); count+=1
    if width==1280:
     if name in ('index','directory'):
      page.add_script_tag(path=str(a.axe.resolve())); ax=page.evaluate("async()=>axe.run({exclude:[['.catalog']]},{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}})")
     else: ax=run_axe(page,a.axe)
     violations=[x['id'] for x in ax['violations']]; incomplete=[x['id'] for x in ax['incomplete']]
     if violations: result['axe_violations'][name]=violations
     if incomplete: result['axe_incomplete'][name]=incomplete
   except Exception as e: result['failures'].append({'width':width,'page':name,'error':str(e)[:500]})
  result['visited'][str(width)]=count; ctx.close(); print('width',width,'cards',count,'failures',len(result['failures']),flush=True)
 b.close()
result['status']='PASS' if not (result['failures'] or result['errors'] or result['requests'] or result['axe_violations']) and all(result['visited'].get(str(w))==len(cards) for w in result['widths']) else 'FAIL'
a.report.write_text(json.dumps(result,indent=2)+'\n'); print('status',result['status'],flush=True); sys.exit(result['status']!='PASS')
