#!/usr/bin/env python3
"""Cotejo offline de identidad, no formaliza decisiones ni consulta proveedor."""
import argparse,csv,io,json,hashlib,re,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--base',type=Path,help='materialización exacta del commit #406; por defecto git show');P.add_argument('--originales',type=Path,help='Opcional: materialización privada autorizada de tres PDF, no incluida');a=P.parse_args()
M=json.loads((H/'manifest.json').read_text());I=json.loads((H/'insumos.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(k):
 x=I[k];b=(a.base/x['path']).read_bytes() if a.base else subprocess.check_output(['git','show',M['corte_integrado']+':'+x['path']]);assert sha(b)==x['sha256'] and blob(b)==x['blob'],k
 return b
def tab(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def norm(x):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',x.strip().lower()).removeprefix('doi:')
cat=tab(read('catalogo'));pilot=tab(read('piloto'));inv=tab(read('inventario'));frozen=tab(read('frozen379'));saldo=tab(read('saldo'))
assert len(cat)==387 and cat[-1]['id']=='SRC-0404' and len(pilot)==862 and len(saldo)==1653
D=lambda r:r['etapa1'] in ('E1','D') or r['etapa2'] in ('I','E1','E2','D')
assert len({r['identidad'] for r in saldo}&{r['id'] for r in pilot if D(r)})==101
assert 2346-1653+101==794 and 1653-101==1552 and M['delta_decisiones']==0
u={r['id_openalex'].strip() or 'doi:'+norm(r['doi']) for r in inv}|{r['id'] for r in frozen};assert len(u)==2346
r1=tab(read('r1'));r2=[json.loads(l) for l in read('r2').decode().splitlines()]
rows=tab((H/'fuentes-propuestas-simbolicas.csv').read_bytes());assert len(rows)==3
expected={'W4386508424':('r1',104),'W4234902153':('r2',71),'W1949805628':('r1',130)}
assert set(expected)=={r['W'] for r in rows}
for r in rows:
 i=r['W'];d=norm(r['DOI_asociado']);n=expected[i][1]
 if expected[i][0]=='r1':
  x=r1[n-2];assert i==x['citing_openalex_id'] and d==norm(x['doi'])
 else:
  x=r2[n-1]['citing_work'];assert i==x['openalex_id'] and d==norm(x['doi'])
 assert i not in u and 'doi:'+d not in u
 assert not any(x['id_openalex']==i or norm(x['doi'])==d for x in inv)
 assert not any(x['id']==i or norm(x['id'])==d for x in pilot)
 assert not any(norm(x['doi'])==d or x['title'].casefold()==r['titulo'].casefold() for x in cat)
 assert r['estado_historico']=='P' and r['estado_actual']=='P_SIN_ALTA_FORMAL'
 if a.originales:
  b=(a.originales/(i+'.pdf')).read_bytes()
  assert len(b)==int(r['bytes']) and sha(b)==r['sha256_original'] and b.startswith(b'%PDF')
assert sum(r['evidencia']=='COTEJO_DOBLE_RATIFICADO_COMPARADOR_PARCIAL_PROPUESTA_NO_DICTAMEN' for r in rows)==2
assert next(r for r in rows if r['W']=='W1949805628')['evidencia']=='CUSTODIA_RECUPERADA_LECTURA_HISTORICA_NO_NUEVO_DICTAMEN'
res=tab((H/'reservas-7.csv').read_bytes());assert len(res)==len({r['W'] for r in res})==7 and not {r['W'] for r in res}&set(expected)
assert all(r['estado']=='P' for r in res)
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,name=line.split('  ',1);assert sha((H/name).read_bytes())==h
print('OK: 3 fuera cohorte, 2 propuestas comparativas sin alta y 1 P custodia; 7 reservas, 0 cambio histórico.')
