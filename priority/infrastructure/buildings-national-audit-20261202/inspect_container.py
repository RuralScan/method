import sys
from pathlib import Path
import json,pyogrio,numpy as np
r=Path(sys.argv[1])
paths=list(r.glob('*.gdb'));assert len(paths)==1,paths
p=paths[0];layers=pyogrio.list_layers(p).tolist()
def clean(v):
 if isinstance(v,np.ndarray):return v.tolist()
 if isinstance(v,np.generic):return v.item()
 if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
 return v
info={name:clean(pyogrio.read_info(p,layer=name)) for name,kind in layers}
(r/'container.json').write_text(json.dumps({'gdb':str(p.relative_to(r)),'layers':layers,'info':info,'pyogrio_version':pyogrio.__version__},indent=2)+'\n')
print(json.dumps(info,indent=2),flush=True)
for name,kind in layers:
 meta,table=pyogrio.read_arrow(p,layer=name,max_features=2,return_fids=True)
 print('ARROW',name,table.schema,flush=True)
 print([{k:v for k,v in row.items() if not isinstance(v,bytes)} for row in table.to_pylist()],flush=True)
