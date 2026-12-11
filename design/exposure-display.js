/* Authored display examples only. These values are not inventory or hazard observations. */
(function(root){
'use strict';
const assets = [
 {name:'Rural roads',unit:'km',symbol:'line',cuts:[1,3],labels:['0','>0–1','>1–3','>3'],color:'#a94c19'},
 {name:'Schools',unit:'school records',symbol:'square',cuts:[1,3],labels:['0','1','2–3','4+'],color:'#174f46'},
 {name:'Health facilities',unit:'health-facility records',symbol:'cross',cuts:[1,2],labels:['0','1','2','3+'],color:'#174f46'},
 {name:'Population',unit:'people',symbol:'none',cuts:[100,500],labels:['0','1–100','101–500','501+'],color:'#174f46'},
 {name:'Mapped electricity routes',unit:'km',symbol:'power',cuts:[1,3],labels:['0','>0–1','>1–3','>3'],color:'#773d8e'},
 {name:'Electrical sites',unit:'site records',symbol:'site',cuts:[1,2],labels:['0','1','2','3+'],color:'#773d8e'},
 {name:'Generators and components',unit:'component records',symbol:'component',cuts:[1,3],labels:['0','1','2–3','4+'],color:'#773d8e'}
];
function amount(cell,index){
 if(cell.depth==='water') return 0;
 const n=Math.abs(Math.imul(cell.i+31,73856093)^Math.imul(cell.j+17,19349663)^Math.imul(index+3,83492791))>>>0;
 // Sparse, invented electrical records for layout demonstration only.
 if(index===5) return n%11<2?1+n%3:0;
 if(index===6) return n%9<2?1+n%5:0;
 if(index===3) return n%5===0?0:20+(n%980);
 if(n%7>2) return 0;
 if(index===0 || index===4) return (1+n%45)/10;
 return 1+n%(index===1?6:4);
}
// Display-only distances in SVG coordinates, not flood modelling or depth estimation.
function waterContextCells(cells,water){
 function segmentDistance(x,y,a,b){
  const dx=b[0]-a[0],dy=b[1]-a[1],len=dx*dx+dy*dy;
  const t=len?Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/len)):0;
  return Math.hypot(x-a[0]-t*dx,y-a[1]-t*dy);
 }
 function inside(x,y,ring){let hit=false;for(let i=0,j=ring.length-1;i<ring.length;j=i++){
  const a=ring[i],b=ring[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])hit=!hit;
 }return hit;}
 const lines=[...water.rivers.map(r=>r.points),...water.lakes.flatMap(l=>l.rings)];
 return cells.map(c=>{
  const x=c.x+c.w/2,y=c.y+c.h/2;
  if(water.lakes.some(l=>inside(x,y,l.rings[0])))return {...c,depth:'water'};
  let d=Infinity;for(const line of lines)for(let k=1;k<line.length;k++)d=Math.min(d,segmentDistance(x,y,line[k-1],line[k]));
  // One authored coverage gap, deliberately separate from hydrology.
  const missing=c.i%43>=20&&c.i%43<=23&&c.j%47>=15&&c.j%47<=19;
  const depth=missing?'unknown':d<c.w*.65?'high':d<c.w*1.35?'medium':d<c.w*2.2?'low':'dry';
  return {...c,depth};
 });
}
function bin(value,cuts){return value===0?0:value<=cuts[0]?1:value<=cuts[1]?2:3;}
function summary(cells,classes){
 const chosen=new Set(classes); const round=n=>Math.round(n*10)/10;
 return assets.map((asset,index)=>{
 let selected=0,unresolved=0,inventory=0;
 cells.forEach(c=>{const n=amount(c,index);inventory+=n;if(c.depth==='unknown')unresolved+=n;else if(chosen.has(c.depth))selected+=n;});
 return {...asset,selected:round(selected),unresolved:round(unresolved),inventory:round(inventory)};
 });
}
const api={assets,amount,bin,summary,waterContextCells};
if(typeof module!=='undefined'&&module.exports)module.exports=api;
root.ExposureDisplay=api;
})(typeof window==='undefined'?globalThis:window);
