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
  const assets = [
    {name: 'Rural roads', unit: 'segments', symbol: 'line'},
    {name: 'Schools', unit: 'records', symbol: 'square'},
    {name: 'Health facilities', unit: 'records', symbol: 'cross'},
    {name: 'Populated areas', unit: 'area records', symbol: 'circle'}
  ];
  function exampleSummary(classes) {
    const selected = new Set(classes.filter(c => ['low','medium','high'].includes(c)));
    return assets.map(asset => ({...asset, selected: selected.size, unresolved: 1, inventory: 4}));
  }
  const api = {exampleSummary, sources, contextDefaults, scenarioLabel, resolve, depthClass, scoringStatus};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;
  const $ = id => document.getElementById(id);
  let summaryView = 'table';
  function drawFigures() {
    const points = [[90,135],[150,185],[210,125],[215,260]];
    $('asset-maps').innerHTML = assets.map((asset, i) => {
      const marks = points.map(([x,y]) => asset.symbol === 'line'
        ? `<path d="M${x-15},${y+12} L${x},${y} L${x+15},${y-10}" stroke="#1f2a26" stroke-width="4" fill="none"/>`
        : asset.symbol === 'square' ? `<rect x="${x-5}" y="${y-5}" width="10" height="10" fill="#1f2a26" stroke="white"/>`
        : asset.symbol === 'cross' ? `<path d="M${x-6},${y}H${x+6}M${x},${y-6}V${y+6}" stroke="white" stroke-width="6"/><path d="M${x-6},${y}H${x+6}M${x},${y-6}V${y+6}" stroke="#1f2a26" stroke-width="3"/>`
        : `<circle cx="${x}" cy="${y}" r="6" fill="#1f2a26" stroke="white"/>`).join('');
      return `<figure><svg viewBox="0 0 300 340" role="img" aria-label="${asset.name}: illustrative layout, three positive-depth ${asset.unit} and one unresolved; not a geographic map">
      <defs><pattern id="unknown-${i}" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M0 7L7 0" stroke="#c3cbc6" stroke-width="1"/></pattern><clipPath id="area-${i}"><path d="M60 60L135 40L235 65L258 140L246 285L170 312L65 267L42 160Z"/></clipPath></defs>
      <rect width="300" height="340" fill="#e9eff2"/><path d="M34 24L166 13L276 54L283 291L182 332L33 285L12 144Z" fill="#f1f1ee" stroke="#aab3ae"/>
      <g clip-path="url(#area-${i})"><rect x="40" y="40" width="220" height="280" fill="url(#unknown-${i})"/><path d="M60 82H120V220H60Z" fill="#bedcea"/><path d="M120 66H180V234H120Z" fill="#6daccb"/><path d="M180 82H242V214H180Z" fill="#245974"/></g>
      <path d="M60 60L135 40L235 65L258 140L246 285L170 312L65 267L42 160Z" fill="none" stroke="#1f2a26" stroke-width="2"/>${marks}<text x="14" y="328" font-size="10" fill="#51605a">ILLUSTRATIVE · NOT GEOGRAPHIC</text></svg><figcaption>${asset.name}<span class="small" style="display:block">${asset.symbol === 'line' ? 'Line: road segment' : asset.symbol === 'square' ? 'Square: school record' : asset.symbol === 'cross' ? 'Cross: health-facility record' : 'Circle: populated-area record'}</span></figcaption></figure>`;
    }).join('');
  }
  function renderSummary() {
    const classes = Array.from(document.querySelectorAll('#summary-classes input:checked')).map(el => el.value);
    const rows = exampleSummary(classes);
    $('summary-status').textContent = `Selected: ${classes.length ? classes.join(' + ') : 'no depth classes'}. Illustrative counts only; unresolved records stay separate.`;
    $('summary-rows').innerHTML = rows.map(row => `<tr><th scope="row">${row.name} (${row.unit})</th><td>${row.selected}</td><td>${row.unresolved}</td><td>${row.inventory}</td></tr>`).join('');
    $('summary-bars').innerHTML = rows.map(row => `<div class="bar-row"><span>${row.name}</span><div class="bar-track" role="img" aria-label="${row.selected} of 4 illustrative ${row.unit} in selected classes"><div class="bar-fill" style="width:${row.selected/4*100}%"></div></div><span>${row.selected} ${row.selected === 1 ? row.unit.replace(/s$/, '') : row.unit}</span></div>`).join('');
    $('summary-caption').textContent = `${summaryView === 'table' ? 'Table' : 'Plot'} 3.5 · Illustrative mapped records by selected depth class.`;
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
    $('depth-demo').hidden = !model.supported;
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
  drawFigures();
  document.querySelectorAll('#summary-classes input').forEach(input => input.addEventListener('change', renderSummary));
  document.querySelectorAll('[data-view]').forEach(button => button.addEventListener('click', () => { summaryView = button.dataset.view; renderSummary(); }));
  renderSummary();
  applyContextDefaults();
})(typeof window !== 'undefined' ? window : globalThis);
