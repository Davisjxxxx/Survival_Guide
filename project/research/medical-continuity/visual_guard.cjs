"use strict";
// Draft-only guard. Production admission additionally requires the repository's visual and qualified technical gates.
// This does not authenticate a human reviewer, inspect an image, or grant publication authority.
function validateVisualPlan(doc,atlas,plan){
 const errors=[],check=(ok,msg)=>{if(!ok)errors.push(msg);},same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const classes=["CLINICAL_FINDING","SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE","RESOURCE_OR_SETUP","TECHNICAL_RELATIONSHIP"];
 check(plan?.version==="1.0.0"&&plan?.state==="DRAFT_BLOCKED","Missing or invalid blocked visual plan");
 check(plan?.standard==="project/publication/LIFE_SAFETY_VISUAL_STANDARD.md","Visual standard reference missing");
 check(plan?.authority==="OD-2026-12-13-MED-VIS","Owner authority mismatch");
 check(Array.isArray(plan?.units),"No visual coverage register");
 if(!Array.isArray(plan?.units))throw Error(errors.join("\n"));
 check(same(Object.keys(plan.classRules||{}).sort(),classes.slice().sort()),"Visual class definitions missing or changed");
 const expected=new Map([...doc.cards.map(c=>[c.id,{kind:"card",title:c.title,sourceIds:c.sources,canonicalBrief:c.visualBrief,context:c.resourceScreen}]),...atlas.resources.map(r=>[r.id,{kind:"resource",title:r.resource,sourceIds:r.sourceIds,canonicalBrief:r.visualRequirements,context:{availability:r.availability,evidenceBoundary:r.evidenceBoundary,safetyAndExclusions:r.safetyAndExclusions}}])]);
 check(expected.size===doc.cards.length+atlas.resources.length,"Duplicate canonical IDs");
 const ids=plan.units.map(u=>u.id);
 check(new Set(ids).size===ids.length,"Duplicate visual coverage unit");
 check(same([...ids].sort(),[...expected.keys()].sort()),"Missing or unexpected coverage units");
 for(const u of plan.units){
  const e=expected.get(u.id);if(!e)continue;
  for(const k of ["kind","title","sourceIds","canonicalBrief","context"])check(same(u[k],e[k]),"Stale visual contract "+u.id+"/"+k);
  check(Array.isArray(u.classes)&&u.classes.length>0&&new Set(u.classes).size===u.classes.length&&u.classes.every(k=>classes.includes(k)),"Invalid visual class "+u.id);
  check(typeof u.acceptanceFocus==="string"&&u.acceptanceFocus.trim().length>0,"Missing visual acceptance requirements "+u.id);
  check(u.state==="BLOCKED_NO_APPROVED_ASSET"&&u.scenePlanStatus==="NEEDS_SCENE_LEVEL_CLAIM_AND_REFERENCE_REVIEW","Unjustified visual production readiness "+u.id);
  check(Array.isArray(u.assets)&&u.assets.length===0&&u.clinicalApproval===null&&u.ownerApproval===null,"Unverified asset or approval in draft "+u.id);
 }
 const requiredClasses={
 MC01:["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],MC05:["MEASUREMENT_AND_DEVICE"],MC07:["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],MC12:["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],MC13:["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],MC15:["CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE"],MC29:["CLINICAL_FINDING","CRITICAL_PROCEDURE"],MC36:["CRITICAL_PROCEDURE"],MC49:["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],MC55:["CRITICAL_PROCEDURE"],MC61:["CRITICAL_PROCEDURE"],MC65:["CRITICAL_PROCEDURE"],MC66:["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],MC101:["CRITICAL_PROCEDURE"],MC104:["CRITICAL_PROCEDURE"],R07:["SPECIMEN_IDENTIFICATION"],R09:["SPECIMEN_IDENTIFICATION"],R20:["SPECIMEN_IDENTIFICATION"],R21:["SPECIMEN_IDENTIFICATION"],R23:["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],R26:["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"]};
 for(const [id,needed] of Object.entries(requiredClasses)){const u=plan.units.find(x=>x.id===id);check(Boolean(u)&&needed.every(x=>u.classes?.includes(x)),"Unsafe visual class downgrade "+id);}
 if(errors.length)throw Error(errors.join("\n"));
 return {coverageUnits:plan.units.length,cardUnits:doc.cards.length,resourceUnits:atlas.resources.length,blockedUnits:plan.units.length,approvedAssets:0,release:"BLOCKED"};
}
function rejectDraftMedia(files){
 const html=files["medical_review.html"],md=files["medical_review.md"];
 if(typeof html!=="string"||typeof md!=="string")throw Error("Draft reader missing");
 // The current reader is text-only. No media, CSS URL, embedded content or script-created image placeholders.
 if(/<(?:img|picture|source|svg|canvas|video|audio|object|embed|iframe|image|applet)\b/i.test(html)||/\b(?:src|srcset|poster)\s*=/i.test(html)||/(?:url\s*\(|@import\b|image-set\s*\(|data\s*:\s*image\/)/i.test(html)||/\b(?:createElementNS|new\s+Image|insertAdjacentHTML|innerHTML|document\.write)\b|createElement\s*\(\s*["'](?:img|svg|picture|canvas)["']/i.test(html))throw Error("Media prohibited in text-only medical review build");
 if(/!\s*\[[^\]]*\]\s*[\[(]|<(?:img|picture|svg|canvas|video|object|embed|iframe|image)\b|data\s*:\s*image\//i.test(md))throw Error("Image or embedded placeholder prohibited in draft manuscript");
 return true;
}
function visualGuardTests(doc,atlas,plan,files){
 const clone=x=>JSON.parse(JSON.stringify(x)),tests=[];
 function reject(name,mutate,mode="plan"){const p=clone(plan),d=clone(doc),a=clone(atlas),f=clone(files);mutate(p,d,a,f);let bad=false;try{mode==="media"?rejectDraftMedia(f):validateVisualPlan(d,a,p);}catch(e){bad=true;}if(!bad)throw Error("Negative test failed: "+name);tests.push(name);}
 validateVisualPlan(doc,atlas,plan);tests.push("all coverage units blocked and bound to canonical data");
 reject("missing card visual unit",p=>p.units.shift());
 reject("missing atlas visual unit",p=>p.units.pop());
 reject("duplicate visual unit",p=>p.units.push(p.units[0]));
 reject("stale visual brief",(p,d)=>d.cards[0].visualBrief+=" altered");
 reject("stale medical source binding",(p,d)=>d.cards[0].sources.push("NEW"));
 reject("stale resource safety boundary",(p,d,a)=>a.resources[0].safetyAndExclusions+=" altered");
 reject("clinical class downgrade",p=>p.units.find(x=>x.id==="MC29").classes=["RESOURCE_OR_SETUP"]);
 reject("botanical class downgrade",p=>p.units.find(x=>x.id==="R07").classes=["RESOURCE_OR_SETUP"]);
 reject("pediatric procedure class downgrade",p=>p.units.find(x=>x.id==="MC55").classes=["RESOURCE_OR_SETUP"]);
 reject("unknown mock class",p=>p.units[0].classes=["MOCK"]);
 reject("invalid empty objective",p=>p.units[0].acceptanceFocus="");
 reject("fabricated candidate",p=>p.units[0].assets=[{path:"mock.png",state:"PASS"}]);
 reject("fabricated approval",p=>p.units[0].clinicalApproval={status:"APPROVED"});
 reject("fabricated owner approval",p=>p.units[0].ownerApproval="APPROVED");
 reject("unauthorized scene readiness",p=>p.units[0].scenePlanStatus="READY");
 reject("unauthorized release state",p=>p.state="RELEASED");
 rejectDraftMedia(files);tests.push("text-only review media check");
 reject("external stock image",(p,d,a,f)=>f["medical_review.html"]+='<img src="https://example.invalid/stock.jpg">',"media");
 reject("inline SVG stand-in",(p,d,a,f)=>f["medical_review.html"]+="<svg></svg>","media");
 reject("canvas stand-in",(p,d,a,f)=>f["medical_review.html"]+="<canvas></canvas>","media");
 reject("CSS background image",(p,d,a,f)=>f["medical_review.html"]+='<style>body{background:url("mock.png")}</style>',"media");
 reject("dynamic image insertion",(p,d,a,f)=>f["medical_review.html"]+='<script>document.createElement("img")</script>',"media");
 reject("Markdown image stand-in",(p,d,a,f)=>f["medical_review.md"]+="\n![placeholder](mock.png)","media");
 reject("HTML image in Markdown",(p,d,a,f)=>f["medical_review.md"]+='<img src="mock.png">',"media");
 return tests;
}
module.exports={validateVisualPlan,rejectDraftMedia,visualGuardTests};
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path");
 try{
  if(process.argv.slice(2).some(a=>a!=="--check"))throw Error("Draft-only visual guard; release is not supported");
  const read=n=>fs.readFileSync(path.join(__dirname,n),"utf8");
  const doc=JSON.parse(read("candidate_cards.json")),atlas=JSON.parse(read("resource_atlas.json")),plan=JSON.parse(read("life_safety_visual_plan.json"));
  const files={"medical_review.html":read("review/medical_review.html"),"medical_review.md":read("review/medical_review.md")};
  const tests=visualGuardTests(doc,atlas,plan,files);
  console.log(JSON.stringify({testsPassed:tests.length,tests,report:validateVisualPlan(doc,atlas,plan)},null,2));
 }catch(e){console.error(String(e));process.exit(1);}
}
