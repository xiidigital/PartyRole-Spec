#!/usr/bin/env python3
import argparse,csv,hashlib,json,re
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent
m=json.loads((here/'anclas.json').read_text())
ap=argparse.ArgumentParser()
ap.add_argument('--criba25',type=Path,required=True)
ap.add_argument('--criba8',type=Path,required=True)
ap.add_argument('--disposiciones',type=Path,default=here/'disposiciones.csv')
ap.add_argument('--borrador',action='store_true',help='Permite estados no terminales sólo en borradores')
args=ap.parse_args()
found={}
for n,p in [(25,args.criba25),(8,args.criba8)]:
 e=next(x for x in m['sources'] if x['bloque']==n);b=p.read_bytes()
 assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
 for r in csv.DictReader(p.open()):
  if r['prioridad']=='A':
   assert r['W'] not in found
   found[r['W']]=(n,r['orden'],r['ancla'],r['sha_indice'])
exp={r['W']:r for r in m['expected']}
assert len(found)==len(exp)==12 and set(found)==set(exp)
assert Counter(r['grupo'] for r in exp.values())=={'alias':4,'cotejo':4,'criterio':4}
rows=list(csv.DictReader(args.disposiciones.open()))
assert len(rows)==12 and len({r['W'] for r in rows})==12 and len({r['DOI'] for r in rows})==12
assert set(r['W'] for r in rows)==set(found)
for r in rows:
 w=r['W'];e=exp[w];assert all(r[k]==str(v) for k,v in e.items())
 assert (int(r['bloque']),r['orden'],r['ancla'],r['sha_indice'])==found[w]
 assert r['delta_fijo']=='0'
 if r['resultado_gestion']=='ESTADO_NO_TERMINAL':
  assert args.borrador;continue
 if r['sha256_pdf']:
  assert re.fullmatch(r'[0-9a-f]{64}',r['sha256_pdf']) and int(r['bytes'])>0 and int(r['paginas'])>0
  assert r['http']=='200' and r['custodia']
 else:
  assert not any(r[k] for k in ('bytes','paginas')) and r['dictamen_condicionado'].startswith('P')
 if r['http']:assert r['http'].isdigit()
 if r['dictamen_condicionado'].startswith('I'):assert r['sha256_pdf'] and r['segundo_cotejo'] in ('RATIFICADA','PENDIENTE')
 assert r['motivo'] and r['version'] and r['licencia']
 assert not re.search(r'libfile_|file_000000|/workspace/|/home/agent/',str(r))
assert Counter(n for n,*_ in found.values())=={25:10,8:2}
if not args.borrador:
 assert Counter(r['resultado_gestion'] for r in rows)=={'ORIGINAL_EDITORIAL':4,'SIN_ORIGINAL':6,'HTTP_TERMINAL_SIN_ORIGINAL':2}
 assert Counter(r['http'] for r in rows)=={'200':4,'403':1,'503':1,'':6}
 assert {r['W'] for r in rows if r['dictamen_condicionado'].startswith('I')}=={'W2128189640','W2042468128'}
 assert all(r['segundo_cotejo']=='RATIFICADA' for r in rows if r['dictamen_condicionado'].startswith('I'))
 assert {r['W'] for r in rows if r['dictamen_condicionado'].startswith('P')}==set(found)-{'W2128189640','W2042468128'}
 assert sorted([{k:r[k] for k in ('W','sha256_pdf','custodia')}|{'bytes':int(r['bytes']),'paginas':int(r['paginas'])} for r in rows if r['sha256_pdf']],key=lambda x:x['W'])==m['custodia_pdf']
print(json.dumps({'identidades':len(rows),'grupos':dict(Counter(r['grupo'] for r in rows)),'gestiones':dict(Counter(r['resultado_gestion'] for r in rows)),'dictamenes_condicionados':dict(Counter(r['dictamen_condicionado'] for r in rows)),'segundo_cotejo':dict(Counter(r['segundo_cotejo'] for r in rows)),'PDF':sum(bool(r['sha256_pdf']) for r in rows),'delta_fijo':0},ensure_ascii=False,indent=2))
