"""Adenda de dos inclusiones, un P conservado; sin llamadas de red."""
import argparse,csv,hashlib,io,json,copy,subprocess
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[3]
CAMPAIGN=HERE.parent/'campana-metadata-e05-pd-1969-local-20261223'/'adjudicacion-propuesta-1708.csv'
BASE_SIZE=278844
BASE_HASH="3cae4883f1e11f367ca8b69914444e844896c37e8e2979dfcfab81c52a8afdaf"
EXPECTED={
"W7155966901":(1573,"L16","10.1007/978-3-032-22940-3_4","10.1007/978-3-032-22940-3_4","I","SRC-0187"),
"W2056265290":(663,"L06","10.3724/sp.j.1001.2009.00041","10.3724/sp.j.1001.2009.03334","I","SRC-0188"),
"W49619584":(1462,"L15","10.1007/978-3-642-03251-6_1","10.1007/978-3-642-03251-6_1","P","")
}
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b): return list(csv.DictReader(io.StringIO(b.decode(),newline="")))
def build(base,D):
 assert len(base)==BASE_SIZE and sha(base)==BASE_HASH
 old=rows(base);assert len(old)==509 and Counter(x['etapa2'] or x['etapa1'] for x in old)==Counter(E1=406,I=80,A=13,E2=7,D=3)
 assert set(x['id'] for x in D)==set(EXPECTED) and len(D)==3
 ids={x['id'] for x in old}
 matches={}
 with CAMPAIGN.open(newline="") as f:
  r=csv.DictReader(f)
  for x in r:
   if x['identidad'] in EXPECTED:
    assert x['identidad'] not in matches
    matches[x['identidad']]=(r.line_num,x)
 assert len(matches)==3
 fields=['fecha','responsable','id','etapa1','motivo','etapa2','pendiente','duplicado_de','motivo_etapa2']
 out=io.StringIO(newline="");w=csv.DictWriter(out,fieldnames=fields,lineterminator="\n")
 for d in D:
  id=d['id']; assert id not in ids
  assert tuple(d[k] for k in ['linea','lote','doi_archivado','doi_edicion','decision','source_id'])==EXPECTED[id],id
  n,row=matches[id];assert (n,row['lote'],row['doi_esperado'].lower(),row['doi_respuesta_primario'].lower(),row['titulo_capturado'],row['decision_propuesta'])==(d['linea'],d['lote'],d['doi_archivado'],d['doi_archivado'],d['titulo'],'P')
  if d['decision']=='I':
   assert d['copia'] and (ROOT/'02-bibliografia'/(d['source_id']+'.md')).is_file()
   w.writerow(dict(fecha='2026-12-23',responsable='César Benjamín',id=id,etapa1='P',motivo=f"E-05: lectura dirigida con procedencia en {d['source_id']} y #131.",etapa2='I',pendiente='',duplicado_de='',motivo_etapa2=f"{d['hallazgo']} Localizadores: {d['localizadores']}. {d['limite']} DOI archivado {d['doi_archivado']}; DOI editorial {d['doi_edicion']}; fuente {d['source_id']}."))
  else: assert d['copia'] is None and not d['source_id']
 adenda=out.getvalue().encode();new=rows(base+adenda)
 assert len(new)==511 and len({x['id'] for x in new})==511
 assert Counter(x['etapa2'] or x['etapa1'] for x in new)==Counter(E1=406,I=82,A=13,E2=7,D=3)
 return adenda
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--build',action='store_true');ap.add_argument('--verify-formal',action='store_true');ap.add_argument('--verify-copies',action='store_true');a=ap.parse_args()
 raw=(ROOT/'registro-investigacion/piloto.csv').read_bytes();base=raw[:BASE_SIZE];D=json.loads((HERE/'decisiones.json').read_text())
 adenda=build(base,D)
 if a.build: (HERE/'adenda.csv').write_bytes(adenda)
 assert (HERE/'adenda.csv').read_bytes()==adenda
 if a.verify_formal: assert raw==base+adenda
 # Negative tests: archived DOI substitution, invalid I, and mutated historical prefix.
 tests=[copy.deepcopy(D),copy.deepcopy(D)]
 tests[0][1]['doi_archivado']=tests[0][1]['doi_edicion']
 tests[1][2]['decision']='I'
 for bad in tests:
  try:build(base,bad)
  except AssertionError: pass
  else: raise AssertionError('no rechazó el negativo')
 try:build(b'x'+base[1:],D)
 except AssertionError: pass
 else:raise AssertionError('prefijo mutado aceptado')
 if a.verify_copies:
  count=0
  for d in D:
   if not d['copia']:continue
   c=d['copia'];f=ROOT/c['ruta'];b=f.read_bytes()
   assert len(b)==c['bytes'] and sha(b)==c['sha256']
   pages=subprocess.check_output(['pdftotext','-layout',str(f),'-']).decode().split('\f')[:-1]
   for n,t in c['anclas']:assert t.casefold() in pages[n-1].casefold(),(f,n,t)
   count+=len(c['anclas'])
  print(f'Copias locales 2/2; anclas verificadas {count}. W49619584 sin copia conservada, P.')
 print(json.dumps(dict(base_filas=509,base_sha256=sha(base),propuesta_filas=511,propuesta_sha256=sha(base+adenda),I_nuevas=2,P_conservada=1,definitivas_proyectadas=498,saldo_pendiente=1848,negativos_rechazados=3,network_calls=0),indent=2,ensure_ascii=False))
if __name__=='__main__':main()
