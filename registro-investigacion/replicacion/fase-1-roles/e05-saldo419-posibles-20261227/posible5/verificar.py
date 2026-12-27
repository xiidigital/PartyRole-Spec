from pathlib import Path
import argparse,csv,json,hashlib
H=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
def check(root):
 for line in (root/'SHA256SUMS').read_text().splitlines():
  h,n=line.split('  ');assert sha((root/n).read_bytes())==h
def verify(priv=None):
 assert __debug__
 check(H)
 m=read(H/'manifest.json')
 rr=list(csv.DictReader((H/'lectura.csv').open()))
 ids=[x['W'] for x in rr];assert ids==['W1986112535','W2076064414','W2097916157','W1496626515','W1997615675']
 assert [x['estado'] for x in rr]==['RESERVA_PREVIA']+['NULO']*4
 assert all(x['delta_fijo']=='0' and x['dictamen']=='NINGUNO' and len(x['titulo_sha256'])==64 for x in rr)
 route='GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(ids[1:])+'&per_page=100&page=1&corpus=core&select=id,doi,title,publication_year,publication_date,abstract_inverted_index'
 t=m['recibo'];assert t['peticion_sha256']==sha(route.encode()) and t['http']==200 and t['n']==4 and t['estado']=='TERMINAL'
 assert t['sha256_original']=='b630434e95ecea21b953ae51e2ba2533cbefced16ea8260f5f44fb26de585fbe' and t['bytes_original']==1916
 assert m['delta_fijo']==0 and m['nulos']==4 and m['reservadas']==1
 if priv:
  check(priv);assert all(read(priv/'receipt.json')[k]==v for k,v in t.items())
  c=read(priv/'capacidad.json');assert c['daily_budget_usd']==1 and c['daily_remaining_usd']>=c['lista_usd']==.0001 and c['autenticada']
  b=(priv/'response.json').read_bytes();assert sha(b)==t['sha256_original'] and len(b)==1916
  d=json.loads(b);z=d['meta'];assert z['count']==len(d['results'])==4 and not z.get('merged_ids') and z['cost_usd']==.0001
  by={x['id'].split('/')[-1]:x for x in d['results']};assert set(by)==set(ids[1:])
  base=read(priv/'titles.json')
  for x in rr:
   w=x['W'];a=base[w];assert sha(a['title'].encode())==x['titulo_sha256'] and a['doi']=='https://doi.org/'+x['DOI'] and a['publication_date']==x['fecha']
   if w in by:
    y=by[w];assert all(a[k]==y[k] for k in ['id','doi','title','publication_date']) and y['publication_year']==int(x['fecha'][:4]) and y['abstract_inverted_index'] is None
  assert sha((priv/'history.csv').read_bytes())==m['historia_sha256']
 print('OK 5 = 1 reserva + 4 nulos. Cotejo privado',bool(priv))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--privado',type=Path);verify(p.parse_args().privado)
