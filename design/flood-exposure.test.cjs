const test = require('node:test');
const assert = require('node:assert/strict');
const {resolve, contextDefaults, scenarioLabel, depthClass, scoringStatus} = require('./flood-exposure.js');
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

const display = require('./exposure-display.js');
test('exposure summary filters cells without treating unknown exposure as zero', () => {
 const cells = [
  {i:1,j:2,depth:'low'}, {i:7,j:8,depth:'medium'},
  {i:15,j:5,depth:'high'}, {i:22,j:11,depth:'unknown'}
 ];
 const all = display.summary(cells,['low','medium','high']);
 const low = display.summary(cells,['low','low']);
 const none = display.summary(cells,[]);
 assert.deepEqual(all.map(r=>r.unit),['km','school records','health-facility records','people','km','site records','component records']);
 all.forEach((row,index)=>{
  const round=n=>Math.round(n*10)/10;
  assert.equal(row.selected,round(cells.slice(0,3).reduce((n,c)=>n+display.amount(c,index),0)));
  assert.equal(row.unresolved,display.amount(cells[3],index));
  assert.equal(low[index].selected,display.amount(cells[0],index));
  assert.equal(none[index].selected,0);
  assert.equal(none[index].inventory,row.inventory);
  assert.equal(none[index].unresolved,row.unresolved);
 });
});
test('cell legend includes zero separately and honours boundaries',()=>{
 assert.deepEqual([0,1,2,3,4].map(v=>display.bin(v,[1,3])),[0,1,2,2,3]);
});
test('water-context fixture preserves opportunity cells and separates water, dry and flooded land',()=>{
 const fs=require('node:fs'),vm=require('node:vm');const context={window:{}};vm.createContext(context);
 for(const f of ['flood-map-boundaries.js','flood-water-context.js'])vm.runInContext(fs.readFileSync(__dirname+'/'+f,'utf8'),context);
 const original=context.window.FLOOD_MAP_BOUNDARIES.cells;
 const result=display.waterContextCells(original,context.window.FLOOD_WATER_CONTEXT);
 assert.equal(result.length,original.length);
 result.forEach((c,i)=>assert.deepEqual([c.x,c.y,c.w,c.h],[original[i].x,original[i].y,original[i].w,original[i].h]));
 const classes=new Set(result.map(c=>c.depth));
 for(const name of ['low','medium','high','dry','water','unknown'])assert.ok(classes.has(name),name);
 for(const c of result.filter(c=>c.depth==='water'))assert.equal(display.amount(c,3),0);
 const dry=display.summary(result.filter(c=>c.depth==='dry'),['low','medium','high']);
 assert.ok(dry.some(r=>r.inventory>0));assert.ok(dry.every(r=>r.selected===0));
});
test('shared opportunity footprint remains identical through class and climate changes', () => {
 const fs=require('node:fs'),vm=require('node:vm');
 const context={window:{location:{search:''}},URLSearchParams,console}; vm.createContext(context);
 for(const name of ['sle_geo.js','v1b-map.js','v1b-fixture.js']) vm.runInContext(fs.readFileSync(__dirname+'/visual-method/'+name,'utf8'),context);
 const F=context.window.FIXTURE,M=context.window.V1BMap;
 const sizes=[];
 for(const state of [{classes:{vh:1,h:1},climate:'base'},{classes:{vh:1,h:1,m:1},climate:'base'},{classes:{vh:1,h:1},climate:'future'}]) {
  const selected=F.rollup(state).sel, nodes={'.m-cells':{},'.m-dfill':{}};
  M.paintCells({_uid:'test',querySelector:key=>nodes[key]},F.cells,c=>selected(c)?'selected':null,{outline:selected});
  const cells=F.cells.filter(selected);
  const shown=require('./exposure-display.js').waterContextCells(cells,{rivers:[],lakes:[]});
  assert.deepEqual(shown.map(c=>[c.i,c.j]),cells.map(c=>[c.i,c.j]));
  assert.match(nodes['.m-cells'].innerHTML,/k-sel-outline/);
  sizes.push(cells.length);
 }
 assert.equal(sizes[0],1097);
 assert.ok(sizes[1]>sizes[0]);
});
test('practice footprints differ, restore deterministically and keep prior rollups stable',()=>{
 const fs=require('node:fs'),vm=require('node:vm');
 const context={window:{location:{search:''}},URLSearchParams,console};vm.createContext(context);
 for(const f of ['sle_geo.js','v1b-map.js','v1b-fixture.js'])vm.runInContext(fs.readFileSync(__dirname+'/visual-method/'+f,'utf8'),context);
 const F=context.window.FIXTURE;
 const state={classes:{vh:1,h:1},climate:'base'};
 const ag=F.rollup({...state,practices:['agro_f1']});
 const ids=r=>Array.from(F.cells.filter(r.sel),c=>`${c.i},${c.j}`).join(';');
 const original=ids(ag),rip=F.rollup({...state,practices:['riparian']}),ripIds=ids(rip);
 const anr=F.rollup({...state,practices:['anr']});
 assert.notEqual(original,ripIds);assert.notEqual(ids(anr),ripIds);
 assert.equal(ids(ag),original);assert.equal(ids(rip),ripIds);
 assert.equal(ids(F.rollup({...state,practices:['agro_f1']})),original);
 assert.equal(F.practices.find(p=>p.id==='riparian').cost.unit,'km');
});
