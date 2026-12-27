from pathlib import Path
import csv,json,hashlib,re,subprocess,io,collections,calendar,datetime,sys
D=Path(__file__).resolve().parent
B='2811d84545f05453845c55cdc190e69bc28be9e5'
F='registro-investigacion/replicacion/fase-1-roles/'
A='e05-citas-propias-413-414-20261227/'
O='e05-citas-propias-415-20261227/'
fields='id,doi,title,publication_date,publication_date_precision,type,is_pulled,is_retracted,is_xpac'
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def canon(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
def wkey(v):return re.fullmatch('(?:https://openalex.org/)?(W[0-9]+)',v)[1]
def pre(repo):
 inp={}
 def read(n):
  b=subprocess.check_output(['git','-C',repo,'show',B+':'+F+n]);inp[F+n]=sha(b);return b
 p=(D/'plan.csv').read_bytes()
 assert sha(p)=='b96a86f45bfa3085b07351bb44cb3e323633dfd30b754de9d50a6cf52406676f'
 q=rows(p);targets=[x['W'] for x in q];ws=set(targets)
 assert len(q)==len(ws)==105 and 'W2039048406' not in ws
 assert all(x['campos_solicitud_maximos']==fields and x['ordinal']==str(i) for i,x in enumerate(q,1))
 pares=rows(read(A+'pares.csv'))+rows(read(O+'pares.csv'))
 assert len(pares)==len({(r['origen'],r['destino'])for r in pares})==163 and len({r['contraparte']for r in pares})==160
 ins={r['contraparte'] for r in pares if r['sentido']=='entrante'}
 dest={r['contraparte'] for r in pares if r['sentido']=='saliente'}
 a='e05-metadatos-salientes-69-terminales-20261227/';b='e05-metadatos-salientes-71-95-20261227/'
 m={wkey(x['id'])for s in [a,b] for l in read(s+'proyeccion.jsonl').splitlines() for x in json.loads(l)['results']}
 miss=set(read(a+'no-devueltas-core.txt').decode().splitlines()+read(b+'no-devueltas-core.txt').decode().splitlines())
 held=set(read(a+'reserva-70.txt').decode().splitlines())
 old=set(read(a+'previos-censo-206.txt').decode().splitlines())
 excluded={r['W'] for r in rows(read(a+'previos.csv'))}
 seen={r['destino'] for r in rows(read('e05-salientes-231w-20261227/destinos.csv'))}
 stopped={r['W'] for r in rows(read('e05-consulta63-proyeccion-20261227/ledger-63.csv'))}
 assert list(map(len,[ins,m,miss,held,old,excluded,seen,stopped]))==[25,9055,306,98,206,22,9855,63]
 assert not ws&(ins|m|miss|held|old|excluded|seen|stopped)
 assert dest-ins-m==ws|{'W2039048406'} and 'W2039048406' in seen
 for n in [A,O]:
  proy=json.loads(read(n+'proyeccion.json'))
  for line in read(n+'recibos.jsonl').splitlines():
   t=json.loads(line)
   if t['tipo']!='saliente':continue
   name=t['archivo']
   for j,w in enumerate(proy[name]):
    if w not in ws:continue
    x=q[targets.index(w)]
    assert x['anclas_salida']==f'{name}#referenced_works[{j}]' and x['sha256_insumos_salida']==t['sha256_custodia']
 assert sum(x['contraparte'] in ws for x in pares)==105
 assert all(x['sentido']=='saliente' and x['destinos_9855']=='0' and x['metadata_9055']=='0' and not x['cohorte_W'] and x['piloto_W']==x['previa_5757']==x['previa_52']=='0' for x in pares if x['contraparte'] in ws)
 return targets,inp
def ruta(g):
 assert 1<=len(g)<=25 and len(set(g))==len(g) and all(re.fullmatch('W[0-9]+',w) for w in g)
 return '/works?filter=ids.openalex:'+'|'.join(g)+'&per_page=25&page=1&corpus=core&select='+fields
def peticion(g):return sha(('GET https://api.openalex.org'+ruta(g)).encode())
def validar(d,g):
 assert set(d)<={'meta','results','group_by','group_by_count'} and not d.get('group_by')
 m=d['meta'];rr=d['results']
 assert m['count']==len(rr)<=25 and m.get('per_page')==25 and m.get('page')==1
 assert not m.get('next_cursor') and not m.get('timed_out') and m.get('cost_usd')==.0001
 assert all(set(x)==set(fields.split(',')) for x in rr)
 alias=m.get('merged_ids') or []
 am={wkey(x['id']):wkey(x['merge_into_id']) for x in alias}
 idx={wkey(x['id']):x for x in rr}
 assert len(idx)==len(rr) and len(am)==len(alias) and set(am)<=set(g)
 assert not set(am)&set(idx) and set(idx)<=set(g)|set(am.values())
 assert all(x['title'] is None or isinstance(x['title'],str) for x in rr)
 return idx,am
def fecha(s,p):
 if not s or p not in ('day','month','year'):return 'SIN_PRECISION'
 try:lo=hi=datetime.date.fromisoformat(s)
 except ValueError:return 'INVALIDA'
 if p=='year':lo=lo.replace(month=1,day=1);hi=hi.replace(month=12,day=31)
 if p=='month':lo=lo.replace(day=1);hi=hi.replace(day=calendar.monthrange(hi.year,hi.month)[1])
 corte=datetime.date(2026,12,12)
 return 'POSTCORTE' if lo>corte else 'CRUZA_CORTE' if hi>corte else 'HASTA_CORTE'
def audit(repo):
 ids,inp=pre(repo)
 hist=(D/'historia.csv').read_bytes()
 assert sha(hist)=='8912f93033a6e10933d5cf9ce3929f0d5de5620bdd9a5f256db4ff7ffb1a5766'
 extra=[];main=collections.Counter()
 for x in rows(hist):
  assert x['prefijo_W']=='1' and x['W'] in ids
  n=x['ruta'];w=x['W']
  if n in {F+d+t for d in (A,O) for t in ('pares.csv','proyeccion.json')}:
   main[w]+=1;continue
  k,i={'W2267176325':(37,18),'W2105265055':(12,38),'W2010595702':(2,82)}[w]
  b=subprocess.check_output(['git','-C',repo,'cat-file','blob',x['objeto']])
  inp[n]=sha(b);r=json.loads(b)['results'][k]
  assert x['apariciones']=='1' and wkey(r['referenced_works'][i])==w and r.get('id','').split('/')[-1]!=w
  extra.append(dict(W=w,objeto=x['objeto'],ancla=f'$.results[{k}].referenced_works[{i}]'))
 assert main==collections.Counter({w:2 for w in ids}) and len(extra)==5
 return [ids[i:i+25] for i in range(0,len(ids),25)],inp,extra
