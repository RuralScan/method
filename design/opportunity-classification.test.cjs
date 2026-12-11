const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs');
const D=require('./opportunity-classification-rules.js'),P=require('./opportunity-classification-panel.js');
test('nine approved rule references preserve unassessed results and source locators',()=>{
 assert.equal(D.rules.length,9);
 for(const r of D.rules){const html=P.render(r.key);assert.equal(r.bounds.length,4);assert.match(html,/Observed result: Not assessed/);assert.match(html,/Class meaning approved/);assert.match(html,/Threshold sources, logic and limitations/);assert.match(html,/Source locators/);assert.doesNotMatch(html,/href="\.\./);assert.ok(r.rationale.includes('../'));}
});
test('Sierra Leone LIC and Haiti LMC references retain exact precision',()=>{
 assert.equal(P.rule('poverty').country,'SLE');
 assert.equal(P.rule('poverty').bounds[2],'>40.86% to ≤67.17333333333333%');
 assert.equal(P.rule('poverty','HTI').bounds[2],'>5.916666666666663% to ≤39.486666666666665%');
 assert.match(P.render('poverty'),/FY2027 low-income/);
});
test('nonuniform boundaries preserve inclusivity and component eligibility',()=>{
 assert.equal(P.rule('flood').bounds[2],'≥1 m to <3 m');
 assert.equal(P.rule('erosion').bounds[0],'≥0 to ≤1');
 assert.equal(P.rule('heat').bounds[2],'≥14 to <28 days/year');
 assert.match(P.rule('biod').bounds[1],/≥1.5 to ≤5 km/);
 assert.match(P.rule('biod').missing,/combined result Not assessed/);
 assert.match(P.rule('food').bounds[3],/mandatory Phase 5 flag/);
 assert.match(P.rule('water').direction,/supplied category code/);
});
test('country context changes flood reference but never combines carbon components',()=>{
 assert.match(P.rule('flood').source,/JRC\/CEMS v2.1 · RP20/);
 assert.match(P.rule('flood','HTI').source,/World Bank Haiti · RP25/);
 assert.deepEqual(P.rule('carbon').bounds,P.rule('carbon','HTI').bounds);
 for(const c of ['SLE','HTI'])assert.match(P.render('carbon',c),/Combined pilot score: Unassessed/);
});
test('C.5 and Section 3.4 use the shared renderer and separate synthetic controls',()=>{
 const c5=fs.readFileSync(__dirname+'/visual-method/00-config.html','utf8'),drawer=fs.readFileSync(__dirname+'/section-3.4-table.js','utf8');
 assert.match(c5,/OpportunityRules.mount/);assert.match(drawer,/OpportunityRules.mount/);
 assert.match(c5,/<div hidden id="class-synthetic" aria-hidden="true">/);assert.match(c5,/native-opportunity-display.js/);
});
