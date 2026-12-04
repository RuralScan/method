from pathlib import Path
import json,sys,hashlib,collections,io,zipfile
import shapefile
from shapely.geometry import shape
from shapely import normalize,wkt
from shapely.ops import transform
from shapely.strtree import STRtree
from pyproj import Transformer
r=Path(sys.argv[1]);out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
historical_zip=Path(sys.argv[3])
config=json.loads((Path(__file__).resolve().parent/'config.json').read_text())
project=Transformer.from_crs(4326,config['area_crs'],always_xy=True).transform
roi=transform(project,shape(json.loads((r/'jeremie_study_area.geojson').read_text())))
tiles=[(wkt.loads(t['geometry']),float(t[f'confidence_threshold_{config["precision_target_percent"]}%_precision'])) for t in json.loads((r/'haiti_threshold_tiles.json').read_text())]
google=json.loads((r/'google_jeremie.geojson').read_text())['features']
sets={};summaries={}
for source in ('google','historical'):
 rows=[];states=collections.Counter();exact=collections.defaultdict(list);ids=collections.Counter();codes=collections.Counter()
 if source=='google':
  entries=[(f.get('id',str(i)),shape(f['geometry']),f['properties']) for i,f in enumerate(google)]
 else:
  with zipfile.ZipFile(historical_zip) as z:
   n=next(n for n in z.namelist() if n.endswith('.shp') and '2014_2016_2017' in n);s=n[:-4]
   reader=shapefile.Reader(shp=io.BytesIO(z.read(n)),dbf=io.BytesIO(z.read(s+'.dbf')),encoding='utf-8')
   entries=[(str(v.record.as_dict()['OBJECTID']),shape(v.shape.__geo_interface__) if v.shape.points else None,v.record.as_dict()) for v in reader.iterShapeRecords()]
 for key,g,p in entries:
  states['source_records']+=1;ids[key]+=1
  if g is None or g.is_empty:states['empty_geometry']+=1;continue
  if not g.is_valid:states['invalid_geometry']+=1;continue
  cutoffs=[]
  if source=='google':
   cutoffs=[v for tile,v in tiles if tile.covers(g.centroid)]
   codes[str(p.get('full_plus_code',''))]+=1
   g=transform(project,g)
  clipped=g.intersection(roi)
  if clipped.area<=0:states['outside_or_touch_only']+=1;continue
  states['positive_area_records']+=1
  exact[normalize(g).wkb_hex].append(key)
  confidence=p.get('confidence')
  rows.append({'id':key,'g':clipped,'confidence':confidence,'passes_tile_precision_threshold':len(cutoffs)==1 and confidence>=cutoffs[0] if source=='google' else None,'tile_assignments':len(cutoffs)})
 sets[source]=rows
 summaries[source]={'counts':dict(states),'duplicate_id_groups':{k:v for k,v in ids.items() if v>1},'exact_normalized_geometry_groups':[v for v in exact.values() if len(v)>1],'repeated_plus_code_groups':{k:v for k,v in codes.items() if v>1} if source=='google' else None,'sum_clipped_footprint_m2':sum(v['g'].area for v in rows)}
 if source=='google':
  summaries[source]['confidence_passing_display_cutoff']=sum(v['confidence']>=config['display_cutoff'] for v in rows)
  summaries[source]['passes_tile_precision_threshold']=sum(v['passes_tile_precision_threshold'] for v in rows)
  summaries[source]['ambiguous_or_missing_tile']=sum(v['tile_assignments']!=1 for v in rows)
# No overlap acceptance cutoff; retain every positive-area pair as candidate.
queue={};cross={}
for source,rows in sets.items():
 geoms=[v['g'] for v in rows];tree=STRtree(geoms);pairs=[]
 for i,g in enumerate(geoms):
  for j in sorted(int(v) for v in tree.query(g)):
   if j<=i:continue
   area=g.intersection(geoms[j]).area
   if area>0:pairs.append({'ids':[rows[i]['id'],rows[j]['id']],'overlap_m2':area,'iou':area/(g.area+geoms[j].area-area)})
 queue[source+'_overlap_pairs']=pairs
 summaries[source]['positive_overlap_pairs']=len(pairs)
 summaries[source]['max_overlap_iou']=max((v['iou'] for v in pairs), default=None)
h=sets['historical'];hg=[v['g'] for v in h];tree=STRtree(hg)
for label,rows in [('all',sets['google']),('tile_precision_threshold',[v for v in sets['google'] if v['passes_tile_precision_threshold']])]:
 matched_g=set();matched_h=set();pairs=0
 for i,v in enumerate(rows):
  for j in tree.query(v['g']):
   if v['g'].intersection(hg[int(j)]).area>0:
    pairs+=1;matched_g.add(v['id']);matched_h.add(h[int(j)]['id'])
 cross[label]={'google_records':len(rows),'historical_records':len(h),'positive_overlap_pairs':pairs,'google_with_any_historical_overlap':len(matched_g),'historical_with_any_google_overlap':len(matched_h)}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
qp=out/'review_queue.json';qp.write_text(json.dumps(queue,indent=2)+'\n')
result={'sources':summaries,'cross_source_overlap':cross,'review_queue_sha256':sha(qp),'input_sha256':{name:sha(r/name) for name in ('google_jeremie.geojson','jeremie_study_area.geojson','haiti_threshold_tiles.json')},'historical_zip_sha256':sha(historical_zip),'runtime_ready':False,'automatic_merge':False,'accuracy_validation':False,'coverage_scope':'Historical Jeremie study area only; full-country geometry overlap not checked','area_crs':config['area_crs'],'config':config,'config_sha256':sha(Path(__file__).resolve().parent/'config.json'),'notes':'Date mismatch prevents interpreting spatial overlap as accuracy, recall, demolition or growth. Intersection-over-union is descriptive only; no overlap threshold or automatic merge is adopted.'}
(out/'inspection.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
