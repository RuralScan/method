"""Reproduce proposed SOC-loss terciles; no runtime or scientific acceptance."""
import argparse,csv,json,math,random,hashlib,collections,gzip
from pathlib import Path
from fractions import Fraction
CONFIG=json.loads((Path(__file__).parent/'config.json').read_text())
MULTIPLIER=Fraction(str(CONFIG['raw_to_stock_multiplier']))
PROBABILITIES=[Fraction(x) for x in CONFIG['quantile_probabilities']]

def q(values,prob):
 a=sorted(values);assert a
 pos=(len(a)-1)*prob;i=pos.numerator//pos.denominator;f=pos-i
 return Fraction(a[i])+(Fraction(a[min(i+1,len(a)-1)])-Fraction(a[i]))*f

def cuts(values):return [float(q(values,p)*MULTIPLIER) for p in PROBABILITIES]
def valid(r):return all(math.isfinite(r[k]) and CONFIG['raw_valid_min']<=r[k]<CONFIG['raw_valid_max_exclusive'] for k in ['start_raw','end_raw'])
def label(delta,rawcuts):
 if delta<=0:return 'no_modelled_net_decline'
 return 'low' if delta<=rawcuts[0] else 'medium' if delta<=rawcuts[1] else 'high'

def main():
 pa=argparse.ArgumentParser();pa.add_argument('--inputs',type=Path,nargs='+',required=True);pa.add_argument('--out',type=Path,required=True);pa.add_argument('--haiti',type=Path);args=pa.parse_args();args.out.mkdir(exist_ok=True,parents=True)
 config=CONFIG;domain=set(config['worldcover_eligible_classes']);rows=[];sources=[]
 for f in args.inputs:
  with (gzip.open(f,'rt',newline='') if f.suffix=='.gz' else f.open(newline='')) as h:
   batch=list(csv.DictReader(h))
  for r in batch:
   for k in ['start_raw','end_raw','cover_2021']:r[k]=float(r[k]) if r[k] else float('nan')
   r['sample_set']=f.parent.name;r['delta_raw']=r['start_raw']-r['end_raw']
  rows+=batch;sources.append({'file':f.name,'sample_set':f.parent.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'n':len(batch)})
 eligible=[r for r in rows if valid(r) and r['cover_2021'] in domain]
 positive=[r for r in eligible if r['delta_raw']>0];values=[r['delta_raw'] for r in positive];rawcuts=[q(values,p) for p in PROBABILITIES];resultcuts=cuts(values)
 assert rawcuts[0]<rawcuts[1]
 sensitivity={}
 for scope,rs in [('primary',eligible),('valid_source_any_cover',[r for r in rows if valid(r)]),('vegetated_rural',[r for r in eligible if r['cover_2021']!=60]),('crop_and_grass_only',[r for r in eligible if r['cover_2021'] in [30,40]])]:
  pos=[r['delta_raw'] for r in rs if r['delta_raw']>0];sensitivity[scope]={'eligible_n':len(rs),'positive_n':len(pos),'cuts_tC_ha':cuts(pos)}
 for name in sorted({r['sample_set'] for r in rows}):
  rs=[r for r in eligible if r['sample_set']==name];pos=[r['delta_raw'] for r in rs if r['delta_raw']>0];sensitivity[name]={'eligible_n':len(rs),'positive_n':len(pos),'cuts_tC_ha':cuts(pos)}
 rng=random.Random(config['bootstrap_seed']);boots=[cuts(rng.choices(values,k=len(values))) for _ in range(config['bootstrap_replicates'])]
 ci=[]
 for j in [0,1]:
  a=sorted(Fraction(str(b[j])) for b in boots);ci.append([float(q(a,p)) for p in [Fraction(1,40),Fraction(39,40)]])
 nbyclass=collections.Counter(label(r['delta_raw'],rawcuts) for r in eligible)
 land=[]
 for c in sorted(domain):
  rs=[r for r in eligible if r['cover_2021']==c];land.append({'worldcover_class':c,'n':len(rs),'classes':dict(collections.Counter(label(r['delta_raw'],rawcuts) for r in rs))})
 summary={'proposal_status':'proposed_numeric_calibration_not_approved','runtime_ready':False,'sources':sources,'drawn_n':len(rows),'eligible_n':len(eligible),'positive_n':len(positive),'counts':dict(nbyclass),'cutoffs_tC_ha':resultcuts,'cutoffs_raw_difference':[str(x) for x in rawcuts],'reference_sample_bootstrap_95pct':ci,'bootstrap_warning':'Monte Carlo reference-sampling variability only; NOT model, change or ecological uncertainty.','sensitivity':sensitivity,'landcover_counts':land,'maximum_positive_loss_tC_ha':float(max(values)*MULTIPLIER)}
 if args.haiti:
  obs=json.loads(args.haiti.read_text())['records'];counts=collections.Counter();landh=[]
  for r in obs:
   v={'start_raw':r['soil_raw'][0],'end_raw':r['soil_raw'][1]}
   if r['worldcover_2021'] not in domain:state='outside_reference_domain'
   elif not valid(v):state='not_assessed'
   else:state=label(v['start_raw']-v['end_raw'],rawcuts)
   counts[state]+=1
  summary['haiti_diagnostic']={'input_sha256':hashlib.sha256(args.haiti.read_bytes()).hexdigest(),'n':len(obs),'counts':dict(counts),'warning':'Existing equal-landcover-stratum sample; NOT national area percentages or validated country classes.'}
 (args.out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
 with (args.out/'positive_reference.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['sample_set','point_id','longitude','latitude','cover_2021','start_raw','end_raw','loss_tC_ha'])
  for r in positive:w.writerow([r['sample_set'],r['id'],r['longitude'],r['latitude'],int(r['cover_2021']),r['start_raw'],r['end_raw'],float(Fraction(r['delta_raw'])*MULTIPLIER)])
 with (args.out/'proposed_classes.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['component','classification','lower_exclusive_tC_ha','upper_inclusive_tC_ha','status','interpretation'])
  w.writerow(['soc_0_30cm','low',0,resultcuts[0],'proposed','Lower global positive-loss tercile; temporal-change confidence unverified'])
  w.writerow(['soc_0_30cm','medium',resultcuts[0],resultcuts[1],'proposed','Middle global positive-loss tercile; temporal-change confidence unverified'])
  w.writerow(['soc_0_30cm','high',resultcuts[1],'','proposed','Upper global positive-loss tercile; temporal-change confidence unverified'])
  w.writerow(['soc_0_30cm','none_very_little','','','not_established','No supported cutoff'])
 print(json.dumps({k:v for k,v in summary.items() if k not in ['landcover_counts','sources']},indent=2))
if __name__=='__main__':main()
