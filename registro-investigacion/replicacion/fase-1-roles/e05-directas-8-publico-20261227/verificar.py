import json,csv,sys,hashlib,copy,datetime,re
from pathlib import Path
from collections import Counter
from filtros import riesgo
if not __debug__:raise RuntimeError()
d=Path(__file__).parent.resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def read(f):return json.loads(f.read_bytes())
def sums(p):
 for l in (p/'SHA256SUMS').read_text().splitlines():
  h,k=l.split('  ');assert sha((p/k).read_bytes())==h
sums(d)
P=read(d/'previo.json')['directas'];n=len(P);assert n in [25,8]
C=read(d/'capacidad.json');R=read(d/'recibos.jsonl');rows=list(csv.DictReader((d/'criba.csv').open()))
def verify(a,r,c):
 assert c['http']==200 and c['autenticada'] and c['daily_budget_usd']==1 and c['daily_remaining_usd']>=.0001 and c['lista_usd']==.0001
 assert (datetime.datetime.fromisoformat(r['inicio_utc'])-datetime.datetime.fromisoformat(c['fin_utc'])).total_seconds()>=1
 assert r['http']==200 and r['estado']=='TERMINAL' and not r['n_alias'] and float(r['X-RateLimit-Cost-USD'])==.0001
 assert len(a)==len(set(x['W'] for x in a))==n
 ids=[k[0] for k in P if k[-1]!='RESERVA_ALCANCE']
 assert r['ids']==ids and r['n']==len(ids)==(25 if n==25 else 6)
 request='GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(ids)+'&per_page=100&page=1&corpus=core&select=id,doi,title,publication_year,publication_date,abstract_inverted_index'
 assert sha(request.encode())==r['sha256_peticion']
 assert Counter(x['estado'] for x in a)==({'NOTA':18,'NULO':5,'RESERVA_ALCANCE':2} if n==25 else {'NOTA':3,'NULO':2,'RESERVA_ALCANCE':1,'RESERVA_PREVIA':2})
 assert Counter(x['prioridad'] for x in a if x['prioridad'])==({'A':10,'B':8} if n==25 else {'A':2,'B':1})
 for i,(x,p) in enumerate(zip(a,P),1):
  assert [x['W'],int(x['ordinal_origen']),x['ancla']]==p[:3] and int(x['orden'])==i and x['delta_fijo']=='0'
  present=x['W'] in ids
  assert x['identidad']==('EXACTA' if present else 'NO_CONSULTADA') and (x['estado']=='RESERVA_PREVIA')!=present
  if not present:assert not x["sha_indice"]
  assert bool(re.fullmatch('[0-9a-f]{64}',x['sha_indice']))==present
  assert (x['sha_indice']==sha(b'null'))==(x['estado']=='NULO')
  for key in ['prioridad','posiciones0','contraste_original']:assert bool(x[key])==(x['estado']=='NOTA')
 assert [x['W'] for k in 'AB' for x in a if x['prioridad']==k]==(d/'prioridades-W.txt').read_text().splitlines()
verify(rows,R,C)
for key in ['W','ancla','estado','delta_fijo','identidad','sha_indice']:
 a=copy.deepcopy(rows);a[0][key]='INVALIDO'
 try:verify(a,R,C)
 except AssertionError:continue
 raise AssertionError(key)
for k,v in [('http',429),('ids',R['ids'][1:]),('n_alias',1),('estado','PRIVACIDAD')]:
 try:verify(rows,dict(R,**{k:v}),C)
 except AssertionError:continue
 raise AssertionError(k)
if len(sys.argv)>1:
 p=Path(sys.argv[1]);sums(p)
 assert sha((p/'1.json').read_bytes())==R['sha256_original'] and sha((p/'1.request').read_bytes())==R['sha256_peticion']
 body=read(p/'1.json');m=body['meta'];assert m['count']==len(body['results'])==R['n'] and not m.get('next_cursor') and not m.get('merged_ids') and m['page']==1 and m['per_page']==100
 O={x['id'].split('/')[-1]:x for x in body['results']};idx=read(p/'fichas.json')
 assert set(O)==set(R['ids']) and set(idx)=={r['W'] for r in rows}
 for x,t in zip(rows,P):
  w=x['W'];q=idx[w];assert sha(canon(q))==t[3] and q['id'].endswith('/'+w) and q['doi'] and q['publication_year']<2026
  assert riesgo(q['title'])==(w not in O)
  if w not in O:continue
  o=O[w];assert set(o)==set(q)|{'publication_date','abstract_inverted_index'} and all(o[k]==v for k,v in q.items())
  date=datetime.date.fromisoformat(o['publication_date']);assert date.year==q['publication_year'] and date<datetime.date(2026,12,13)
  a=o['abstract_inverted_index'];assert sha(canon(a))==x['sha_indice']
  if a is None:continue
  assert any(riesgo(t) for t in a)==(x['estado']=='RESERVA_ALCANCE')
  if x['estado']=='NOTA':
   pos=sorted(j for js in a.values() for j in js);assert pos==list(range(len(pos))) and set(map(int,x['posiciones0'].split()))<=set(pos)
print('OK',n,'privado' if len(sys.argv)>1 else 'publico','10 negativos')
