"""Read-only HUMERIS access/coverage diagnostics; no classification or stock conversion."""
import ee,json,hashlib,datetime
from pathlib import Path
import argparse
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--inputs',type=Path,required=True)
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
p=args.output;p.mkdir(parents=True,exist_ok=True)
inputs=args.inputs
ee.Initialize();ee.data.setDeadline(60000)
root='projects/gee-mdv/assets/HUMERIS/Map/OC'
b=json.loads((inputs/'boundary.json').read_text());region=ee.FeatureCollection(b).geometry()
col=ee.ImageCollection(root).sort('year');proj=ee.Image(col.first()).projection()
images=[ee.Image(root+'/'+str(y)).rename('y'+str(y)) for y in range(1985,2024)]
stack=ee.Image.cat(images)
# Sum pixel areas on native grid; unweighted reducer uses cell-centre country inclusion.
area=ee.Image.pixelArea()
common=stack.mask().reduce(ee.Reducer.min()).rename('common_39_years')
pair=images[15].mask().And(images[-1].mask()).rename('common_2000_2023')
areas=stack.mask().addBands(common).addBands(pair).unmask(0,sameFootprint=False).multiply(area).addBands(area.rename('total'))
coverage=areas.reduceRegion(ee.Reducer.sum().unweighted(),region,crs=proj,maxPixels=10000000,tileScale=4).getInfo()
(p/'coverage.json').write_text(json.dumps(coverage,indent=2));print('coverage',coverage,flush=True)
# A small fixed diagnostic set spanning land-cover strata; not national estimates.
raw=json.loads((inputs/'stratified_points.geojson').read_text());seen={};fs=[]
for f in raw['features']:
 c=f['properties']['landcover'];seen[c]=seen.get(c,0)+1
 if seen[c]<=3:fs.append(ee.Feature(ee.Geometry.Point(f['geometry']['coordinates'],proj=f['geometry'].get('crs',{}).get('properties',{}).get('name','EPSG:4326')),{'sample_id':str(f.get('id')),'landcover_2021':c}))
points=ee.FeatureCollection(fs)
samples=stack.unmask(-9999,sameFootprint=False).sampleRegions(collection=points,projection=proj,geometries=True).getInfo()
(p/'samples_raw.geojson').write_text(json.dumps(samples,indent=2));print('sample_count',len(samples['features']),flush=True)
meta={str(y):ee.Image(root+'/'+str(y)).getInfo() for y in [1985,2000,2022,2023]}
(p/'endpoint_metadata.json').write_text(json.dumps(meta,indent=2))
manifest={'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'collection':root,'earthengine_api_version':ee.__version__,'input_sha256':{n:hashlib.sha256((inputs/n).read_bytes()).hexdigest() for n in ['boundary.json','stratified_points.geojson']},'scope':'coverage and raw samples; no decoded units, classification or independent validation'}
(p/'probe_manifest.json').write_text(json.dumps(manifest,indent=2));print('done',flush=True)
