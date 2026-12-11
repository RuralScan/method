/* Current evidence counts come only from the published evidence base. No snapshot fallback. */
(function () {
  'use strict';
  const URL = 'https://raw.githubusercontent.com/RuralScan/evidence/main/publication/review-queue.json';
  const states = {reviewed_kept:'Reviewed and kept',pending:'Pending',held:'Held · unresolved',rejected:'Rejected'};
  function fromQueue(q) {
    const h = q.evidence_hierarchy;
    const sources = new Map(q.registers.SRC_source_register.map(s => [s.source_id, s]));
    const cited = Object.fromEntries(['T3','T6'].map(t => [t,new Set(q.membership[t])]));
    const seen = new Set();
    const findings = q.registers.EV_evidence_register.map(u => {
      const f = h.findings[u.evidence_id];
      if (seen.has(u.evidence_id) || !f || !h.nodes[f.node] || !states[f.review_status] || !sources.has(u.source_id)) throw Error('Invalid evidence record');
      seen.add(u.evidence_id);
      const lane = {structural_suitability:'T4',operational_risk:'M2b',nbs_effect:'effects',asset_vulnerability:'effects'}[u.use_role] || 'other';
      return {evidence_id:u.evidence_id,source_id:u.source_id,citation:sources.get(u.source_id).citation || u.source_id,
        node:f.node,status:f.review_status,variable:u.variable || '',lanes:['all',lane,...['T3','T6'].filter(t=>cited[t].has(u.evidence_id))],
        url:'https://ruralscan.github.io/method/dashboard.html#review-evidence='+encodeURIComponent(u.evidence_id)};
    });
    if (seen.size !== Object.keys(h.findings).length) throw Error('Incomplete hierarchy');
    const result = {nodes:h.nodes,scopes:h.coverage,findings,sources:[...sources.values()],metadata:{states}};
    // Validate producer aggregates against unique finding IDs before displaying anything.
    for (const [node, expected] of Object.entries(h.coverage)) {
      const c = counts(result,node);
      for (const field of ['reviewed_kept','pending','held','rejected','retained_total']) {
        if (c[field] !== expected[field]) throw Error('Evidence totals disagree');
      }
      if (c.registered_total !== expected.total) throw Error('Evidence total disagrees');
    }
    return result;
  }
  function counts(data,node='',lane='all',relation='included') {
    let ids = null;
    if (node) {
      const s = data.scopes[node];
      if (!s) throw Error('Evidence scope unavailable');
      ids = new Set(relation === 'broader' ? s.broader_evidence_ids : relation === 'legacy' ? s.legacy_scope_evidence_ids : [...s.direct_evidence_ids,...s.descendant_evidence_ids]);
    }
    const fs = data.findings.filter(f=>(!ids || ids.has(f.evidence_id)) && f.lanes.includes(lane));
    const c = {reviewed_kept:0,pending:0,held:0,rejected:0};
    fs.forEach(f=>c[f.status]++);
    return {...c,registered_total:fs.length,retained_total:fs.length-c.rejected,awaiting:c.pending+c.held,
      sources_retained:new Set(fs.filter(f=>f.status!=='rejected').map(f=>f.source_id)).size};
  }
  if (typeof module !== 'undefined') module.exports = {fromQueue,counts};
  if (typeof document === 'undefined') return;
  const make=(tag,text)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;return e;};
  const link=(text,node='',lane='all',state='retained',relation='included')=>{
    const e=make('a',text);e.href='evidence-findings.html?'+new URLSearchParams({node,lane,state,relation});return e;
  };
  const label=(data,key)=>data.nodes[key].label.split('__').pop().replaceAll('_',' ');
  const row=(data,name,node,lane='all')=>{
    const c=counts(data,node,lane);return [name,...['reviewed_kept','pending','held','rejected','all'].map(s=>link((s==='all'?c.registered_total:c[s]).toLocaleString(),node,lane,s))];
  };
  function renderTable(root,rows,headers) {
    const t=make('table');t.append(make('caption',root.querySelector('caption')?.textContent || root.dataset.caption));
    const head=make('thead'),hr=make('tr');headers.forEach(x=>{const th=make('th',x);th.scope='col';hr.append(th);});head.append(hr);t.append(head);
    const body=make('tbody');for(const r of rows){const tr=make('tr');for(const x of r){const td=make('td');td.append(typeof x==='string'?document.createTextNode(x):x);tr.append(td);}body.append(tr);}t.append(body);
    root.replaceChildren(t);
  }
  const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),30000);
  const queueRequired=!!document.querySelector('[data-live-coverage]:not([data-live-coverage="searches"]), #coverage-browser');
  window.ruralScanEvidence = queueRequired ? fetch(URL,{cache:'no-store',signal:controller.signal}).then(r=>{if(!r.ok)throw Error('Evidence base unavailable');return r.json();})
    .then(fromQueue).finally(()=>clearTimeout(timer)) : Promise.resolve(null);
  if(!queueRequired) clearTimeout(timer);
  window.ruralScanEvidence.then(data=>{
    if(!data) return;
    document.querySelectorAll('[data-live-coverage]').forEach(root=>{
      const node=root.dataset.node || '',kind=root.dataset.liveCoverage;
      if(kind==='sources') {
        const rows=data.sources.slice().sort((a,b)=>(a.citation||a.source_id).localeCompare(b.citation||b.source_id)).map(s=>{
          const a=link(s.citation||s.source_id);a.href='evidence-findings.html?'+new URLSearchParams({q:s.source_id,state:'all'});
          return [a,s.source_category||'',s.benchmark_tier||'',s.study_country||'',String(data.findings.filter(f=>f.source_id===s.source_id && f.status!=='rejected').length)];
        });renderTable(root,rows,['Source · open findings','Discovery process','Tier','Study country','Retained findings']);
      } else if(kind==='searches') {
        return;
      } else if(kind==='headline') {
        const c=counts(data,node),stats=make('div');stats.className='stats';
        for(const s of ['reviewed_kept','pending','held','rejected']){const box=make('div'),b=make('b');b.append(link(c[s].toLocaleString(),node,'all',s));box.append(b,make('span',states[s]));stats.append(box);}
        root.replaceChildren(stats,make('p',`${c.registered_total.toLocaleString()} registered findings: ${c.retained_total.toLocaleString()} retained from ${c.sources_retained.toLocaleString()} source records; ${c.rejected.toLocaleString()} rejected. Held findings remain unresolved.`));
      } else if(kind==='scopes') {
        const rows=Object.keys(data.nodes).filter(k=>data.nodes[k].nbs_id===root.dataset.practice && ['family','group','legacy_family'].includes(data.nodes[k].level)).sort().map(k=>{
          const c=counts(data,k);return [link(label(data,k),k),link(c.retained_total.toLocaleString(),k),link(counts(data,k,'all','broader').retained_total.toLocaleString(),k,'all','retained','broader'),link(counts(data,k,'all','legacy').retained_total.toLocaleString(),k,'all','retained','legacy')];
        });renderTable(root,rows,['Scope','Retained findings','Broader retained context','Earlier-scope retained pointers']);
      } else {
        const rows=kind==='practices'?Object.keys(data.nodes).filter(k=>data.nodes[k].level==='practice').sort().map(k=>row(data,link(label(data,k),k),k)):
          [['T4','Suitability'],['effects','All collected effects'],['M2b','Operational feasibility'],['other','Other evidence'],['T3','Cited by T3'],['T6','Cited by T6']].map(([lane,name])=>row(data,name,node,lane));
        renderTable(root,rows,['Evidence','Kept','Pending','Held','Rejected','All registered']);
      }
    });
    document.querySelectorAll('.live-evidence-status').forEach(e=>{e.textContent='Live evidence base loaded '+new Date().toLocaleString()+'. Reload to refresh. Official finding statuses; personal votes are not consensus. Counts are not evidence strength or synthesis acceptance.';});
    for(const a of document.querySelectorAll('[data-live-download]')) {
      const raw=a.dataset.liveDownload==='queue'?null:JSON.stringify(data,null,2);
      a.href=raw?URLObject(raw):URL;a.removeAttribute('aria-disabled');
    }
  }).catch(()=>{
    document.querySelectorAll('[data-live-coverage]:not([data-live-coverage="searches"])').forEach(e=>e.replaceChildren(make('p','Current evidence counts unavailable. Reload or open the live review queue. No historical counts substituted.')));
    document.querySelectorAll('.live-evidence-status').forEach(e=>e.textContent='Live evidence base could not be loaded. Current totals are unavailable.');
  });
  const searches=document.querySelector('[data-live-coverage="searches"]');
  if(searches) fetch('https://raw.githubusercontent.com/RuralScan/evidence/main/engine/schema/registers/SRCH_search_register.json',{cache:'no-store',signal:AbortSignal.timeout(30000)})
    .then(r=>{if(!r.ok)throw Error('Search register unavailable');return r.json();}).then(records=>{
      if(!Array.isArray(records) || records.some(r=>!r.search_id))throw Error('Invalid search register');
      renderTable(searches,records.map(r=>{const detail=make('details'),title=make('summary',r.search_id);detail.id=r.search_id;detail.append(title);
        for(const key of ['search_terms','screening_steps','inclusion_criteria','limits'])detail.append(make('p',key.replaceAll('_',' ')+': '+(typeof r[key]==='object'?JSON.stringify(r[key]):r[key]||'Not reported')));
        return [detail,r.nbs_id||'',r.table||'',r.category||'',r.search_date||'',String(r.n_retrieved??'Not reported'),String(r.n_screened??'Not reported'),String(r.n_included??'Not reported')];}),['Search protocol','Practice','Table','Process','Date','Retrieved','Screened','Included']);
      document.querySelector(".live-evidence-status").textContent='Current search register loaded '+new Date().toLocaleString()+'. Searches may overlap; do not sum counts as unique papers.';
    }).catch(()=>{searches.replaceChildren(make('p','Current search register unavailable. No snapshot substituted.'));document.querySelector(".live-evidence-status").textContent='Current search register could not be loaded.';});
  function URLObject(text){return window.URL.createObjectURL(new Blob([text],{type:'application/json'}));}
})();
