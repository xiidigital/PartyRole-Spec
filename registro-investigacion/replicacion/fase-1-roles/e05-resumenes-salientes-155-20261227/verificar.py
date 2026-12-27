from pathlib import Path
import sys,csv,json,hashlib,collections,datetime
def H(b):return hashlib.sha256(b).hexdigest()
P=Path('public')
def check(p):
 for l in (p/'SHA256SUMS').read_text().splitlines():
  h,f=l.split('  ');assert H((p/f).read_bytes())==h
assert __debug__
check(P)
q=list(csv.DictReader((P/'criba.csv').open()))
logs=list(map(json.loads,(P/'recibos.jsonl').read_text().splitlines()))
m=json.loads((P/'manifest.json').read_text())
assert len(q)==len(set(x['W'] for x in q))==155
assert H(('\n'.join(r['W'] for r in q)+'\n').encode())=='5c76e6ce39c46b208f42b479c01d86e10fac40901aef4e98775d67c17b492400'
assert collections.Counter(r['prioridad'] for r in q)=={'A':15,'B':49,'C':41,'R':7,'SIN_INDICE':39,'PREVIA':4}
assert all((r['prioridad']=='PREVIA')==(not r['lote']) for r in q)
cap=json.loads((P/'capacidad.json').read_text())
assert cap['autenticada'] and cap['daily_budget_usd']==1 and cap['daily_remaining_usd']>=.0002 and cap['lista_usd']==.0001
last=cap['fin_utc']
assert len(logs)==2
for i,t in enumerate(logs,1):
 g=[r['W'] for r in q if r['lote']==str(i)]
 assert len(g)==t['n']==[100,51][i-1] and t['estado']=='TERMINAL' and t['http']==200 and t['coste']==.0001
 assert (datetime.datetime.fromisoformat(t['inicio_utc'])-datetime.datetime.fromisoformat(last)).total_seconds()>=1
 last=t['fin_utc']
 assert H(('GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(g)+'&per_page=100&page=1&corpus=core&select=id,doi,title,publication_date,publication_date_precision,abstract_inverted_index').encode())==t['peticion_sha256']
 for r in q:
  if r['lote']!=str(i):continue
  if r['prioridad'] in ['A','B','C','R']:
   assert 0<=int(r['desde'])<=int(r['hasta'])<int(r['posiciones']) and len(r['sha256_indice'])==64
  else:assert not r['posiciones'] and not r['desde']
print('Proyección pública verificada')
if '--privado' in sys.argv:
 from control import ws,hashes,reserve,groups,priv,validar,integridad
 check(Path('private'))
 import negativos
 assert ws==[r['W'] for r in q] and m['sha256_insumos']==hashes
 assert [x["doi"] for x in q]==[z["doi"] for z in __import__("plan").q]
 assert all(x["prioridad"]=="PREVIA" for x in q if x["W"] in reserve)
 for r in q:
  if r['W'] in reserve:assert r['lectura']==reserve[r['W']]
 for i,(g,t) in enumerate(zip(groups,logs),1):
  raw=Path(f'private/{i}.json').read_bytes()
  assert H(raw)==t['sha256_original'] and len(raw)==t['bytes_original'] and not priv.search(raw)
  d=json.loads(raw);validar(d,g)
  assert not priv.search(json.dumps(d,ensure_ascii=False).encode())
  assert {z["id"].split("/")[-1] for z in d["results"]}==set(g)
  assert [r['W'] for r in q if r['lote']==str(i)]==g
  for r in q:
   if r['lote']!=str(i):continue
   z=d['results'][int(r['fila_desde_0'])]
   assert z['id'].endswith('/'+r['W']) and z['doi']=='https://doi.org/'+r['doi']
   a=z['abstract_inverted_index'];estado,n=integridad(a)
   assert estado==r['estado'] and str(n or '')==r['posiciones']
   if n:
    assert H(json.dumps(a,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())==r['sha256_indice'] and len(a)==int(r['terminos'])
 print('Cotejo de insumos, identidades e índices privados correcto')
