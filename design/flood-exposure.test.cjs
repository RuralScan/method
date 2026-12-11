const test = require('node:test');
const assert = require('node:assert/strict');
const {exampleSummary, resolve, contextDefaults, scenarioLabel, depthClass, scoringStatus} = require('./flood-exposure.js');
test('initial default is global JRC RP20', () => {
 const state = contextDefaults();
 const r = resolve(state.context, state.choice, state.event);
 assert.equal(r.key, 'jrc'); assert.equal(r.event, 20); assert.equal(r.supported, true);
});
test('context switch global to Haiti to global applies approved event defaults', () => {
 const scenarios = ['global', 'haiti', 'global'].map(context => {
   const state = contextDefaults(context);
   return resolve(state.context, state.choice, state.event);
 });
 assert.deepEqual(scenarios.map(r => [r.key, r.event, r.supported]), [['jrc',20,true],['wb',25,true],['jrc',20,true]]);
});
test('summary labels keep exact model and return period', () => {
 for (const context of ['global','haiti']) {
   const state = contextDefaults(context);
   const r = resolve(context, state.choice, state.event);
   const label = scenarioLabel(r);
   assert.ok(label.includes(r.name));
   assert.ok(label.includes(`RP${state.event}`));
   assert.ok(label.includes(`${state.event}-year return period`));
 }
});
test('explicit unsupported Haiti RP20 remains unavailable', () => {
 const r=resolve('haiti','auto',20); assert.equal(r.key,'wb'); assert.equal(r.event,20); assert.equal(r.supported,false);
 assert.equal(resolve('haiti','jrc',20).supported,true);
});
test('Haiti supports native events; matched comparison limited to RP100', () => {
 for(const rp of [5,25,100]) assert.equal(resolve('haiti','auto',rp).supported,true);
 assert.equal(resolve('haiti','auto',25).comparison,false);
 assert.equal(resolve('haiti','auto',100).comparison,true);
 assert.equal(resolve('haiti','jrc',100).comparison,false);
});
test('depth boundaries preserve positive shallow and unknown states', () => {
 assert.match(depthClass(0.04),/Positive shallow/); assert.match(depthClass(0.09),/Low/);
 assert.match(depthClass(0.999),/Low/); assert.match(depthClass(1),/Medium/);
 assert.match(depthClass(2.999),/Medium/); assert.match(depthClass(3),/High/);
 assert.match(depthClass(null),/unresolved/); assert.match(depthClass(0),/must be confirmed/);
 assert.match(depthClass(-1),/Invalid/);
});
test('preview cannot produce a score, even with evidence toggles requested', () => {
 const result=scoringStatus({priority:true,google:true,comparison:true});
 assert.equal(result.eligible,false); assert.equal(result.contribution,null);
});

test('illustrative class summaries retain unresolved records and asset units', () => {
 const all = exampleSummary(['low','medium','high']);
 assert.equal(all.length,4);
 assert.deepEqual(all.map(r => [r.selected,r.unresolved,r.inventory]),Array(4).fill([3,1,4]));
 assert.equal(all[0].unit,'segments');
 for (const row of exampleSummary(['high','high','unknown'])) assert.equal(row.selected,1);
 for (const row of exampleSummary([])) { assert.equal(row.selected,0); assert.equal(row.unresolved,1); }
});
