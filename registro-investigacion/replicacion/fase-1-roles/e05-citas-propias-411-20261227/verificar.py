from control import *
import sys,collections,datetime,io,subprocess
D=Path(__file__).resolve().parent
base='ba4ab822fb7ab71119496634a7ad15169383a3fd'
def check(p):
 for l in (p/'SHA256SUMS').read_text().splitlines():
  h,n=l.split('  ');assert sha((p/n).read_bytes())==h
def generar(root,priv=None,crear=False):
 assert __debug__
 if not crear:check(D)
 if priv and not crear:check(priv)
 f=root/'registro-investigacion/replicacion/fase-1-roles'
 exp=f/'e05-ronda-externa-1-20261227'
 ant=f/'e05-citas-propias-406-tres-20261227'
 ini=f/'e05-salientes-231w-20261227'
 ins={}
 def rows(p):
  ins[str(p.relative_to(root))]=sha(p.read_bytes())
  return tabla(p)
 q=rows(exp/'ledger-1.csv')
 pi=rows(root/'registro-investigacion/piloto.csv')
 ca=rows(root/'02-bibliografia/fuentes.csv')
 assert len(pi)==869 and sum(r['etapa2']=='I' for r in pi)==289 and len(ca)==394
 for p,h in [('02-bibliografia/fuentes.csv','13a8fbc2fa5c446afee925a6379bbab7fe0ee5d7'),('registro-investigacion/piloto.csv','7402a0053e6346a9ca8f5c11bb1dad486c52f8d1')]:
  b=(root/p).read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
 semillas={r['W']:r for r in q};assert set(semillas)=={'W326827024'}
 assert all(r['id'] in semillas and r['etapa2']=='I' for r in pi[-1:])
 antes=rows(ini/'censo-279.csv')
 logs=[json.loads(l) for l in (ant/'peticiones.jsonl').read_text().splitlines()]
 assert len(logs)==6 and not set(semillas).intersection([r['w'] for r in antes+logs])
 ent=sum(r['entrante_proyectada']=='TERMINAL' for r in antes)+sum(r['estado']=='TERMINAL' for r in logs)
 sal=sum(r['estado'].startswith('LISTA_') for r in antes)+sum(r['estado']=='LISTA' for r in logs)
 assert (ent,sal)==(265,266)
 previos={(r['origen'],r['destino']) for p in [ini/'aristas.csv',ant/'pares.csv'] for r in rows(p)}
 previos.update((r['citante'],r['semilla']) for r in rows(ini/'entrante-tantra.csv'))
 previos.update((r['citing_openalex_id'],r['seed_id']) for r in rows(f/'salientes-43-nuevas-20261222/pares-entrantes-43.csv'))
 previos.update((r['citing_openalex_id'],r['seed_openalex_id']) for r in rows(f/'citas-entrantes-r1-20261218/pares-semilla-citante.csv'))
 seis=D.parent/'e05-citas-propias-405-410-20261227'
 check(seis)
 assert sha((seis/'manifest.json').read_bytes())=='88de05469e85a657210b45b5944d623859fdfb1e3e8a5894198a3a2e7c0567c5'
 assert sha((seis/'proyeccion.json').read_bytes())=='c4155b0209004ca1b31ffc221852303bc4aa65bd933109fcdbcb39bf758b72d3'
 anterior=json.loads((seis/'manifest.json').read_bytes())
 assert anterior['base']=='6b6a2e6f7b7183a3edce35e2a68bd455bee1c2fe' and not set(semillas)&set(anterior['detalle'])
 ent+=sum(x['terminal'] for x in anterior['detalle'].values())
 sal+=sum(x['salientes'] is not None for x in anterior['detalle'].values())
 assert (ent,sal)==(271,272)
 for n,refs in json.loads((seis/'proyeccion.json').read_bytes()).items():
  k=n.split('-')[0]
  previos.update((k,r) if n.endswith('-0.json') else (r,k) for r in refs)
 for x in q:
  for k in x['origenes'].split('|'):assert ((x['W'],k) if x['direccion']=='ENTRANTE_R1' else (k,x['W'])) in previos
 cap=json.loads((D/'capacidad.json').read_bytes())
 assert cap['autenticada'] and cap['daily_budget_usd']==1 and cap['lista_usd']==.0001 and cap['unitario_usd']==0 and cap['daily_remaining_usd']>=.0001
 rec=[json.loads(l) for l in (D/'recibos.jsonl').read_text().splitlines()]
 ant_t=cap['fin_utc'];last={};tot={};seen=collections.defaultdict(set);cont=collections.Counter()
 pairs=[];allpairs=set();est={w:{'fuente':x['SRC_propuesto'],'salientes':None,'entrantes_observadas':0,'terminal':False,'paginas':0} for w,x in semillas.items()}
 proy={} if crear else json.loads((D/'proyeccion.json').read_bytes())
 for idx,t in enumerate(rec):
  w=t['w'];s=t['tipo']=='saliente';e=est[w];x=semillas[w]
  if t['estado'] not in ('LISTA','CONTINUA','TERMINAL'):
   assert idx==len(rec)-1;break
  assert t['http']==200 and t['consulta']==params(w,s) and float(t['X-RateLimit-Cost-USD'])==(0 if s else .0001)
  assert (datetime.datetime.fromisoformat(t['inicio_utc'])-datetime.datetime.fromisoformat(ant_t)).total_seconds()>=1
  ant_t=t['fin_utc'];name=t['archivo']
  assert name==f"{w}-{0 if s else t['pagina']}.json"
  if priv:
   raw=(priv/name).read_bytes();assert sha(raw)==t['sha256_custodia']
   import control
   assert not control.priv.search(raw)
   obj=json.loads(raw)
   if s:keys=verificar_saliente(obj,x)
   else:
    assert obj['meta']['cursor_sha256']==t['salida']
    keys=validar_entrada(obj['meta'],obj['results'],w,seen[w],t['declaradas'])
   if crear:proy[name]=keys
   assert keys==proy[name]
  v=proy[name];assert t['observadas']==len(v) and all(re.fullmatch('W[0-9]+',k) for k in v)
  if s:
   assert e['salientes'] is None and t['estado']=='LISTA'
   e['salientes']=len(v);sal+=1;last[w]=sha(b'*')
  else:
   assert t['pagina']==e['paginas']+1 and t['entrada']==last[w] and last[w] and len(v)==len(set(v))<=100 and not seen[w].intersection(v)
   seen[w].update(v);e['paginas']+=1;e['entrantes_observadas']+=len(v)
   assert tot.setdefault(w,t['declaradas'])==t['declaradas']>=len(seen[w])
   last[w]=t['salida']
   if last[w] is None:
    assert t['estado']=='TERMINAL' and len(seen[w])==tot[w]
    e['terminal']=True;ent+=1
   else:assert t['estado']=='CONTINUA'
  for k in v:
   par=(w,k) if s else (k,w)
   allpairs.add(par)
   if par in previos:pairs.append(par)
 assert len(rec)==2 and len(allpairs)==52 and pairs==[("W2296564582","W326827024")]
 assert est["W326827024"]==dict(fuente="SRC-0411",salientes=19,entrantes_observadas=33,terminal=True,paginas=1)
 assert len(last)==1 and all(v is None for v in last.values()) and (ent,sal)==(272,273)
 assert all(re.fullmatch("[a-f0-9]{64}",t[k]) for t in rec for k in ("sha256_original","sha256_custodia"))
 assert set(proy)=={r['archivo'] for r in rec if 'archivo' in r}
 m=dict(base=base,insumos=ins,detalle=est,entrantes=ent,salientes=sal,I=289,decisiones_fijas=794,universo=2346,pendientes=1552,pares_distintos=len(allpairs),pares_anteriores=sorted([list(p) for p in set(pairs)]),peticiones=len(rec),cuota_usd=round(sum(float(t.get('X-RateLimit-Cost-USD',0)) for t in rec),5))
 for file,data in [('manifest.json',m),('proyeccion.json',proy)]:
  if crear:(D/file).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
  else:assert json.loads((D/file).read_bytes())==data
 print(est,ent,sal,len(allpairs),len(set(pairs)),m['cuota_usd'])
if __name__=='__main__':generar(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
