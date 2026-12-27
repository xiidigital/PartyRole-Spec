"""Verificación sin conexión. Los cuerpos descartados no se reconstruyen."""
from pathlib import Path
from collections import Counter
import json,csv,hashlib,datetime,sys,re,io
from zoneinfo import ZoneInfo
D=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Ejecutar sin optimización')
def sha(b):return hashlib.sha256(b).hexdigest()
def msg(t):return datetime.datetime.fromisoformat(t)
def mx(t):return msg(t).astimezone(ZoneInfo('America/Mexico_City')).isoformat()
def filas(p):return list(csv.DictReader(p.open()))
def csvbytes(rows):
 buf=io.StringIO();w=csv.DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows);return buf.getvalue().encode()
def verificar(plan,recibos):
 assert len(plan)==len({v['W'] for v in plan})==63
 assert sum(v['W']=='W4244203510' and v['lote']=='0' for v in plan)==1
 assert all(re.fullmatch('W[0-9]+',r['W']) and len(r['ancla'])>0 for r in plan)
 assert len(recibos)==3 and Counter(r['lote'] for r in plan)=={'1':25,'2':25,'3':12,'0':1}
 assert [r['estado'] for r in recibos]==['DETENCION_PRIVACIDAD','DETENCION_ALCANCE','DETENCION_ALCANCE']
 assert all((msg(y['inicio_utc'])-msg(x['fin_utc'])).total_seconds()>=1 for x,y in zip(recibos,recibos[1:]))
 assert len(set(r['sha256_original'] for r in recibos))==3
 for i,r in enumerate(recibos,1):
  assert r['lote']==i and r['http']==200 and r['coste_cuota_usd']=='0.0001'
  assert r['bytes_original']>0 and re.fullmatch('[0-9a-f]{64}',r['sha256_original'])
  assert r['ids']==[v['W'] for v in plan if v['lote']==str(i)]
  url='GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(r['ids'])+'&per_page=100&page=1&corpus=core&select=id,doi,title,publication_year,publication_date,abstract_inverted_index'
  assert r['peticion_sha256']==sha(url.encode())
 salida=[]
 for v in plan:
  i=int(v['lote']);r=recibos[i-1] if i else None
  salida.append(dict(**v,fecha_hora=mx(r['inicio_utc']) if i else '',http=200 if i else '',motivo=r['estado'] if i else 'RESERVA_TITULO_INTERNO_W1966377320',intentos=int(bool(i)),sha256_respuesta=r['sha256_original'] if i else '',cuerpo_conservado=0,cotejo_respuesta='NO_DETERMINADO' if i else 'NO_CONSULTADA',indice_resumen='NO_DETERMINADO',accion='NO_REINTENTAR' if i else 'MANTENER_RESERVA',dictamen='NINGUNO'))
 return csvbytes(salida)
def main():
 files={line[66:]:line[:64] for line in (D/'SHA256SUMS').read_text().splitlines()}
 for p,h in files.items():assert sha((D/p).read_bytes())==h
 a=filas(D/'plan.csv');b=json.loads((D/'recibos.json').read_text())
 assert verificar(a,b)==(D/'ledger-63.csv').read_bytes()
 import copy
 for j,k,val in [(0,'http',403),(1,'ids',b[0]['ids']),(2,'sha256_original',''),(0,'estado','TERMINAL'),(1,'peticion_sha256',''),(2,'coste_cuota_usd','1'),(2,'inicio_utc',b[1]['fin_utc'])]:
  x=copy.deepcopy(b);x[j][k]=val
  try:verificar(a,x)
  except AssertionError:continue
  raise AssertionError(k)
 if len(sys.argv)>1:
  p=Path(sys.argv[1])
  assert sha(p.read_bytes())=='522c918585c60619e8fd2dcc71e9ebc030ac79e4ca139d8e86cabf465f55c8d5'
  c={x['W']:x for x in filas(p)}
  for x in a:
   y=c[x['W']]
   assert y['ancla']==x['ancla'] and y['categoria_logistica']=='DIRECTA' and int(y['ordinal'])>1000 and y['alerta_corte']=='0'
 print('OK: 63 claves, una reserva previa, tres peticiones disjuntas para 62 W, siete negativos.')
if __name__=='__main__':main()
