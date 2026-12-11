/* Presentation state only; no runtime binding or scientific scoring. */
(function (root) {
  'use strict';
  const sources = {
    jrc: {name: 'JRC / CEMS global river flood', edition: 'Raw continuous depth · verified edition/band required at binding', resolution: '3 arc-seconds (approximately 90 m)', events: [10,20,50,75,100,200,500]},
    wb: {name: 'World Bank Haiti flood depth', edition: 'Revised June 2021 · provisional Haiti override', resolution: '10 m', events: [5,25,100]}
  };
  function contextDefaults(context = 'global') {
    return {context, choice: 'auto', event: context === 'haiti' ? 25 : 20};
  }
  function scenarioLabel(model) {
    return `${model.name} · RP${model.event} · ${model.event}-year return period${model.supported ? '' : ' · unavailable'}`;
  }
  function resolve(context, choice, event) {
    const key = context === 'haiti' && choice !== 'jrc' ? 'wb' : 'jrc';
    return {key, ...sources[key], event: Number(event), supported: sources[key].events.includes(Number(event)), comparison: context === 'haiti' && key === 'wb' && Number(event) === 100};
  }
  function depthClass(value) {
    if (value === null || !Number.isFinite(value)) return 'Outside mapped footprint — physical interpretation unresolved';
    if (value < 0) return 'Invalid depth — unassessed';
    if (value === 0) return 'Zero reported — assessed dry coverage must be confirmed';
    if (value < 0.09) return 'Positive shallow depth — class unresolved';
    if (value < 1) return 'Low depth · 0.09–<1 m';
    if (value < 3) return 'Medium depth · 1–<3 m';
    return 'High depth · ≥3 m';
  }
  // No scoring implementation is supplied by this integration preview.
  function scoringStatus() { return {eligible: false, contribution: null, reason: 'Coverage, denominator, aggregation and duplicate-concern checks remain unresolved.'}; }
  // Authored layout fixtures, independent of source/event; not analytical inputs.
  const display = typeof module !== 'undefined' && module.exports ? require('./exposure-display.js') : window.ExposureDisplay;
  const assets = display.assets;
  const api = {sources, contextDefaults, scenarioLabel, resolve, depthClass, scoringStatus};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;
  const $ = id => document.getElementById(id);
  let summaryView = 'table';
  const water = window.FLOOD_WATER_CONTEXT;
  const mapCells = display.waterContextCells(window.FLOOD_MAP_BOUNDARIES.cells,water);
  function drawFigures() {
    const geo = window.FLOOD_MAP_BOUNDARIES;
    const mode = $('map-mode').value;
    const symbols = $('show-symbols').checked;
    const facilities = $('show-facilities').checked;
    const chosen = new Set(Array.from(document.querySelectorAll('#summary-classes input:checked')).map(el=>el.value));
    const depthColors = {low:'#b9d7e7',medium:'#579bc0',high:'#174f70'};
    const amountColors = ['#f0f2ef','#b8dac9','#52977a','#15513f'];
    $('asset-maps').innerHTML = assets.map((asset,i)=>{
      const cells = mapCells;
      const raster = cells.map(c=>{
        const v=display.amount(c,i);
        const fill=c.depth==='water'?'#72b4d5':c.depth==='dry'?'#f0f2ef':c.depth==='unknown'?`url(#unknown-${i})`:!chosen.has(c.depth)?'#dce0e4':mode==='depth'?depthColors[c.depth]:amountColors[display.bin(v,asset.cuts)];
        return `<rect aria-hidden="true" x="${c.x}" y="${c.y}" width="${c.w+0.12}" height="${c.h+0.12}" fill="${fill}" ${c.depth==='unknown'?'stroke="#8a5819" stroke-width="0.9"':''}><title>${c.depth==='water'?'Permanent water (schematic lake)':c.depth==='dry'?'No exposure in illustrative scenario':c.depth==='unknown'?'Exposure unresolved':!chosen.has(c.depth)?'Depth class not selected':mode==='depth'?c.depth+' illustrative depth':v+' '+asset.unit+' exposed (illustrative)'}</title></rect>`;
      }).join('');
      // Symbols and line traces are drawn only in occupied example cells.
      const marks = cells.filter(c=>display.amount(c,i)>0 && (c.depth==='unknown'||chosen.has(c.depth))).map(c=>{
        const x=c.x+c.w/2,y=c.y+c.h/2;
        if(asset.symbol==='line'||asset.symbol==='power'){
          if(!symbols || c.i%7!==0)return '';
          const d=`M${c.x+0.5},${y+1.5}L${x},${y-1.5}L${c.x+c.w-0.5},${y+0.5}`;
          return `<path d="${d}" fill="none" stroke="white" stroke-width="4.3"/><path d="${d}" fill="none" stroke="${asset.color}" stroke-width="2.5" ${asset.symbol==='power'?'stroke-dasharray="3 1"':''}/>`;
        }
        if(!facilities||asset.symbol==='none'||c.i%9!==0)return '';
        if(asset.symbol==='square')return `<rect x="${x-2.5}" y="${y-2.5}" width="5" height="5" fill="#192d29" stroke="white" stroke-width="1"/>`;
        return `<path d="M${x-3},${y}H${x+3}M${x},${y-3}V${y+3}" stroke="white" stroke-width="3.5"/><path d="M${x-3},${y}H${x+3}M${x},${y-3}V${y+3}" stroke="#192d29" stroke-width="1.7"/>`;
      }).join('');
      const key=asset.symbol==='line'?'━ Orange line: sample schematic road trace':asset.symbol==='power'?'┄ Purple dashed line: sample schematic electricity trace':asset.symbol==='square'?'■ Square: sample cell with school records; not one symbol per school':asset.symbol==='cross'?'+ Cross: sample cell with health records; not one symbol per facility':'Population shown by cell colour; no point symbols';
      const legend=mode==='amount'?asset.labels.map((label,n)=>`<span><i class="sw" style="background:${amountColors[n]}"></i>${label}</span>`).join(''):'<span><i class="sw" style="background:#f0f2ef"></i>No exposure in example</span><span><i class="sw depth-low"></i>0.09–<1 m</span><span><i class="sw depth-medium"></i>1–<3 m</span><span><i class="sw depth-high"></i>≥3 m</span>';
      return `<figure><svg viewBox="${geo.viewBox}" role="img" aria-label="${asset.name}: ${mode==='amount'?'illustrative exposed '+asset.unit+' per 5 km cell':'illustrative flood depth'}, shared Sierra Leone opportunity footprint">
      <defs><clipPath id="land-${i}"><path d="${geo.land}"/></clipPath><pattern id="unknown-${i}" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#f6d89c"/><path d="M-1 1L1 -1M0 5L5 0M4 6L6 4" stroke="#7b4b13" stroke-width="1.6"/></pattern></defs>
      <rect x="352" y="14" width="590" height="606" fill="#cce3ee"/><path d="${geo.land}" fill="#f7f7f4" stroke="#78867f" stroke-width="1.5"/><g clip-path="url(#land-${i})">${raster}<g fill="none" stroke="#9ca8a1" stroke-width="0.7">${geo.districts.map(d=>`<path d="${d}"/>`).join('')}</g>${marks}<g class="water-overlay">${water.lakes.map(l=>`<path d="${l.path}" fill="#72b4d5" stroke="#246b97" stroke-width="1.2"/>`).join('')}${water.rivers.map(r=>`<path d="${r.path}" fill="none" stroke="white" stroke-width="3.1"/><path d="${r.path}" fill="none" stroke="#246b97" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>`).join('')}</g><path d="${geo.outline}" fill="none" stroke="#1f2a26" stroke-width="2.2"/></g><text x="365" y="510" fill="#3f728d" font-size="12" letter-spacing="1.2" transform="rotate(-55 365 510)">ATLANTIC OCEAN</text></svg><figcaption>${asset.name}<span class="small metric-label">${mode==='amount'?'Exposed '+asset.unit+' per 5 km cell · illustrative':'Flood depth · illustrative'}</span><div class="panel-key">${legend}</div><span class="small symbol-key">${key}${asset.symbol==='none'?'':(asset.symbol==='line'||asset.symbol==='power'?symbols:facilities)?'':' · off'}</span></figcaption></figure>`;
    }).join('') + '<div class="electric-sites"><h3>Electrical sites</h3><p class="pill">Inventory not yet assessed</p><p>Substations, transformers and generation facilities need a separate site inventory. No exposure count, capacity or service impact is shown.</p><p class="small">Electricity routes are shown separately in kilometres. Flooded ground beneath overhead lines does not establish submerged conductors, equipment damage or outages.</p></div>';
  }

  function renderSummary() {
    const classes = Array.from(document.querySelectorAll('#summary-classes input:checked')).map(el => el.value);
    const rows = display.summary(mapCells,classes);
    $('summary-status').textContent = `Selected: ${classes.length ? classes.join(' + ') : 'no depth classes'}. Illustrative amounts only; unknown exposure stays separate. Maps and summary use the same example cells.`;
    $('summary-rows').innerHTML = rows.map(row => `<tr><th scope="row">${row.name} (${row.unit})</th><td>${row.selected.toLocaleString('en-GB')}</td><td>${row.unresolved.toLocaleString('en-GB')}</td><td>${row.inventory.toLocaleString('en-GB')}</td></tr>`).join('');
    const icons = [
      '<path d="M15 5 9 43M33 5l6 38M24 7v7m0 7v7m0 7v7"/>',
      '<path d="m5 20 19-13 19 13M9 19v23h30V19M20 42V30h8v12M14 23h3m14 0h3M24 7V3h10v6H24"/>',
      '<path d="M8 43V13h32v30M18 43V32h12v11M20 18h8m-4-4v8M13 28h3m16 0h3"/>',
      '<circle cx="24" cy="12" r="6"/><path d="M14 42V29a10 10 0 0 1 20 0v13M6 38V27m36 11V27"/><circle cx="7" cy="18" r="4"/><circle cx="41" cy="18" r="4"/>',
      '<path d="m16 43 8-38 8 38M10 17h28M7 27h34M16 43l14-16M32 43 18 27M12 17v6m24-6v6M9 27v6m30-6v6"/>'
    ];
    $('summary-infographic').innerHTML = rows.map((row,i) => `<article class="exposure-stat" aria-label="${row.name}"><div class="stat-heading"><svg viewBox="0 0 48 48" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">${icons[i]}</svg><h4>${row.name}</h4></div><p class="stat-number">${row.selected.toLocaleString('en-GB')}<span>${row.unit}</span></p><p class="stat-label">Exposed in selected depth classes</p><dl><div><dt>Exposure unresolved</dt><dd>${row.unresolved.toLocaleString('en-GB')} ${row.unit}</dd></div><div><dt>Total example inventory</dt><dd>${row.inventory.toLocaleString('en-GB')} ${row.unit}</dd></div></dl></article>`).join('');
    $('summary-caption').textContent = `${summaryView === 'table' ? 'Table' : 'Infographic'} 3.5 · Illustrative exposed amounts by selected depth class.`;
    drawFigures();
    $('summary-table').hidden = summaryView !== 'table';
    $('summary-plot').hidden = summaryView !== 'plot';
    document.querySelectorAll('[data-view]').forEach(button => button.setAttribute('aria-pressed',String(button.dataset.view === summaryView)));
  }
  function render() {
    const context = $('context').value;
    if (context !== 'haiti') { $('source').value = 'auto'; }
    $('source').disabled = context !== 'haiti';
    const model = resolve(context, $('source').value, $('event').value);
    $('figure-scenario').textContent = scenarioLabel(model);
    $('resolved').textContent = model.name;
    $('edition').textContent = model.edition;
    $('resolution').textContent = model.resolution;
    $('event-label').textContent = `Selected event: RP${model.event} · ${model.event}-year return period`;
    Array.from($('event').options).forEach(option => {
      const event = Number(option.value);
      option.disabled = !model.events.includes(event);
      option.textContent = `RP${event} — ${event}-year${model.events.includes(event) ? '' : ' · unavailable in selected source'}`;
    });
    $('unsupported').hidden = model.supported;
    $('unsupported').textContent = model.supported ? '' : `${model.name} has no ${model.event}-year layer. Choose a supported event (${model.events.map(x => 'RP'+x).join(', ')})${context === 'haiti' ? ' or explicitly select the JRC alternative' : ''}. No layer, exposure result or score is substituted.`;
    $('depth-demo').hidden = !model.supported || context === 'haiti';
    $('footprint-unavailable').hidden = context !== 'haiti';
    $('inventory-note').textContent = scenarioLabel(model) + '. ' + (model.supported ? 'Opportunity footprint and inventory not connected. No exposure totals calculated.' : 'Exposure unavailable for the requested source/event.');
    $('scenario').textContent = scenarioLabel(model);
    $('comparison').disabled = !model.comparison;
    if (!model.comparison) $('comparison').checked = false;
    $('comparison-panel').hidden = !$('comparison').checked;
    $('comparison-help').textContent = model.comparison ? 'Separate JRC RP100 sensitivity view; never a second criterion.' : 'Matched JRC comparison available here only for World Bank Haiti RP100. No automatic event change.';
    $('google-panel').hidden = !$('google').checked;
    $('excluded').hidden = model.key !== 'jrc';
    const scoring = scoringStatus();
    document.querySelector('.action').disabled = !scoring.eligible;
    $('priority-state').textContent = $('priority').checked ? 'Requested · unscored' : 'Off · no infrastructure contribution';
    $('priority-detail').textContent = $('priority').checked ? 'Keep descriptive exposure visible. No numerical contribution or new ranking is calculated; missing coverage is not assigned zero.' : 'Optional priority is off by default. Requesting it does not bypass the eligibility checks.';
  }
  function applyContextDefaults() {
    const defaults = contextDefaults($('context').value);
    $('source').value = defaults.choice;
    $('event').value = String(defaults.event);
    $('comparison').checked = false;
    render();
  }
  $('context').addEventListener('change', applyContextDefaults);
  ['source','event','google','comparison','priority'].forEach(id => $(id).addEventListener('change',render));
  document.querySelectorAll('[data-depth]').forEach(button => button.addEventListener('click', () => {
    const value = button.dataset.depth === 'null' ? null : Number(button.dataset.depth);
    $('inspection').textContent = `Illustrative cell: ${value === null ? 'NoData' : value+' m raw depth'}. ${depthClass(value)}. ${value > 0 ? 'Positive-depth exposure observation; not a damage threshold.' : 'Do not infer dry or safe.'}`;
  }));
  // Separate tab panels; URL hashes select panels without scrolling the page.
  const hazardIds = ['overview','flood','fire','landslides','winds'];
  const surfaceIds = ['opportunity','hotspots','sources'];
  let activeHazard = 'overview';
  function showPanelFromHash() {
    const requested = location.hash.slice(1);
    if (hazardIds.includes(requested)) activeHazard = requested;
    const surface = ['hotspots','sources'].includes(requested) ? requested : 'opportunity';
    surfaceIds.forEach(id => { $(id).hidden = id !== surface; });
    hazardIds.forEach(id => { $(id).hidden = id !== activeHazard; });
    document.querySelectorAll('[role="tablist"] a').forEach(tab => {
      const id = tab.getAttribute('href').slice(1);
      const on = surfaceIds.includes(id) ? id === surface : id === activeHazard;
      tab.setAttribute('aria-selected', String(on));
      tab.tabIndex = on ? 0 : -1;
    });
  }
  document.querySelectorAll('[role="tablist"]').forEach(list => {
    const tabs = Array.from(list.querySelectorAll('a'));
    tabs.forEach((tab,index) => {
      const id = tab.getAttribute('href').slice(1);
      tab.id = 'tab-' + id;
      tab.setAttribute('role','tab');
      tab.setAttribute('aria-controls',id);
      $(id).setAttribute('role','tabpanel');
      $(id).setAttribute('aria-labelledby',tab.id);
      tab.addEventListener('click', event => {
        event.preventDefault();
        history.pushState(null,'',tab.getAttribute('href'));
        showPanelFromHash();
      });
      tab.addEventListener('keydown', event => {
        let next;
        if(event.key === 'ArrowRight') next = (index+1)%tabs.length;
        if(event.key === 'ArrowLeft') next = (index+tabs.length-1)%tabs.length;
        if(event.key === 'Home') next = 0;
        if(event.key === 'End') next = tabs.length-1;
        if(next !== undefined) { event.preventDefault(); tabs[next].focus(); tabs[next].click(); }
      });
    });
  });
  window.addEventListener('hashchange',showPanelFromHash);
  window.addEventListener('popstate',showPanelFromHash);
  showPanelFromHash();
  ['map-mode','show-symbols','show-facilities'].forEach(id=>$(id).addEventListener('change',drawFigures));
  document.querySelectorAll('#summary-classes input').forEach(input => input.addEventListener('change', renderSummary));
  document.querySelectorAll('[data-view]').forEach(button => button.addEventListener('click', () => { summaryView = button.dataset.view; renderSummary(); }));
  renderSummary();
  applyContextDefaults();
})(typeof window !== 'undefined' ? window : globalThis);
