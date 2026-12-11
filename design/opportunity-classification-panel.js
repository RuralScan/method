/* One read-only rule view shared by C.5 and the Section 3.4 source drawer. */
(function(root){'use strict';
const D=typeof module!=='undefined'&&module.exports?require('./opportunity-classification-rules.js'):root.OpportunityRuleData;
const repo='https://github.com/RuralScan/method/blob/'+D.method_commit+'/priority/';
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function md(s){return esc(s).replace(/\[([^\]]+)\]\(\.\.\/([^)]+)\)/g,(_,label,path)=>'<a href="'+repo+path+'" target="_blank" rel="noopener">'+label+'</a>').replace(/\*\*(.*?)\*\*/g,'<b>$1</b>');}
function rule(key,country='SLE'){
 const base=D.rules.find(r=>r.key===(key==='biod'?'biodiversity':key));if(!base)return null;
 const r=Object.assign({},base,{bounds:base.bounds.slice(),country:country==='HTI'?'HTI':'SLE'});
 if(r.key==='poverty'){
  r.context=r.country==='HTI'?'Haiti · FY2027 lower-middle-income (LMC) reference; 2012 survey lined up to 2024':'Sierra Leone · FY2027 low-income (LIC) reference; survey-area headcounts, not rural-only estimates';
  if(r.country==='HTI')r.bounds=['Unassigned','≥0% to ≤5.916666666666663%','>5.916666666666663% to ≤39.486666666666665%','>39.486666666666665% to ≤100%'];
 }else if(r.key==='flood'){
  if(r.country==='HTI')r.source='World Bank Haiti · RP25 · June 2021 revised raster · 10 m cells';
  r.context='Different default events are not a matched-return-period comparison. RP100 is an explicit matched comparison option. Grid resolution is horizontal support; depth is measured in metres.';
 }else r.context='Rule meaning retained across contexts; source coverage, observation period and applicability must still be verified.';
 return r;
}
function render(key,country='SLE'){
 const r=rule(key,country);if(!r)return '<p>Classification rule not available.</p>';
 return '<article class="native-rule" data-rule="'+esc(r.key)+'" data-country="'+r.country+'"><h3>'+esc(r.label)+' · method classification</h3>'+ 
 '<p class="native-status"><b>Class meaning approved</b> · '+D.snapshot+'. Dataset access, coverage, release and numerical hotspot eligibility remain separate decisions.</p>'+
 '<label class="fld"><span>Rule context</span><select data-rule-context><option value="SLE"'+(r.country==='SLE'?' selected':'')+'>Sierra Leone · current mock-up</option><option value="HTI"'+(r.country==='HTI'?' selected':'')+'>Haiti · country-switch example</option></select></label>'+
 '<p>'+esc(r.context)+'</p><dl><dt>Source and spatial / temporal support</dt><dd>'+esc(r.source)+'</dd><dt>Native measure</dt><dd>'+esc(r.unit)+'</dd><dt>Direction and combination</dt><dd>'+esc(r.direction)+'</dd></dl>'+
 '<table class="s34-bounds"><caption>Exact class boundaries · native units</caption><thead><tr><th scope="col">Class</th><th scope="col">Boundary / interpretation</th></tr></thead><tbody>'+r.bounds.map((b,i)=>'<tr><th scope="row">'+['Very little','Low','Medium','High'][i]+'</th><td>'+esc(b)+'</td></tr>').join('')+'</tbody></table>'+
 '<h4>Zero, missing data and eligibility</h4><p>'+esc(r.missing)+'</p><p class="native-result"><b>Observed result: Not assessed.</b> '+(r.country==='SLE'?'Sierra Leone':'Haiti example')+' observations and coverage are not verified in this mock-up. Maps and percentages classify invented native-unit examples, not observed source data. No Haiti diagnostic values populate Sierra Leone maps.</p>'+
 (r.key==='carbon'?'<p class="native-result"><b>Soil class: Not assessed · Woody class: Not assessed · Combined pilot score: Unassessed.</b> Do not combine components or recalibrate their global cutoffs by country.</p>':'')+
 '<details><summary>Threshold sources, logic and limitations</summary><p>'+md(r.rationale)+'</p></details>'+
 '<p class="native-links"><a href="'+repo+'classifications/rules.csv">Rule register</a> · <a href="'+repo+'classifications/sources.csv">Source locators</a> · <a href="'+repo+'visual-scope.md">Decisions</a></p><p class="native-note">Country switch changes this rule reference only. Displayed mock-up observations retain the Sierra Leone rule context. No numerical infrastructure priority is enabled.</p></article>';
}
function context(){try{return root.localStorage.getItem('opportunity-rule-context')==='HTI'?'HTI':'SLE';}catch(e){return 'SLE';}}
function mount(el,key){if(!el)return;el.innerHTML=render(key,context());el.querySelector('[data-rule-context]')?.addEventListener('change',function(e){try{root.localStorage.setItem('opportunity-rule-context',e.target.value);}catch(ignore){}mount(el,key);});}
const api={rule,render,mount,context};if(typeof module!=='undefined'&&module.exports)module.exports=api;else root.OpportunityRules=api;
})(typeof window!=='undefined'?window:globalThis);
