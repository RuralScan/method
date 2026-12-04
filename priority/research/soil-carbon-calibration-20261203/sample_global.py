"""Exploratory calibration sampling, preserving raw observations and missingness."""
from pathlib import Path
import argparse,random,math,json,csv,concurrent.futures,time,datetime
import ee
parser=argparse.ArgumentParser();parser.add_argument('--count',type=int,default=50000);parser.add_argument('--seed',type=int,default=20261203);parser.add_argument('--batch',type=int,default=1000);parser.add_argument('--workers',type=int,default=3);parser.add_argument('--out',type=Path,required=True);args=parser.parse_args()
p=args.out;p.mkdir(exist_ok=True,parents=True)
config=json.loads((Path(__file__).parent/'config.json').read_text())
ee.Initialize();ee.data.setDeadline(60000)
start_asset=config['start_asset'];end_asset=config['end_asset']
a=ee.Image(start_asset).rename('start_raw');b=ee.Image(end_asset).rename('end_raw');wc=ee.ImageCollection(config['landcover_asset']).first().select('Map').rename('cover_2021')
image=ee.Image.cat([a,b,wc]).unmask(config['missing_sentinel'],sameFootprint=False);proj=a.projection()
rng=random.Random(args.seed);lo,hi=map(lambda v:math.sin(math.radians(v)),config['latitude_range']);points=[]
for i in range(args.count):
 lon=rng.uniform(*config['longitude_range']);lat=math.degrees(math.asin(rng.uniform(lo,hi)));points.append((i,lon,lat))
with (p/'drawn_points.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','longitude','latitude']);w.writerows(points)
def run(start):
 dest=p/f'batch_{start:06d}.json'
 if dest.exists():return json.loads(dest.read_text())
 rows=points[start:start+args.batch]
 fs=ee.FeatureCollection([ee.Feature(ee.Geometry.Point([x,y]),{'point_id':i}) for i,x,y in rows])
 for attempt in range(2):
  try:
   data=image.reduceRegions(collection=fs,reducer=ee.Reducer.first(),crs=proj,tileScale=4).getInfo()
   vals=[dict(v['properties']) for v in data['features']];assert len(vals)==len(rows)
   dest.write_text(json.dumps(vals,separators=(',',':')));print('batch',start,'n',len(vals),flush=True);return vals
  except Exception as e:
   if attempt:raise
   print('retry',start,str(e)[:160],flush=True)
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
 for result in pool.map(run,range(0,args.count,args.batch)):rows.extend(result)
rows.sort(key=lambda r:r['point_id'])
with (p/'samples.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['id','longitude','latitude','start_raw','end_raw','cover_2021'])
 for row in rows:
  i=row['point_id'];w.writerow([i,points[i][1],points[i][2],row.get('start_raw'),row.get('end_raw'),row.get('cover_2021')])
(p/'sampling.json').write_text(json.dumps({'seed':args.seed,'count':args.count,'longitude_range':config['longitude_range'],'latitude_range':config['latitude_range'],'design':'uniform longitude and uniform sine(latitude); independent uniform spherical surface-area points, conditioned subsequently on source validity and explicit land-cover domain','soil_assets':[start_asset,end_asset],'landcover':config['landcover_asset'],'soil_query_projection':proj.getInfo(),'missing_sentinel':config['missing_sentinel'],'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'earthengine_api_version':ee.__version__},indent=2))
print('COMPLETE',len(rows),flush=True)
