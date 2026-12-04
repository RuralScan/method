from pathlib import Path
import rasterio,json,numpy as np,csv,collections
from rasterio.windows import Window
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);parser.add_argument('--points',type=Path,default=Path(__file__).parent.parent/'carbon-loss-audit-20261126/observations.json');args=parser.parse_args()
root=Path(__file__).parent;out=args.out;out.mkdir(exist_ok=True,parents=True)
meta=json.loads((root/'tiff_metadata.json').read_text())
p=args.points
obs=json.loads(p.read_text())['records'];xy=np.array([x['lon_lat'] for x in obs]);rows=np.floor((90-xy[:,1])/.01).astype(int);cols=np.floor((xy[:,0]+180)/.01).astype(int)
r0,r1=rows.min(),rows.max()+1;c0,c1=cols.min(),cols.max()+1;window=Window(int(c0),int(r0),int(c1-c0),int(r1-r0));values={}
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_TIMEOUT='20',GDAL_HTTP_MAX_RETRY='0'):
 for k,m in meta.items():
  with rasterio.open(m['url']) as ds:
   a=ds.read(1,window=window);values[k]=a[rows-r0,cols-c0].astype(int).tolist();print(k,'read',flush=True)
records=[{'point_id':r['id'],'longitude':r['lon_lat'][0],'latitude':r['lon_lat'][1],'row':int(rows[i]),'col':int(cols[i]),'worldcover_2021':r['worldcover_2021'],**{k:v[i] for k,v in values.items()}} for i,r in enumerate(obs)]
with (out/'haiti_tiff_samples.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
unique={(r['row'],r['col']):r for r in records}
summary={'n':len(records),'unique_cells':len(unique),'flags':dict(collections.Counter(r['DIFF_QF'] for r in records)),'flags_unique_cells':dict(collections.Counter(r['DIFF_QF'] for r in unique.values())),'warning':'GeoTIFF diagnostics only; band-description version mismatch unresolved, no NetCDF equivalence claim; equal-landcover strata, not national area percentages.'}
summary['eligible_unique_cells_with_negative_difference']=sum(r['DIFF_QF'] in [1,2] and -10000<=r['DIFF']<0 and 0<=r['DIFF_SD']<=10000 for r in unique.values())
summary['points_source_sha256']=__import__('hashlib').sha256(p.read_bytes()).hexdigest()
(out/'haiti_tiff_summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
