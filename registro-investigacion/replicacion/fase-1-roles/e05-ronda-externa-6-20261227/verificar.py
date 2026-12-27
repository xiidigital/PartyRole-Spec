#!/usr/bin/env python3
"""Verifica propuesta externa; no ejecuta API ni altera originales/maestros."""
import argparse,csv,io,json,hashlib,re,subprocess,collections
from pathlib import Path
H=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--base',type=Path,help='checkout materializado exacto del commit base; por defecto git show');P.add_argument('--candidatos',type=Path,help='opcional: directorio aislado de los maestros propuestos');P.add_argument('--originales',type=Path,help='opcional: PDFs privados autorizados con nombre W.pdf, no incluidos');a=P.parse_args()
M=json.loads((H/'manifest.json').read_text());I=json.loads((H/'insumos.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(k):
 x=I[k];b=(a.base/x['path']).read_bytes() if a.base else subprocess.check_output(['git','show',M['commit_base']+':'+x['path']]);assert sha(b)==x['sha256'] and blob(b)==x['blob'],k
 return b
def tab(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def norm(x):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',x.strip().lower()).removeprefix('doi:')
def tn(x):return re.sub(r'[^\w]+',' ',x.casefold()).strip()
cat=tab(read('catalogo'));pilot=tab(read('piloto'));inv=tab(read('inventario'));frozen=tab(read('frozen379'));saldo=tab(read('saldo'))
assert len(cat)==387 and cat[-1]['id']=='SRC-0404' and len(pilot)==862 and len(saldo)==1653
D=lambda r:r['etapa1'] in ('E1','D') or r['etapa2'] in ('I','E1','E2','D')
assert len({r['identidad'] for r in saldo}&{r['id'] for r in pilot if D(r)})==101
assert 2346-1653+101==794 and 1653-101==1552 and M['delta_fijo']==0
u={r['id_openalex'].strip() or 'doi:'+norm(r['doi']) for r in inv}|{r['id'] for r in frozen};assert len(u)==2346
r1=tab(read('r1'));r2=[json.loads(l) for l in read('r2').decode().splitlines()]
dest=tab(read('destinos'));prior={r['W']:r for src in ('metadata_prior','metadata71_prior') for r in tab(read(src))}
proj={x['id'].split('/')[-1]:(j['lote'],k,x) for src in ('metadata_proj','metadata71_proj') for l in read(src).decode().splitlines() for j in [json.loads(l)] for k,x in enumerate(j['results'])}
a223={r['W']:r for r in tab(read('abstract223'))}
a490={r['W']:r for r in tab(read('abstract490'))};a155={r['W']:r for r in tab(read('abstract155'))}
rows=tab((H/'ledger-6.csv').read_bytes());assert len(rows)==len({r['W'] for r in rows})==6
assert collections.Counter(x['direccion'] for x in rows)=={'ENTRANTE_R1':1,'SALIENTE':5}
expected={'W4386508424':('r1',104),'W2171156193':('destinos',5499),'W2106390965':('destinos',3947),'W2032470582':('destinos',2686),'W2148223342':('destinos',4942),'W3040098638':('destinos',7257)}
assert set(expected)=={r['W'] for r in rows}
for r in rows:
 i=r['W'];d=norm(r['DOI']);typ,n=expected[i]
 if typ=='r1':
  x=r1[n-2];assert i==x['citing_openalex_id'] and d==norm(x['doi']) and r['origenes']==x['seed_openalex_id']
 else:
  x=dest[n-2];assert i==x['destino'] and r['origenes']==x['origenes']
  l,k,p=proj[i];assert d==norm(p['doi'])==norm(prior[i]['doi']) and tn(p['title'])==tn(r['titulo']) and str(l)==prior[i]['lote'] and str(len(r['origenes'].split('|')))==prior[i]['origenes']
  assert str(k) in r['ancla_metadato'] and p['publication_date']==r['fecha_registro']
 if i in ('W2171156193','W2032470582'):
  assert a223[i]['prioridad']=='A' and a223[i]['sha256_indice'] in r['ancla_abstract']
 if i in ('W2106390965','W2148223342'):
  assert a490[i]['prioridad']=='A' and a490[i]['huella'] in r['ancla_abstract']
 if i=='W3040098638':
  assert a155[i]['prioridad']=='A' and a155[i]['sha256_indice'] in r['ancla_abstract'] and norm(a155[i]['doi'])==d
 assert i not in u and 'doi:'+d not in u
 assert not any(x['id_openalex']==i or norm(x['doi'])==d or tn(x['titulo'])==tn(r['titulo']) for x in inv)
 assert not any(x['id']==i or norm(x['id'])==d for x in pilot)
 assert not any(norm(x['doi'])==d or tn(x['title'])==tn(r['titulo']) for x in cat)
 assert not any(x['citing_work']['openalex_id']==i or norm(x['citing_work']['doi'] or '')==d for x in r2)
 assert r['estado_previo']=='P_EXTERNA_SIN_ALTA' and r['propuesta']=='I_PARCIAL_NUEVA_RONDA_EXTERNA' and r['delta_fijo']=='0'
 assert r['lectura']=='DOBLE_COTEJO_EXACTO_RATIFICADO' and r['citas_nuevas']=='ENTRANTES_Y_SALIENTES_PENDIENTES_NO_EJECUTADAS'
 if a.originales:
  b=(a.originales/(i+'.pdf')).read_bytes();assert len(b)==int(r['bytes']) and sha(b)==r['sha256'] and b.startswith(b'%PDF')
cp=tab((H/'catalog-addendum.csv').read_bytes());pp=tab((H/'pilot-addendum.csv').read_bytes())
assert len(cp)==len(pp)==len(rows)==6 and [r['id'] for r in cp]==[f'SRC-{n:04}' for n in range(405,411)]
assert [r['id'] for r in pp]==[r['W'] for r in rows]
assert all(r['etapa1']=='P' and r['etapa2']=='I' and not r['duplicado_de'] for r in pp)
assert all(r['status']=='I parcial etapa 2' for r in cp)
for l,c,p in zip(rows,cp,pp):
 assert l['SRC_propuesto']==c['id'] and l['DOI']==c['doi'] and l['sha256'] in c['notes'] and l['sha256'] in p['motivo'] and l['localizador'] in p['motivo_etapa2']
assert len(cat+cp)==393 and len(pilot+pp)==868 and sum(r['etapa2']=='I' for r in pilot+pp)==288
assert len({r['id'] for r in cat+cp})==393 and len({r['id'] for r in pilot+pp})==868
# Exact historical identities and decisions remain as before; external rows not counted as historical.
assert len({r['identidad'] for r in saldo}&{r['id'] for r in pilot+pp if D(r)})==101
if a.candidatos:
 for k,rs,n in [('catalogo',cp,'02-bibliografia/fuentes.csv'),('piloto',pp,'registro-investigacion/piloto.csv')]:
  s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(rs[0]),lineterminator='\n');w.writerows(rs)
  assert read(k)+s.getvalue().encode()==(a.candidatos/n).read_bytes()
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,name=line.split('  ',1);assert sha((H/name).read_bytes())==h
print('OK: 6 propuestas externas exactas, 1 entrante R1 + 5 salientes, 288 I globales, 868 piloto, 393 catálogo; histórico 794/2346 y 1552 P/A, sin cambio. Citas nuevas no ejecutadas.')
