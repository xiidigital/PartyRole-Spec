#!/usr/bin/env python3
"""Control independiente; no recupera red, no requiere publicar originales."""
from pathlib import Path
import argparse,csv,json,collections,hashlib,re
H=Path(__file__).resolve().parent
P=argparse.ArgumentParser()
P.add_argument('--proyeccion',type=Path,required=True,help='proyección pública SRC0411 52 IDs exactos')
P.add_argument('--adenda',type=Path,required=True,help='identidades.csv cruce general adenda SRC0411')
P.add_argument('--seis-identidades',type=Path,required=True)
P.add_argument('--queue63',type=Path,required=True)
P.add_argument('--raw-entrantes',type=Path,help='opcional privado, metadatos exactos 33 citantes')
P.add_argument('--raw-salientes',type=Path,help='opcional privado, metadatos exactos 19 referencias')
P.add_argument('--seis-raw-dir',type=Path,help='opcional privado, archivos exactos seis fuentes previas')
a=P.parse_args();m=json.loads((H/'manifest.json').read_text());sha=lambda b:hashlib.sha256(b).hexdigest()
def check(p,h):b=p.read_bytes();assert sha(b)==h,p.name;return b
def table(p):
 with p.open(newline='',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
doi=lambda s:(s or '').lower().strip().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
tn=lambda s:re.sub(r'[^\w]+',' ',(s or '').casefold()).strip()
proj=json.loads(check(a.proyeccion,m['insumos_cruce']['proyeccion']))
check(a.adenda,m['insumos_cola']['adenda0411']);check(a.seis_identidades,m['insumos_cola']['seis_identidades']);check(a.queue63,m['insumos_cola']['seis_queue63'])
led=table(H/'ledger-52.csv');lg9=table(H/'ledger-9.csv');q8=table(H/'queue8.csv')
assert len(led)==len({x['W'] for x in led})==52
assert len(lg9)==len({x['W'] for x in lg9})==9 and len(q8)==len({x['W'] for x in q8})==8
ad={x['W']:x for x in table(a.adenda)};assert set(ad)=={x['W'] for x in led}
seen6={x['W'] for x in table(a.seis_identidades)}
q63=table(a.queue63);assert len(q63)==63
for row in led:
 w=row['W'];direction=row['direccion'];o=int(row['ordinal']);f='W326827024-1.json' if direction=='ENTRANTE' else 'W326827024-0.json'
 assert proj[f][o-1]==w and f+'#'+str(o) in ad[w]['anclas']
 assert row['dictamen']=='NINGUNO_FUERA_NUEVA_RONDA' and not row['pendiente_fijo']
 assert row['ancla_actual']==f+(':'+'results' if direction=='ENTRANTE' else ':'+'referenced_works')+f'[{o-1}]'
 if direction=='ENTRANTE':assert re.fullmatch('[0-9a-f]{64}',row['sha256_titulo_recibido'])
 else:assert not row['sha256_titulo_recibido'] and row['prioridad']=='SIN_CRIBADO_TITULAR_NUEVO'
assert collections.Counter(x['direccion'] for x in led)=={'SALIENTE':19,'ENTRANTE':33}
assert dict(collections.Counter(x['prioridad'] for x in led if x['direccion']=='ENTRANTE'))==m['conteos']['prioridades']
assert dict(collections.Counter(x['estado_historial'] for x in led))==m['conteos']['estado_historial']
assert {x['W'] for x in led if x['candidato_abstract_nuevo']=='SI_CONDICIONAL'}=={x['W'] for x in lg9}
assert sum(bool(x['pilot']) for x in led)==2 and sum(bool(x['gestiones58']) for x in led)==3
ld={x['W']:x for x in led};l9={x['W']:x for x in lg9};eligible={x['W'] for x in q8}
assert eligible=={x['W'] for x in lg9 if x['classification']=='DIRECTA_CONDICIONAL'}
assert {x['W'] for x in lg9 if x['classification']=='RESERVA'}=={'W2572699025'} and not l9['W2572699025']['DOI']
assert all(l9[w]['query']=='NO' for w in set(l9)-eligible)
for x in q8:
 w=x['W'];r=ld[w];l=l9[w]
 assert all(x[k]==l[k] for k in x)
 assert x['classification']=='DIRECTA_CONDICIONAL' and x['query']=='SOLO_RESUMEN_PROPIO_CONDICIONAL'
 assert r['prioridad']=='DIRECTA' and r['direccion']=='ENTRANTE' and int(x['year'])<2026 and int(x['year'])==int(r['anio_recibido'])
 assert doi(x['DOI'])==r['DOI_en_respuesta'] and doi(x['DOI'])
 assert x['title_sha256']==r['sha256_titulo_recibido']
 assert w not in seen6 and not any(y['W']==w or doi(y['DOI'])==doi(x['DOI']) for y in q63)
 assert not any(r[k] for k in ('inv','pilot','catalogo','pendiente_fijo','resumen_o_gestion_previa','gestiones58'))
if a.raw_entrantes:
 j=json.loads(check(a.raw_entrantes,m['insumos_cruce']['entrantes']))
 assert len(j['results'])==33
 for k,x in enumerate(j['results'],1):
  w=x['id'].split('/')[-1];r=ld[w];assert int(r['ordinal'])==k and r['direccion']=='ENTRANTE'
  assert r['DOI_en_respuesta']==doi(x.get('doi')) and int(r['anio_recibido'])==x['publication_year'] and sha(x['title'].encode())==r['sha256_titulo_recibido']
if a.raw_salientes:
 j=json.loads(check(a.raw_salientes,m['insumos_cruce']['salientes']))
 assert [x.split('/')[-1] for x in j['referenced_works']]==proj['W326827024-0.json']
if a.seis_raw_dir:
 assert a.raw_entrantes, 'El cotejo de títulos de seis fuentes requiere raw entrantes 0411 autorizado.'
 j=json.loads(a.raw_entrantes.read_bytes());tit={tn(x['title']) for x in j['results'] if x['id'].split('/')[-1] in l9}
 ws=set(l9);ds={doi(x['DOI']) for x in lg9 if x['DOI']}
 for fn,h in m['hashes_piezas_seis'].items():
  p=a.seis_raw_dir/fn;j=json.loads(check(p,h))
  if fn.endswith('-0.json'):assert not ws&{x.split('/')[-1] for x in j.get('referenced_works',[])}
  else:
   for x in j.get('results',[]):assert x['id'].split('/')[-1] not in ws and doi(x.get('doi')) not in ds and tn(x.get('title')) not in tit
for l in (H/'SHA256SUMS').read_text().splitlines():
 h,p=l.split('  ',1);assert sha((H/p).read_bytes())==h
print('PASS: 52 identidades exactas, 33 títulos priorizados, 8 directas condicionadas y 1 reserva sin DOI; ningún dictamen.')
print('Cotejo raw privado:',bool(a.raw_entrantes and a.raw_salientes),'cotejo raw seis:',bool(a.seis_raw_dir))
