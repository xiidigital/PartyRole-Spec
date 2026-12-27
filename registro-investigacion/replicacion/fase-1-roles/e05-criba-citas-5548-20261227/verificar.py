from pathlib import Path
import csv,json,hashlib,re,collections,argparse,io
from motivos import CODES,DIRECT,code,reason_sha
D=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open()))
def validate(a,m,codes,base=None,priv=None):
 fields={'W','ordinal','ancla','categoria_logistica','alerta_corte','senal_directa_condicionada','senal_comparar_condicionada','bloque','sha_insumo','motivo_categoria','sha_motivo_origen','alerta_vacia','cola_logistica'}
 assert set(codes[0])=={'codigo','categoria','definicion'}
 assert {r['codigo']:(r['categoria'],r['definicion']) for r in codes}==CODES and len(codes)==len(CODES)
 assert set(a[0])==fields and m['n']==len(a)==len({r['W'] for r in a})==5548
 assert [int(r['ordinal']) for r in a]==list(range(1,5549))
 assert [r['W'] for r in a]==sorted(r['W'] for r in a)
 oldfields=['W','ordinal','ancla','categoria_logistica','alerta_corte','senal_directa_condicionada','senal_comparar_condicionada','bloque','sha_insumo']
 f=io.StringIO(newline='');w=csv.DictWriter(f,fieldnames=oldfields,lineterminator='\n',extrasaction='ignore');w.writeheader();w.writerows(a)
 assert hashlib.sha256(f.getvalue().encode()).hexdigest()==m['ledger_previo_sha256']=='522c918585c60619e8fd2dcc71e9ebc030ac79e4ca139d8e86cabf465f55c8d5'
 for r in a:
  assert re.fullmatch(r'W[0-9]+',r['W']) and r['categoria_logistica'] in {'DIRECTA','POSIBLE','AJENA_PROVISIONAL','RESERVA','SIN_TITULO'}
  assert all(r[k] in {'0','1'} for k in ('alerta_corte','senal_directa_condicionada','senal_comparar_condicionada','alerta_vacia'))
  assert all(re.fullmatch(r'W\d+-\d+\.json#\d+',x) for x in r['ancla'].split('|'))
  assert all(re.fullmatch(r'[a-f0-9]{64}',r[k]) for k in ('sha_insumo','sha_motivo_origen'))
  assert r['motivo_categoria'] in CODES and CODES[r['motivo_categoria']][0]==r['categoria_logistica']
  if r['alerta_corte']=='1':
   assert r['categoria_logistica'] in {'RESERVA','SIN_TITULO'} and r['alerta_vacia']=='0'
   if r['categoria_logistica']=='RESERVA':assert r['motivo_categoria']=='R_CORTE'
  if r['motivo_categoria']=='R_CORTE':assert r['alerta_corte']=='1'
  if r['categoria_logistica']=='DIRECTA':
   assert r['senal_directa_condicionada']=='1'
   if int(r['ordinal'])>1000:assert r['motivo_categoria']==DIRECT[int(r['ordinal'])]
  if r['senal_comparar_condicionada']=='1':assert r['categoria_logistica']=='RESERVA'
  if r['senal_directa_condicionada']=='1':assert r['categoria_logistica'] in {'DIRECTA','RESERVA'}
  eligible=r['categoria_logistica']=='DIRECTA' and r['alerta_vacia']=='1'
  assert r['cola_logistica']==('PRIMER_25' if eligible and int(r['ordinal'])<=1000 else 'PREVIA_63' if eligible else 'NO')
 assert m['motivos_categoria']==dict(collections.Counter(r['motivo_categoria'] for r in a))
 assert m['categorias']==dict(collections.Counter(r['categoria_logistica'] for r in a))
 assert m['alerta_corte']==sum(r['alerta_corte']=='1' for r in a)==2096
 assert m['senales_directas']=={c:sum(r['senal_directa_condicionada']=='1' for r in a if r['categoria_logistica']==c) for c in sorted(m['categorias'])}
 assert m['senal_comparar_condicionada']==sum(r['senal_comparar_condicionada']=='1' for r in a)==7
 blocks=m['bloques'];assert len(blocks)==6
 for b in blocks:
  start,end=map(int,b['bloque'].split('-'));rr=a[start-1:end]
  assert len(rr)==b['n'] and all(r['bloque']==b['bloque'] and r['sha_insumo']==b['sha_insumo'] for r in rr)
  assert dict(collections.Counter(r['categoria_logistica'] for r in rr))==b['categorias']
  assert sum(r['alerta_corte']=='1' for r in rr)==b['alerta_corte']
  assert {c:sum(r['senal_directa_condicionada']=='1' for r in rr if r['categoria_logistica']==c) for c in b['categorias']}==b['senales_directas']
  assert sum(r['cola_logistica']!='NO' for r in rr)==b['directa_doi_alerta_vacia']
 assert sum(r['cola_logistica']=='PREVIA_63' for r in a)==m['cola63_preexistente_exacta']==63
 assert sum(r['cola_logistica']=='PRIMER_25' for r in a)==m['cola25_primer_bloque_no_ejecutada']==25
 assert m['directa_doi_alerta_vacia']==sum(b['directa_doi_alerta_vacia'] for b in blocks)==88
 assert all(m[k]==0 for k in ('dictamenes','consultas','cambio_universo_fijo'))
 if base:
  assert sha(base)==m['base_identidades_sha256']
  ref=[r for r in rows(base) if r['clase']=='SIN_ANTECEDENTE_W'];assert len(ref)==len(a)
  for r,j in zip(a,ref):
   assert r['W']==j['W'] and all(x in j['anclas'].split('|') for x in r['ancla'].split('|'))
   assert (r['alerta_corte']=='1')==('SOLO_ANIO_CORTE' in j['alertas'].split('|'))
   assert (r['alerta_vacia']=='1')==(not j['alertas'])
 if priv:
  paths=['primer-bloque-armonizado.csv','1001-2000/ledger-1000.csv','2001-3000/ledger.csv','3001-4000/ledger-1000.csv','4001-5000/ledger.csv','5001-5548/ledger-548.csv']
  for path,b in zip(paths,blocks):
   q=priv/path;assert sha(q)==b['sha_insumo'];start,end=map(int,b['bloque'].split('-'))
   rr=rows(q);assert len(rr)==b['n']
   for x,r in zip(rr,a[start-1:end]):
    assert x['W']==r['W'] and x['categoria']==r['categoria_logistica'] and reason_sha(x)==r['sha_motivo_origen'] and code(x,r)==r['motivo_categoria']
  fl=rows(priv/'filtro-base-minimo.csv');assert len(fl)==len(a)
  for r,j in zip(a,fl):
   assert r['W']==j['W'] and all(x in j['anclas'].split('|') for x in r['ancla'].split('|'))
   assert (r['alerta_corte']=='1')==('SOLO_ANIO_CORTE' in j['alertas'].split('|'))
   assert (r['alerta_vacia']=='1')==(not j['alertas'])
 return True
def main():
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path);p.add_argument('--privado',type=Path);a=p.parse_args()
 for l in (D/'SHA256SUMS').read_text().splitlines():
  h,n=l.split('  ',1);assert sha(D/n)==h
 assert validate(rows(D/'criba-consolidada.csv'),json.loads((D/'resumen.json').read_text()),rows(D/'codigos-motivo.csv'),a.base,a.privado)
 print('OK: 5.548 identidades, 98 DIRECTA con razón conceptual, 88 prioridades, códigos y huellas.')
if __name__=='__main__':main()
