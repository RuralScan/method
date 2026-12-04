from pathlib import Path
import json, rasterio,os
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,required=True);args=parser.parse_args()
root=Path(__file__).parent;out=args.out;out.mkdir(exist_ok=True,parents=True)
listing=json.loads((root/'aggregated_list.json').read_text())
meta={}
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR',CPL_VSIL_CURL_ALLOWED_EXTENSIONS='.tif',GDAL_HTTP_TIMEOUT='20',GDAL_HTTP_MAX_RETRY='1'):
 for prefix in ['DIFF','DIFF_QF','DIFF_SD']:
  item=next(x for x in listing['items'] if x['name']==f'ESACCI-BIOMASS-L4-AGB-MERGED-{prefix}-1000m-fv7.0.tif')
  url=item['download'].split('?')[0]
  with rasterio.open(url) as ds:
   meta[prefix]={'url':url,'count':ds.count,'shape':ds.shape,'dtypes':ds.dtypes,'nodata':ds.nodata,'scales':ds.scales,'offsets':ds.offsets,'transform':list(ds.transform),'descriptions':ds.descriptions,'block_shapes':ds.block_shapes,'tags':ds.tags()}
   print(prefix,meta[prefix],flush=True)
(out/'tiff_metadata.json').write_text(json.dumps(meta,indent=2)+'\n')
