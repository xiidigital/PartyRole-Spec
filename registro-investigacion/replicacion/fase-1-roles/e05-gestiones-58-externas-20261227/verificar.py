#!/usr/bin/env python3
"""Verify metadata-only 58 A dispositions against the frozen merged #411 snapshot."""
import argparse,csv,json,hashlib,subprocess,re,io
from pathlib import Path
from collections import Counter
p=argparse.ArgumentParser();p.add_argument('--base',type=Path,help='Exact materialized repo snapshot; otherwise git show frozen main.');a=p.parse_args()
w=Path(__file__).resolve().parent;m=json.loads((w/'manifest.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def load(v):
 b=(a.base/v['ruta']).read_bytes() if a.base else subprocess.check_output(['git','show',m['main_integrado_PR411']+':'+v['ruta']])
 assert sha(b)==v['sha256'] and blob(b)==v['Git_blob'],v['ruta']
 return b
def read(b):return list(csv.DictReader(io.StringIO(b.decode('utf8'),newline='')))
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',str(s or '').strip().lower())
B={n:load(v) for n,v in {**m['insumos'],**m['maestros_solo_lectura']}.items()}
A={}
for n in ['abstract223','abstract490_200','abstract155','abstract90']:
 rows=read(B[n])
 if n=='abstract490_200':rows=rows[:200]
 for j,x in enumerate(rows,2):
  if x['prioridad']!='A':continue
  assert x['W'] not in A
  A[x['W']]=(n,j,x)
assert len(A)==58
M={}
for n in ('meta69','meta71_95'):
 for ln,l in enumerate(B[n].decode('utf8').splitlines(),1):
  j=json.loads(l)
  for i,x in enumerate(j['results']):
   k=x['id'].split('/')[-1];M[k]=(n,ln,i,j['lote'],x)
L={x['W']:(j,x) for j,x in enumerate(read(B['ledger411']),2)}
P={x['id']:x for x in read(B['piloto'])};C={x['id']:x for x in read(B['catalogo'])}
assert len(P)==868 and len(C)==393
assert sum(x['etapa2']=='I' for x in P.values())==288
D={}
for n,h in m['salidas'].items():
 b=(w/n).read_bytes();assert sha(b)==h,n;D[n]=read(b)
R=D['disposiciones-58.csv'];assert len(R)==58 and {x['W'] for x in R}==set(A)
assert len({x['DOI'] for x in R})==58
assert set(L)&set(A)=={x['W'] for x in R if x['estado_propuesta']=='I_GLOBAL_INTEGRADA_PR411'}
assert set(L)-set(A)=={'W4386508424'} and len(L)==6
for k,(j,x) in L.items():
 assert P[k]['etapa2']=='I' and x['delta_fijo']=='0' and doi(C[x['SRC_propuesto']]['doi'])==doi(x['DOI'])
for x in R:
 k=x['W'];n,j,z=A[k];assert x['bloque']==n and int(x['criba_registro'])==j
 assert x['criba_ruta']==m['insumos'][n]['ruta']
 assert x['huella_abstract']==(z.get('sha256_indice') or z.get('huella') or z.get('sha256_campo'))
 n2,ln,i,lote,obj=M[k]
 assert x['metadata_ruta']==m['insumos'][n2]['ruta'] and int(x['metadata_linea'])==ln and int(x['metadata_indice0'])==i and int(x['metadata_lote'])==lote
 assert x['DOI']==doi(obj['doi']) and x['titulo']==obj['title'] and x['fecha_metadata']==obj['publication_date']
 if z.get('doi'):assert doi(z['doi'])==x['DOI']
 assert x['delta_fijo']=='0'
 has=x['estado'] in {'EDITORIAL_EXACTA','VARIANTE_RESERVADA','COPIA_AUTOR_RESERVA_MANIFESTACION'}
 if has:assert re.fullmatch(r'[0-9a-f]{64}',x['PDF_sha256']) and int(x['PDF_bytes'])>0 and int(x['PDF_paginas'])>0 and x['custodia']=='PRIVADA_REMATERIALIZADA_SHA_VERIFICADO'
 else:assert not x['PDF_sha256'] and not x['PDF_bytes'] and not x['PDF_paginas'] and x['custodia']=='SIN_ORIGINAL'
 if k in L:assert x['ancla_propuesta']==m['insumos']['ledger411']['ruta']+'#'+str(L[k][0])
 else:assert not x['ancla_propuesta']
 if x['estado_propuesta']=='CANDIDATA_I_PARCIAL_RATIFICADA_NO_FORMALIZADA':assert k=='W326827024' and k not in P
 assert not any(t in str(x).lower() for t in ['/workspace','/tmp/','libfile_','file_00000'])
assert dict(Counter(x['estado'] for x in R))==m['censo']['estados']
assert dict(Counter(x['bloque'] for x in R))==m['censo']['bloques']
assert sum(bool(x['PDF_sha256']) for x in R)==26
top=D['prioridad-275.csv'];assert len(top)==5 and len({x['W'] for x in top})==5
for x in top:
 y=next(y for y in R if y['W']==x['W']);assert y['DOI']==x['DOI'] and y['estado']==x['estado'] and x['estado'] in {'HTTP_TERMINAL','SIN_RUTA_INTEGRA_ACREDITADA'}
 assert x['seguimiento'].endswith('#issuecomment-8110384578')
assert m['censo']['delta_universo_2346']==0
print('OK: 58 A disjuntas, 26 huellas documentales, 5 I globales #411 en A58, sexta fuera A58, W326827024 no formal, 32 sin original, delta fijo 0.')
