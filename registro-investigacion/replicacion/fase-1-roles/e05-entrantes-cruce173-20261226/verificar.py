#!/usr/bin/env python3
import argparse,csv,re,json
from pathlib import Path
from collections import Counter,defaultdict
ROOT=Path(__file__).resolve().parent
PHASE=Path('registro-investigacion/replicacion/fase-1-roles')
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def norm(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',s.strip().casefold()).rstrip('.,;')
def status(r):return r['etapa2'] or r['etapa1']
def validate(edges,ws,keys):
 e={(r['seed_id'],r['citing_openalex_id']) for r in edges}
 assert len(edges)==len(e)==181 and e==keys
 assert len(ws)==len({r['citing_openalex_id'] for r in ws})==173
 assert Counter(r['fixed_status'] for r in ws)=={'NO_EXACT_LINK':156,'I':10,'P':3,'E1':3,'A':1}
 assert Counter(r['current_pilot_status'] for r in ws)=={'NO_EXACT_CURRENT_PILOT_LINK':158,'I':11,'E1':3,'A':1}
def verify(receipts,inv,fr,cat,pilot,r1,r2):
 p=read(receipts);edges=read(ROOT/'directed-edge-crosswalk.csv');ws=read(ROOT/'unique-work-crosswalk.csv')
 keys={(r['seed_id'],r['citing_openalex_id']) for r in p}
 assert len(p)==len(keys)==181
 validate(edges,ws,keys)
 old={(x['seed_openalex_id'],x['citing_openalex_id']) for x in read(r1)}
 old|={(x['seed_id'],x['citing_work']['openalex_id']) for x in map(json.loads,r2.read_text().splitlines())}
 assert len(old)==634 and not old&keys and len({x[1] for x in old}&{x[1] for x in keys})==40
 assert all(x['prior_exact_directed_pair']=='no' for x in edges)
 groups=defaultdict(list)
 for r in p:groups[r['citing_openalex_id']].append(r)
 inv=read(inv);fr=read(fr);cat=read(cat);pilot=read(pilot)
 fr=[x for x in fr if x['id'] not in {'W3154360074','W4415532933','W7152552949','W7225742120'}]
 ids={r['id'] for r in fr}
 assert len(inv)==1969 and len(ids)==568 and len(ids|{r['identidad'] for r in inv})==2346
 for w in ws:
  k=w['citing_openalex_id']
  d={norm(r['doi']) for r in groups[k] if r['doi']}
  matches=[r for r in inv if k in (r['identidad'],r['id_openalex']) or (r['doi'] and norm(r['doi']) in d)]
  catalog=[r['id'] for r in cat if r['doi'] and norm(r['doi']) in d]
  mapped=set(catalog)|{k}|{x['identidad'] for x in matches}
  frozen=[x for x in fr if x['id'] in mapped]
  current=[x for x in pilot if x['id'] in mapped]
  assert len({status(x) for x in frozen})<=1 and len({status(x) for x in current})<=1
  fs=status(frozen[0]) if frozen else (matches[0]['decision_actual'] if matches else 'NO_EXACT_LINK')
  cs=status(current[0]) if current else 'NO_EXACT_CURRENT_PILOT_LINK'
  assert (w['fixed_2346_exact_link']=='yes')==bool(matches or frozen),k
  assert (fs,cs)==(w['fixed_status'],w['current_pilot_status']),k
  for field,actual in [('inventory_ids',{x['identidad'] for x in matches}),('inventory_status',{x['decision_actual'] for x in matches}),('frozen_pilot_ids',{x['id'] for x in frozen}),('exact_catalog_ids',set(catalog)),('current_pilot_identity',{x['id'] for x in current})]:
   assert set(filter(None,w[field].split(';')))==actual,(k,field)
  assert len(groups[k])==int(w['appearances']) and set(w['seed_ids'].split(';'))=={x['seed_id'] for x in groups[k]}
  assert all((x['fixed_status'],x['current_pilot_status'],x['exact_fixed_universe_link'])==(fs,cs,w['fixed_2346_exact_link']) for x in edges if x['citing_openalex_id']==k)
 assert sum(w['fixed_2346_exact_link']=='no' and w['current_pilot_status']=='NO_EXACT_CURRENT_PILOT_LINK' for w in ws)==155
 assert {r['citing_openalex_id'] for r in ws if r['fixed_status']=='P'}=={'W2123694583','W7150830168','W7170086280'}
 assert sum(bool(r['exact_catalog_ids']) for r in ws)==3
 scr=read(ROOT/'archived-screening-evidence.csv');assert len(scr)==142 and len({x['citing_openalex_id'] for x in scr})==59
 assert {x['citing_openalex_id'] for x in read(ROOT/'summary-evidence-metadata.csv')}=={'W2123694583','W7150830168','W7163068672','W7165746909','W7170086280'}
 for kind in ('omission','duplicate','status'):
  e=[dict(x) for x in edges];w=[dict(x) for x in ws]
  if kind=='omission':e.pop()
  elif kind=='duplicate':e.append(dict(e[0]))
  else:next(x for x in w if x['fixed_status']=='I')['fixed_status']='P'
  try:validate(e,w,keys)
  except AssertionError:pass
  else:raise AssertionError('control negativo no detectado: '+kind)
 print('181 aristas, 173 W; 17 fijos (10 I,3 E1,3 P,1 A), 15 en piloto actual, 155 sin enlace fijo o actual; 142/59 antecedentes, tres negativos rechazados.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=Path('.'));p.add_argument('--recibos',type=Path);p.add_argument('--inventario',type=Path);p.add_argument('--congelado',type=Path);p.add_argument('--catalogo',type=Path);p.add_argument('--piloto',type=Path);p.add_argument('--r1',type=Path);p.add_argument('--r2',type=Path);a=p.parse_args();b=a.base
 verify(a.recibos or b/PHASE/'e05-entrantes-cinco-20261226/citing-pairs.csv',a.inventario or b/PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv',a.congelado or b/PHASE/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv',a.catalogo or b/'02-bibliografia/fuentes.csv',a.piloto or b/'registro-investigacion/piloto.csv',a.r1 or b/PHASE/'citas-entrantes-r1-20261218/pares-semilla-citante.csv',a.r2 or b/PHASE/'citas-entrantes-r2-20261218/citing_pairs.jsonl')
