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
  const api = {sources, contextDefaults, scenarioLabel, resolve, depthClass, scoringStatus};
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  if (typeof document === 'undefined') return;
  const $ = id => document.getElementById(id);
  function render() {
    const context = $('context').value;
    if (context !== 'haiti') { $('source').value = 'auto'; }
    $('source').disabled = context !== 'haiti';
    const model = resolve(context, $('source').value, $('event').value);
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
  applyContextDefaults();
})(typeof window !== 'undefined' ? window : globalThis);
