#!/usr/bin/env python3
"""Valida insumos congelados y, opcionalmente, presencia exacta de las tres filas en el candidato."""
import argparse,csv,hashlib,io,json
from pathlib import Path
H=Path(__file__).resolve().parent
m=json.loads((H/'manifest.json').read_text())
ap=argparse.ArgumentParser()
ap.add_argument('--inputs',required=True,type=Path,help='materialización de los once insumos por ruta, catálogo del corte #415')
ap.add_argument('--candidate',type=Path,help='árbol candidato conjunto o árbol integrado; no afirma merge')
args=ap.parse_args()
def sha(b):return hashlib.sha256(b).hexdigest()
def verify(i,b):
 assert len(b)==i['bytes'] and sha(b)==i['sha256'] and hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==i['git_blob'],i['role']
 return b
data={i['role']:verify(i,(args.inputs/i['path']).read_bytes()) for i in m['insumos']}
table=lambda b:list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
l=table(data['LEDGER_2_PROPUESTAS'])+table(data['LEDGER_OREA_PROPUESTA'])
c=table(data['EXTERNA_CATALOG_ADENDA'])+table(data['OREA_CATALOG_ADENDA'])
p=table(data['EXTERNA_PILOT_ADENDA'])+table(data['OREA_PILOT_ADENDA'])
assert len(l)==len(c)==len(p)==3
assert [r['SRC_condicional'] for r in l]==['SRC-0413','SRC-0414','SRC-0415']
assert [r['W'] for r in l]==['W2042468128','W2128189640','W3006834538']
assert all(r['cotejo']=='DOBLE_COTEJO_RATIFICADO' for r in l)
assert all(r['propuesta'].startswith('I_PARCIAL') for r in l)
assert [r['delta_fijo'] for r in l]==['0','0','1'] and m['delta_fijo_borrador']==0
old=table(data['CATALOGO_BASE_415'])
assert len(old)==394 and {'SRC-0369','SRC-0406','SRC-0297','SRC-0301'}.issubset({r['id'] for r in old})
for x,y,z,e in zip(l,c,p,m['propuestas']):
 assert e['W']==x['W']==z['id'] and e['SRC_condicional']==x['SRC_condicional']==y['id']
 assert x['sha256']==e['sha256_original'] and x['sha256'] in z['motivo'] and x['sha256'] in y['notes']
 assert z['etapa1']=='P' and z['etapa2']=='I' and x['cotejo']==e['cotejo'] and x['propuesta']==e['propuesta']
if args.candidate:
 # All contextual documents and both scientific subexpedients must persist exactly.
 for i in m['insumos']:
  if i['role']!='CATALOGO_BASE_415':verify(i,(args.candidate/i['path']).read_bytes())
 cat=table((args.candidate/'02-bibliografia/fuentes.csv').read_bytes())
 pilot=table((args.candidate/'registro-investigacion/piloto.csv').read_bytes())
 assert len({r['id'] for r in cat})==len(cat) and len({r['id'] for r in pilot})==len(pilot)
 assert all(r in cat for r in c) and all(r in pilot for r in p)
 # SESsION must have occupied the separately reserved complementary slot.
 s=[r for r in cat if r['id']=='SRC-0412'];assert len(s)==1 and s[0]['status']=='Documental complementaria fuera E-05'
 print('PRECONDICIÓN DE CANDIDATO EXACTO: tres filas de catálogo y piloto, ledgers y antecedentes verificados; no prueba merge.')
else:
 print('CONDICIÓN PENDIENTE: once insumos y tres propuestas exactas; no se ha verificado un árbol candidato ni una fusión.')
print(json.dumps({'insumos':len(m['insumos']),'propuestas':3,'delta_fijo_adenda':0,'candidato_exacto':bool(args.candidate),'F0001':'PROVISIONAL'},ensure_ascii=False,indent=2))
