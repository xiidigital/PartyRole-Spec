"""Reproduce la conciliación documental del cribado titular; no adjudica E-05 ni consulta la red."""
import csv, json, hashlib, pathlib, re, collections, sys
D=pathlib.Path(__file__).resolve().parent
ROOT=pathlib.Path(sys.argv[1]).resolve()
BASE=ROOT/'registro-investigacion/replicacion/fase-1-roles'
if not __debug__:raise RuntimeError('Ejecutar con aserciones')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open(newline='',encoding='utf8')))
def doi(x):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',str(x or '').strip().casefold())
def fuente(name):
 p=BASE/name
 meta={}
 for i,l in enumerate((p/'proyeccion.jsonl').read_text().splitlines(),1):
  z=json.loads(l)
  for j,x in enumerate(z['results']):
   w=x['id'].split('/')[-1];assert w not in meta
   meta[w]=(x,i,j,z['lote'])
 prior=rows(p/'priorizacion.csv')
 return p,meta,prior
fuentes={1:fuente('e05-metadatos-salientes-69-terminales-20261227'),2:fuente('e05-metadatos-salientes-71-95-20261227')}
assert not set(fuentes[1][1])&set(fuentes[2][1])
M=json.loads((D/'manifest.json').read_text())
safety=re.compile(r'\b(?:weapon\w*|missile\w*|attack\w*|militar\w*|drone\w*|surveillance|exploits?|malware|terroris\w*|combat\w*|bomb\w*|gun\w*|firearm\w*)\b',re.I)
allw=set();allq=set();total=collections.Counter()
for g,fkey,levels in [('R1R2',1,{'R1','R2'}),('R3',1,{'R3'}),('R4',1,{'R4'}),('71-95',2,{'R1','R2','R4'})]:
 path,metadata,prior=fuentes[fkey];m=M['grupos'][g]
 assert sha(path/'proyeccion.jsonl')==m['proyeccion_sha256'] and sha(path/'priorizacion.csv')==m['priorizacion_sha256']
 p={r['W']:r for r in prior if r['prioridad'] in levels}
 rs=rows(D/(g+'-cribado.csv'));q=rows(D/(g+'-cola-condicional.csv'));keys={r['W'] for r in rs}
 assert len(rs)==len(keys)==m['n']==len(p) and keys==set(p) and allw.isdisjoint(keys)
 allw.update(keys);counts=collections.Counter(r['clasificacion'] for r in rs);assert dict(counts)==m['recuento'];total.update(counts)
 assert sum(bool(x['prioridad_frente']) for x in rs)==m['prioridades_frente']
 items=[]
 for r in rs:
  w=r['W'];x,i,j,lote=metadata[w];pr=p[w]
  assert int(r['lote'])==lote and int(r['linea_proyeccion'])==i and int(r['indice_resultado'])==j
  assert r['doi']==doi(x.get('doi'))==pr['doi'] and r['fecha']==x['publication_date'] and r['precision']==x['publication_date_precision']
  assert int(r['origenes'])==int(pr['origenes']) and pr['corte']=='HASTA_CORTE'
  assert not any(x.get(k) for k in ('is_pulled','is_retracted','is_xpac')) and r['decision_E05']=='NINGUNA' and r['incremento_universo']=='0'
  flag=bool(safety.search(x['title'] or ''));assert r['bandera_reserva_sensible']==('SI' if flag else 'NO')
  action='SEGUNDA_ETAPA_ABSTRACT_CONDICIONAL' if r['clasificacion']=='DIRECTA' and r['doi'] and not flag else 'RESERVAR'
  assert r['accion']==action
  if action.startswith('SEGUNDA'):items.append(r)
 items.sort(key=lambda x:(not bool(x['prioridad_frente']),x['grupo'],int(x['prioridad_frente'] or 999),-int(x['origenes']),x['W']))
 assert items==q and len(q)==m['condicional'] and [x['W'] for x in q]==(D/(g+'-cola-W.txt')).read_text().splitlines()
 assert allq.isdisjoint(x['W'] for x in q);allq.update(x['W'] for x in q)
assert len(allw)==M['total']==8094 and len(allq)==M['cola_total_condicional']==868
assert dict(total)==M['recuentos'] and M['decision_E05_nuevas']==M['incremento_universo_historico']==0
for l in (D/'SHA256SUMS').read_text().splitlines():
 h,f=l.split('  ',1);assert sha(D/f)==h
print('OK · 8094 W disjuntas, 868 prioridades condicionales; 0 adjudicaciones E-05, 0 ampliación universo')
