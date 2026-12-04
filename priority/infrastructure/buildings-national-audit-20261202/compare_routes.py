"""Spatial candidate comparison of GEE and HDX subsets; no accepted identity joins."""
from pathlib import Path
import sys,json,hashlib
import numpy as np,shapely
from shapely.geometry import shape
from pyproj import Transformer
folder=Path(__file__).resolve().parent
gee_path,hdx_path,threshold_path,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=True)
config=json.loads((folder/'config.json').read_text())
gee=json.loads(gee_path.read_text())['features'];hdx=json.loads(hdx_path.read_text())['features']
tr=Transformer.from_crs(config['source_crs'],config['area_crs'],always_xy=True)
gg=shapely.transform(np.array([shape(f['geometry']) for f in gee],dtype=object),tr.transform,interleaved=False)
hg=shapely.transform(np.array([shape(f['geometry']) for f in hdx],dtype=object),tr.transform,interleaved=False)
tree=shapely.STRtree(hg);tiles=json.loads(threshold_path.read_text());rows=[]
for i,g in enumerate(gg):
 candidates=tree.query(g);best=[];maximum=0
 for j in candidates:
  a=g.intersection(hg[j]).area
  if a<=0:continue
  iou=a/(g.area+hg[j].area-a)
  if iou>maximum:maximum=iou;best=[int(j)]
  elif iou==maximum:best.append(int(j))
 row={'gee_id':gee[i].get('id',str(i)),'maximum_iou':maximum,'best_candidate_ids':[hdx[j]['id'] for j in best]}
 if len(best)==1:
  j=best[0];c=float(gee[i]['properties']['confidence']);h=float(hdx[j]['properties']['confidence'])
  tile_cutoffs=[float(t[f'confidence_threshold_{config["precision_target_percent"]}%_precision']) for t in tiles if shapely.from_wkt(t['geometry']).covers(shape(gee[i]['geometry']).centroid)]
  row.update({'gee_confidence':c,'hdx_confidence':h,'confidence_difference':h-c,'matches_gee_rounded_4dp':h==round(c,4),'display_cutoff_class_changed':(c>=config['display_cutoff'])!=(h>=config['display_cutoff']),'tile_cutoff_class_changed':((c>=tile_cutoffs[0])!=(h>=tile_cutoffs[0])) if len(tile_cutoffs)==1 else None})
 rows.append(row)
# Check the reverse best-overlap relation without an identity-acceptance cutoff.
gtree=shapely.STRtree(gg);reverse={}
for j,h in enumerate(hg):
 maximum=0;best=[]
 for i in gtree.query(h):
  a=h.intersection(gg[i]).area
  if a<=0:continue
  iou=a/(h.area+gg[i].area-a)
  if iou>maximum:maximum=iou;best=[int(i)]
  elif iou==maximum:best.append(int(i))
 reverse[hdx[j]['id']]=best
for i,row in enumerate(rows):
 row['mutual_unique_best']=len(row['best_candidate_ids'])==1 and reverse[row['best_candidate_ids'][0]]==[i]
q=out/'route_candidate_pairs.json';q.write_text(json.dumps(rows,indent=2)+'\n')
matched=[x for x in rows if 'confidence_difference' in x];iou=np.array([x['maximum_iou'] for x in matched]);diff=np.array([x['confidence_difference'] for x in matched])
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
result={'gee_records':len(gee),'hdx_records':len(hdx),'gee_without_positive_overlap':sum(not x['best_candidate_ids'] for x in rows),'gee_tied_best_candidates':sum(len(x['best_candidate_ids'])>1 for x in rows),'single_best_candidates':len(matched),'distinct_hdx_best_candidates':len({x['best_candidate_ids'][0] for x in matched}),'maximum_iou_distribution':{'min':float(iou.min()),'median':float(np.median(iou)),'max':float(iou.max())},'confidence_difference_range':[float(diff.min()),float(diff.max())],'confidence_matches_rounded_4dp':sum(x['matches_gee_rounded_4dp'] for x in matched),'display_cutoff_changes':sum(x['display_cutoff_class_changed'] for x in matched),'tile_cutoff_changes':sum(x['tile_cutoff_class_changed'] is True for x in matched),'input_sha256':{'gee':sha(gee_path),'hdx':sha(hdx_path),'thresholds':sha(threshold_path)},'config_sha256':sha(folder/'config.json'),'candidate_queue_sha256':sha(q),'accepted_identity_join':False,'method':'Best positive-area intersection-over-union candidate per GEE footprint; no acceptance cutoff, snapping, geometry repair or automated source substitution. Results apply only to the Jeremie diagnostic area.'}
mutual=[x for x in matched if x['mutual_unique_best']]
result['mutual_unique_best_candidates']={'count':len(mutual),'minimum_iou':min(x['maximum_iou'] for x in mutual),'maximum_absolute_confidence_difference':max(abs(x['confidence_difference']) for x in mutual),'confidence_matches_rounded_4dp':sum(x['matches_gee_rounded_4dp'] for x in mutual),'display_cutoff_changes':sum(x['display_cutoff_class_changed'] for x in mutual),'tile_cutoff_changes':sum(x['tile_cutoff_class_changed'] is True for x in mutual)}
result['method']+=' Mutual unique best-overlap candidates are reported separately to avoid interpreting incidental neighbor overlaps as source-field changes.'
(out/'route_comparison.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
