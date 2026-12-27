"""Comprobación sin red. Ninguna identidad genera una decisión científica."""
from control import *
from filtros import priv,sensitive
from collections import Counter
def dump(rs):
 out=io.StringIO(newline='');w=csv.DictWriter(out,fieldnames=rs[0],lineterminator='\n');w.writeheader();w.writerows(rs);return out.getvalue().encode()
def check(d):
 s={l.split('  ')[1]:l.split('  ')[0] for l in (d/'SHA256SUMS').read_text().splitlines()}
 assert set(s)=={p.name for p in d.iterdir() if p.is_file() and p.name!='SHA256SUMS'}
 for n,h in s.items():assert Path(n).name==n and sha((d/n).read_bytes())==h,n
def proyectar(t,b):
 assert sha(b)==t['sha256_original'] and len(b)==t['bytes_original'] and not priv.search(b)
 d=json.loads(b);assert not priv.search(canon(d))
 g=t['ids'];ix,am=validar(d,g);m=d['meta']
 assert am==t['alias']=={} and len(ix)==t['n'] and set(ix)<=set(g)
 assert ('next_cursor' in m)==t['campo_cursor']==False and not m.get('next_cursor')
 f=m['x_query']['oqo']['filter_rows'];assert len(f)==1 and f[0]['join']=='or'
 assert f[0]['filters']==[dict(column_id='ids.openalex',value=w)for w in g]
 res=[]
 for pos,x in enumerate(d['results'],1):
  y={k:v for k,v in x.items()if k not in ('title','doi','id')}
  y.update(W=wkey(x['id']),lote=t['lote'],posicion=pos,doi=x['doi']or'',titulo_sha256=sha(x['title'].encode())if x['title']else '',alerta=bool(sensitive.search(x['title']or'')))
  res.append(y)
 return res
def revisar(t,g,i,t0):
 assert t['lote']==i and t['ids']==g and t['sha256_peticion']==peticion(g)
 assert t['http']==200 and t['terminal'] and t['estado']=='TERMINAL' and t['siguiente'] is None and t['campo_cursor'] is False
 assert t['alias']=={} and t['n']==[25,25,25,25,3][i-1]
 assert float(t['X-RateLimit-Cost-USD'])==.0001 and float(t['X-RateLimit-Remaining-USD'])>=.0001*(5-i)
 dt=datetime.datetime.fromisoformat
 assert (dt(t['inicio_utc'])-dt(t0)).total_seconds()>=1 and dt(t['fin_utc'])>=dt(t['inicio_utc'])
 assert re.fullmatch('[0-9a-f]{64}',t['sha256_original'])
# Codificación manual de los títulos de este corte por ordinal inmutable.
motivos={
 'TIEMPO_ASIGNACION':[1], 'DELEGACION_ROL':[3], 'ROL_AGENTE':[15,17,37,50,58,68],
 'INTERACCION_POR_ROL':[21,66], 'COORDINACION_OBLIGACION':[23], 'TRANSICION_ROL':[32],
 'APLICACION_OPERATIVA':[6,24,82,99], 'UNIDAD_O_EDICION':[7,48,85,87,105],
 'EQUIPO_COORDINACION':[2,10,11,13,33,53,75,100], 'METAMODELO_Y_TAREA':[20,65,71,97],
 'MARCO_ORGANIZATIVO':[16,63,78,83,84,95,98],
 'AGENTES_Y_MODELOS':[4,8,12,19,22,26,29,42,55,70,80,88,89,90,91,94,101,104],
 'METODO_GENERAL':[5,18,25,28,35,39,51,56,69,77,79,92,93],
 'APLICACION_SECTORIAL':[9,14,27,30,31,34,36,38,40,41,43,44,45,46,47,49,52,54,57,59,60,61,62,64,67,72,73,74,76,81,86,96],
 'NO_RETORNO':[102,103]}
codes={n:k for k,ns in motivos.items()for n in ns}
assert set(codes)==set(range(1,106)) and sum(map(len,motivos.values()))==105
def criba(i,y,indic):
 m=codes[i]
 if not y:
  assert m=='NO_RETORNO'
  return 'SIN_DEVOLUCION',m,'FALTA_CORE'
 assert m!='NO_RETORNO'
 if not y['titulo_sha256']:return 'SIN_TITULO',m,'SIN_TITULO'
 if y['alerta'] or any(y[k] is not False for k in ['is_pulled','is_retracted','is_xpac']):return 'RESERVA',m,'ALERTA'
 if i==105:return 'RESERVA',m,'POSTERIOR_A_SEMILLA'
 if m in ('APLICACION_OPERATIVA','UNIDAD_O_EDICION'):return 'RESERVA',m,m
 if indic and i!=19:return 'RESERVA',m,'INDICIO_NO_EQUIVALENCIA'
 if m in ('TIEMPO_ASIGNACION','DELEGACION_ROL','ROL_AGENTE','INTERACCION_POR_ROL','COORDINACION_OBLIGACION','TRANSICION_ROL'):
  if not y['doi'] or y['corte']!='HASTA_CORTE' or indic:return 'RESERVA',m,'IDENTIDAD_O_FECHA'
  return 'DIRECTA',m,'COTEJO_CONDICIONAL'
 if m in ('METODO_GENERAL','APLICACION_SECTORIAL'):return 'AJENA_PROVISIONAL',m,'SIN_PRIORIDAD'
 return 'POSIBLE',m,'MECANISMO_INCIERTO'
def verify(repo,cust=None,crear=False):
 if not __debug__:raise RuntimeError('No usar -O')
 if not crear:check(D)
 if cust:check(cust)
 gs,ins,ex=audit(repo)
 c=json.loads((D/'capacidad.json').read_bytes());assert c['autenticada'] and c['http']==200 and c['daily_budget_usd']==1 and c['daily_remaining_usd']>=.0005 and c['lista_usd']==.0001
 recibos=(D/'recibos.jsonl').read_bytes();assert sha(recibos)=='658e8bc92f28d25c96cbfb43d82821b5ab112ac9aab61a1aa626d2b9b7f4ad99'
 rec=list(map(json.loads,recibos.splitlines()));assert len(rec)==len(gs)==5
 t0=c['fin_utc'];proj=[] if crear else list(map(json.loads,(D/'proyeccion.jsonl').read_bytes().splitlines()))
 for i,(t,g) in enumerate(zip(rec,gs),1):
  revisar(t,g,i,t0);t0=t['fin_utc']
  if cust:
   zz=proyectar(t,(cust/f'{i}.json').read_bytes())
   if crear:proj.extend(zz)
   else:assert zz==[z for z in proj if z['lote']==i]
  block=[z for z in proj if z['lote']==i]
  assert len(block)==t['n'] and [v['posicion'] for v in block]==list(range(1,t['n']+1))
  assert all(z['W'] in g and re.fullmatch('[a-f0-9]{64}',z['titulo_sha256']) for z in block)
 idx={x['W']:x for x in proj};assert len(idx)==len(proj)==103
 assert set(sum(gs,[]))-set(idx)=={'W7097959457','W7124178606'}
 assert len({x['doi'].lower() for x in proj if x['doi']})==sum(bool(x['doi'])for x in proj)==72
 a=(D/'alias.csv').read_bytes();assert sha(a)=='f2f8f9b148f373c16e8041c3843917cfe9ea5be452378b0462e6e9233a23885a'
 hints=Counter(x['W'] for x in rows(a));assert len(hints)==7 and sum(hints.values())==83
 ledger=[];k=0
 for r in rows((D/'plan.csv').read_bytes()):
  i=int(r['ordinal']);w=r['W'];y=idx.get(w,{}).copy()
  if y:
   y['corte']=fecha(y['publication_date'],y['publication_date_precision'])
   assert (int(y['publication_date'][:4])>(2008 if r['anclas_salida'].startswith('W2128189640') else 2009))==(i==105)
  cat,m,accion=criba(i,y,hints[w])
  ledger.append(dict(ordinal=i,W=w,ancla=r['anclas_salida'],lote=(i-1)//25+1,posicion=y.get('posicion',''),estado='EXACTA' if y else 'SIN_DEVOLUCION_CORE',doi=y.get('doi',''),tipo=y.get('type',''),fecha=y.get('publication_date',''),precision=y.get('publication_date_precision',''),corte=y.get('corte',''),titulo_sha256=y.get('titulo_sha256',''),indicios_git=hints[w],categoria=cat,motivo=m,accion=accion,dictamen='NINGUNO',delta_fijo=0))
 directas=[z for z in ledger if z['categoria']=='DIRECTA']
 co=Counter(x['corte']for x in ledger);assert co=={'HASTA_CORTE':80,'SIN_PRECISION':23,'':2}
 cnt=Counter(x['categoria']for x in ledger)
 meta=dict(base=B,insumos=ins,commits=929,blobs=29850,plan=105,peticiones=5,terminales=5,cuota_gratuita_usd=.0005,exactas=103,con_doi=72,fechas=dict(co),categorias=cnt,decision_fija=0)
 for n,b in [('proyeccion.jsonl',b''.join(map(canon,proj))),('ledger-105.csv',dump(ledger)),('prioridades-condicionales.csv',dump(directas)),('menciones-previas.csv',dump(ex)),('manifest.json',(json.dumps(meta,indent=2,ensure_ascii=False)+'\n').encode())]:
  if crear:(D/n).write_bytes(b)
  else:assert b==(D/n).read_bytes(),n
 print('OK',len(idx),'exactas;',len(ins),'insumos;',cnt,co)
if __name__=='__main__':verify(sys.argv[1],Path(sys.argv[2])if len(sys.argv)>2 else None)
