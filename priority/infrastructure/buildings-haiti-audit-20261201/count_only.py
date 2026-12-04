import sys
from pathlib import Path
import ee,json,datetime
from shapely.geometry import shape,mapping
from shapely.ops import unary_union
r=Path(sys.argv[1])
ee.Initialize();ee.data.setDeadline(240000);ee.data.setMaxRetries(0)
aoi=unary_union([shape(f['geometry']) for f in json.loads((r/'boundary.json').read_text())['features']])
c=ee.FeatureCollection('GOOGLE/Research/open-buildings/v3/polygons').filterBounds(ee.Geometry(mapping(aoi),None,False))
try:
 result={'count':c.size().getInfo(),'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'selection':'Footprint intersection with pinned Haiti boundary, no confidence filter'}
 (r/'country-count-only.json').write_text(json.dumps(result,indent=2)+'\n');print(result,flush=True)
except Exception as e:
 (r/'country-count-only-error.txt').write_text(str(e));print('ERROR',str(e),flush=True)
