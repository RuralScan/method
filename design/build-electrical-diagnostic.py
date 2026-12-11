"""Render the pinned Artibonite diagnostic; no hazard analysis or scoring."""
from pathlib import Path
import json
from html import escape as esc
base=Path(__file__).parent
data=json.loads((base/'diagnostics/artibonite-electrical.json').read_text())
labels={'substation':'Substation','plant':'Plant','generator':'Generator','transformer':'Transformer','mounted_or_other_transformer':'Pole-mounted transformer'}
flags={
 'inventory_completeness_unknown':'Inventory completeness unknown',
 'current_operation_unverified':'Current operation unverified',
 'capacity_not_verified':'Capacity unverified',
 'source_fixme: location approximate':'Approximate mapped location; overlap applies only to that point',
 'source_dates_do_not_verify_current_condition':'Source dates do not verify current condition',
 'component_within_parent_site':'Nested component; do not add to its parent as a unique facility',
 'multiple_unverified_output_tags':'Multiple conflicting or unverified output tags; no capacity inference',
 'generator_source_method_conflict':'Diesel/gasification source–method tag conflict',
 'electricity_identity_unresolved_solar_thermal':'Held solar-thermal identity: electricity generation not established; excluded from electricity totals',
 'pole_mounted_not_ground_equipment':'Pole-mounted: ground flooding does not establish equipment inundation',
 'equipment_location: underground':'Underground: ground depth does not establish underground ingress',
 'equipment_location: indoor':'Indoor: building and equipment vulnerability unknown',
 'substation_apartment_tag_conflict':'Substation/apartment tag conflict; electrical identity uncertain'
}
def record(r):
 depth='—' if r['depth_m'] is None else f"{r['depth_m']:.2f} m"
 band={'0.09_to_lt1m':'0.09–<1 m','1_to_lt3m':'1–<3 m','ge3m':'≥3 m'}.get(r['deepest_positive_band'],'')
 result='Positive-depth overlap' if r['positive_depth_overlap'] else 'Outside mapped flood footprint — coverage interpretation unresolved'
 if r['positive_depth_overlap'] and r['has_blank_overlap']:result+='; part of polygon remains outside mapped footprint — unresolved'
 group='Held identity · excluded' if r['reporting_group']=='held_identity_record' else ('Site record' if r['reporting_group']=='site' else 'Generator/component record')
 relationships=''
 for key,title in [('parents','Parent site'),('children','Nested component')]:
  if r[key]:relationships+=f'<p>{title}: <a href="#electrical-{esc(r[key].replace("/","-"))}">{esc(r[key])}</a>. Counts overlap.</p>'
 return f'''<tr id="electrical-{esc(r['id'].replace('/','-'))}"><th scope="row"><a href="https://www.openstreetmap.org/{esc(r['id'])}">{esc(r['id'])}</a><br>{esc(r['name'] or 'Unnamed mapped record')}<br><span class="small">{esc(labels[r['category']])} · {group}</span></th><td>{result}<br><b>{depth}</b> {band}</td><td><ul>{''.join('<li>'+esc(flags[f])+'</li>' for f in r['flags'])}</ul>{relationships}</td></tr>'''
groups=[('Substation sites','substation','site'),('Plant sites','plant','site'),('Generator records','generator','component_or_generator_record'),('Transformer components','transformer','component_or_generator_record'),('Pole-mounted transformer components','mounted_or_other_transformer','component_or_generator_record'),('Held solar-thermal identity — excluded','generator','held_identity_record')]
summary=''
for label,category,group in groups:
 rows=[r for r in data['records'] if r['category']==category and r['reporting_group']==group]
 summary+=f'<tr><th scope="row">{label}</th><td>{len(rows)}</td><td>{sum(r["positive_depth_overlap"] for r in rows)}</td><td>{sum(not r["positive_depth_overlap"] and r["has_blank_overlap"] for r in rows)}</td></tr>'
block=f'''<!-- ARTIBONITE-DIAGNOSTIC:START -->
<details id="artibonite-electrical" class="electrical-diagnostic"><summary>Artibonite electrical infrastructure · real department diagnostic, separate from illustrative maps</summary>
<p class="notice"><b>{esc(data['scope'])}.</b> These results are not for the Sierra Leone maps above and are not an NbS opportunity-footprint result. Fixed diagnostic: changing the illustrative map controls, source, return period or class filters does not recalculate this panel.</p>
<h4>World Bank Haiti · RP25 electrical exposure</h4><p><b>{esc(data['scenario'])}.</b> Sites/components checked 11 December 2026; route diagnostic 10 December 2026. Horizontal cell size is not depth or proof of positional accuracy.</p>
<div class="exposure-infographic">
<article class="exposure-stat"><h4>Mapped electricity routes</h4><p class="stat-number">3.583<span>km overlapping positive depth</span></p><p>6.556 km mapped; 2.973 km outside mapped footprint, interpretation unresolved. Route length is separate from equipment counts.</p></article>
<article class="exposure-stat"><h4>Electrical sites</h4><p class="stat-number">5 of 7<span>mapped site records overlap positive depth</span></p><p>4 substations and 1 plant. Two site records fall wholly in blank cells; one positive-overlap substation also has an unresolved remainder.</p></article>
<article class="exposure-stat"><h4>Generators and components</h4><p class="stat-number">4 of 10<span>mapped records overlap positive depth</span></p><p>2 generators, 1 transformer and 1 pole-mounted transformer. Six records fall wholly in blank cells. Held solar-thermal record excluded.</p></article></div>
<p><b>Do not add site and component counts into unique facilities.</b> Transformer node/1227254934 is inside plant way/106695820; both overlap positive depth. Drouet plant and its nested generator both fall in blank cells. These are 18 mapped records, including one held identity, not 18 independent verified ground-level facilities.</p>
<div class="table-wrap"><table><caption>Separate reporting groups · records, not service capacity</caption><thead><tr><th>Group</th><th>Mapped records</th><th>Positive-depth overlap</th><th>Entirely blank / unresolved</th></tr></thead><tbody>{summary}</tbody></table></div>
<p><b>Held identity:</b> one solar-thermal record overlaps positive depth but electricity generation is not established. It remains visible below and excluded from electricity totals.</p>
<p><b>Coverage:</b> eight records fall entirely outside the mapped flood footprint — coverage interpretation unresolved. No record intersects valid zero-depth cells. Blank cells do not establish dry ground or prove missing modelling coverage. One substation polygon has both positive overlap and a blank remainder. No assessed wet-and-dry exposure percentage is reported.</p>
<p><b>Depth bands:</b> 0.09–&lt;1 m; 1–&lt;3 m; ≥3 m. All published positive depths count as overlap. No record encounters positive depth below 0.09 m. These bands are not damage thresholds.</p>
<details><summary>All 18 records · depth, identity, location and parent/component flags</summary><p>Depth is the containing-cell value for points, or maximum positive intersecting-cell depth for polygons. Classification uses unrounded values. Polygon overlap uses exact positive-area cell intersections, not centroids. Ground flood depth does not establish inundation inside or above-ground equipment.</p><div class="table-wrap"><table class="electrical-records"><thead><tr><th>Mapped record</th><th>Flood result / depth band</th><th>Uncertainty and relationships</th></tr></thead><tbody>{''.join(record(r) for r in data['records'])}</tbody></table></div></details>
<p>Completeness, current operation, equipment elevation, capacity and service connections remain unverified. No capacity weighting, outage estimate, customer count, NbS protection benefit or combined km-plus-count score is supported. These diagnostics do not lift the optional hotspot-priority hold.</p>
<p class="small">Sources: © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors (ODbL)</a>; pinned inventory and boundary hashes retained in the snapshot. <a href="https://datacatalogfiles.worldbank.org/ddh-published/0048128/3/DR0062969/Haiti_Flood_Hazard_Map_25yr_10m_res_Revised_June_2021.tif">World Bank revised June 2021 RP25 raster</a>. Live OSM links identify records; they may differ from the pinned extract. <a href="../diagnostics/artibonite-electrical.csv">Download record results and flags (CSV)</a> · <a href="../diagnostics/artibonite-electrical.json">Pinned snapshot and provenance</a> · <a href="../diagnostics/artibonite-electrical-verification.json">Verification results</a> · <a href="../diagnostics/README.md">Diagnostic methods and provenance</a>.</p>
</details>
<!-- ARTIBONITE-DIAGNOSTIC:END -->'''
p=base/'visual-method/03-opportunity.html';s=p.read_text()
if '<!-- ARTIBONITE-DIAGNOSTIC:START -->' in s:
 a=s.index('<!-- ARTIBONITE-DIAGNOSTIC:START -->');b=s.index('<!-- ARTIBONITE-DIAGNOSTIC:END -->')+len('<!-- ARTIBONITE-DIAGNOSTIC:END -->');s=s[:a]+block+s[b:]
else:s=s.replace('<details><summary>Counting rules and limits of this display</summary>',block+'\n<details><summary>Counting rules and limits of this display</summary>')
p.write_text(s)
