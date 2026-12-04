import fsspec,h5py,json,numpy as np
from pathlib import Path
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);args=parser.parse_args()
root=Path(__file__).parent;out=args.out;out.mkdir(exist_ok=True,parents=True)
u=json.loads((root/'download_record.json').read_text())['download']
def clean(v):
 if isinstance(v,bytes):return v.decode()
 if isinstance(v,np.ndarray):return [clean(x) for x in v.tolist()]
 if isinstance(v,np.generic):return v.item()
 if isinstance(v,(int,float,str,list)):return v
 return str(v)
meta={}
with fsspec.open(u,'rb',block_size=65536,cache_type='blockcache') as f:
 with h5py.File(f) as ds:
  meta['global']={k:clean(v) for k,v in ds.attrs.items()}
  meta['variables']={}
  for name,v in ds.items():
   meta['variables'][name]={'shape':list(v.shape),'dtype':str(v.dtype),'attrs':{k:clean(x) for k,x in v.attrs.items() if k not in ['DIMENSION_LIST','REFERENCE_LIST']}}
   if name in ['lat','lon']:meta['variables'][name]['edges']=[float(v[0]),float(v[-1])]
(out/'native_metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
print(json.dumps(meta,indent=2))
