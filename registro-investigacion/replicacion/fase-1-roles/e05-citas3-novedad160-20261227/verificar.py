from pathlib import Path
import json,csv,hashlib,re,collections,argparse
from generar import rows,sha,plan,FIELDS,UNSEEN
D=Path(__file__).resolve().parent
def validar(a,b,r,q,m,old=None):
 n=m['novedad'];z=m['censo_sin_titulo']
 assert len(a)==len({x['W'] for x in a})==160 and sum(int(x['arcos']) for x in a)==163
 assert collections.Counter(x['fuente_titulo'] for x in a)=={'CITANTE_TITULO_ACTUAL':25,'METADATA9055_EXISTENTE':29,'SIN_TITULO_EN_INSUMOS_EXACTOS':106}
 assert dict(collections.Counter(x['estado_logistico'] for x in a))==n['estados'] and n['cola_consulta']==0
 assert {x['W'] for x in b}=={'W2775071012','W2896639301'} and all(x['semilla']=='W2128189640' and x['autoría']=='NO_DEVUELTA' and x['estado']=='RESERVA_COMPARATIVA_LINAJE_NO_ACREDITADO' for x in b)
 assert len(r)==len({x['W'] for x in r})==106
 assert {x['W'] for x in r}=={x['W'] for x in a if x['fuente_titulo']=='SIN_TITULO_EN_INSUMOS_EXACTOS'}
 prev=[x for x in r if x['estado']=='PREVIA_EXCLUIR_COLA'];assert len(prev)==1 and prev[0]['W']=='W2039048406'
 assert prev[0]['en_destinos9855']=='1'
 new=[x for x in r if x['estado']=='CANDIDATA_METADATA_MINIMA_CONDICIONAL_HISTORIA']
 assert len(new)==len(q)==105 and len({x['W'] for x in q})==105
 flags=('en_destinos9855','en_meta9055','en_no_retorno306','en_privacidad98','en_previas206','en_5757_o_52')
 for x,y in zip(new,q):
  assert all(x[f]=='0' for f in flags) and x['menciones_archivo_previo']=='0' and not x['antecedentes']
  assert x['W']==y['W'] and x['anclas_salida']==y['anclas_salida'] and x['sha256_insumos_salida']==y['sha256_insumos_salida']
  assert y['campos_solicitud_maximos']==FIELDS and y['campos_no_observados_en_insumos']==UNSEEN
  assert y['estado']=='CONDICIONAL_HISTORIA_GIT_INTEGRAL' and y['accion']=='NO_EJECUTADA_EN_ESTA_AUDITORIA'
  aa=y['anclas_salida'].split('|');hh=y['sha256_insumos_salida'].split('|');assert len(aa)==len(hh)
  for anch,h in zip(aa,hh):
   name,idx=anch.split('#');assert re.fullmatch(r'W\d+-0\.json',name) and re.fullmatch(r'referenced_works\[\d+\]',idx) and h==z['raws_actuales_sha256'][name]
 assert [int(x['ordinal']) for x in q]==list(range(1,106))
 assert z['sets']['destinos']==9855 and z['sets']['meta_exacta']==9055 and z['sets']['no_retorno']==306 and z['sets']['privacidad']==98 and z['sets']['previas']==206
 assert z['consultas_hechas']==z['decisiones']==0
 if old:
  for k,h in m['respaldo_sha256'].items():assert sha(old/k)==h
  assert a==rows(old/'ledger-novedad-160.csv') and b==rows(old/'reservas-comparativas-2.csv') and r==rows(old/'censo-sin-titulo-106.csv')
  assert [{k:str(v) for k,v in plan(x,n).items()} for n,x in enumerate(rows(old/'cola-metadata-minima-105-CONDICIONAL.csv'),1)]==q
  oldz=json.loads((old/'manifest-sin-titulo.json').read_text())
  for path,h in oldz['insumos_previos_sha256'].items():assert sha(old/path)==h
  for y in q:
   for anch in y['anclas_salida'].split('|'):
    f,i=anch.split('#referenced_works[');p=next(old.glob('PartyRole-*-privado-*/privado/'+f));val=json.loads(p.read_text())['referenced_works'][int(i[:-1])]
    assert val.rsplit('/',1)[-1]==y['W']
 return True
def main():
 p=argparse.ArgumentParser();p.add_argument('--respaldo',type=Path);a=p.parse_args()
 for l in (D/'SHA256SUMS').read_text().splitlines():
  h,n=l.split('  ',1);assert sha(D/n)==h
 m=json.loads((D/'resumen.json').read_text());assert sha(D/'plan-metadata-minima-105-CONDICIONAL.csv')==m['plan_sha256']
 assert not rows(D/'cola-condicional-vacia.csv')
 assert validar(rows(D/'ledger-novedad-160.csv'),rows(D/'reservas-comparativas-2.csv'),rows(D/'censo-sin-titulo-106.csv'),rows(D/'plan-metadata-minima-105-CONDICIONAL.csv'),m,a.respaldo)
 print('OK 106 sin título, una previa, 105 plan condicional sin ejecutar; 54 títulos ya cotejados y dos reservas comparativas, sin cola de resumen.')
if __name__=='__main__':main()
