"""Control puramente local. Uso: python3 -B verificar.py REPO [--custodia DIR]."""
from analisis import *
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
 for k,v in [('lote',70),('ids',ids[::-1]),('http',429),('terminal',False),('siguiente','*'),('coste',.001),('sha256_peticion','0'*64),('sha256_original','')]:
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
 p=argparse.ArgumentParser();p.add_argument('repo');p.add_argument('--custodia',type=Path);a=p.parse_args()
 sums={f:h for h,f in (s.split('  ',1) for s in (D/'SHA256SUMS').read_text().splitlines())}
 assert sums.keys()=={f.name for f in D.iterdir() if f.is_file() and f.name!='SHA256SUMS'}
 for f,h in sums.items():assert not (D/f).is_symlink() and sha((D/f).read_bytes())==h,f
 # Reproducir el control de campos y privacidad con el archivo original de #407.
 ant=previo('captura.py');assert sha(ant)=='8be730e91439c667dd8a747aa2d4d007440b9a11328fcb8219d4ba8109cae61f'
 def filtros(b):return [l for l in b.splitlines() if b'assert not re.search' in l or b'assert os.environ' in l or l.startswith(b'campos=')]
 assert len(filtros(ant))==3 and filtros(ant)==filtros((D/'captura.py').read_bytes())
 assert sha((D/'recibos.jsonl').read_bytes())=='44f2424342e6faf663b24e6f2c73df92097d9c3c43d367e4a0fcd2882f6626e0'
 assert sha((D/'proyeccion.jsonl').read_bytes())=='429cd03e288a7e71933d08b41f08d3f2148dcbc2e21c59f0453fee118600a07d'
 if a.custodia:
  assert {f.name for f in a.custodia.iterdir()}=={'%03d.%s'%(i,e) for i in range(71,96) for e in ('request','json')}
  for i in range(71,96):
   raw=(a.custodia/('%03d.json'%i)).read_bytes()
   assert not re.search(rb'(?i)api_key=|bearer [a-z0-9._-]{15,}|authorization:|[a-z0-9._+-]+@[a-z0-9.-]+\.[a-z]{2,}',raw)
 for f,b in generar(a.custodia).items():assert b==(D/f).read_bytes(),f
 info=json.loads((D/'resumen.json').read_bytes())
 assert info['recuentos']['estado']=={'EXACTA':2206,'NO_DEVUELTA_CORE':270}
 assert info['consultadas']==2476 and info['coste_cuota_usd']=='0.0025'
 assert info['recuentos']['corte']=={'CRUZA_CORTE':66,'HASTA_CORTE':1940,'SIN_PRECISION':200}
 negativos()
 print('OK. 25 lotes terminales. 2.476 W disjuntas. Custodia comprobada:',bool(a.custodia))
if __name__=='__main__':verificar()
