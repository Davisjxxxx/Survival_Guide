#!/usr/bin/env node
"use strict";
// Dependency-free, draft-only review builder. Run from any directory using Node 18+.
// Do not use to publish clinical guidance.
function validate(doc,reg){
  const errors=[],add=(ok,msg)=>{if(!ok)errors.push(msg);};
  const required=["id","conditions","title","recognition","role","resources","actions","pediatric","escalate","limits","sources","pathways","visualBrief"];
  const expectedPaths=["botanical","nutrition","animal","fungal_microbial","chemical_mineral","physical","environment","conventional","historical"];
  const same=(a,b)=>JSON.stringify([...a].sort())===JSON.stringify([...b].sort());
  const unique=a=>new Set(a).size===a.length;
  if(!doc||!reg||!Array.isArray(doc.cards)||!doc.sources||!Array.isArray(reg.conditions)||!Array.isArray(reg.pathways))throw Error("Malformed input");
  add(doc.status==="DRAFT_UNAPPROVED","Card data must remain draft");add(reg.status==="DRAFT_RESEARCH_QUEUE","Register status invalid");
  add(same(reg.pathways,expectedPaths)&&unique(reg.pathways),"Nine-pathway schema mismatch");
  const cardIds=doc.cards.map(c=>c.id), conditionIds=reg.conditions.map(c=>c.id);
  add(unique(cardIds),"Duplicate card IDs");add(unique(conditionIds),"Duplicate condition IDs");
  for(let i=1;i<=92;i++)add(conditionIds.includes("D"+String(i).padStart(2,"0")),"Missing prior condition D"+i);
  for(const [id,s] of Object.entries(doc.sources)){
    add(typeof s.title==="string"&&s.title.length>0,"Missing source title "+id);
    add(typeof s.url==="string"&&/^https:\/\/[a-z0-9.-]+\//i.test(s.url),"Source URL invalid "+id);
  }
  for(const c of doc.cards){
    add(/^MC\d{2,}$/.test(c.id),"Bad card ID "+c.id);
    for(const k of required)add(Array.isArray(c[k])?c[k].length>0:typeof c[k]==="string"&&c[k].trim().length>0,"Missing field "+c.id+"/"+k);
    for(const k of ["conditions","sources","pathways"])add(Array.isArray(c[k])&&unique(c[k]),"Invalid or duplicate references "+c.id+"/"+k);
    for(const id of c.conditions||[])add(conditionIds.includes(id),"Missing condition "+c.id+"/"+id);
    for(const id of c.sources||[])add(Boolean(doc.sources[id]),"Missing source "+c.id+"/"+id);
    for(const p of c.pathways||[])add(expectedPaths.includes(p),"Bad pathway "+c.id+"/"+p);
  }
  const slots=[];
  for(const c of reg.conditions){
    add(/^D\d{2,}$/.test(c.id)&&Boolean(c.title&&c.preliminaryScreen&&c.pediatricGate),"Missing condition metadata "+c.id);
    const expected=doc.cards.filter(x=>x.conditions.includes(c.id)).map(x=>x.id);
    add(Array.isArray(c.cardIds)&&same(c.cardIds||[],expected),"Stale condition-card map "+c.id);
    add(same(Object.keys(c.pathwaySlots||{}),expectedPaths),"Missing pathway slots "+c.id);
    for(const p of expectedPaths){
      const s=c.pathwaySlots?.[p];if(!s)continue;slots.push(s);
      const matching=doc.cards.filter(x=>x.conditions.includes(c.id)&&x.pathways.includes(p));
      const matches=matching.map(x=>x.id), sources=[...new Set(matching.flatMap(x=>x.sources))];
      add(Array.isArray(s.cardIds)&&same(s.cardIds||[],matches),"Stale pathway-card map "+c.id+"/"+p);
      add(Array.isArray(s.sourceIds)&&same(s.sourceIds||[],sources),"Stale pathway-source map "+c.id+"/"+p);
      add(s.status===(matches.length?"DRAFT_CARD_LINKED":"UNSEARCHED"),"Unjustified status "+c.id+"/"+p);
      add(s.reviewer===null&&s.disposition==="OPEN","Unexpected approval in draft "+c.id+"/"+p);
    }
  }
  if(errors.length)throw Error(errors.join("\n"));
  return {conditionGroups:reg.conditions.length,candidateCards:doc.cards.length,groupsWithCards:reg.conditions.filter(c=>c.cardIds.length).length,sourceRecords:Object.keys(doc.sources).length,pathwaySlots:slots.length,draftCardLinkedSlots:slots.filter(s=>s.status==="DRAFT_CARD_LINKED").length,unsearchedSlots:slots.filter(s=>s.status==="UNSEARCHED").length,qualifiedApprovals:0,visualAssetsAccepted:0,release:"BLOCKED — draft-only tooling; clinical, regional and visual review outstanding"};
}
function escapeHtml(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);}
function csv(rows){return rows.map(row=>row.map(x=>'"'+String(x??"").replaceAll('"','""')+'"').join(",")).join("\n")+"\n";}
function generate(doc,reg){
 const stats=validate(doc,reg), h=escapeHtml;
 const label={botanical:"Plants and botanical products",nutrition:"Food and nutrients",animal:"Animal-derived resources",fungal_microbial:"Fungi and microbes",chemical_mineral:"Chemical and mineral supplies",physical:"Physical methods",environment:"Environment and sanitation",conventional:"Medicine and equipment",historical:"Historical pharmaceutical reconstruction"};
 const fields=[["recognition","Recognize"],["role","Purpose"],["resources","Required resources"],["actions","Possible actions — review draft"],["pediatric","Children and infants"],["escalate","When to escalate"],["limits","Limits and exclusions"]];
 const sourceList=ids=>ids.map(id=>`<a href="#src-${h(id)}">${h(id)}</a>`).join(" · ");
 const cardIndex=doc.cards.map(c=>`<li><a href="#${h(c.id)}">${h(c.title)}</a><small>${h(c.recognition)}</small></li>`).join("\n");
 const conditionRows=reg.conditions.map(c=>`<tr class="condition-row"><th scope="row">${h(c.id)}</th><td>${h(c.title)}</td><td>${c.cardIds.length?c.cardIds.map(id=>`<a href="#${h(id)}">${h(id)}</a>`).join(", "):"Research queue only"}</td><td>${h(c.priority)}</td></tr>`).join("\n");
 const pathwayIndex=reg.pathways.map(p=>`<section><h3>${h(label[p])}</h3><p>${doc.cards.filter(c=>c.pathways.includes(p)).map(c=>`<a href="#${h(c.id)}">${h(c.title)}</a>`).join(" · ")||"Research queue only"}</p></section>`).join("\n");
 const cards=doc.cards.map(c=>`<article class="medical-card" id="${h(c.id)}"><p class="draft">REVIEW DRAFT • NOT FIELD APPROVED • ${h(c.id)}</p><h2>${h(c.title)}</h2><p class="meta">Condition IDs: ${h(c.conditions.join(", "))}</p>${fields.map(([key,title])=>`<section class="${key==="escalate"?"urgent":key==="pediatric"?"child":""}"><h3>${title}</h3><p>${h(c[key])}</p></section>`).join("")}<p class="meta">Evidence links: ${sourceList(c.sources)}. Individual claims require independent clinical signoff.</p><p class="meta">Visual production: pending; no illustration approved.</p></article>`).join("\n");
 const sources=Object.entries(doc.sources).map(([id,s])=>`<li id="src-${h(id)}"><strong>${h(id)} — ${h(s.title)}</strong><br><a href="${h(s.url)}">${h(s.url)}</a></li>`).join("\n");
 const html=`<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Survival Guide | Medical review draft</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#eee;color:#17212b;font:16px/1.55 system-ui,sans-serif}main{max-width:1050px;margin:auto;background:white;padding:clamp(16px,3vw,36px)}h1,h2,h3{line-height:1.2;color:#18324a}h1{font-size:2rem}h2{font-size:1.55rem}h3{font-size:1rem;margin-bottom:.35rem}p{margin:.45rem 0 1rem}a{color:#144b7d;overflow-wrap:anywhere}a:focus-visible,input:focus-visible{outline:3px solid #1764a3;outline-offset:3px}.warning{border:3px solid #a02323;padding:14px;background:#fff5f5;color:#541515}.draft{color:#8c1d1d;font-size:.85rem;font-weight:bold;letter-spacing:.05em}.meta,small{color:#495c6a;font-size:.9rem}small{display:block}nav{display:flex;flex-wrap:wrap;gap:1em;margin:1.2em 0}input{font:inherit;width:100%;padding:.6rem;border:1px solid #53616d;border-radius:.25rem}section{scroll-margin-top:1em}ul{padding-left:1.4em}li{margin:.35em 0}.medical-card{border-top:3px solid #18324a;padding:20px 0;margin:24px 0;scroll-margin-top:1em}.medical-card section{padding:0 .7em}.child{border-left:4px solid #557b9e}.urgent{border-left:4px solid #a02323}.urgent h3{color:#8c1d1d}.table-wrap{overflow-x:auto}table{width:100%;border-collapse:collapse;font-size:.9rem}th,td{text-align:left;padding:7px;border-bottom:1px solid #ced6dc;vertical-align:top}thead th{background:#eef2f5}#card-index ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(235px,1fr));column-gap:25px}#pathways section{border-top:1px solid #ddd}.sources-list li{margin-bottom:.75rem}[hidden]{display:none!important}@media print{body,main{background:white;padding:0;font-size:10.5pt}main{max-width:none}nav,.search-ui{display:none}article{break-before:page;break-inside:auto}article h2,article h3{break-after:avoid}a{color:inherit}article[hidden],tr[hidden]{display:revert!important}.warning{background:white}.medical-card{border:none}}
</style></head><body><main>
<header><p class="draft">EDITORIAL REVIEW • 2026-12-13 • NOT A FIELD MANUAL</p><h1>Essential medical continuity and pediatric survival medicine</h1><p>Upper Midwest survival encyclopedia — standalone candidate review, not approved guidance. ${stats.candidateCards} candidate cards cover ${stats.groupsWithCards} of ${stats.conditionGroups} condition groups. The rest of the inventory is a research queue.</p></header>
<div class="warning"><strong>Medical release blocked.</strong> This file is for editorial and qualified clinical review. In an actual emergency, activate emergency response or evacuation; do not delay definitive care to try an unverified remedy. This draft does not replace emergency training, individualized prescriptions or pediatric assessment.</div>
<nav aria-label="Review navigation"><a href="#card-index">Symptom / topic index</a><a href="#conditions">Condition index</a><a href="#pathways">Resource pathways</a><a href="#cards">Candidate cards</a><a href="#sources">Sources</a></nav>
<div class="search-ui"><label for="query"><strong>Filter candidate cards and condition index</strong></label><input id="query" type="search" placeholder="Example: fever, insulin, dehydration, lice" autocomplete="off"><p id="results" role="status" aria-live="polite">All entries visible.</p></div>
<section id="card-index"><h2>Symptom / topic index</h2><ul>${cardIndex}</ul></section>
<section id="conditions"><h2>Condition inventory</h2><p>Grouped research entries, not diagnoses or completed protocols. Linked cards are not clinical approvals.</p><div class="table-wrap"><table><thead><tr><th>ID</th><th>Condition group</th><th>Candidate cards</th><th>Draft priority</th></tr></thead><tbody>${conditionRows}</tbody></table></div></section>
<section id="pathways"><h2>Resource pathway index</h2><p>Links indicate preliminary consideration, not an independently proven pathway.</p>${pathwayIndex}</section>
<section id="cards"><h2>Candidate field cards</h2>${cards}</section>
<section id="sources"><h2>Evidence directory</h2><p>Source titles and URLs retained offline. External pages need connectivity. No source snapshot or claim-level independent signoff is implied.</p><ol class="sources-list">${sources}</ol></section>
<footer><p class="draft">END OF REVIEW DRAFT • DO NOT RELEASE FOR FIELD USE</p></footer>
</main><script>
(function(){const q=document.getElementById("query"),out=document.getElementById("results");const articles=Array.from(document.querySelectorAll(".medical-card"));const rows=Array.from(document.querySelectorAll(".condition-row"));q.addEventListener("input",function(){const term=q.value.trim().toLowerCase();for(const e of articles.concat(rows)){e.hidden=Boolean(term)&&!e.textContent.toLowerCase().includes(term);}out.textContent=articles.filter(e=>!e.hidden).length+" candidate cards; "+rows.filter(e=>!e.hidden).length+" condition groups visible.";});document.addEventListener("click",function(event){const a=event.target.closest("a[href^='#']");if(a&&q.value){q.value="";q.dispatchEvent(new Event("input"));}});})();
</script></body></html>\n`;
 const markdown=`# Essential medical continuity and pediatric survival medicine\n\n**REVIEW DRAFT — NOT FIELD APPROVED.** ${stats.candidateCards} candidate field cards; ${stats.groupsWithCards}/${stats.conditionGroups} condition groups linked. All clinical, botanical and visual approval gates remain open. This manuscript is generated from \`candidate_cards.json\` and \`condition_pathway_register.json\`. Edit those sources, not the generated manuscript.\n\n## Topic index\n\n${doc.cards.map(c=>`- ${c.id} — [${c.title}](#${c.id.toLowerCase()})`).join("\n")}\n\n${doc.cards.map(c=>`## ${c.id}\n\n**${c.title}**\n\n**REVIEW DRAFT — NOT FIELD APPROVED** | Conditions: ${c.conditions.join(", ")}\n\n${fields.map(([k,l])=>`**${l}:** ${c[k]}`).join("\n\n")}\n\nEvidence: ${c.sources.map(id=>`[${id}](${doc.sources[id].url})`).join(", ")}. Visual and qualified clinical review pending.\n`).join("\n---\n\n")}\n`;
 const visual=csv([["visual_id","card_id","title","brief","required_origin","asset_path","source_license","qa_status","clinical_review","botanical_review","release"],...doc.cards.map(c=>["MED-V-"+c.id,c.id,c.title,c.visualBrief,"Verified photo or explicitly labeled reviewed training model/illustration; actual clinical images must be authentic; botanical ID requires verified photographs","","","PENDING","PENDING","REVIEW_IF_APPLICABLE","BLOCKED"])]);
 const queue=csv([["condition_id","condition","priority","pathway","status","linked_cards","source_ids","reviewer","disposition"],...reg.conditions.flatMap(c=>reg.pathways.map(p=>[c.id,c.title,c.priority,p,c.pathwaySlots[p].status,c.pathwaySlots[p].cardIds.join(";"),c.pathwaySlots[p].sourceIds.join(";"),c.pathwaySlots[p].reviewer,c.pathwaySlots[p].disposition]))]);
 return {"medical_review.html":html,"medical_review.md":markdown,"visual_production_register.csv":visual,"pathway_review_queue.csv":queue,"validation_report.json":JSON.stringify({...stats,structuralValidation:"PASS",buildMode:"DRAFT",note:"Structural validation is not clinical validation. No field release allowed."},null,2)+"\n"};
}
function runSelfTests(doc,reg){
 const clone=x=>JSON.parse(JSON.stringify(x));
 const cases=[];
 function mustReject(name,mutate){const d=clone(doc),r=clone(reg);mutate(d,r);let rejected=false;try{validate(d,r);}catch(e){rejected=true;}if(!rejected)throw Error("Negative test failed: "+name);cases.push(name);}
 validate(doc,reg);cases.push("valid input");
 mustReject("duplicate card",(d,r)=>d.cards.push(d.cards[0]));
 mustReject("missing pediatric guard",(d,r)=>delete d.cards[0].pediatric);
 mustReject("missing evidence reference",(d,r)=>d.cards[0].sources.push("NONEXISTENT"));
 mustReject("missing legacy condition",(d,r)=>r.conditions.splice(0,1));
 mustReject("stale condition map",(d,r)=>r.conditions[0].cardIds=[]);
 mustReject("missing pathway slot",(d,r)=>delete r.conditions[0].pathwaySlots.botanical);
 mustReject("unjustified approval",(d,r)=>{r.conditions[0].pathwaySlots.botanical.reviewer="unverified";r.conditions[0].pathwaySlots.botanical.disposition="APPROVED";});
 mustReject("invalid pathway",(d,r)=>d.cards[0].pathways.push("unknown"));
 mustReject("invalid source URL",(d,r)=>d.sources[d.cards[0].sources[0]].url="javascript:alert(1)");
 if(escapeHtml("<img src=x onerror=alert(1)>")!=="&lt;img src=x onerror=alert(1)&gt;")throw Error("HTML escaping failed");
 cases.push("HTML escaping");
 const a=generate(doc,reg),b=generate(doc,reg);
 if(JSON.stringify(a)!==JSON.stringify(b))throw Error("Non-deterministic output");
 cases.push("deterministic rebuild");
 if(!a["medical_review.html"].includes("NOT FIELD APPROVED")||!a["medical_review.html"].includes("Medical release blocked."))throw Error("Missing draft gate");
 cases.push("visible draft warning");
 for(const c of doc.cards)if(!a["medical_review.html"].includes('id="'+c.id+'"'))throw Error("Missing HTML card anchor "+c.id);
 cases.push("all card anchors present");
 for(const c of doc.cards){if(!a["medical_review.md"].includes("](#"+c.id.toLowerCase()+")")||!a["medical_review.md"].includes("\n## "+c.id+"\n"))throw Error("Missing Markdown navigation target "+c.id);}
 cases.push("all Markdown card targets present");
 return cases;
}
const fs=require("node:fs"),path=require("node:path");
const args=process.argv.slice(2);
if(args.some(a=>!["--check","--test"].includes(a))){console.error("Unsupported option. This builder does not publish clinical releases.");process.exit(2);}
const read=p=>JSON.parse(fs.readFileSync(path.join(__dirname,p),"utf8"));
try{
  const d=read("candidate_cards.json"),r=read("condition_pathway_register.json");
  const tests=runSelfTests(d,r),files=generate(d,r),out=path.join(__dirname,"review");
  if(args.includes("--test")){console.log(JSON.stringify({passed:tests.length,tests,stats:validate(d,r)},null,2));}
  else if(args.includes("--check")){for(const [name,content] of Object.entries(files))if(fs.readFileSync(path.join(out,name),"utf8")!==content)throw Error("Generated output differs: "+name);console.log("PASS: "+tests.length+" self-tests and all "+Object.keys(files).length+" generated outputs match.");}
  else{fs.mkdirSync(out,{recursive:true});for(const [name,content] of Object.entries(files))fs.writeFileSync(path.join(out,name),content,"utf8");console.log(JSON.stringify({passed:tests.length,stats:validate(d,r),output:out},null,2));}
}catch(error){console.error(String(error));process.exit(1);}
