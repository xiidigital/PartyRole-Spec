#!/usr/bin/env python3
"""Verifica identidad bibliográfica y efectos en cohorte histórica, sin API."""
import argparse,hashlib,io,csv,json,subprocess,re,collections
from pathlib import Path
H=Path(__file__).resolve().parent
m=json.loads((H/'manifest.json').read_text());i=m['insumos']
P=argparse.ArgumentParser();P.add_argument('--base',type=Path,help='checkout exacto #412; defecto git show');P.add_argument('--combined',type=Path,help='raíz del candidato combinado');P.add_argument('--extra',type=Path,action='append',default=[],help='adenda adicional explícita permitida, CSV');a=P.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rd(k):
 x=i[k];b=(a.base/x['path']).read_bytes() if a.base else subprocess.check_output(['git','show',m['base_verificada']+':'+x['path']]);assert sha(b)==x['sha256'] and blob(b)==x['blob'],k;return b
def tab(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
norm=lambda s:re.sub(r'[^\w]+',' ',s.casefold()).strip()
d=lambda s:re.sub(r'^https?://(?:dx\.)?doi\.org/','',s.casefold()).removeprefix('doi:')
a1=tab(rd('acta'))[0];b=tab(rd('pares'))[581];c=json.loads(rd('raw'))['results'][92]
assert a1['grupo']=='SRC-S-0910' and a1['doi']=='10.1109/wi-iat.2012.125' and 'W2001082261' in a1['observaciones'] and 'Crossref HTTP200' in a1['observaciones']
assert b['citing_openalex_id']=='W2001082261' and d(b['citing_doi'])==a1['doi'] and b['sanitized_page_sha256']==m['anclas']['pares']['sha_pagina']
assert c['id'].endswith('/W2408441917') and c['doi'] is None
assert norm(a1['titulo'])==norm(b['citing_title'])==norm(c['title'])
assert json.loads(b['citing_authors_json'])==[x['author']['display_name'] for x in c['authorships']]==m['autores']
assert b['citing_publication_year']==c['publication_date'][:4]=='2012'==m['anio']
inv=tab(rd('inventario'));frozen=tab(rd('frozen379'));saldo=tab(rd('saldo'));pilot=tab(rd('piloto'));cat=tab(rd('catalogo'))
assert len(inv)==1969 and len(frozen)==379 and len(saldo)==1653
u={x['id_openalex'].strip() or 'doi:'+d(x['doi']) for x in inv}|{x['id'] for x in frozen}
assert len(u)==2346 and 'W2408441917' in u and 'doi:'+a1['doi'] in u and 'W2001082261' not in u
x=inv[436];y=inv[1784];assert x['identidad']=='W2408441917' and x['id_openalex']=='W2408441917' and not x['doi'] and x['decision_actual']=='P'
assert y['identidad']=='SRC-S-0910' and d(y['doi'])==a1['doi'] and y['decision_actual']=='P'
assert saldo[982]['identidad']=='W2408441917' and saldo[456]['identidad']=='SRC-S-0910'
keys={'SRC-S-0910','W2408441917','W2001082261'}
assert not any(x['id'] in keys or d(x['id'])==a1['doi'] for x in pilot)
assert not any(x['id'] in keys or d(x['doi'])==a1['doi'] for x in cat)
assert len(cat)==394 and len(pilot)==869 and sum(x['etapa2']=='I' for x in pilot)==289
D=lambda x:x['etapa1'] in ('E1','D') or x['etapa2'] in ('I','E1','E2','D')
S={x['identidad'] for x in saldo}
before=len(S&{x['id'] for x in pilot if D(x)});assert before==101
p=tab((H/'pilot-addendum.csv').read_bytes());assert len(p)==2
assert p[0]['id']=='SRC-S-0910' and p[0]['etapa1']=='P' and not D(p[0]) and not p[0]['duplicado_de']
assert p[1]['id']=='W2408441917' and p[1]['etapa1']=='D' and p[1]['duplicado_de']==p[0]['id'] and not p[1]['etapa2']
assert len({x['id'] for x in pilot+p})==871 and len(S&{x['id'] for x in pilot+p if D(x)})==102
assert 2346-1653+before==794 and 2346-1653+before+1==795 and 1653-before-1==1551
assert sum(x['etapa2']=='I' for x in pilot+p)==289
l=tab((H/'ledger-alias.csv').read_bytes());assert [x['clave'] for x in l]==[x['id'] for x in p] and [x['delta_fijo'] for x in l]==['0','1']
# Individual projection reproducible without changing any file.
s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(p[0]),lineterminator='\n');w.writerows(p);individual=rd('piloto')+s.getvalue().encode()
assert sha(individual)==m['proyeccion_individual']['piloto_sha256'] and blob(individual)==m['proyeccion_individual']['piloto_blob']
if a.combined:
 base=rd('piloto');actual=(a.combined/i['piloto']['path']).read_bytes()
 assert actual.startswith(base)
 assert (a.combined/i['catalogo']['path']).read_bytes()==rd('catalogo')
 extras=[]
 for e in a.extra:
  ext=tab(e.read_bytes());assert ext and all(set(x)==set(p[0]) for x in ext);extras.extend(ext)
 wanted=p+extras
 def canon(x):return tuple(x[j] for j in p[0])
 allrows=tab(actual)
 assert len(allrows)==len(pilot)+len(wanted) and len({x['id'] for x in allrows})==len(allrows)
 assert collections.Counter(canon(x) for x in allrows[len(pilot):])==collections.Counter(canon(x) for x in wanted)
 assert {x['id'] for x in extras}.isdisjoint({x['id'] for x in p})
 assert sum(x['etapa2']=='I' for x in allrows)==289
 assert len(S&{x['id'] for x in allrows if D(x)})==before+1+sum(D(x) and x['id'] in S for x in extras)
 print('OK candidato combinado: filas=',len(allrows),'definitivas fijas=',2346-1653+before+1+sum(D(x) and x['id'] in S for x in extras))
else:assert not a.extra
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,p=line.split('  ',1);assert sha((H/p).read_bytes())==h
print('OK: 1 D bibliográfica, 1 P canónica retenida; histórico 795/2346,1551 P/A; no transferencia de mérito ni equivalencia de bytes.')
