const test = require('node:test');
const assert = require('node:assert/strict');
const view = require('./override-review.js');
function model() {
  return {format:'ruralscan.override-review.v2',revision:'a'.repeat(40),activate:false,runtime_integration:'not_established_by_candidate',source_status:{},scientific_acceptance:'pending',examples:[{id:'mangrove-partial-unit',candidate_id:'shared',inputs:{},result:{state:'partial_unit',score:0,area_ha:null,area_lower_ha:0,area_upper_ha:100}}],records:[{sha256:'b'.repeat(64),curves:[],candidate:{id:'shared',format:'ruralscan.t4-profile-candidate.v1',status:'pending',activate:false,evidence_refs:[{url:'javascript:alert(1)',citation:'<script>unsafe</script>',locator:'page 1'}],justification:{rationale:'<img src=x onerror=alert(1)>'},profile:{type:'precomputed_unit_index',scope:[{nbs_id:'one',family_id:'first',subpractice_ids:[]},{nbs_id:'two',family_id:'second',subpractice_ids:[]}],inputs:{},score_input:'native',area_input:'restorable_km2',area_to_hectares:100,area_policy:'bounds'}}}]};
}
test('scope filters match one declared scope without duplicating multi-practice rules',()=>{
  const m=view.validate(model());
  assert.equal(view.select(m).length,1);
  assert.equal(view.select(m,'two','second').length,1);
  assert.equal(view.select(m,'one','second').length,0);
  assert.equal(view.select(m,'','','missing').length,0);
});
test('active, accepted, duplicate and unsupported candidates fail closed',()=>{
  for (const mutate of [m=>m.activate=true,m=>m.runtime_integration='implemented',m=>m.records[0].candidate.status='accepted',m=>m.records[0].candidate.activate=true,m=>m.records.push(m.records[0]),m=>m.records[0].candidate.profile.type='new_kind']) {
    const m=model(); mutate(m); assert.throws(()=>view.validate(m));
  }
});
test('missing point estimate remains unknown while true zero remains zero',()=>{
  const m=model(), html=view.renderCard(m.records[0],m);
  assert.match(html,/<td>0<\/td><td>Unknown \/ not assigned<\/td><td>0<\/td><td>100<\/td>/);
  assert.match(html,/No · inactive candidate/);
  assert.match(html,/Source admission is separate from finding Keep/);
  assert.doesNotMatch(html,/<button|<form/);
});
test('source text is escaped and unsafe source URLs cannot become links',()=>{
  const m=model(), html=view.renderCard(m.records[0],m);
  assert.match(html,/&lt;script&gt;unsafe/);
  assert.doesNotMatch(html,/<img|<script|href="javascript:/);
  assert.equal(view.safeUrl('javascript:alert(1)'),'');
  assert.equal(view.safeUrl('https://example.org/paper'),'https://example.org/paper');
});
test('candidate deep links retain the complete identifier and minimum nesting',()=>{
  assert.equal(view.routeId('#overrides/shared'),'shared');
  assert.equal(view.routeId('#evidence'),'');
  assert.equal(view.expression({kind:'minimum',children:[{kind:'logistic',input:'aridity'},{kind:'minimum',children:[{kind:'logistic',input:'thermal_mean'},{kind:'logistic',input:'thermal_days'}]}]}),'minimum(aridity support, minimum(thermal mean support, thermal days support))');
});
test('show-all resets filters even when the URL already names the catalogue',async()=>{
  const fs=require('node:fs'),vm=require('node:vm');
  const nodes={};
  const element=()=>({value:'',listeners:{},addEventListener(event,fn){this.listeners[event]=fn;},set innerHTML(value){this.html=value;this.value='';},get innerHTML(){return this.html;}});
  for(const key of ['[data-practice]','[data-family]','[data-count]','[data-cards]','[data-reset]'])nodes[key]=element();
  const root={dataset:{source:'data/t4-overrides.json'},querySelector:key=>nodes[key],closest:()=>({dataset:{captionScope:'3.11'},querySelectorAll:()=>[]}),querySelectorAll:()=>[]};
  const context={URL,module:{exports:{}},location:{hash:'#overrides'},history:{replaceState(a,b,h){context.location.hash=h;}},fetch:async()=>({ok:true,json:async()=>model()}),document:{baseURI:'https://example.org/',readyState:'complete',querySelectorAll:()=>[root]},window:{addEventListener(){}}};
  vm.runInNewContext(fs.readFileSync(require.resolve('./override-review.js'),'utf8'),context);
  await new Promise(resolve=>setImmediate(resolve));
  nodes['[data-practice]'].value='one';nodes['[data-family]'].value='second';
  nodes['[data-family]'].listeners.change();
  assert.match(nodes['[data-count]'].textContent,/^0 typed candidates/);
  nodes['[data-reset]'].listeners.click({preventDefault(){}});
  assert.equal(nodes['[data-practice]'].value,'');assert.equal(nodes['[data-family]'].value,'');
  assert.match(nodes['[data-count]'].textContent,/^1 typed candidates/);
  assert.equal(context.location.hash,'#overrides');
});
test('exact equations use supplied anchors and keep the log zero boundary separate',()=>{
  assert.equal(view.formula({kind:'logistic',x20:3,x80:10}),'support(x) = 1 / (1 + exp(−2 ln(4) × ((x − 3) / (10 − 3) − 1/2)))');
  assert.match(view.formula({kind:'log_logistic',x20:0.03,x80:0.2}),/ln\(0.03\).*ln\(0.2\)/);
  assert.match(view.formula({kind:'log_logistic',x20:0.1,x80:0.7}),/ln\(0.1\).*ln\(0.7\)/);
});
test('register observation supersedes old admission wording without implying finding Keep',()=>{
  const m=model();
  m.source_status.paper={registered:true,extraction_status:'pending',finding_count:0,review_states:{}};
  const html=view.sourceState({source_id:'paper',admission_status:'source_admission_pending'},m);
  assert.match(html,/Source ID registered/);
  assert.match(html,/no finding Keep can be inferred/);
  assert.doesNotMatch(html,/source_admission_pending/);
  assert.match(view.sourceState({source_id:'missing'},m),/status unavailable/);
});

test('forest worksheets remain non-executable and moisture has no numerical curve',()=>{
  const cp=require('node:child_process');
  const raw=cp.execFileSync(process.env.PYTHON || 'python3',['-c','import json,forest_review; print(json.dumps(forest_review.payload()))'],{cwd:__dirname,encoding:'utf8'});
  const m=model();m.review_worksheets=JSON.parse(raw);view.validate(m);
  assert.equal(view.selectWorksheets(m,'forest_restoration').length,3);
  assert.equal(view.selectWorksheets(m,'','','forest_restoration').length,3);
  assert.equal(view.selectWorksheets(m,'other').length,0);
  assert.equal(view.select(m,'forest_restoration').length,0);
  for(const r of m.review_worksheets.records){
    const html=view.worksheetCard(r,m);
    assert.match(html,/Not active · non-executable worksheet/);
    assert.match(html,/Replacements<\/dt><dd>None/);
    assert.doesNotMatch(html,/<button|<form/);
    if(r.review_kind==='cold_component'){
      assert.match(html,/Cold component only/);assert.equal((html.match(/<svg /g)||[]).length,2);
      for(const curve of r.curves){for(const [x,y] of [[curve.x20,.2],[curve.x80,.8]]) assert.ok(Math.abs(curve.points.find(p=>p[0]===x)[1]-y)<1e-12);}
    }else assert.doesNotMatch(html,/<svg /);
    if(r.review_kind==='independent_ecosystem_gate')assert.match(html,/Planting no-conversion principle already adopted; preserved/);
  }
  for(const mutate of [w=>w.records[0].activate=true,w=>w.records[0].status='accepted',w=>w.records[1].relationship.score=1,w=>w.records[1].curves=[{}],w=>w.records[0].replaces=['old']]){
    const bad=structuredClone(m);mutate(bad.review_worksheets);assert.throws(()=>view.validate(bad));
  }
});
