import sys
from pathlib import Path
import ee,json,time,datetime,hashlib
from shapely.geometry import shape,mapping
from shapely import wkt
from shapely.ops import unary_union
r=Path(sys.argv[1])
ee.Initialize();ee.data.setDeadline(240000);ee.data.setMaxRetries(0)
asset='GOOGLE/Research/open-buildings/v3/polygons';fc=ee.FeatureCollection(asset)
(r/'asset.json').write_text(json.dumps(ee.data.getAsset(asset),indent=2)+'\n')
aoi=unary_union([shape(f['geometry']) for f in json.loads((r/'boundary.json').read_text())['features']])
deps=json.loads((r/'departments.geojson').read_text())['features']
tiles=json.loads((r/'haiti_threshold_tiles.json').read_text())
# Count footprints intersecting each region; shared boundary footprints can recur.
regions=[('Haiti',aoi,None)]+[(f['properties']['nom2_dep'],shape(f['geometry']).intersection(aoi),None) for f in deps]+[(f"tile_{t['s2_token']}",wkt.loads(t['geometry']).intersection(aoi),t) for t in tiles]
for name,g,t in regions:
 path=r/f'counts_{name}.json'
 if path.exists():continue
 try:
  c=fc.filterBounds(ee.Geometry(mapping(g),None,False))
  thresholds=[0.65,0.7,0.75]+([float(t[f'confidence_threshold_{p}%_precision']) for p in (80,85,90)] if t else [])
  stats={'all':c.size(),'with_confidence':c.filter(ee.Filter.notNull(['confidence'])).size(),'confidence_min':c.aggregate_min('confidence'),'confidence_max':c.aggregate_max('confidence'),'source_area_sum_m2':c.aggregate_sum('area_in_meters')}
  for cutoff in sorted(set(thresholds)):stats[f'gte_{cutoff}']=c.filter(ee.Filter.gte('confidence',cutoff)).size()
  out=ee.Dictionary(stats).getInfo();out.update({'region':name,'selection':'Footprint intersects region; no clipping; department/tile counts are not additive','threshold_policy':'Sensitivity only; no adopted inclusion cutoff','queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
  path.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print(name,out,flush=True)
 except Exception as e:
  (r/f'error_{name}.txt').write_text(type(e).__name__+': '+str(e));print(name,'ERROR',str(e),flush=True)
