/* Demonstrator only: invented native-unit observations classified by the C.5 decision snapshot.
   This is not the analytical runtime, source binding, or an observation of Sierra Leone. */
(function(root){'use strict';
const Rules=typeof module!=='undefined'&&module.exports?require('./opportunity-classification-panel.js'):root.OpportunityRules;
const names=['Very little','Low','Medium','High'];
function classify(key,o){
 if(!o||o.missing||o.water||o.spurious)return null;
 const rule=Rules.rule(key.startsWith('carbon_')?'carbon':key),spec=rule?.displayRule;
 if(!spec)return null;
 const v=o.value;
 if(spec.kind==='biodiversity'){
  if(!Number.isFinite(o.bii)||o.bii<0||o.bii>100||!o.kbaComplete||!Number.isFinite(o.distance)||o.distance<0)return null;
  const a=spec.depletion.filter(c=>100-o.bii>c).length,b=o.inside?3:o.distance>spec.distance[1]?0:o.distance>=spec.distance[0]?1:2;
  return Math.max(a,b);
 }
 if(key==='carbon'||!Number.isFinite(v))return null;
 if(spec.complete&&!o.complete||spec.min!==undefined&&v<spec.min||spec.max!==undefined&&v>spec.max)return null;
 if(spec.kind==='upper')return spec.cuts.filter(c=>v>c).length;
 if(spec.kind==='flood')return v===0?(o.assessedDry?0:null):v<spec.cuts[0]?null:v<spec.cuts[1]?1:v<spec.cuts[2]?2:3;
 if(spec.kind==='heat')return v===spec.cuts[0]?0:v<spec.cuts[1]?1:v<spec.cuts[2]?2:3;
 if(spec.kind==='poverty')return 1+(o.country==='HTI'?spec.haiti:spec.cuts).filter(c=>v>c).length;
 if(spec.kind==='codes'){
  if(spec.flag5&&!o.applicable||v===spec.scarcityCode&&!o.scarcity)return null;
  return Object.prototype.hasOwnProperty.call(spec.codes,String(v))?spec.codes[String(v)]:null;
 }
 if(spec.kind==='components')return v<=0||!o.eligible?null:1+spec[key==='carbon_soil'?'soil':'woody'].filter(c=>v>c).length;
 return null;
}
const examples={drought:[0,1,4,5,8,9,15,25,42],flood:[0,0.05,0.09,0.5,1,2,3,5],erosion:[0,0.5,1,2,3,4,5,8,12],heat:[0,7,14,21,28,40,60],poverty:[0,20,40.86,55,67.17333333333333,80,95],food:[1,2,3,4,5],water:[0,1,2,3,4,-1],carbon_soil:[0,0.6,1.2,2.4,3.6,5,8],carbon_woody:[0,0.7,1.41,3,5.17,7,10],biod:[0,8,15,30,55,80]};
function observation(key,c,period){
 const rawKey=key.startsWith('carbon_')?'carbon':key;
 const hash=Math.imul(c.i+17,374761393)^Math.imul(c.j+31,668265263);
 const n=((Math.imul(hash^(hash>>>13),1274126177)>>>0)%1001)/1000;
 const raw=Number.isFinite(c.ind?.[rawKey])?c.ind[rawKey]:n;
 // A reproducible display sample, never a conversion of a scientific raster.
 const u=Math.max(0,Math.min(.999,(raw+.3)*1.2+n*.08));
 const a=examples[key]||[0],v=a[Math.floor(u*a.length)];
 const missing=!!c.unknown||Math.abs(c.i*13+c.j*7)%29===0;
 const o={value:v,missing,country:'SLE',complete:true,applicable:true,eligible:true,assessedDry:v===0,scarcity:v===-1};
 if(key==='drought')o.value=v/42*100;
 if(key==='biod'){o.bii=100-v;o.distance=[8,5,1.5,0.5,0][Math.min(4,Math.floor((Number.isFinite(c.ind?.water)?Math.max(0,Math.min(.999,c.ind.water+.5)):n)*5))];o.inside=o.distance===0;o.kbaComplete=!missing;}
 if(key==='food')o.critical_phase_5=v===5;
 // No invented climate projection: baseline native-unit examples remain fixed across suitability scenarios.
 return o;
}
function build(key,state){
 const F=root.FIXTURE,base=key.startsWith('carbon_')?'carbon':key,r=Rules.rule(base,'SLE');
 const component=key==='carbon_soil'?'soil':key==='carbon_woody'?'woody':null;
 const cuts=component?r.displayRule[component]:null;
 const bounds=cuts?['Unassigned','>0 to ≤'+cuts[0]+' t C/ha','>'+cuts[0]+' to ≤'+cuts[1]+' t C/ha','>'+cuts[1]+' t C/ha']:r.bounds;
 const selected=F.rollup(state).sel,sample=F.cells.filter(c=>selected(c)&&!c.excluded),colors=[18,34,74,100].map(n=>'color-mix(in srgb,#205b41 '+n+'%,var(--paper))');
 const get=c=>observation(key,c,'base'),cl=c=>classify(key,get(c));
 const assessed=sample.filter(c=>cl(c)!==null),counts=names.map((_,i)=>assessed.filter(c=>cl(c)===i).length);
 return {error:'',native:true,unit:r.unit,source:r.source,direction:'higher_worse',order:[0,1,2,3],names,count:4,method:'native',cuts:[],sample,assessed,counts,unknown:sample.length-assessed.length,colors,values:assessed.map(c=>get(c).value),severity:i=>i,
 value:c=>get(c).value,classify:cl,score:c=>cl(c)===null?null:[0,.33,.66,1][cl(c)],high:c=>cl(c)===3,mapKey:c=>cl(c)===null?'unknown':'lhq'+[0,1,3,4][cl(c)],range:i=>bounds[i],
 flags:{phase5:sample.filter(c=>!get(c).missing&&get(c).critical_phase_5).length,scarcity:sample.filter(c=>!get(c).missing&&get(c).scarcity).length},
 note:key==='carbon'?'Combined pilot carbon score: Unassessed. See separate soil and woody maps.':'Invented native-unit values · approved C.5 classes · not observations. Baseline examples are held fixed across suitability scenarios.'};
}
const api={classify,observation,build};if(typeof module!=='undefined'&&module.exports)module.exports=api;else{root.NativeOpportunityDisplay=api;if(root.V1BClassification)root.V1BClassification.build=build;}
})(typeof window!=='undefined'?window:globalThis);
