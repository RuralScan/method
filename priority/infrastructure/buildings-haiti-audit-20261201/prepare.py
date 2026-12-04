import sys
from pathlib import Path
import urllib.request,json,hashlib,csv,io,zipfile
import shapefile
from shapely.geometry import shape,mapping
from shapely import wkt
from shapely.ops import unary_union,transform
from pyproj import Transformer
r=Path(sys.argv[1])

boundary=unary_union([shape(f['geometry']) for f in json.loads((r/'boundary.json').read_text())['features']])
url='https://storage.googleapis.com/open-buildings-data/v3/score_thresholds_s2_level_4.csv'
b=urllib.request.urlopen(url,timeout=45).read();(r/'score_thresholds.csv').write_bytes(b)
rows=list(csv.DictReader(io.StringIO(b.decode())));selected=[x for x in rows if wkt.loads(x['geometry']).intersects(boundary)]
(r/'haiti_threshold_tiles.json').write_text(json.dumps(selected,indent=2)+'\n')
print('Haiti threshold tiles:',json.dumps([{k:v for k,v in x.items() if k!='geometry'} for x in selected]),flush=True)
with zipfile.ZipFile(r/'ro_jeremie_buildings.zip') as z:
 names=[n for n in z.namelist() if n.endswith('.shp')];print('Shapefiles:',names,flush=True)
 n=next(n for n in names if '2014_2016_2017' not in n);stem=n[:-4]
 reader=shapefile.Reader(shp=io.BytesIO(z.read(n)),dbf=io.BytesIO(z.read(stem+'.dbf')),encoding='utf-8')
 crs=z.read(stem+'.prj').decode();tr=Transformer.from_crs(crs,4326,always_xy=True).transform
 g=unary_union([transform(tr,shape(s.__geo_interface__)) for s in reader.shapes() if s.points]);assert g.is_valid
 (r/'jeremie_study_area.geojson').write_text(json.dumps(mapping(g))+'\n')
print('Study area prepared',g.bounds,flush=True)
(r/'metadata-acquisition.json').write_text(json.dumps({'url':url,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'date':'2026-12-01','haiti_intersecting_tiles':len(selected)},indent=2)+'\n')
