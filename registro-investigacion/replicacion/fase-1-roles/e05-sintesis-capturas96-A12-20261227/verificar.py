#!/usr/bin/env python3
"""Conciliación documental offline; preserva los verificadores originales."""
import argparse,csv,hashlib,io,json,subprocess,sys,tempfile
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent
root=here.parent
m=json.loads((here/'manifest.json').read_text())
ap=argparse.ArgumentParser()
ap.add_argument('--criba-p1',type=Path)
ap.add_argument('--base415',type=Path)
ap.add_argument('--complemento',type=Path)
a=ap.parse_args()
assert not a.complemento or a.base415
sha=lambda b:hashlib.sha256(b).hexdigest()
table=lambda p:list(csv.DictReader(p.open()))
for f in m['files']:
 p=root/f['path'];b=p.read_bytes()
 assert len(b)==f['bytes'] and sha(b)==f['sha256'],f['path']
for name in m['subexpedientes']:
 assert {p.name for p in (root/name).iterdir()}=={Path(f['path']).name for f in m['files'] if f['path'].startswith(name+'/')}
p25,p8,p63,pA,pI=[root/n for n in m['subexpedientes']]
r25,r8,r63=table(p25/'criba.csv'),table(p8/'criba.csv'),table(p63/'ledger-63.csv')
assert [len(r25),len(r8),len(r63)]==[25,8,63]
assert len({r['W'] for r in r25+r8+r63})==96
state=Counter(r['estado'] for r in r25+r8)
assert state=={'NULO':7,'RESERVA_ALCANCE':3,'NOTA':21,'RESERVA_PREVIA':2}
assert Counter(r['identidad'] for r in r25+r8)=={'EXACTA':31,'NO_CONSULTADA':2}
assert Counter(r['prioridad'] for r in r25+r8)=={'A':12,'B':9,'':12}
assert sum(r['http']=='200' and r['cuerpo_conservado']=='0' and r['cotejo_respuesta']=='NO_DETERMINADO' and r['dictamen']=='NINGUNO' for r in r63)==62
assert sum(r['cotejo_respuesta']=='NO_CONSULTADA' and r['lote']=='0' and r['dictamen']=='NINGUNO' for r in r63)==1
A=table(pA/'disposiciones.csv');I=table(pI/'ledger-2.csv')
assert set(r['W'] for r in A)=={r['W'] for r in r25+r8 if r['prioridad']=='A'} and len(A)==12
assert sum(bool(r['sha256_pdf']) for r in A)==4
assert set(r['W'] for r in I)=={r['W'] for r in A if r['dictamen_condicionado']=='I_PARCIAL_EXTERNA_RATIFICADA_NO_INTEGRADA'} and len(I)==2
for r in I:
 q=next(x for x in A if x['W']==r['W'])
 assert r['DOI']==q['DOI'] and r['sha256']==q['sha256_pdf'] and r['bytes']==q['bytes'] and r['paginas']==q['paginas'] and q['segundo_cotejo']=='RATIFICADA'
assert all(r['delta_fijo']=='0' for r in r25+r8+A+I)
assert [r['SRC_condicional'] for r in I]==['SRC-0413','SRC-0414']
run=lambda p,*x:subprocess.run([sys.executable,'-B',str(p/'verificar.py'),*map(str,x)],cwd=p,check=True)
run(p25);run(p8)
if a.criba_p1:
 e=m['criba_p1'];b=a.criba_p1.read_bytes();assert sha(b)==e['sha256']
 rows=list(csv.DictReader(io.StringIO(b.decode())))
 assert len(rows)==e['filas'] and list(rows[0])==e['columnas_historicas']+e['columnas_nuevas']
 buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=e['columnas_historicas'],lineterminator='\n',extrasaction='ignore');w.writeheader();w.writerows(rows);prior=buf.getvalue().encode()
 assert sha(prior)==e['historica_sha256']
 with tempfile.TemporaryDirectory() as tmp:
  f=Path(tmp)/'criba.csv';f.write_bytes(prior);run(p63,f)
else:run(p63)
run(pA,'--criba25',p25/'criba.csv','--criba8',p8/'criba.csv')
if a.base415:
 args=['--base',str(a.base415.resolve()),'--criba25',str(p25/'criba.csv')]
 if a.complemento:args+=['--complemento',str(a.complemento.resolve())]
 run(pI,*args)
print(json.dumps({'subexpedientes':len(m['subexpedientes']),'archivos':len(m['files']),'counts':m['counts'],'cohorte_fija':m['cohorte_fija'],'P1_reconstruida':bool(a.criba_p1),'propuesta_I_verificada_con_base':bool(a.base415),'condicion_previa':m['condicion_previa']},ensure_ascii=False,indent=2))
