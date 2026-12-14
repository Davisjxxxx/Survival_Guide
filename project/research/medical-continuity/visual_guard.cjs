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
  const c=u.kind==="card"?doc.cards.find(x=>x.id===u.id):atlas.resources.find(x=>x.id===u.id);
  if(c){const snapshot=u.kind==="card"?Object.fromEntries(["recognition","role","resources","actions","pediatric","escalate","limits"].map(k=>[k,c[k]])):{pathways:c.pathways,regionalPracticality:c.regionalPracticality,cardIds:c.cardIds};check(same(u.claimSnapshot,snapshot),"Stale life-safety claim snapshot "+u.id);}
  else check(false,"Missing claim source "+u.id);
  check(Array.isArray(u.classes)&&u.classes.length>0&&new Set(u.classes).size===u.classes.length&&u.classes.every(k=>classes.includes(k)),"Invalid visual class "+u.id);
  check(typeof u.acceptanceFocus==="string"&&u.acceptanceFocus.trim().length>0,"Missing visual acceptance requirements "+u.id);
  check(u.state==="BLOCKED_NO_APPROVED_ASSET"&&u.scenePlanStatus==="NEEDS_SCENE_LEVEL_CLAIM_AND_REFERENCE_REVIEW","Unjustified visual production readiness "+u.id);
  check(Array.isArray(u.assets)&&u.assets.length===0&&u.clinicalApproval===null&&u.ownerApproval===null,"Unverified asset or approval in draft "+u.id);
 }
 const legacyRequiredClasses={
 MC01:["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],MC05:["MEASUREMENT_AND_DEVICE"],MC07:["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],MC12:["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],MC13:["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],MC15:["CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE"],MC29:["CLINICAL_FINDING","CRITICAL_PROCEDURE"],MC36:["CRITICAL_PROCEDURE"],MC49:["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],MC55:["CRITICAL_PROCEDURE"],MC61:["CRITICAL_PROCEDURE"],MC65:["CRITICAL_PROCEDURE"],MC66:["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],MC101:["CRITICAL_PROCEDURE"],MC104:["CRITICAL_PROCEDURE"],R07:["SPECIMEN_IDENTIFICATION"],R09:["SPECIMEN_IDENTIFICATION"],R20:["SPECIMEN_IDENTIFICATION"],R21:["SPECIMEN_IDENTIFICATION"],R23:["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],R26:["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"]};
 const requiredClasses={"MC01":["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],"MC02":["CLINICAL_FINDING","CRITICAL_PROCEDURE"],"MC03":["RESOURCE_OR_SETUP","CRITICAL_PROCEDURE"],"MC04":["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],"MC05":["MEASUREMENT_AND_DEVICE"],"MC06":["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],"MC07":["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],"MC08":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"MC09":["MEASUREMENT_AND_DEVICE","SPECIMEN_IDENTIFICATION"],"MC10":["CRITICAL_PROCEDURE"],"MC11":["CRITICAL_PROCEDURE"],"MC12":["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],"MC13":["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],"MC14":["CRITICAL_PROCEDURE"],"MC15":["CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE"],"MC16":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC17":["RESOURCE_OR_SETUP","CRITICAL_PROCEDURE"],"MC18":["CRITICAL_PROCEDURE"],"MC19":["CRITICAL_PROCEDURE"],"MC20":["CRITICAL_PROCEDURE"],"MC21":["RESOURCE_OR_SETUP"],"MC22":["CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE"],"MC23":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC24":["RESOURCE_OR_SETUP"],"MC25":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC26":["CRITICAL_PROCEDURE"],"MC27":["RESOURCE_OR_SETUP","CLINICAL_FINDING"],"MC28":["CRITICAL_PROCEDURE"],"MC29":["CLINICAL_FINDING","CRITICAL_PROCEDURE"],"MC30":["CLINICAL_FINDING","CRITICAL_PROCEDURE"],"MC31":["CRITICAL_PROCEDURE"],"MC32":["RESOURCE_OR_SETUP","CLINICAL_FINDING"],"MC33":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"MC34":["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"],"MC35":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"MC36":["CRITICAL_PROCEDURE"],"MC37":["RESOURCE_OR_SETUP"],"MC38":["RESOURCE_OR_SETUP"],"MC39":["RESOURCE_OR_SETUP"],"MC40":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC41":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC42":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"MC43":["RESOURCE_OR_SETUP","CLINICAL_FINDING"],"MC44":["RESOURCE_OR_SETUP","CLINICAL_FINDING"],"MC45":["RESOURCE_OR_SETUP"],"MC46":["CRITICAL_PROCEDURE"],"MC47":["CRITICAL_PROCEDURE"],"MC48":["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],"MC49":["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],"MC50":["CLINICAL_FINDING","MEASUREMENT_AND_DEVICE"],"MC51":["CRITICAL_PROCEDURE"],"MC52":["RESOURCE_OR_SETUP"],"MC53":["RESOURCE_OR_SETUP","CLINICAL_FINDING"],"MC54":["CRITICAL_PROCEDURE","CLINICAL_FINDING"],"MC55":["CRITICAL_PROCEDURE"],"MC56":["CRITICAL_PROCEDURE"],"MC57":["CLINICAL_FINDING","CRITICAL_PROCEDURE"],"MC58":["TECHNICAL_RELATIONSHIP"],"MC59":["MEASUREMENT_AND_DEVICE"],"MC60":["CRITICAL_PROCEDURE","CLINICAL_FINDING"],"MC61":["CRITICAL_PROCEDURE"],"MC62":["CRITICAL_PROCEDURE","TECHNICAL_RELATIONSHIP"],"MC63":["MEASUREMENT_AND_DEVICE"],"MC64":["MEASUREMENT_AND_DEVICE"],"MC65":["CRITICAL_PROCEDURE"],"MC66":["SPECIMEN_IDENTIFICATION","CRITICAL_PROCEDURE"],"MC67":["MEASUREMENT_AND_DEVICE","RESOURCE_OR_SETUP"],"MC68":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"MC69":["RESOURCE_OR_SETUP","CRITICAL_PROCEDURE"],"MC70":["CLINICAL_FINDING","RESOURCE_OR_SETUP"],"MC71":["RESOURCE_OR_SETUP"],"MC72":["RESOURCE_OR_SETUP"],"MC73":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"MC74":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC75":["MEASUREMENT_AND_DEVICE"],"MC76":["MEASUREMENT_AND_DEVICE","CRITICAL_PROCEDURE"],"MC77":["CRITICAL_PROCEDURE"],"MC78":["CRITICAL_PROCEDURE"],"MC79":["CRITICAL_PROCEDURE"],"MC80":["RESOURCE_OR_SETUP"],"MC81":["MEASUREMENT_AND_DEVICE"],"MC82":["MEASUREMENT_AND_DEVICE"],"MC83":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC84":["RESOURCE_OR_SETUP"],"MC85":["CRITICAL_PROCEDURE"],"MC86":["CRITICAL_PROCEDURE"],"MC87":["RESOURCE_OR_SETUP"],"MC88":["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],"MC89":["RESOURCE_OR_SETUP"],"MC90":["RESOURCE_OR_SETUP"],"MC91":["RESOURCE_OR_SETUP"],"MC92":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC93":["CRITICAL_PROCEDURE"],"MC94":["RESOURCE_OR_SETUP"],"MC95":["TECHNICAL_RELATIONSHIP"],"MC96":["CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE"],"MC97":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"MC98":["CRITICAL_PROCEDURE"],"MC99":["RESOURCE_OR_SETUP"],"MC100":["MEASUREMENT_AND_DEVICE","RESOURCE_OR_SETUP"],"MC101":["CRITICAL_PROCEDURE"],"MC102":["RESOURCE_OR_SETUP"],"MC103":["MEASUREMENT_AND_DEVICE"],"MC104":["CRITICAL_PROCEDURE"],"MC105":["CRITICAL_PROCEDURE"],"MC106":["MEASUREMENT_AND_DEVICE","RESOURCE_OR_SETUP"],"MC107":["MEASUREMENT_AND_DEVICE"],"MC108":["MEASUREMENT_AND_DEVICE"],"MC109":["MEASUREMENT_AND_DEVICE"],"MC110":["RESOURCE_OR_SETUP","CRITICAL_PROCEDURE"],"R01":["CRITICAL_PROCEDURE"],"R02":["MEASUREMENT_AND_DEVICE"],"R03":["RESOURCE_OR_SETUP"],"R04":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"R05":["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"],"R06":["SPECIMEN_IDENTIFICATION","RESOURCE_OR_SETUP"],"R07":["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"],"R08":["RESOURCE_OR_SETUP"],"R09":["SPECIMEN_IDENTIFICATION"],"R10":["RESOURCE_OR_SETUP"],"R11":["RESOURCE_OR_SETUP"],"R12":["RESOURCE_OR_SETUP","SPECIMEN_IDENTIFICATION"],"R13":["RESOURCE_OR_SETUP"],"R14":["MEASUREMENT_AND_DEVICE"],"R15":["CRITICAL_PROCEDURE","MEASUREMENT_AND_DEVICE"],"R16":["CRITICAL_PROCEDURE"],"R17":["CRITICAL_PROCEDURE"],"R18":["CRITICAL_PROCEDURE"],"R19":["CRITICAL_PROCEDURE"],"R20":["SPECIMEN_IDENTIFICATION"],"R21":["SPECIMEN_IDENTIFICATION"],"R22":["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"],"R23":["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],"R24":["MEASUREMENT_AND_DEVICE","TECHNICAL_RELATIONSHIP"],"R25":["TECHNICAL_RELATIONSHIP"],"R26":["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"],"R27":["TECHNICAL_RELATIONSHIP","MEASUREMENT_AND_DEVICE"],"R28":["MEASUREMENT_AND_DEVICE"],"R29":["RESOURCE_OR_SETUP","MEASUREMENT_AND_DEVICE"],"R30":["CRITICAL_PROCEDURE"],"R31":["MEASUREMENT_AND_DEVICE"],"R32":["MEASUREMENT_AND_DEVICE"],"R33":["MEASUREMENT_AND_DEVICE"],"R34":["SPECIMEN_IDENTIFICATION","MEASUREMENT_AND_DEVICE"]};
 for(const [id,needed] of Object.entries(legacyRequiredClasses))check(needed.every(k=>requiredClasses[id]?.includes(k)),"Internal mandatory class regression "+id);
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
 reject("stale clinical action claim",(p,d)=>d.cards[0].actions+=" altered");
 reject("stale pediatric restriction",(p,d)=>d.cards[0].pediatric+=" altered");
 reject("stale atlas availability description",(p,d,a)=>a.resources[0].regionalPracticality+=" altered");
 reject("stale atlas condition link",(p,d,a)=>a.resources[0].cardIds=[]);
 reject("stale resource safety boundary",(p,d,a)=>a.resources[0].safetyAndExclusions+=" altered");
 reject("clinical class downgrade",p=>p.units.find(x=>x.id==="MC29").classes=["RESOURCE_OR_SETUP"]);
 reject("botanical class downgrade",p=>p.units.find(x=>x.id==="R07").classes=["RESOURCE_OR_SETUP"]);
 reject("pediatric procedure class downgrade",p=>p.units.find(x=>x.id==="MC55").classes=["RESOURCE_OR_SETUP"]);
 reject("unknown mock class",p=>p.units[0].classes=["MOCK"]);
 reject("other critical procedure class downgrade",p=>p.units.find(x=>x.id==="MC20").classes=["RESOURCE_OR_SETUP"]);
 reject("other resource class downgrade",p=>p.units.find(x=>x.id==="R19").classes=["RESOURCE_OR_SETUP"]);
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
