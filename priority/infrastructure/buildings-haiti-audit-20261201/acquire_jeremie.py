import sys
from pathlib import Path
import ee,json,datetime,hashlib
r=Path(sys.argv[1])
ee.Initialize();ee.data.setDeadline(60000)
g=json.loads((r/'jeremie_study_area.geojson').read_text())
fc=ee.FeatureCollection('GOOGLE/Research/open-buildings/v3/polygons').filterBounds(ee.Geometry(g,None,False))
features=[];token=None;pages=[]
while True:
 params={'expression':fc,'pageSize':1000}
 if token:params['pageToken']=token
 data=ee.data.computeFeatures(params);rows=data['features'];features.extend(rows)
 pages.append(len(rows));print('page',len(pages),'features',len(features),flush=True)
 token=data.get('nextPageToken')
 if not token:break
p=r/'google_jeremie.geojson';p.write_text(json.dumps({'type':'FeatureCollection','features':features},ensure_ascii=False)+'\n')
(r/'jeremie-acquisition.json').write_text(json.dumps({'asset':'GOOGLE/Research/open-buildings/v3/polygons','queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'filter':'Footprint intersects historical study area; no confidence filter','pages':pages,'features':len(features),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'study_area_sha256':hashlib.sha256((r/'jeremie_study_area.geojson').read_bytes()).hexdigest()},indent=2)+'\n')
print('Complete',len(features),flush=True)
