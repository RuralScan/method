from pathlib import Path
import json,fsspec,h5py,numpy as np,csv,collections,hashlib
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);parser.add_argument('--points',type=Path,default=Path(__file__).parent.parent/'carbon-loss-audit-20261126/observations.json');args=parser.parse_args()
root=args.out;root.mkdir(exist_ok=True,parents=True)
config=json.loads((Path(__file__).parent/'config.json').read_text())
source=args.points
obs=json.loads(source.read_text())['records']
coords=np.array([r['lon_lat'] for r in obs]);rows=np.floor((90-coords[:,1])/config['grid_degrees']).astype(int);cols=np.floor((coords[:,0]+180)/config['grid_degrees']).astype(int)
r0,r1=int(rows.min()),int(rows.max()+1);c0,c1=int(cols.min()),int(cols.max()+1)
u=config['source_url'];arrays={};chunks={}
with fsspec.open(u,'rb',block_size=65536,cache_type='blockcache') as f:
 with h5py.File(f) as ds:
  for k in ['diff','diff_sd','diff_qf']:
   chunks[k]=ds[k].chunks;arrays[k]=ds[k][0,r0:r1,c0:c1];print(k,'read',arrays[k].shape,flush=True)
records=[]
for i,r in enumerate(obs):
 records.append({'point_id':r['id'],'longitude':coords[i,0],'latitude':coords[i,1],'worldcover_2021':r['worldcover_2021'],'row':int(rows[i]),'col':int(cols[i]),**{k:int(a[rows[i]-r0,cols[i]-c0]) for k,a in arrays.items()}})
with (root/'haiti_samples.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
unique={(r['row'],r['col']):r for r in records}
summary={'n_locations':len(records),'unique_grid_cells':len(unique),'flags_locations':dict(collections.Counter(r['diff_qf'] for r in records)),'flags_unique_cells':dict(collections.Counter(r['diff_qf'] for r in unique.values())),'source_points_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'read_window_rows':[r0,r1],'read_window_columns':[c0,c1],'chunks':chunks,'download':'read-only remote HDF5 window, not full raster download','warning':'Existing equal-landcover-stratum sample, multiple locations may share a 1 km cell; not national area fractions or validation.'}
(root/'haiti_summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
