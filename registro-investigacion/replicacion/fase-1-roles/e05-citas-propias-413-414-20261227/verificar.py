"""Reproducción sin red. El modo normal no escribe en el expediente."""
from control import *
import datetime,io,sys,collections,urllib.parse
D=Path(__file__).resolve().parent
base='2358c70737a664cb6e1ba7c2302f43a46e5b1af6'
def check(p):
 filas=[l.split('  ') for l in (p/'SHA256SUMS').read_text().splitlines()]
 assert {x.name for x in p.iterdir() if x.is_file()}=={'SHA256SUMS'}|{n for h,n in filas}
 for h,n in filas:assert Path(n).name==n and sha((p/n).read_bytes())==h,n
def csvb(rows):
 s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=list(rows[0]),lineterminator='\n')
 w.writeheader();w.writerows(rows);return s.getvalue().encode()
def generar(root,cust=None,crear=False):
 if not __debug__:raise ValueError('Requiere aserciones activas')
 if not crear:check(D)
 if cust:check(cust)
 f=root/'registro-investigacion/replicacion/fase-1-roles'
 ins={}
 def leer(p):
  b=p.read_bytes();ins[str(p.relative_to(root))]=sha(b);return b
 def rows(p):return list(csv.DictReader(io.StringIO(leer(p).decode('utf-8-sig'),newline='')))
 def emit(n,b):
  if crear:(D/n).write_bytes(b)
  else:assert (D/n).read_bytes()==b,n
 pi=rows(root/'registro-investigacion/piloto.csv');ca=rows(root/'02-bibliografia/fuentes.csv')
 assert list(ins.values())==['f118bdcef8b0a13a7d12404253cd9136a53b6ef7069acd34339daa365b71cf12','3c48b20a93f985c28cdb4a9cd9a9ab7c6833ed243d792f995535482ac2926f65']
 assert len(pi)==874 and len(ca)==397
 pilotos={x['id'] for x in pi};inc={x['id'] for x in pi if x['etapa2']=='I'}
 assert len(pilotos)==874 and len(inc)==291
 q=rows(f/'e05-ronda-externa-2-20261227/ledger-2.csv')
 seeds={x['W']:x for x in q};ws=set(seeds)
 assert list(seeds)==['W2042468128','W2128189640'] and len(q)==2
 assert sha((D/'historia.csv').read_bytes())=='875b68bbea3cc88289300bf1036e056ddcf47b9d23c83a4cccf1a348d9e3a018'
 h=tabla(D/'historia.csv');assert len(h)==22 and all(set(x['W'].split('|'))==ws for x in h)
 assert not ws&{x['W'] for x in rows(f/'e05-consulta63-proyeccion-20261227/ledger-63.csv')}
 antes=rows(f/'e05-censo-17-16-20261227/censo-289.csv')
 assert len(antes)==289 and {r['piloto'] for r in antes}==inc-ws and not ws&{x['w'] for x in antes}
 ent=sum(r['entrante']=='TERMINAL' for r in antes);sal=sum(r['saliente'].startswith('LISTA_') for r in antes)
 assert (ent,sal)==(272,273)
 cr=f/'e05-cruce-5757-adenda52-20261227/salida'
 hist=rows(cr/'cohorte.csv');est={r['identidad']:r['estado'] for r in hist}
 assert len(est)==2346 and sum(v in ('P','A') for v in est.values())==1552
 assert [z['id'] for z in pi[-5:-2]]==['SRC-S-0234','SRC-S-0910','W2408441917']
 for z in pi[-5:-2]:
  assert est[z['id']]=='P';est[z['id']]=z['etapa2'] or z['etapa1']
 assert collections.Counter(est.values())==dict(P=1539,A=11,I=266,E1=490,E2=30,D=10)
 assert not set(est)&ws
 histw=collections.defaultdict(set)
 for r in hist:
  if re.fullmatch('W[0-9]+',r['identidad']):histw[r['identidad']].add(r['identidad'])
 inv=rows(f/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')
 assert len(inv)==1969
 for z0 in inv:
  if z0['id_openalex'] and z0['identidad'] in est:histw[z0['id_openalex']].add(z0['identidad'])
 for z0 in antes:
  if z0['w'] and z0['piloto'] in est:histw[z0['w']].add(z0['piloto'])
 assert not ws&set(histw)
 prev={(x['citante'],x['citado']) for x in rows(cr/'pares.csv')}
 assert len(prev)==5757 and {v for v in prev if set(v)&ws}=={(k,'W2171156193') for k in ws}
 anteriores={x['W'] for x in rows(cr/'identidades.csv')}
 ap={x['W'] for x in rows(f/'e05-criba-apendice-src0411-20261227/ledger-52.csv')}
 dest={x['destino']for x in rows(f/'e05-salientes-231w-20261227/destinos.csv')}
 md=set()
 for part in ('69-terminales','71-95'):
  for line in leer(f/('e05-metadatos-salientes-'+part+'-20261227/proyeccion.jsonl')).splitlines():
   md.update(W(y['id']) for y in json.loads(line)['results'])
 assert len(md)==9055
 proj=json.loads(leer(f/'e05-citas-propias-405-410-20261227/proyeccion.json'))
 for i,x in enumerate(q):
  w=x['W'];z=ca[-2+i]
  assert pi[-2+i]['id']==w and w in inc and z['id']==x['SRC_condicional']==['SRC-0413','SRC-0414'][i]
  assert z['doi']==x['DOI'] and z['year']==x['anio'] and norm(z['title'])==norm(x['titulo']) and x['delta_fijo']=='0'
  assert x['citas_nuevas']=='ENTRANTES_Y_SALIENTES_PENDIENTES_NO_EJECUTADAS'
  assert proj['W2171156193-1.json'][[27,15][i]]==w
 cap=json.loads((D/'capacidad.json').read_bytes())
 assert cap['http']==200 and cap['autenticada'] and cap['daily_budget_usd']==1 and cap['lista_usd']==.0001 and cap['unitario_usd']==0 and cap['daily_remaining_usd']>=.0002
 rec=[json.loads(l) for l in (D/'recibos.jsonl').read_text().splitlines()]
 assert len(rec)==4
 data={} if crear else json.loads((D/'proyeccion.json').read_bytes())
 detalle={};pares=[];t0=cap['fin_utc']
 for i,t in enumerate(rec):
  x=q[i//2];w=x['W'];s=i%2==0
  assert t['w']==w and t['tipo']==('saliente' if s else 'entrante') and t['pagina']==1
  assert t['http']==200 and t['consulta']==params(w,s) and float(t['X-RateLimit-Cost-USD'])==(0 if s else .0001)
  assert t['entrada']==(None if s else sha(b'*')) and float(t['X-RateLimit-Remaining-USD'])>=0
  assert t['estado']==('LISTA' if s else 'TERMINAL')
  if not s:assert t['salida'] is None and t['declaradas']==t['observadas']<=100
  arg=params(w,s)
  if not s:arg['cursor']='*'
  url='https://api.openalex.org/works'+('/'+w if s else '')+'?'+urllib.parse.urlencode(arg)
  assert sha(('GET '+url).encode())==t['peticion_sha256']
  assert all(re.fullmatch('[a-f0-9]{64}',t[k]) for k in ('sha256_custodia','sha256_original'))
  dt=datetime.datetime.fromisoformat
  assert (dt(t['inicio_utc'])-dt(t0)).total_seconds()>=1 and dt(t['fin_utc'])>=dt(t['inicio_utc'])
  t0=t['fin_utc'];name=t['archivo'];assert name==f"{w}-{0 if s else 1}.json"
  if cust:
   b=(cust/name).read_bytes();assert sha(b)==t['sha256_custodia'] and not priv.search(b)
   o=json.loads(b)
   if s:keys=verificar_saliente(o,x)
   else:
    assert o['meta']['cursor_sha256'] is None
    keys=validar_entrada(o['meta'],o['results'],w,set(),t['declaradas'])
   if crear:data[name]=keys
   assert keys==data[name]
  v=data[name];assert len(v)==t['observadas']==len(set(v)) and all(re.fullmatch('W[0-9]+',k) for k in v)
  if s:detalle[w]=dict(fuente=x['SRC_condicional'],salientes=len(v));sal+=1
  else:detalle[w].update(entrantes=len(v),terminal=True);ent+=1
  for j,k in enumerate(v,1):
   a,b=(w,k) if s else (k,w)
   pares.append(dict(origen=a,destino=b,semilla=w,sentido=t['tipo'],ordinal=j,previo_5757=int((a,b) in prev),contraparte=k,cohorte_W='|'.join(sorted(histw.get(k,[]))),piloto_W=int(k in pilotos),I_censo_W=int(k in {z['w'] for z in antes}),previa_5757=int(k in anteriores),previa_52=int(k in ap),destinos_9855=int(k in dest),metadata_9055=int(k in md)))
 assert set(data)=={x['archivo'] for x in rec}
 assert [(e['salientes'],e['entrantes'])for e in detalle.values()]==[(33,8),(27,17)]
 assert len({(r['origen'],r['destino'])for r in pares})==len(pares)==85 and (ent,sal)==(274,275)
 assert {(r['origen'],r['destino'])for r in pares if r['previo_5757']}=={(k,'W2171156193') for k in ws}
 cols=['cohorte_W','piloto_W','I_censo_W','previa_5757','previa_52','destinos_9855','metadata_9055']
 stats={k:len({r['contraparte']for r in pares if r[k]})for k in cols}
 m=dict(base=base,insumos=ins,detalle=detalle,pares=85,previos_5757=2,contrapartes=len({r['contraparte']for r in pares}),cruces_W=stats,entrantes=ent,salientes=sal,I=291,definitivas_fijas=796,universo=2346,pendientes=1550,peticiones=4,cuota_gratuita_usd=.0002)
 emit('pares.csv',csvb(pares))
 emit('censo-291.csv',csvb(antes+[dict(piloto=w,w=w,entrante='TERMINAL',saliente='LISTA_NO_VACIA')for w in seeds]))
 for n,d in [('manifest.json',m),('proyeccion.json',data)]:emit(n,(json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode())
 print('OK',len(ins),detalle,len(pares),m['contrapartes'],stats,ent,sal)
if __name__=='__main__':generar(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
