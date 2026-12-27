"""Reconciliación offline de una detención global, sin acceso a contenidos."""
from pathlib import Path
import json,datetime,hashlib,re,csv,io,sys
D=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def obj(p):return json.loads(p.read_bytes())
def rows(p):return list(csv.DictReader(io.StringIO(p.read_text(),newline='')))
def check(p):
 m={l.split('  ')[1]:l.split('  ')[0] for l in (p/'SHA256SUMS').read_text().splitlines()}
 assert set(m)=={x.name for x in p.iterdir() if x.is_file()}-{'SHA256SUMS'}
 for n,h in m.items():assert Path(n).name==n and sha((p/n).read_bytes())==h,n
def validar(q,c,r,p):
 assert len(q)==len({x['W']for x in q})==len({x['doi']for x in q})==12
 ids=[x['W']for x in q]
 assert p['base']=='2811d84545f05453845c55cdc190e69bc28be9e5' and p['delta']=='6164054f5807f369e5a105a0f30bd853c34e1edc'
 assert len(p['objetos'])==15 and [x['W']for x in p['control']]==ids
 for a,b in zip(q,p['control']):
  assert re.fullmatch('W[0-9]+',a['W']) and a['estado']=='EXACTA' and a['categoria']=='DIRECTA' and a['corte']=='HASTA_CORTE' and a['indicios_git']=='0'
  assert b['campo']=='NO_LOCALIZADO' and b['alerta'] is False and b['historia']=='DOS_MENCIONES_REFERENCIA'
  assert int(a['lote'])==b['lote105'] and int(a['posicion'])==b['posicion105']
 assert c['http']==200 and c['autenticada'] and c['daily_budget_usd']==1 and c['daily_remaining_usd']>=.0001 and c['lista_usd']==.0001
 assert r['ids']==ids and r['http']==200 and r['estado']=='DETENCION_ALCANCE' and r['conservado'] is False
 assert set(r)==set('X-RateLimit-Cost-USD X-RateLimit-Remaining-USD X-RateLimit-Reset bytes_original conservado estado fin_utc http ids inicio_utc sha256_original sha256_peticion'.split())
 assert float(r['X-RateLimit-Cost-USD'])==.0001 and float(r['X-RateLimit-Remaining-USD'])>=0
 dt=datetime.datetime.fromisoformat
 assert (dt(r['inicio_utc'])-dt(c['fin_utc'])).total_seconds()>=1 and dt(r['fin_utc'])>=dt(r['inicio_utc'])
 url='GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(ids)+'&per_page=100&page=1&corpus=core&select=id,doi,title,publication_year,publication_date,abstract_inverted_index'
 assert r['sha256_peticion']==sha(url.encode())=='f47d028f6015af98d95e7b4d90fb9973c92767e50be73e698d94b7de10a2a9f2'
 assert r['bytes_original']==16132 and r['sha256_original']=='8b10baa13c2aba831bf0794287e0df8a9af06201cad77ceb0e7ab31f33aaf52f'
 return [dict(orden=str(i),ordinal105=x['ordinal'],W=x['W'],ancla=x['ancla'],lote='1',http_lote='200',estado_lote=r['estado'],cuerpo_conservado='0',identidad_respuesta='NO_DETERMINADA',indice='NO_DETERMINADO',prioridad='RESERVA',accion='NO_REINTENTAR_NI_DIVIDIR',dictamen='NINGUNO',delta_fijo='0')for i,x in enumerate(q,1)]
def comprobar(d=D):
 if not __debug__:raise ValueError('No usar -O')
 check(d)
 for n,h in [('cola.csv','c82114a83abe2cdfa014a0d553ff06afb0d043ee4751bbfcd0096d879b953ec7'),('previo.json','4f56e1c4bd057cee48a0265db9f452f30f34737627d6f5bb1354be2a216dcbb1'),('capacidad.json','c4feba4e9d883bc91c80d453deb8afb4e29cddeb49a7dddc7a049bef53d0fd75'),('recibo.json','40557bd590e82de9b8367dd8408b960da9c89c34bb01ab05cf334092d0b5c7a9')]:
  assert sha((d/n).read_bytes())==h
 a=validar(rows(d/'cola.csv'),obj(d/'capacidad.json'),obj(d/'recibo.json'),obj(d/'previo.json'))
 assert rows(d/'ledger-12.csv')==a
 print('OK · 12 reservas, una petición detenida, cero cuerpos, sin adjudicación')
if __name__=='__main__':comprobar()
