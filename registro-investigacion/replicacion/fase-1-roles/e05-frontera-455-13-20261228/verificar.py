#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,re,subprocess,pathlib,importlib.util
P=pathlib.Path(__file__).resolve().parent
ROOT='registro-investigacion/replicacion/fase-1-roles/'
BASE='784ec6bf23e2941f84567767accf0e4176d10bb3';OLD='826783a76a406978c77278b7c9c72c1c0920b987'
PREV=ROOT+'e05-citas-propias-diez-nuevas-20261227/'
F452=ROOT+'e05-frontera-451-1573-20261228/'
F455=ROOT+'e05-citas-propias-w4407248674-20261228/pares.csv'
PAIR_FILES=[
 (PREV+'pares.csv','f5c8336b795750be97cb377b568ac758e3c6ad4c'),
 (ROOT+'e05-citas-propias-obaapp-20261227/pares.csv','06527ab867cabbc8301337e8b5b5b80c11043792'),
 (ROOT+'e05-citas-propias-dos-443-20261228/pares.csv','9c02acf38f1692f2ab5c01e5261f85ffc54892c6'),
 (ROOT+'e05-citas-propias-tres-445-20261228/pares.csv','7d80d8fc38030f94d0069cac416098bc62fb09e0'),
 (ROOT+'e05-citas-propias-dos-448-20261228/pares.csv','d60022d3597baa2a3507c05857d552735535672d'),
 (ROOT+'e05-citas-propias-w2799899844-20261228/pares.csv','8167632046a5155aa731828253cc3074b04be114'),
 (ROOT+'e05-citas-propias-dos-452-20261228/pares.csv','53a79b1f5e3d183da450c89cbe70a86d6507330b')]
def rows(b):return list(csv.DictReader(io.StringIO(b.decode(),newline='')))
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
sha=lambda b:hashlib.sha256(b).hexdigest()
A=argparse.ArgumentParser();g=A.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--local',type=pathlib.Path);A.add_argument('--privado',type=pathlib.Path);z=A.parse_args()
def git(path,ref=BASE):return subprocess.check_output(['git','-C',str(z.repo),'show',ref+':'+path])
if z.local:
 pv=z.local/'partyrole-443-citas-20261228/prev439';localpaths=[pv/'pares.csv',pv/'pares-441.csv',*(z.local/f'partyrole-{i}-citas-20261228/publico/pares.csv' for i in [443,445,448,450,452])];fr=z.local/'partyrole-451-frontera-20261228/candidato'
else:pv=z.repo/PREV
vp=pv/'verificar.py';assert blob(vp.read_bytes())=='b4f4ef7e4acb37a0ec952c6a1b7549ff91e7af19' and blob((pv/'insumos-historicos.json').read_bytes())=='967aaa05684869be9e5316cdfb57931343b8c4b5'
spec=importlib.util.spec_from_file_location('v439',vp);v=importlib.util.module_from_spec(spec);spec.loader.exec_module(v)
old=set(v.history(json.loads((pv/'insumos-historicos.json').read_text()),lambda x:(pv.parent/'historicos'/f"{x['i']}.blob").read_bytes() if z.local else git(x['path'],OLD)))
for i,(p,h) in enumerate(PAIR_FILES):
 b=localpaths[i].read_bytes() if z.local else git(p);assert blob(b)==h
 old|={(x['origen'],x['destino']) for x in rows(b)}
assert len(old)==25887
e={w for p in old for w in p}
extras=set()
for n,h in [('exclusion-ids.txt','63b289da3ccead8e0fa6b13e5ea9574eb0e98439'),('semillas.txt','678cd63a7c141fe9c1b145c21b8d4659c1a413f8')]:
 b=(fr/n).read_bytes() if z.local else git(F452+n);assert blob(b)==h;extras|=set(b.decode().splitlines())
b=(z.local/'partyrole-454-citas-20261228/publico/pares.csv').read_bytes() if z.local else git(F455);assert blob(b)=='5c01c8ecc39b11037c9ffb1c00e2045ec0dbf357'
rs=rows(b);assert len(rs)==21 and {r['semilla'] for r in rs}=={'W4407248674'}
c={x['origen'] if x['sentido']=='entrante' else x['destino'] for x in rs};assert len(c)==21 and len(c&e)==8 and not ((c-e)&extras)
seeds=(P/'semillas.txt').read_text().splitlines();assert len(seeds)==len(set(seeds))==13 and set(seeds)==c-e-extras
r=json.loads((P/'recibo-minimo.json').read_text());p=rows((P/'criba-13.csv').read_bytes());assert r['http']==200 and r['estado']=='TERMINAL' and r['devueltos']==13 and r['no_devueltos']==0 and set(r['solicitados'])==set(seeds) and {x['W'] for x in p}==set(seeds) and len(p)==13
from collections import Counter
assert Counter(x['categoria_titular'] for x in p)=={'RESERVA_ALCANCE':3,'REFERENCIA_NORMATIVA':2,'PRIORIDAD_TITULAR':2,'SIN_PRIORIDAD_DIRECTA':6}
assert all(not x['doi_no_reserva'] and not x['titulo_prioridad_o_norma'] for x in p if x['categoria_titular']=='RESERVA_ALCANCE')
assert all(re.fullmatch('[0-9a-f]{64}',x['sha256_titulo']) for x in p)
q=rows((P/'resultados-4.csv').read_bytes());assert len(q)==len({x['W'] for x in q})==4 and all(x['disposicion']=='P' for x in q)
assert {x['W'] for x in q}=={'W7127054417','W2153426584','W7161736011','W7164866138'}
pr=(z.local/'partyrole-452-segunda-lectura-20261228/candidato/prioridades-secundarias.csv').read_bytes() if z.local else git(ROOT+'e05-segunda-lectura-frontera-452-20261228/prioridades-secundarias.csv')
ge=(z.local/'partyrole-454-gestiones-seis-20261228/resultados-6.csv').read_bytes() if z.local else git(ROOT+'e05-gestiones-seis-454-20261228/resultados-6.csv')
todo={x['W'] for x in rows(pr) if x['resultado_en_11']=='0'}-{x['W'] for x in rows(ge)}
assert len(todo)==10 and {'W7161736011','W7164866138'}<=todo
if z.privado:
 q=json.loads((z.privado/'proyecciones-metadatos.jsonl').read_text());assert sha((json.dumps(q,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode())==r['sha256_proyeccion']
 qd={x['id'].split('/')[-1]:x for x in q['results']};assert set(qd)==set(seeds)
 for x in p:
  y=qd[x['W']];assert sha(y['title'].encode())==x['sha256_titulo']
  if x['doi_no_reserva']:assert x['doi_no_reserva']==y['doi']
  if x['titulo_prioridad_o_norma']:assert x['titulo_prioridad_o_norma']==y['title']
print('OK: 21 contrapartes, 8 extremos históricos, 13 semillas, 13 respuestas; criba mínima, reservas no divulgadas.')
