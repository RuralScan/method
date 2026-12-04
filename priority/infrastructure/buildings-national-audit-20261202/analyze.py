"""Full HDX Haiti inventory inspection. Flags are not automatic deduplication."""
from pathlib import Path
import sys,json,hashlib,collections,math
import pyogrio,shapely,numpy as np
from shapely.geometry import shape
from shapely.ops import unary_union
from pyproj import Transformer

folder=Path(__file__).resolve().parent
r,boundary_path,departments_path,threshold_path,jeremie_path,out=map(Path,sys.argv[1:])
out.mkdir(parents=True,exist_ok=True)
config=json.loads((folder/'config.json').read_text())
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
 return h.hexdigest()
def groups(values,ids):
 first={};dups={}
 for value,key in zip(values,ids):
  key=int(key)
  if value in first:dups.setdefault(value,[first[value]]).append(key)
  else:first[value]=key
 return list(dups.values())
boundary=unary_union([shape(f['geometry']) for f in json.loads(boundary_path.read_text())['features']]);assert boundary.is_valid
shapely.prepare(boundary)
deps={f['properties'][config['department_field']]:shape(f['geometry']) for f in json.loads(departments_path.read_text())['features']}
assert len(deps)==10 and all(g.is_valid for g in deps.values())
national=unary_union(list(deps.values()));shapely.prepare(national)
tiles=json.loads(threshold_path.read_text())
meta,table=pyogrio.read_arrow(r/'hti_buildings.gdb',layer=config['layer'],return_fids=True)
assert meta['crs']==config['source_crs']
geom_col=meta['geometry_name'] or 'wkb_geometry'
ids=np.asarray(table['OBJECTID']);confidence=np.asarray(table['confidence']);native_area=np.asarray(table['area_in_meters'])
g=shapely.from_wkb(table[geom_col].to_numpy());del table
print('Loaded',len(g),'records',flush=True)
empty=shapely.is_empty(g)|shapely.is_missing(g);valid=shapely.is_valid(g)&~empty
geom_types=dict(collections.Counter(str(x) for x in shapely.get_type_id(g)))
invalid_ids=ids[~valid].tolist();all_ids_unique=len(np.unique(ids))==len(ids)
source_n=len(g);source_conf_range=[float(np.nanmin(confidence)),float(np.nanmax(confidence))]
conf_ok=np.isfinite(confidence)&(confidence>=0.65)&(confidence<=1)
source_conf_quantized=int(np.sum(np.isfinite(confidence)&np.isclose(confidence*10000,np.round(confidence*10000),atol=1e-7,rtol=0)))
# Exact hashes of normalized native geometry; no coordinate rounding or snapping.
print('Checking exact geometry groups',flush=True)
normalized=shapely.to_wkb(shapely.normalize(g[valid]))
geometry_groups=groups((hashlib.sha256(b).digest() for b in normalized),ids[valid]);del normalized
print('Exact groups',len(geometry_groups),flush=True)
# Same pinned LSIB selection as prior inventory diagnostics: positive footprint area.
inside=np.zeros(len(g),dtype=bool);national_inside=np.zeros(len(g),dtype=bool)
bs=config['batch_size']
for start in range(0,len(g),bs):
 stop=min(start+bs,len(g));ix=np.arange(start,stop)[valid[start:stop]];gg=g[ix]
 fully_in=shapely.covers(boundary,gg);inside[ix[fully_in]]=True
 hit=shapely.intersects(boundary,gg)&~fully_in;ix2=ix[hit]
 inside[ix2]=shapely.area(shapely.intersection(g[ix2],boundary))>0
 fully_national=shapely.covers(national,gg);national_inside[ix[fully_national]]=True
 nhit=shapely.intersects(national,gg)&~fully_national;ixn=ix[nhit]
 national_inside[ixn]=shapely.area(shapely.intersection(g[ixn],national))>0
 if start%500000==0:print('Boundary checked',stop,'/',len(g),flush=True)
print('Boundary counts',int(inside.sum()),int(national_inside.sum()),flush=True)
keep=np.flatnonzero(inside);selected=g[keep].copy();sel_ids=ids[keep];sel_conf=confidence[keep]
# Clip only boundary-crossing footprints; interior geometry stays byte-derived unchanged.
fully=shapely.covers(boundary,selected)
selected[~fully]=shapely.intersection(selected[~fully],boundary)
points=shapely.point_on_surface(selected);assigned=np.full(len(selected),-1,dtype=np.int16);matches=np.zeros(len(selected),dtype=np.int8)
department_names=sorted(deps)
for index,name in enumerate(department_names):
 shapely.prepare(deps[name]);mask=shapely.covers(deps[name],points);assigned[mask]=index;matches[mask]+=1
assigned[matches==0]=-1;assigned[matches>1]=-2
# Confidence threshold assignment uses native polygon centroid and the publisher tile geometries.
tile_matches=np.zeros(len(selected),dtype=np.int8);thresholds=np.full(len(selected),np.nan)
centers=shapely.centroid(g[keep]);tile_stats={}
for row in tiles:
 tg=shapely.from_wkt(row['geometry']);shapely.prepare(tg);mask=shapely.covers(tg,centers)
 cutoff=float(row[f'confidence_threshold_{config["precision_target_percent"]}%_precision'])
 thresholds[mask]=cutoff;tile_matches[mask]+=1
 tile_stats[row['s2_token']]={'centroid_records':int(mask.sum()),'cutoff':cutoff,'passing':int(np.sum(mask&(sel_conf>=cutoff)))}
passes=(tile_matches==1)&np.isfinite(sel_conf)&(sel_conf>=thresholds)
department_counts={}
for idx,name in [(-1,'UNMATCHED'),(-2,'AMBIGUOUS')]+list(enumerate(department_names)):
 mask=assigned==idx
 department_counts[name]={'records':int(mask.sum()),'confidence_passing_display_cutoff':int(np.sum(mask&(sel_conf>=config['display_cutoff']))),'passing_tile_precision_threshold':int(np.sum(mask&passes))}
tr=Transformer.from_crs(config['source_crs'],config['area_crs'],always_xy=True)
projected=shapely.transform(selected,tr.transform,interleaved=False)
areas=shapely.area(projected)
print('Starting country-wide positive-area overlap check',flush=True)
tree=shapely.STRtree(projected);pair_count=0;max_iou=0;queue=out/'overlap_pairs.jsonl';examples=[]
with queue.open('w') as f:
 for start in range(0,len(projected),config['overlap_batch_size']):
  stop=min(start+config['overlap_batch_size'],len(projected))
  pairs=tree.query(projected[start:stop]);li=pairs[0]+start;ri=pairs[1];mask=li<ri;li=li[mask];ri=ri[mask]
  if len(li):
   common=shapely.intersection(projected[li],projected[ri]);aa=shapely.area(common);good=aa>0;li=li[good];ri=ri[good];aa=aa[good]
   iou=aa/(areas[li]+areas[ri]-aa)
   if len(iou):max_iou=max(max_iou,float(iou.max()))
   for i,j,a,v in zip(li,ri,aa,iou):
    item={'ids':[int(sel_ids[i]),int(sel_ids[j])],'overlap_m2':float(a),'iou':float(v)}
    f.write(json.dumps(item)+'\n')
    if len(examples)<20:examples.append(item)
   pair_count+=len(li)
  if start%500000==0:print('Overlap checked',stop,'/',len(projected),'pairs',pair_count,flush=True)
# Compare same Jeremie study polygon; raw HDX attributes/geometry remain separate from GEE.
jroi=shape(json.loads(jeremie_path.read_text()));shapely.prepare(jroi)
jix=np.flatnonzero(valid&shapely.intersects(jroi,g));jg=shapely.intersection(g[jix],jroi);positive=shapely.area(jg)>0;jix=jix[positive]
# Save only this diagnostic subset for independent cross-route comparison outside Git.
jpath=out/'hdx_jeremie.geojson'
features=[{'type':'Feature','id':str(int(ids[i])),'geometry':json.loads(shapely.to_geojson(g[i])),'properties':{'confidence':float(confidence[i]),'area_in_meters':float(native_area[i])}} for i in jix]
jpath.write_text(json.dumps({'type':'FeatureCollection','features':features})+'\n')
result={'runtime_ready':False,'automatic_merge':False,'inventory_completeness_established':False,'hazard_exposure_computed':False,'source_features':source_n,'source_crs':meta['crs'],'source_fields':list(meta['fields']),'source_geometry_type_ids':geom_types,'source_empty_geometry':int(empty.sum()),'source_invalid_nonempty_geometry':int(np.sum(~valid&~empty)),'invalid_or_empty_ids':invalid_ids,'source_ids_unique':bool(all_ids_unique),'source_confidence_range':source_conf_range,'source_confidence_out_of_domain':int(np.sum(~conf_ok)),'source_confidence_on_0001_grid':source_conf_quantized,'source_native_area_nonpositive_or_missing':int(np.sum(~np.isfinite(native_area)|(native_area<=0))),'source_exact_normalized_geometry_groups':geometry_groups,'source_exact_duplicate_excess_records':sum(len(x)-1 for x in geometry_groups),'pinned_haiti_positive_area_records':int(inside.sum()),'national_union_positive_area_records':int(national_inside.sum()),'national_only_records':int(np.sum(national_inside&~inside)),'pinned_only_records':int(np.sum(inside&~national_inside)),'pinned_haiti_confidence_passing_display_cutoff':int(np.sum(sel_conf>=config['display_cutoff'])),'pinned_haiti_passing_tile_precision_threshold':int(passes.sum()),'tile_assignment_missing':int(np.sum(tile_matches==0)),'tile_assignment_ambiguous':int(np.sum(tile_matches>1)),'tile_statistics':tile_stats,'department_assignment':'Interior representative point of LSIB-clipped footprint; ambiguous/unmatched kept explicit','department_counts':department_counts,'clipped_area_sum_km2':float(areas.sum()/1e6),'positive_area_overlap_pairs':pair_count,'maximum_overlap_iou':max_iou,'overlap_examples':examples,'overlap_queue_sha256':sha(queue),'jeremie_positive_area_records':len(jix),'jeremie_subset_sha256':sha(jpath),'confidence_policy':config['confidence_policy'],'config_sha256':sha(folder/'config.json'),'input_sha256':{'archive':sha(r/'hti_buildings.gdb.zip'),'boundary':sha(boundary_path),'departments':sha(departments_path),'thresholds':sha(threshold_path),'jeremie_study_area':sha(jeremie_path)},'versions':{'pyogrio':pyogrio.__version__,'shapely':shapely.__version__,'numpy':np.__version__},'limitations':'HDX UN-boundary country subset, not proof of complete global-asset coverage inside LSIB. Exact normalization and positive-area overlaps do not establish building identity. No geometry repaired or records merged.'}
assert sum(v['records'] for v in department_counts.values())==int(inside.sum())
(out/'inspection.json').write_text(json.dumps(result,indent=2)+'\n');print('COMPLETE',source_n,int(inside.sum()),pair_count,flush=True)
