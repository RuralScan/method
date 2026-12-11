const test=require('node:test'),assert=require('node:assert/strict');
const N=require('./native-opportunity-display.js');
const classify=(key,value,extra={})=>N.classify(key,{value,complete:true,applicable:true,eligible:true,...extra});
test('approved endpoints stay exact in native units',()=>{
 assert.deepEqual([0,10,10.001,20,20.001,100,101,-1].map(v=>classify('drought',v)),[0,1,2,2,3,3,null,null]);
 assert.deepEqual([0,1,1.001,3,3.001,5,5.001].map(v=>classify('erosion',v)),[0,0,1,1,2,2,3]);
 assert.deepEqual([0,13.99,14,27.99,28].map(v=>classify('heat',v)),[0,1,2,2,3]);
 assert.deepEqual([0,40.86,40.86001,67.17333333333333,67.17333333333334,100].map(v=>classify('poverty',v)),[1,1,2,2,3,3]);
 assert.equal(classify('poverty',5.916666666666663,{country:'HTI'}),1);
});
test('flood does not infer dry ground from zero or missing',()=>{
 assert.deepEqual([null,-1,0,.05,.09,.999,1,2.999,3].map(v=>classify('flood',v)),[null,null,null,null,1,1,2,2,3]);
 assert.equal(classify('flood',0,{assessedDry:true}),0);
 assert.equal(classify('flood',3,{missing:true}),null);
});
test('IPC and Aqueduct categorical flags remain distinct',()=>{
 assert.deepEqual([0,1,2,3,4,5,6].map(v=>classify('food',v)),[null,0,1,2,3,3,null]);
 assert.equal(classify('food',3,{applicable:false}),null);
 assert.deepEqual([0,1,2,3,4,-1].map(v=>classify('water',v)),[0,1,2,3,3,null]);
 assert.equal(classify('water',-1,{scarcity:true}),3);
});
test('carbon components retain eligibility and combined score hold',()=>{
 assert.deepEqual([0,1.2,1.2001,3.6,3.6001].map(v=>classify('carbon_soil',v)),[null,1,2,2,3]);
 assert.deepEqual([0,1.41,1.4101,5.17,5.1701].map(v=>classify('carbon_woody',v)),[null,1,2,2,3]);
 assert.equal(classify('carbon_soil',5,{eligible:false}),null);assert.equal(classify('carbon',5),null);
});
test('biodiversity needs both valid components; KBA boundary wins',()=>{
 assert.equal(N.classify('biod',{bii:90,kbaComplete:true,distance:6}),0);
 assert.equal(N.classify('biod',{bii:90,kbaComplete:true,distance:1.5}),1);
 assert.equal(N.classify('biod',{bii:90,kbaComplete:true,distance:0,inside:true}),3);
 assert.equal(N.classify('biod',{bii:90,kbaComplete:false,distance:6}),null);
});
test('native mock values are deterministic and do not invent a future hazard',()=>{
 for(const key of ['drought','flood','heat','carbon_soil','food','water']){
 const cell={i:23,j:9,ind:{drought:.4,heat:.7}};
 assert.deepEqual(N.observation(key,cell,'base'),N.observation(key,cell,'ssp'));
 assert.equal(N.observation(key,{...cell,unknown:true}).missing,true);
 }
});
test('all practice and climate views share classified flood flags and native summaries',()=>{
 const fs=require('node:fs'),vm=require('node:vm');
 const ctx={window:{location:{search:''}},URLSearchParams,console};vm.createContext(ctx);
 for(const f of ['visual-method/sle_geo.js','visual-method/v1b-map.js','opportunity-classification-rules.js','opportunity-classification-panel.js','native-opportunity-display.js','visual-method/v1b-fixture.js'])vm.runInContext(fs.readFileSync(__dirname+'/'+f,'utf8'),ctx);
 const F=ctx.window.FIXTURE,N=ctx.window.NativeOpportunityDisplay;
 for(const practice of ['agro_f1','riparian','anr'])for(const climate of ['base','ssp']){
  const state={practices:[practice],climate,classes:{vh:1,h:1}};
  const roll=F.rollup(state),m=N.build('flood',state);
  assert.equal(roll.totals.floodHigh,m.counts[3]);
  assert.equal(m.counts.reduce((a,b)=>a+b,0)+m.unknown,m.sample.length);
  for(const key of ['erosion','poverty','food','biod','carbon_soil','carbon_woody','water']){
   const d=N.build(key,state);assert.equal(d.counts.reduce((a,b)=>a+b,0),d.assessed.length);assert.ok(d.assessed.length>0,key);
  }
  assert.equal(N.build('carbon',state).assessed.length,0);
 }
});
