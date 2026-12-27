"""Control puramente local. Uso: python3 -B verificar.py REPO [--custodia DIR] [--historial] [--censo DIR]."""
from analisis import *
from previos import previos
from censo import censo
from copy import deepcopy
import argparse
def negativos():
 t=json.loads((D/'recibos.jsonl').read_text().splitlines()[0])
 i,ids,ruta=next(lotes())
 z=json.loads((D/'proyeccion.jsonl').read_text().splitlines()[0])
 x=dict(results=z['results'],meta=dict(count=t['n'],page=1,per_page=100,cost_usd=t['coste'],merged_ids=t['alias']))
 antes(t,i,ids,ruta);lotedata(t,x)
 def fallo(f,*args):
  try:f(*args)
  except AssertionError:return
  raise RuntimeError('Mutación aceptada')
 for k,v in [('lote',2),('ids',ids[::-1]),('http',429),('terminal',False),('siguiente','*'),('coste',.001),('sha256_peticion','0'*64),('sha256_original','')]:
  fallo(antes,{**t,k:v},i,ids,ruta)
 for k,v in [('count',-1),('page',2),('per_page',99),('next_cursor','*'),('cost_usd',.002)]:
  y=deepcopy(x);y['meta'][k]=v;fallo(lotedata,t,y)
 y=deepcopy(x);y['results'][0]['authorships']=[];fallo(lotedata,t,y)
 y=deepcopy(x);y['results'][0]=y['results'][1];fallo(lotedata,t,y)
 y=deepcopy(x);y['results'][0]['id']='W1';fallo(lotedata,t,y)
 y=deepcopy(x);a=[dict(id=y['results'][0]['id'],merge_into_id=y['results'][1]['id'])];y['meta']['merged_ids']=a;fallo(lotedata,{**t,'alias':a},y)
 for p,s,c in [('year','2026-01-01','CRUZA_CORTE'),('month','2026-12-01','CRUZA_CORTE'),('day','2026-12-13','POSTCORTE'),('day','2026-12-12','HASTA_CORTE'),(None,'2025-01-01','SIN_PRECISION')]:
  assert corte(dict(publication_date=s,publication_date_precision=p))==c
 print('17 negativos y 5 casos de fecha correctos')
def verificar():
 if not __debug__:raise RuntimeError('Ejecutar con aserciones')
 p=argparse.ArgumentParser();p.add_argument('repo');p.add_argument('--custodia',type=Path);p.add_argument('--historial',action='store_true');p.add_argument('--censo',type=Path);a=p.parse_args()
 sums={f:h for h,f in (s.split('  ',1) for s in (D/'SHA256SUMS').read_text().splitlines())}
 assert sums.keys()=={f.name for f in D.iterdir() if f.is_file() and f.name!='SHA256SUMS'}
 for f,h in sums.items():assert not (D/f).is_symlink() and sha((D/f).read_bytes())==h,f
 if a.custodia:
  assert {p.name for p in a.custodia.iterdir()}=={'%03d.request'%i for i in range(1,71)}|{'%03d.json'%i for i in range(1,70)}
 if a.censo:censo(a.censo)
 if a.historial:
  out=io.StringIO();report(out);assert out.getvalue().encode()==(D/'hallazgos.csv').read_bytes()
 out=io.StringIO();previos(out);assert out.getvalue().encode()==(D/'previos.csv').read_bytes()
 for f,b in generar(a.custodia).items():assert b==(D/f).read_bytes(),f
 info=json.loads((D/'resumen.json').read_bytes())
 assert info['recuentos']['estado']=={'EXACTA':6849,'NO_DEVUELTA_CORE':36,'RETENIDO_PRIVACIDAD':98,'NO_EJECUTADO':2476}
 assert info['consultadas']==6983 and info['coste_cuota_usd']=='0.0070'
 negativos()
 print('OK. 69 lotes terminales, 1 detenido, 25 sin ejecutar. Custodia comprobada:',bool(a.custodia))
if __name__=='__main__':verificar()
