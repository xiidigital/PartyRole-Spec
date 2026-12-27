"""Reproducción sin red. El modo normal no escribe en el expediente."""
from control import *
import datetime,io,sys,collections,urllib.parse
D=Path(__file__).resolve().parent
base='ab1cab4c319399e546dabf5b7e5d8e89a6699bb2'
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
 assert list(ins.values())==['f4eb750cbf3e56c543c83485ac64d7ad1f9c97587d2a0548ab185eacc0181e0d','87bc4b08a05755a1ed07fd4b663be0b21a09227f7a73388013de74583bef55c1']
 assert len(pi)==875 and len(ca)==398
 pilotos={x['id'] for x in pi};inc={x['id'] for x in pi if x['etapa2']=='I'}
 assert len(pilotos)==875 and len(inc)==292
 l,=rows(f/'e05-orea-20261227/ledger-1.csv')
 w='W3006834538';z=ca[-1];ws={w}
 assert pi[-1]['id']==l['W']==w and w in inc and z['id']==l['SRC_condicional']=='SRC-0415'
 assert not z['doi'] and not l['DOI'] and l['identidad']=='ID_ONLY_EXACTA' and l['delta_fijo']=='1'
 raw=leer(root/l['raw']);assert sha(raw)==l['raw_sha256']
 r=json.loads(raw)['results'][92]
 assert W(r['id'])==w and r['doi'] is None and r['title']==z['title'] and r['type']=='dissertation'
 assert r['publication_date'][:4]==z['year']=='2009' and [u['author']['display_name']for u in r['authorships']]==[z['authors']]==['Mahamadou Belem']
 assert r['locations'][0]['pdf_url']==l['url_publica']==z['url'] and 'referenced_works' not in r
 q=[dict(W=w,titulo=z['title'],DOI='',anio=z['year'],SRC_condicional=z['id'])]
 seeds={w:q[0]}
 assert sha((D/'historia.csv').read_bytes())=='382d2e040f5fe0653bfff2ad2c04b1483ff5f9949f8a182e0a2323cc54c17109'
 h=tabla(D/'historia.csv');assert len(h)==61 and all(x['W']==w for x in h)
 otras={'W2042468128','W2128189640'}
 assert [x['id'] for x in pi[-3:-1]]==['W2042468128','W2128189640']
 assert not ws&{x['W'] for x in rows(f/'e05-consulta63-proyeccion-20261227/ledger-63.csv')}
 antes=rows(f/'e05-censo-17-16-20261227/censo-289.csv')
 assert len(antes)==289 and {r['piloto'] for r in antes}==inc-ws-otras and not ws&{x['w'] for x in antes}
 ent=sum(r['entrante']=='TERMINAL' for r in antes);sal=sum(r['saliente'].startswith('LISTA_') for r in antes)
 assert (ent,sal)==(272,273)
 cr=f/'e05-cruce-5757-adenda52-20261227/salida'
 hist=rows(cr/'cohorte.csv');est={r['identidad']:r['estado'] for r in hist}
 assert len(est)==2346 and sum(v in ('P','A') for v in est.values())==1552
 assert [z['id'] for z in pi[-6:-3]]==['SRC-S-0234','SRC-S-0910','W2408441917']
 for z in pi[-6:-3]:
  assert est[z['id']]=='P';est[z['id']]=z['etapa2'] or z['etapa1']
 assert collections.Counter(est.values())==dict(P=1539,A=11,I=266,E1=490,E2=30,D=10)
 assert est[w]=='P' and est['W1666452064']=='P'
 est[w]=pi[-1]['etapa2']
 assert collections.Counter(est.values())==dict(P=1538,A=11,I=267,E1=490,E2=30,D=10)
 histw=collections.defaultdict(set)
 for r in hist:
  if re.fullmatch('W[0-9]+',r['identidad']):histw[r['identidad']].add(r['identidad'])
 inv=rows(f/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')
 assert len(inv)==1969
 for z0 in inv:
  if z0['id_openalex'] and z0['identidad'] in est:histw[z0['id_openalex']].add(z0['identidad'])
 for z0 in antes:
  if z0['w'] and z0['piloto'] in est:histw[z0['w']].add(z0['piloto'])
 assert histw[w]=={w}
 prev={(x['citante'],x['citado']) for x in rows(cr/'pares.csv')}
 assert len(prev)==5757 and not any(set(v)&ws for v in prev)
 anteriores={x['W'] for x in rows(cr/'identidades.csv')}
 ap={x['W'] for x in rows(f/'e05-criba-apendice-src0411-20261227/ledger-52.csv')}
 dest={x['destino']for x in rows(f/'e05-salientes-231w-20261227/destinos.csv')}
 md=set()
 for part in ('69-terminales','71-95'):
  for line in leer(f/('e05-metadatos-salientes-'+part+'-20261227/proyeccion.jsonl')).splitlines():
   md.update(W(y['id']) for y in json.loads(line)['results'])
 assert len(md)==9055
 prev43={(x['citing_openalex_id'],x['seed_id'])for x in rows(f/'salientes-43-nuevas-20261222/pares-entrantes-43.csv')}
 assert {v for v in prev43 if set(v)&ws}=={(w,'W2039048406')}
 r=json.loads(leer(f/'salientes-43-nuevas-20261222/citas-entrantes-43/W2039048406-p8.json'))['results'][32]
 assert r['citing_openalex_id']==w and not r['doi'] and r['title']==q[0]['titulo'] and 'referenced_works' not in r
 cap=json.loads((D/'capacidad.json').read_bytes())
 assert cap['http']==200 and cap['autenticada'] and cap['daily_budget_usd']==1 and cap['lista_usd']==.0001 and cap['unitario_usd']==0 and cap['daily_remaining_usd']>=.0001
 rec=[json.loads(l) for l in (D/'recibos.jsonl').read_text().splitlines()]
 assert len(rec)==2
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
   if s:assert o['doi'] is None and o['title']==x['titulo'];keys=verificar_saliente(o,x)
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
   pares.append(dict(origen=a,destino=b,semilla=w,sentido=t['tipo'],ordinal=j,previo_43=int((a,b) in prev43),contraparte=k,cohorte_W='|'.join(sorted(histw.get(k,[]))),piloto_W=int(k in pilotos),I_censo_W=int(k in {z['w'] for z in antes}),previa_5757=int(k in anteriores),previa_52=int(k in ap),destinos_9855=int(k in dest),metadata_9055=int(k in md)))
 assert set(data)=={x['archivo'] for x in rec}
 assert [(e['salientes'],e['entrantes'])for e in detalle.values()]==[(78,0)]
 assert len({(r['origen'],r['destino'])for r in pares})==len(pares)==78 and (ent,sal)==(273,274)
 assert {(r['origen'],r['destino'])for r in pares if r['previo_43']}=={(k,'W2039048406') for k in ws}
 cols=['cohorte_W','piloto_W','I_censo_W','previa_5757','previa_52','destinos_9855','metadata_9055']
 stats={k:len({r['contraparte']for r in pares if r[k]})for k in cols}
 m=dict(base=base,insumos=ins,detalle=detalle,pares=78,previos_43=1,contrapartes=len({r['contraparte']for r in pares}),cruces_W=stats,entrantes=ent,salientes=sal,I=292,definitivas_fijas=797,universo=2346,pendientes=1549,peticiones=2,cuota_gratuita_usd=.0001)
 emit('pares.csv',csvb(pares))
 emit('censo-292-solo-orea.csv',csvb(antes+[dict(piloto=k,w=k,entrante='FUERA_DEL_EXPEDIENTE',saliente='FUERA_DEL_EXPEDIENTE') for k in sorted(otras)]+[dict(piloto=w,w=w,entrante='TERMINAL',saliente='LISTA_NO_VACIA')]))
 for n,d in [('manifest.json',m),('proyeccion.json',data)]:emit(n,(json.dumps(d,ensure_ascii=False,indent=2)+'\n').encode())
 print('OK',len(ins),detalle,len(pares),m['contrapartes'],stats,ent,sal)
if __name__=='__main__':generar(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
