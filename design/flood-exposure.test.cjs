const test = require('node:test');
const assert = require('node:assert/strict');
const {resolve, depthClass, scoringStatus} = require('./flood-exposure.js');
test('global default preserves approved RP20', () => {
 const r=resolve('global','auto',20); assert.equal(r.key,'jrc'); assert.equal(r.event,20); assert.equal(r.supported,true);
});
test('Haiti override preserves unavailable RP20, never substitutes RP25', () => {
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
