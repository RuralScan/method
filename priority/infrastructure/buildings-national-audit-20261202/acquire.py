import sys
from pathlib import Path
import json,urllib.request,hashlib,datetime,zipfile
r=Path(sys.argv[1])
meta=json.loads((r/'hdx-metadata.json').read_text())['result'];item=next(x for x in meta['resources'] if x['name']=='hti_buildings.gdb.zip')
p=r/'hti_buildings.gdb.zip';tmp=r/'hti_buildings.gdb.zip.partial'
h=hashlib.sha256();count=0
with urllib.request.urlopen(item['url'],timeout=60) as f, tmp.open('wb') as out:
 headers={k:v for k,v in f.headers.items() if k.lower() in ('content-length','content-type','last-modified','etag')};resolved=f.url
 while True:
  chunk=f.read(8*1024*1024)
  if not chunk:break
  out.write(chunk);h.update(chunk);count+=len(chunk)
  if count%(32*1024*1024)==0:print('Downloaded',count,'bytes',flush=True)
assert count==item['size'],(count,item['size'])
with zipfile.ZipFile(tmp) as z:
 assert z.testzip() is None
 members=[{'name':v.filename,'bytes':v.file_size,'crc32':f'{v.CRC:08x}'} for v in z.infolist()]
tmp.replace(p)
record={'url':item['url'],'resolved_url':resolved,'file':p.name,'bytes':count,'sha256':h.hexdigest(),'headers':headers,'retrieved_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'members':members,'metadata_sha256':hashlib.sha256((r/'hdx-metadata.json').read_bytes()).hexdigest(),'licence_recorded':meta['license_title'],'national_selection':'HDX country curation using UN Geospatial Hub boundaries; not identical to pinned LSIB boundary'}
(r/'acquisition.json').write_text(json.dumps(record,indent=2)+'\n');print('COMPLETE',count,h.hexdigest(),flush=True)
with zipfile.ZipFile(p) as z:
 for name in z.namelist():
  assert not Path(name).is_absolute() and '..' not in Path(name).parts
 z.extractall(r/'hti_buildings.gdb')
print('Extracted',flush=True)
