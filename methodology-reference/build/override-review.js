/* Shared read-only view of pinned pending candidates. No scientific evaluation or writes. */
(function () {
  'use strict';
  const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const words = value => String(value === 'ai' ? 'aridity index' : value ?? '').replace(/^.*__/, '').replaceAll('_', ' ').replace(/\bfmnr\b/g, 'FMNR').replace(/\banr\b/g, 'ANR');
  const num = value => value == null ? 'Unknown / not assigned' : Number(value).toLocaleString('en', {maximumFractionDigits: 4});
  const safeUrl = url => { try { const u = new URL(url); return ['https:', 'http:'].includes(u.protocol) ? u.href : ''; } catch (_) { return ''; } };
  const link = (url, label) => safeUrl(url) ? `<a href="${esc(safeUrl(url))}" target="_blank" rel="noopener noreferrer">${esc(label)}</a>` : esc(label);
  const details = (title, body, open=false) => `<details${open ? ' open' : ''}><summary>${esc(title)}</summary>${body}</details>`;
  const para = value => `<p>${esc(value)}</p>`;
  const table = (caption, headings, rows) => `<div class="ovr-table" tabindex="0" role="region" aria-label="${esc(caption)}"><table><caption>${esc(caption)}</caption><thead><tr>${headings.map(h => `<th scope="col">${esc(h)}</th>`).join('')}</tr></thead><tbody>${rows.map(row => `<tr>${row.map(cell => `<td>${esc(cell)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
  function validate(model) {
    if (model.format !== 'ruralscan.override-review.v2' || !/^[a-f0-9]{40}$/.test(model.revision) || model.activate !== false || model.runtime_integration !== 'not_established_by_candidate' || model.scientific_acceptance !== 'pending' || !model.source_status || !Array.isArray(model.records) || !model.records.length) throw Error('Unsupported review snapshot');
    const ids = new Set();
    for (const item of model.records) {
      const r = item.candidate;
      if (!r || r.status !== 'pending' || r.activate !== false || r.format !== 'ruralscan.t4-profile-candidate.v1' || ids.has(r.id) || !/^[a-z0-9_-]+$/.test(r.id) || !Array.isArray(r.profile?.scope) || !r.profile.scope.length || !['composite_scoping','precomputed_unit_index'].includes(r.profile.type)) throw Error('Snapshot contains an unsupported or non-pending candidate');
      ids.add(r.id);
    }
    if (model.review_worksheets) {
      const w = model.review_worksheets;
      if (!/^[a-f0-9]{40}$/.test(w.revision) || !Array.isArray(w.records) || w.records.length !== 3 || !Array.isArray(w.sources)) throw Error('Unsupported review worksheet');
      for (const r of w.records) {
        if (r.format !== 'ruralscan.override-review.v1' || r.status !== 'pending' || r.activate !== false || r.replaces.length || !r.scope.length || ids.has(r.id)) throw Error('Active or malformed worksheet');
        if (r.review_kind !== 'cold_component' && (r.relationship.score !== null || r.curves.length)) throw Error('Uncalibrated worksheet has a score');
        ids.add(r.id);
      }
    }
    return model;
  }
  const worksheets = model => model.review_worksheets?.records || [];
  const scopes = model => [...model.records.flatMap(i => i.candidate.profile.scope), ...worksheets(model).flatMap(r => r.scope)];
  function selectWorksheets(model, practice='', family='', id='') {
    return worksheets(model).filter(r => (r.id === id || !(model.historical_worksheet_ids || []).includes(r.id)) && (!id || r.id === id || id === 'forest_restoration') && r.scope.some(s => (!practice || s.nbs_id === practice) && (!family || s.family_id === family)));
  }
  const worksheetTitle = r => ({cold_component:'Forest restoration: cold component only', moisture_component:'Forest restoration: moisture calibration held', independent_ecosystem_gate:'Forest restoration: ecosystem safeguard'})[r.review_kind];
  function worksheetCard(r, model) {
    const w = model.review_worksheets, base = `https://github.com/RuralScan/evidence/blob/${w.revision}/suitability/overrides/reviews/forest-restoration-2026-12-11/`;
    const scope = table('Declared forest-restoration scope', ['Family','Subpractice','Pathway'], r.scope.map(s => [words(s.family_id),s.subpractice_ids.map(words).join(', '),s.pathways.map(words).join(', ')]));
    const evidence = r.source_refs.map(ref => {
      const src = w.sources.find(s => s.source_id === ref.source_id);
      return `<li>${src ? link(src.url,src.citation) : esc(ref.source_id)}<p>${esc(ref.locator)} · ${esc(ref.role)}</p><code>${esc(ref.source_id)}</code></li>`;
    }).join('');
    let relationship = '<p>No numerical function or default score. Combined climate support remains unresolved when no applicable moisture rule exists.</p>';
    if (r.review_kind === 'cold_component') {
      const p = {inputs:{thermal_mean:{unit:'°C'},thermal_days:{unit:'days'}}};
      relationship = '<p><strong>Cold component only — not whole climate suitability or opportunity area.</strong> Minimum of the two proposed memberships. These curves illustrate analyst choices; they do not evaluate an area or establish forest transfer.</p>';
      relationship += `<div class="ovr-curves">${r.curves.map((c,i)=>curve(c,p,i)).join('')}</div>`;
      relationship += table('Proposed cold functions', ['Input','Function'], leaves(r.relationship.score).map(n=>[words(n.input),formula(n)]));
      relationship += table('Proposed separate cold screens', ['Input','Exclude when'], r.relationship.screens.map(s=>[words(s.input),`${s.operator === 'lt' ? '<' : s.operator} ${s.threshold}`]));
      relationship += '<p>Equality passes the strict screens. Source climate-belt boundaries differ. No combined-score cutoff, weight or hectare multiplier.</p>';
    } else if (r.review_kind === 'independent_ecosystem_gate') {
      relationship = '<p><strong>Planting no-conversion principle already adopted; preserved.</strong> Spatial binding and explicit regeneration application remain pending. No blanket grassland or wetland mask.</p>' + table('Proposed ecosystem gate states', ['State','Meaning'], Object.entries(r.relationship.states).map(([state,meaning])=>[words(state),meaning]));
    }
    return `<article class="ovr-card" id="rule-${esc(r.id)}"><h3>${esc(worksheetTitle(r))}</h3>${(model.historical_worksheet_ids||[]).includes(r.id)?'<p class="ovr-notice"><strong>Historical worksheet.</strong> Preserved unchanged. <a href="#overrides/forest_restoration">Open the current pending combined-climate proposal</a>.</p>':''}<p class="ovr-id">${esc(r.id)}</p><dl class="ovr-lifecycle"><div><dt>Scientific proposal</dt><dd>Pending · ${esc(words(r.readiness))}</dd></div><div><dt>Runtime</dt><dd>Not active · non-executable worksheet</dd></div><div><dt>Replacements</dt><dd>None</dd></div></dl>${relationship}${scope}<h4>Fallback trigger and selection policy</h4>${para(r.trigger)}${para(r.selection_policy)}<h4>Mechanism</h4>${para(r.mechanism)}<h4>What sources report</h4>${para(r.source_claim)}<h4>Analyst choices</h4>${para(r.analyst_choice)}${details('Evidence IDs, citations and locators',para(r.evidence_ids.join(' · '))+'<ul>'+evidence+'</ul>',true)}${details('Bindings and unknown states',para(r.binding)+para(r.unknown_policy),true)}${details('Replacement policy and approval still required',para(r.replacement_policy)+para(r.approval_remaining),true)}<p>${link(base+'README.md','Full review and behavior cases')} · ${link(base+'proposed-overrides.csv','Authoritative review worksheet')} · ${link(base+'evidence-audit.csv','Source audit')} · <a href="#overrides/${esc(r.id)}">Link to this review</a></p><p>Review-input revision: <code>${esc(w.revision)}</code>. Separate from the typed candidate catalogue; synthesis does not discover this worksheet automatically.</p></article>`;
  }
  function select(model, practice = '', family = '', id = '') {
    if (id === 'forest_restoration') {practice = id; id = '';}
    return model.records.filter(({candidate:r}) => (!id || r.id === id) && r.profile.scope.some(s => (!practice || s.nbs_id === practice) && (!family || s.family_id === family)));
  }
  function expression(node) {
    return node.kind === 'minimum' ? `minimum(${node.children.map(expression).join(', ')})` : `${words(node.input)} support`;
  }
  function title(r) {
    if(r.id === 'forest_restoration__native_forest_woodland__climate_fallback_v1') return 'Forest restoration: proposed global moisture and cold convention';
    // Presentation labels only. Scope, coefficients and decisions come from the record.
    const labels = {planted_silvoarable:'Planted silvoarable', regeneration_farmland:'Farmer-managed / assisted natural regeneration (FMNR / ANR)', planted_silvopastoral:'Planted silvopastoral', tidal_coastal:'Mangrove restoration'};
    return [...new Set(r.profile.scope.map(s => s.family_id.endsWith('__silvopastoral') && s.pathways?.length && s.pathways.every(p=>p === 'planted') ? 'Planted silvopastoral' : labels[s.family_id.split('__').pop()] || words(s.family_id)))].join(' / ');
  }
  function leaves(node) { return node.kind === 'minimum' ? node.children.flatMap(leaves) : [node]; }
  function formula(node) {
    const transform = node.kind === 'log_logistic' ? 'ln(x)' : 'x';
    const lo = node.kind === 'log_logistic' ? `ln(${node.x20})` : String(node.x20);
    const hi = node.kind === 'log_logistic' ? `ln(${node.x80})` : String(node.x80);
    return `support(x) = 1 / (1 + exp(−2 ln(4) × ((${transform} − ${lo}) / (${hi} − ${lo}) − 1/2)))`;
  }
  function condition(screen, profile) {
    return `${words(screen.input)} ${{lt:'<',le:'≤',gt:'>',ge:'≥'}[screen.operator]} ${screen.threshold} ${profile.inputs[screen.input].unit}`;
  }
  function brief(r) {
    const p = r.profile;
    return p.type === 'composite_scoping'
      ? leaves(p.score).map(n => `${words(n.input)}: ${words(n.kind)}, 20% at ${n.x20}, 80% at ${n.x80} ${p.inputs[n.input].unit}`).join('; ')
      : `Native ${p.score_input} unchanged; ${p.area_to_hectares} × ${p.area_input} gives source estimated hectares, reported separately.`;
  }
  function sourceState(ref, model) {
    const state = model.source_status[ref.source_id];
    if (!state) return '<p>Register status unavailable. No source admission or finding review inferred.</p>';
    const states = Object.entries(state.review_states).map(([key,value]) => `${words(key)}: ${value}`).join('; ');
    return `<p><strong>Source register:</strong> ${state.registered ? 'Source ID registered' : 'No matching source ID in this register observation'}. <strong>Extraction:</strong> ${esc(words(state.extraction_status || 'not recorded'))}.</p><p><strong>Finding review:</strong> ${state.finding_count ? `${esc(state.finding_count)} source-linked units (${esc(states)}). These counts do not establish support for this particular relationship.` : 'No source-linked Evidence Register units; no finding Keep can be inferred.'}</p><p>${esc(model.source_observation || 'Pinned source/EV observation at '+model.revision)}. Registration, claim admission and numerical-convention approval are separate decisions.</p>`;
  }
  function currentSourceStatus(queue, model) {
    const sources = new Map(queue.registers.SRC_source_register.map(s=>[s.source_id,s]));
    const units = queue.registers.EV_evidence_register, findings = queue.evidence_hierarchy.findings;
    const result = {};
    for (const id of new Set(model.records.flatMap(i=>i.candidate.evidence_refs.map(r=>r.source_id)))) {
      const rows = units.filter(u=>u.source_id===id), states = {};
      for (const row of rows) {
        const state = findings[row.evidence_id]?.review_status;
        if (!['reviewed_kept','pending','held','rejected'].includes(state)) throw Error('Invalid finding status');
        states[state]=(states[state]||0)+1;
      }
      result[id]={registered:sources.has(id),extraction_status:sources.get(id)?.extraction_status || null,finding_count:rows.length,review_states:states};
    }
    return result;
  }
  function forestConvention(item, model) {
    const review = model.forest_review;
    if(!review || item.candidate.id !== review.candidate_id) return '';
    const node=leaves(item.candidate.profile.score).find(n=>n.input==='ai');
    const exponent=Math.log(16)/Math.log(node.x80/node.x20), midpoint=Math.sqrt(node.x20*node.x80);
    const power = Math.abs(exponent-2)<1e-12 ? "²" : "^"+num(exponent);
    const expression = `AI${power} / (AI${power} + ${num(Math.pow(midpoint,exponent))})`;
    const values=[0,.03,node.x20,.1,node.x80,.3].map(x=>[num(x),num(x===0?0:1/(1+Math.pow(midpoint/x,exponent)))]);
    const registration=model.registration_review;
    const admission=registration ? `<h4>Source registration and claim review</h4><p>${esc(registration.prepared_status)} ${link(registration.url,'Registration PR #189')} · ${link(registration.audit_url,'Source admission audit')}</p><p><strong>Current published registration:</strong> ${registration.source_ids.map(id=>esc(id)+': '+(model.source_status[id]?.registered ? 'recorded' : 'not recorded in this observation')).join('; ')}. ${esc(model.source_observation || 'Pinned observation at '+model.revision)}.</p><p>Bastin remains context-only; intervention-claim inclusion is held. Mesa-Sierra has conditional native-restoration scope. Neither source calibrates annual AI membership. Verified local team-library copies do not establish remote SharePoint sync.</p>` : '';
    const alternatives=review.choices.map(c=>`<h5>${esc(c.label)}</h5>${para(words(c.role))}${curve(c,item.candidate.profile,0)}`).join('');
    return `<section class="ovr-reasoning"><h4>Original moisture proposal · status at submission</h4><p class="ovr-formula">${esc(expression)}</p><p>AI = precipitation / reference evapotranspiration. Membership is 20% at AI ${num(node.x20)} and 80% at AI ${num(node.x80)}. Positive dry tail; zero gives zero; missing stays unknown. No hard dry cutoff.</p><p><strong>Analyst planning convention, not fitted restoration success.</strong> Aridity-zone boundaries inform the anchors; literature supports water-supply/evaporative-demand limitation and native dry-forest/open-woodland scope. It does not empirically calibrate these memberships.</p>${admission}${table('Proposed moisture values', ['AI','Moisture support'],values)}<p>Climate support = minimum(moisture support, minimum(cold mean support, cold duration support)). This climate component is not whole suitability or an opportunity-area estimate. No score × hectares.</p><p>Independent ecosystem safeguards remain required. Native open habitats must not be converted; appropriate open-woodland structure is retained, with no imported canopy-closure or 10% canopy mask. Unknown baseline remains unresolved. Known water refuges are conditional and unscored. The adopted planting no-conversion principle is preserved; spatial binding and regeneration extension remain pending.</p>${details('Sensitivity alternatives · not confidence intervals','<p>Recommended convention and alternative analyst choices use the same display range. The agroforestry curve is a comparison, not a forest rule.</p>'+alternatives)}<p>${link(review.base_url+'README.md','Moisture review and mechanism')} · ${link(review.base_url+'source-audit.csv','Source identity and acquisition audit')} · ${link(review.base_url+'review-choices.csv','Authoritative sensitivity choices')} · ${link(review.base_url+'curve-values.csv','Curve values')}</p></section>`;
  }
  function overview(model) {
    return '<nav class="ovr-index" aria-label="Proposed override rules">'+model.records.map(({candidate:r})=>`<a href="#overrides/${esc(r.id)}"><strong>${esc(title(r))}</strong><span>${esc(brief(r))}</span><small>${esc(r.status)} · inactive</small></a>`).join('')+selectWorksheets(model).map(r=>`<a href="#overrides/${esc(r.id)}"><strong>${esc(worksheetTitle(r))}</strong><small>Pending · non-executable review</small></a>`).join('')+'</nav>';
  }
  function curve(item, p, index) {
    const pts = item.points, lo = pts[0][0], hi = pts[pts.length-1][0];
    const x = v => 48 + (v-lo)/(hi-lo)*350, y = v => 140-v*110;
    const path = pts.map(([a,b], i) => `${i?'L':'M'}${x(a).toFixed(2)},${y(b).toFixed(2)}`).join(' ');
    const title = `${words(item.input)} membership — original proposal`;
    const unit = p.inputs[item.input].unit;
    return `<figure class="ovr-curve"><svg viewBox="0 0 440 192" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><path class="ovr-axis" d="M48 30V140H398"/><text x="36" y="35" text-anchor="end">1</text><text x="36" y="145" text-anchor="end">0</text><path class="ovr-line" d="${path}"/>${[[item.x20,.2],[item.x80,.8]].map(([a,b]) => `<circle cx="${x(a)}" cy="${y(b)}" r="4"/><text x="${x(a)}" y="${y(b)-10}" text-anchor="middle">${num(a)} → ${b}</text>`).join('')}<text x="48" y="160">${num(lo)}</text><text x="398" y="160" text-anchor="end">${num(hi)}</text><text x="223" y="184" text-anchor="middle">${esc(words(item.input))} (${esc(unit)})</text></svg><figcaption>Figure ${index+1}. ${esc(title)}. Displayed range is not an exclusion range.</figcaption></figure>`;
  }
  function renderCard(item, model) {
    const r = item.candidate, p = r.profile, j = r.justification;
    const isForest = r.id === model.forest_review?.candidate_id;
    const source = `https://github.com/RuralScan/evidence/blob/${model.revision}/suitability/overrides/candidates/${r.id}.json`;
    const scope = table('Declared intervention scope', ['Practice','Family','Subpractice','Pathway'], p.scope.map(s => [words(s.nbs_id), words(s.family_id), s.subpractice_ids.map(words).join(', '), s.pathways ? s.pathways.map(words).join(', ') : 'No pathway predicate declared']));
    const inputs = table('Proposed inputs and bindings', ['Input','Canonical variable','Dataset release','Unit'], Object.entries(p.inputs).map(([k,v]) => [words(k),v.variable,v.dataset_id,v.unit]));
    let relationship;
    if (p.type === 'composite_scoping') {
      relationship = `<p class="ovr-formula">${esc(expression(p.score))}</p><p>Membership describes climatic limitation, not establishment probability or an area fraction. The continuous curve and separate screens serve different purposes.</p><div class="ovr-curves">${item.curves.map((c,i) => curve(c,p,i)).join('')}</div>`;
      relationship += table('Exact continuous functions', ['Input x','Function','Boundary and units'], leaves(p.score).map(n => [words(n.input), formula(n), `${p.inputs[n.input].unit}; ${n.kind === 'log_logistic' ? 'x = 0 gives support 0; negative input invalid' : 'Logistic tails retained'}. Missing input stays unknown.`]));
      relationship += table('Separate exclusion screens', ['Screen','Condition','Mapped water may bypass this screen'], p.screens.map(s => [words(s.id), condition(s,p), s.water_bypass ? 'Conditional pathway only; no score or automatic hectares' : 'No']));
      relationship += `<p>Combined-score cutoff: ${p.combined_score_cutoff === null ? 'none' : esc(p.combined_score_cutoff)}. Criterion weight: ${p.weight === null ? 'not assigned' : esc(p.weight)}.</p>`;
      const t = p.thermal_season;
      if(t) relationship += `<h4>Temperature-only cold inputs</h4><p>Reconstruct ${t.month_lengths.reduce((a,b)=>a+b,0)} daily temperatures by periodic linear interpolation between monthly means. Count all days at or above ${esc(t.threshold)} ${esc(p.inputs[t.input].unit)} and average their temperatures. Complete zero qualifying days gives support ${esc(t.empty_season_score)}; an incomplete monthly series stays unknown. Water-limited growing-season products cannot substitute for these independent cold inputs.</p>`;
      relationship += '<p>Strict lower screens retain equality. Missing climate remains unknown; a known independent cold, host or legal exclusion still applies. Mapped water refuges stay conditional and unscored. Retention-only parklands and mismatched pathways receive no inherited recruitment exclusion.</p>';
    } else {
      relationship = `<p class="ovr-formula">Score = native ${esc(p.score_input)} where ${esc(p.area_input)} &gt; 0</p><p>Keep the source score unchanged. Support polygons are not restoration footprints. Zero modelled area and missing coverage have different meanings.</p><p>Source area conversion: ${esc(p.area_to_hectares)} hectares per km². Allocation policy: ${esc(words(p.area_policy))}. No score-weighted hectares or polygon-area proration.</p>`;
      relationship += table('Score and area have different meanings', ['Case','Score','Source estimated hectares'], [
        ['Whole source unit','Preserve native score',`${p.area_to_hectares} × ${p.area_input}, once per source unit`],
        ['Partial unit; no verified loss allocation','Preserve native score','Point estimate unknown; allocation interval 0 to whole-unit estimate'],
        ['Zero modelled area and zero score','No modelled restorable area in this release','0'],
        ['Missing coverage or geometry','Unknown','Unknown; no complete finite AOI bounds'],
        ['Inconsistent zero values or invalid inputs','Validation fails','No area calculation']]);
      relationship += '<p>Union overlapping areas of interest and deduplicate source unit IDs before totals. Allocation bounds are not confidence intervals. A separately verified eligible-loss footprint and spatial adapter are required for pixel intersections. Rasterising support polygons does not create that footprint.</p>';
    }
    const examples = model.examples.filter(e => e.candidate_id === r.id).map(e => {
      const v = e.result;
      return details(e.id === 'mangrove-partial-unit' ? 'Worked example: synthetic partial unit' : e.id === 'forest-native-dry-woodland' ? 'Worked example: synthetic dry woodland climate' : 'Worked example: selected climate reference', `<p>${e.id === 'mangrove-partial-unit' ? 'Synthetic arithmetic only; not a mapped restoration unit.' : (e.id === 'forest-native-dry-woodland' ? 'Synthetic inputs, not an observed restoration site. Host/legal context unresolved; no eligible hectares.' : 'Selected contradiction check; host/legal context unresolved. Not global validation or site eligibility.')}</p>${table('Reference-evaluator output', ['State','Score','Point estimate (ha)','Lower allocation bound (ha)','Upper allocation bound (ha)'], [[words(v.state),num(v.score),num(v.area_ha),num(v.area_lower_ha),num(v.area_upper_ha)]])}<pre>${esc(JSON.stringify(e.inputs,null,2))}</pre>`);
    }).join('');
    const evidence = r.evidence_refs.map(ref => `<li>${link(ref.url,ref.citation)}<p><strong>Locator:</strong> ${esc(ref.locator)}</p><p><strong>What this reference supports:</strong> ${esc(ref.claim_role)}</p>${sourceState(ref,model)}<code>${esc(ref.source_id)}</code></li>`).join('');
    const sourceIds = [...new Set(r.evidence_refs.map(ref=>ref.source_id))];
    const registered = sourceIds.filter(id=>model.source_status[id]?.registered).length;
    const findingCount = sourceIds.reduce((sum,id)=>sum+(model.source_status[id]?.finding_count || 0),0);
    return `<article class="ovr-card" id="rule-${esc(r.id)}"><h3>${esc(title(r))}</h3><p class="ovr-id">${esc(r.id)}</p><dl class="ovr-lifecycle"><div><dt>Reference code</dt><dd>Implemented for review</dd></div><div><dt>Source registration</dt><dd>${registered} of ${sourceIds.length} source IDs registered</dd></div><div><dt>Linked finding records</dt><dd>${findingCount ? `${findingCount} source-linked units; see status below` : 'No linked finding records'}</dd></div><div><dt>Scientific status at submission</dt><dd>${esc(words(r.status))}</dd></div><div><dt>Activated by candidate file</dt><dd>${r.activate === false ? 'No · inactive candidate' : 'Unsupported'}</dd></div></dl><p>Code is present in the pinned evidence revision; software merge and validation do not approve the science. Production spatial integration is not established by this candidate. Source-level finding review is shown with each citation. ${esc(model.source_observation || "Pinned source/EV observation at "+model.revision)}. Registration does not itself admit a claim or approve this numerical convention.</p>${para(j.rationale)}${forestConvention(item,model)}${scope}<section class="ovr-reasoning"><h4>What the sources report</h4>${para(j.source_relationship)}<h4>Mechanism interpretation</h4>${para(j.mechanism)}<h4>Analyst choices and transfer assumptions</h4>${para(j.analyst_choices)}${para(j.transfer_limits)}</section>${details('Quantitative relationship and separate screens',relationship,true)}${examples}${details('Evidence, citations, locators and recorded review status','<p>Source admission is separate from finding Keep and relationship acceptance. These bibliographic references are not invented Evidence Register units. The observation date or pinned revision below identifies the source and finding records being shown. Candidate provenance remains unchanged.</p><ul class="ovr-sources">'+evidence+'</ul>',isForest)}${details('Dataset bindings and area accounting',inputs+para(j.binding)+'<h4>Area accounting</h4>'+para(j.area_accounting))}${details('Intended replacements and remaining approval', '<h4>Replacement intention</h4>'+para(j.replacement_policy)+'<h4>Approval still required</h4>'+para(j.approval_remaining)+'<p>Exact variable-withdrawal lists, mapping fingerprints, dependencies, supersession decisions and an authenticated acceptance receipt are not supplied by this pending candidate. No prior rule is withdrawn. A source Keep or successful software test cannot supply these missing decisions.',true)}<p>${link(source,'Exact candidate at this revision')} · <a href="#overrides/${esc(r.id)}">Link to this rule</a></p><details><summary>Exact profile and candidate fingerprint</summary><p>Candidate SHA-256: <code>${esc(item.sha256)}</code></p><pre>${esc(JSON.stringify(p,null,2))}</pre></details></article>`;

  }
  function routeId(hash) { return hash.startsWith('#overrides/') ? hash.slice(11) : ''; }
  function numberCaptions(root) {
    const main = root.closest('main'), scope = main?.dataset.captionScope || '3.2';
    for (const [selector,label] of [['figcaption','Figure'],['caption','Table']]) {
      let next = 0;
      for (const caption of (main || document).querySelectorAll(selector)) {
        if (root.contains(caption)) continue;
        const prefix = `${label} ${scope}.`;
        if (caption.textContent.startsWith(prefix)) next = Math.max(next, parseInt(caption.textContent.slice(prefix.length),10) || 0);
      }
      for (const caption of root.querySelectorAll(selector)) {
        caption.textContent = `${label} ${scope}.${++next}. ` + caption.textContent.replace(/^(Figure|Table) [\d.]+\s*/, '');
      }
    }
  }
  async function mount(root) {
    try {
      const response = await fetch(new URL(root.dataset.source, document.baseURI));
      if (!response.ok) throw Error('Snapshot unavailable');
      const model = validate(await response.json());
      const practices = [...new Set(scopes(model).map(s=>s.nbs_id))].sort();
      root.innerHTML = `<p class="ovr-notice"><strong>Original submissions · status at the pinned revision.</strong> An override records a deliberate relationship when pooling literature findings would not answer the suitability question. Read the source findings, mechanism and analyst choices separately. The December 2026 method decisions are recorded separately. These cards preserve the submitted versions.</p><p>Select a rule below to inspect its function, exclusion screens, source evidence and outstanding decisions without leaving this page.</p>${overview(model)}${details('Earlier forest review worksheets · history','<p>Preserved review history; newer combined climate proposal is above. No earlier record is rewritten, approved or activated.</p>'+worksheets(model).filter(r=>(model.historical_worksheet_ids||[]).includes(r.id)).map(r=>`<p><a href="#overrides/${esc(r.id)}">${esc(worksheetTitle(r))} · historical worksheet</a></p>`).join(''))}<div class="ovr-filters"><label>Practice<select data-practice><option value="">All practices</option>${practices.map(p => `<option value="${esc(p)}">${esc(words(p))}</option>`).join('')}</select></label><label>Family<select data-family></select></label><a href="#overrides" data-reset>Show all rules</a></div><p data-count role="status"></p><div data-cards></div>${details('Snapshot provenance and downloads',`<p>The authoritative override CSV generates typed candidates; this view projects those candidates and the source/evidence registers. Forest-restoration review worksheets are a separate, explicitly pinned non-executable input; their provenance is shown on each card. It is not another rule store. Earlier OVR dashboard projections do not establish current acceptance or active mappings.</p><p>${link(model.summary_url,'Scientific review summary')} · ${(model.catalogues || [{url:model.source_csv}]).map((c,i)=>link(c.url,i?'Append-only catalogue addition':'Original catalogue')).join(' · ')} · <a href="${esc(root.dataset.source)}">Download review snapshot</a></p><p>Evidence revision: <code>${esc(model.revision)}</code>. Candidate and scientific status are recorded at this revision. Source and finding status refresh from the current published evidence base; each card identifies that observation or an explicit pinned fallback. The historical evidence edition elsewhere in this site retains its own pin.</p>`)}`;

      const practice = root.querySelector('[data-practice]'), family = root.querySelector('[data-family]');
      function families() {
        const fs = [...new Set(scopes(model).filter(s => !practice.value || s.nbs_id === practice.value).map(s=>s.family_id))].sort();
        family.innerHTML = '<option value="">All families</option>'+fs.map(f => `<option value="${esc(f)}">${esc(words(f))}</option>`).join('');
      }
      function render() {
        const id = routeId(location.hash);
        if (id) { practice.value=''; families(); }
        const items = select(model, practice.value, family.value, id);
        const reviews = selectWorksheets(model, practice.value, family.value, id);
        root.querySelector('[data-count]').textContent = `${items.length} typed candidates · ${reviews.length} non-executable reviews · no active relationships`;
        root.querySelector('[data-cards]').innerHTML = items.map(i => renderCard(i,model)).join('') + reviews.map(r=>worksheetCard(r,model)).join('') || '<p>No matching pending rule in this snapshot.</p>';
        numberCaptions(root);
      }
      function filter() { if (routeId(location.hash)) history.replaceState(null,'','#overrides'); render(); }
      practice.addEventListener('change',()=>{families();filter();}); family.addEventListener('change',filter);
      root.querySelector('[data-reset]').addEventListener('click',event=>{event.preventDefault();practice.value='';families();history.replaceState(null,'','#overrides');render();});
      window.addEventListener('hashchange',()=>{if(location.hash === '#overrides'){practice.value='';families();}render();});
      families();render();
      fetch('https://raw.githubusercontent.com/RuralScan/evidence/main/publication/review-queue.json',{cache:'no-store',signal:AbortSignal.timeout(30000)})
        .then(r=>{if(!r.ok)throw Error('Current register unavailable');return r.json();})
        .then(q=>{model.source_status=currentSourceStatus(q,model);model.source_observation='Current published source/EV records loaded '+new Date().toLocaleString();render();})
        .catch(()=>{model.source_observation='Current source/EV status unavailable; showing pinned observation at '+model.revision;render();});
    } catch (error) { root.innerHTML='<p role="alert">Pending rule snapshot unavailable or unsupported. No active rule is inferred. Reload to retry.</p>'; }
  }
  const api={validate,select,renderCard,expression,formula,brief,overview,sourceState,routeId,safeUrl,selectWorksheets,worksheetCard,currentSourceStatus,forestConvention};
  if(typeof module!=='undefined') module.exports=api;
  if(typeof document!=='undefined') { const start=()=>document.querySelectorAll('[data-override-review]').forEach(mount); if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start(); }
})();
