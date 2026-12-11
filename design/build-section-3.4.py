from pathlib import Path
import csv,json,hashlib,subprocess,argparse
parser=argparse.ArgumentParser(description='Export a read-only Section 3.4 display snapshot; does not run synthesis.')
parser.add_argument('evidence_snapshot',type=Path)
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]; ep=args.evidence_snapshot.resolve(); e=json.loads(ep.read_text())
visual=list(csv.DictReader((root/'priority/classifications/visual_variables.csv').open()))
lines=(root/'priority/visual-scope.md').read_text().splitlines(); rows=[x for x in lines if x.startswith('| ')][1:10]
meta={
'drought':('FAO Annual Agricultural Stress Index, Season 1, 1984–2025; cropland or grassland.','Years with >30% affected / 42 × 100; administrative values delivered on a 30-arcsecond grid. All 42 valid years required.','research/2026-12-06-agricultural-drought-frequency.md'),
'flood':('JRC / CEMS raw river-inundation depth; global RP20. Haiti override: World Bank revised June 2021 RP25.','Metres; JRC approximately 90 m, Haiti World Bank 10 m. Keep selected model/event visible. Different defaults are not a matched-event comparison.','infrastructure/2026-12-10-flood-dataset-policy.md'),
'erosion':('GloSEM: broad global context and finer cropland candidates; source depends on land-system coverage.','Modelled soil loss, tonnes/ha/year. GloSEM 1.3 2019 is cropland-only; do not fill forest or other land with cropland estimates.','research/2026-11-26-soil-erosion-binding.md'),
'heat':('CHIRTS-ERA5 daily maximum temperature, baseline 1991–2020.','Mean annual days with Tmax >35°C. Complete-record zero only; frequency is not a calibrated livelihood-loss estimate.','research/2026-12-05-rural-heat-evidence.md'),
'poverty':('World Bank GSAP Fall 2026; poor300_ln, estimates aligned to 2024; $3/day, 2021 PPP.','Fraction × 100. Published subnational survey areas; all population, not rural-only. Select FY2027 income-tier reference.','research/2026-11-25-poverty-context-calibration.md'),
'food':('Applicable IPC acute area-phase assessment; retain native phase and assessment period.','Haiti inspected period: September 2026–February 2027. Phase 5 flag mandatory. Acute, chronic and FIES prevalence are different measures.','research/2026-11-27-food-insecurity-approved.md'),
'biod':('BII 2020 provisional coarse context (approximately 10 km) and Key Biodiversity Areas geometry.','Depletion = 100 − BII; combine with KBA distance by taking higher class. Both inputs required; KBA access/geometry remains a separate binding check.','conservation/README.md'),
'carbon':('Soil: OpenLandMap v20250204, 0–30 cm; woody aboveground: ESA CCI v7, nominal 1 km.','t C/ha over stated periods. Soil: 2000–2005 minus 2020–2022 blocks; woody: 2010–2020. Components separate; combined pilot score Unassessed.','research/2026-12-04-combined-carbon-classification-proposal.md'),
'water':('WRI Aqueduct 4.0 baseline annual; bws_raw, bws_cat, bws_label.','Basin support; baseline targets 2019. Use producer category, not rounded ratios. Preserve arid/low-use and physical-scarcity flags.','research/2026-11-25-water-stress-four-classes.md')}
ev={x['evidence_id']:x for x in e['registers']['EV_evidence_register']};src={x['source_id']:x for x in e['registers']['SRC_source_register']}
rr={r['variable_id']:r for r in e['recipes']['agroforestry']['T6_nbs_scorecard'] if r.get('suitability_family_id')=='agroforestry__planted_silvoarable'}
result=[]
for v,line in zip(visual,rows):
 parts=[p.strip() for p in line.strip('|').split('|')];r=rr[v['variable_id']];j=r.get('justification',{});m=meta[v['visual_key']]
 refs=[]
 for eid in r['evidence_ids']:
  u=ev[eid];s=src.get(u['source_id'],{});refs.append(dict(id=eid,source=u['source_id'],citation=s.get('citation',u['source_id']),url=s.get('url',''),locator=str(u.get('locator') or u.get('page') or 'Locator not recorded'),state=u.get('review_state','not recorded')))
 result.append(dict(**v,metric=parts[0],classes=parts[1:5],decision=parts[5],source=m[0],support=m[1],sourceNote='priority/'+m[2],mechanism=r.get('effect_mechanism',''),conditions=r.get('conditionality') or j.get('conditionality',''),limits=r.get('caveats') or j.get('maladaptation') or '',applicability=r.get('applicability',{}),record=r['record_id'],evidence=refs))
# Exact CSV values, not rounded display bands.
poverty=[{k:r[k] for k in ['context_value','low_upper','medium_upper','classification_id','status']} for r in csv.DictReader((root/'priority/classifications/rules.csv').open()) if r['rule_set_id']=='poverty_wb_income']
d=dict(variables=result,poverty=poverty,evidence_sha256=hashlib.sha256(ep.read_bytes()).hexdigest(),evidence_revision=subprocess.check_output(['git','-C',str(ep.parent.parent),'rev-parse','HEAD'],text=True).strip(),classification_sha256=hashlib.sha256((root/'priority/visual-scope.md').read_bytes()).hexdigest(),historical_rows_accepted=e['effect_synthesis']['historical_rows_are_accepted'])
(root/'design/section-3.4-data.js').write_text('// Read-only display snapshot; no analytical rules are executed here.\nwindow.SECTION34 = '+json.dumps(d,ensure_ascii=False,indent=2)+';\n')
