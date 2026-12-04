import sys
from pathlib import Path
import ee,json,datetime
from shapely.geometry import shape,mapping
from shapely.ops import unary_union
r=Path(sys.argv[1])
ee.Initialize();ee.data.setDeadline(45000);ee.data.setMaxRetries(0)
aoi=unary_union([shape(f['geometry']) for f in json.loads((r/'boundary.json').read_text())['features']])
deps=json.loads((r/'departments.geojson').read_text())['features']
fc=ee.FeatureCollection('GOOGLE/Research/open-buildings/v3/polygons');results=[]
for f in deps:
 name=f['properties']['nom2_dep'];g=shape(f['geometry']).intersection(aoi)
 try:
  sample=fc.filterBounds(ee.Geometry(mapping(g),None,False)).limit(1).getInfo()
  (r/f'presence_sample_{name}.json').write_text(json.dumps(sample,indent=2)+'\n')
  result={'department':name,'at_least_one_footprint':bool(sample['features']),'sample_count':len(sample['features']),'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 except Exception as e:result={'department':name,'error':str(e)}
 results.append(result);(r/'department_presence.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n');print(result,flush=True)
