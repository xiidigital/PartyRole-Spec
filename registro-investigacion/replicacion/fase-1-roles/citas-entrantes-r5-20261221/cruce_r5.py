#!/usr/bin/env python3
"""Cruce de cada arista R5 con IDs y DOI que constan en R1–R4, sin fusionar registros."""
import csv,json,re
from pathlib import Path
R=Path(__file__).resolve().parent; BASE=R.parent

def norm(v): return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(v or '').strip(),flags=re.I).lower()
prev=[]
for pkg in BASE.glob('citas-entrantes-r[1-4]-*'):
 for f in pkg.rglob('*'):
  if not f.is_file(): continue
  if f.suffix=='.csv':
   try:
    for n,row in enumerate(csv.DictReader(f.open(encoding='utf-8-sig')),2):
     ident=next((v.strip() for k,v in row.items() if k and 'id' in k.lower() and v and re.fullmatch(r'W\d+',v.strip())), '')
     doi=next((norm(v) for k,v in row.items() if k and 'doi' in k.lower() and v and norm(v)), '')
     if ident or doi: prev.append((ident,doi,str(f.relative_to(BASE)),n))
   except Exception: pass
  elif f.suffix=='.jsonl':
   for n,line in enumerate(f.read_text(encoding='utf-8').splitlines(),1):
    try:d=json.loads(line)
    except:continue
    works=[d]
    if isinstance(d.get('citing_work'),dict): works.append(d['citing_work'])
    if isinstance(d.get('seed'),dict): works.append(d['seed'])
    for w in works:
     ident=w.get('openalex_id') or w.get('citing_openalex_id') or ''; doi=norm(w.get('doi') or '')
     if ident or doi: prev.append((ident,doi,str(f.relative_to(BASE)),n))
byid={};bydoi={}
for i,d,p,n in prev:
 if i: byid.setdefault(i,[]).append(f'{p}:{n}')
 if d: bydoi.setdefault(d,[]).append(f'{p}:{n}')
rows=[]
for pagefile in sorted((R/'datos').glob('W*-p*.json')):
 d=json.loads(pagefile.read_text(encoding='utf-8'))
 for ordinal,x in enumerate(d.get('results',[]),1):
  rows.append({'semilla_id':d['seed_id'],'pagina':d['page'],'ordinal':ordinal,'citante_id':x['citing_openalex_id'],'doi_normalizado':norm(x.get('doi') or '')})
with (R/'cruce-r5-r1-r4.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,lineterminator='\n');w.writerow(['semilla_id','pagina','ordinal','citante_id','doi_normalizado','id_match_previos','doi_match_previos','arista_preservada'])
 for x in rows: w.writerow([x['semilla_id'],x['pagina'],x['ordinal'],x['citante_id'],x['doi_normalizado'],';'.join(byid.get(x['citante_id'],[])),';'.join(bydoi.get(x['doi_normalizado'],[])) if x['doi_normalizado'] else '','sí'])
print(json.dumps({'apariciones_cruzadas':len(rows),'ID_con_match_previo':sum(bool(byid.get(x['citante_id'])) for x in rows),'DOI_con_match_previo':sum(bool(x['doi_normalizado'] and bydoi.get(x['doi_normalizado'])) for x in rows),'sin_match_ID_ni_DOI':sum(not byid.get(x['citante_id']) and not (x['doi_normalizado'] and bydoi.get(x['doi_normalizado'])) for x in rows)}))
