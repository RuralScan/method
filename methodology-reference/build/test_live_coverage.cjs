const assert = require('node:assert/strict');
const {fromQueue,counts} = require('./live-coverage.js');
const mk = () => ({registers:{SRC_source_register:[{source_id:'s',citation:'Shared source'}],EV_evidence_register:[
  {evidence_id:'a',source_id:'s',nbs_id:'p',use_role:'structural_suitability'},
  {evidence_id:'b',source_id:'s',nbs_id:'p',use_role:'nbs_effect'},
  {evidence_id:'c',source_id:'s',nbs_id:'p',use_role:'nbs_effect'},
  {evidence_id:'d',source_id:'s',nbs_id:'p',use_role:'nbs_effect'}]},membership:{T3:['b'],T6:['b']},evidence_hierarchy:{nodes:{p:{level:'practice',label:'Practice',nbs_id:'p'}},findings:Object.fromEntries(['reviewed_kept','pending','held','rejected'].map((review_status,i)=>['abcd'[i],{node:'p',review_status}])),coverage:{p:{direct_evidence_ids:['a','b'],descendant_evidence_ids:['b','c','d'],broader_evidence_ids:[],legacy_scope_evidence_ids:[],reviewed_kept:1,pending:1,held:1,rejected:1,retained_total:3,total:4}}}});
const data=fromQueue(mk());
assert.deepEqual(counts(data,'p'),{reviewed_kept:1,pending:1,held:1,rejected:1,registered_total:4,retained_total:3,awaiting:2,sources_retained:1});
assert.equal(counts(data,'p','effects').registered_total,3);
assert.equal(counts(data,'p','T3').registered_total,1);
assert.equal(counts(data,'p','T6').registered_total,1);
assert.equal(counts(data,'p','all','broader').registered_total,0);
assert.throws(()=>counts(data,'missing'),/scope unavailable/);
for (const mutate of [q=>q.evidence_hierarchy.coverage.p.total++,q=>q.registers.EV_evidence_register.push(q.registers.EV_evidence_register[0]),q=>q.evidence_hierarchy.findings.a.review_status='unknown',q=>q.registers.SRC_source_register=[],q=>q.evidence_hierarchy.findings.a.node='missing']) {
  const q=mk();mutate(q);assert.throws(()=>fromQueue(q));
}
// An applied new decision changes the next page load; no build snapshot is involved.
const newer=mk();newer.evidence_hierarchy.findings.b.review_status='reviewed_kept';newer.evidence_hierarchy.coverage.p.reviewed_kept++;newer.evidence_hierarchy.coverage.p.pending--;
assert.equal(counts(fromQueue(newer),'p').reviewed_kept,2);
console.log('PASS: live counts deduplicate, preserve overlapping lanes and unresolved holds, update from new decisions and fail closed on invalid records');
