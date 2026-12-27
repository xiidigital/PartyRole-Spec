"""Cruce offline de seis semillas #411 contra la cabeza revisada #412."""
from pathlib import Path
import json,hashlib,re,csv,sys,io
from collections import Counter,defaultdict
if not __debug__: raise RuntimeError("No usar -O")
root,pub=map(Path,sys.argv[1:3])
priv=Path(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3]!='-' else None
out=Path(__file__).resolve().parent
build='--crear' in sys.argv and priv
hashes={}
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(p):
 b=(root/p).read_bytes()
 hashes[str(p)]=sha(b)
 return b
def tabla(p):return list(csv.DictReader(io.StringIO(blob(p).decode('utf-8-sig'))))
def emit(name,b):
 if build:(out/name).write_bytes(b)
 else:assert (out/name).read_bytes()==b,name
def js(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,indent=1).encode()+b'\n'
def write(name,keys,rows):
 s=io.StringIO();w=csv.writer(s,lineterminator='\n');w.writerow(keys.split());w.writerows(rows)
 emit(name+'.csv',s.getvalue().encode())
def join(s):return '|'.join(sorted(set(s)))
FASE='registro-investigacion/replicacion/fase-1-roles/'
CENSO=FASE+'e05-censo-recibos-220-20261226/recibos-220.csv'
PREVIO=FASE+'e05-entrantes-71w-20261227/'
OCHO=FASE+'e05-entrantes-8w-20261227/'
NUEVA='W3135312249'
def t(g):return tabla(FASE+g)
def anteriores():
    pares = defaultdict(set)
    def agregar(semilla, citante):
        assert re.fullmatch('W[0-9]+', semilla) and re.fullmatch('W[0-9]+', citante)
        assert semilla not in pares[citante]
        pares[citante].add(semilla)

    for archivo, campo_s, campo_w in [
        ('citas-entrantes-r1-20261218/pares-semilla-citante.csv','seed_openalex_id','citing_openalex_id'),
        ('citas-entrantes-r3-20261220/cribado-r3.csv','seed_id','citing_openalex_id'),
        ('citas-entrantes-r4-20261220/cribado-r4.csv','seed_id','citing_openalex_id'),
        ('citas-entrantes-r5-20261221/cribado-r5.csv','semilla_id','citante_id'),
        ('salientes-43-nuevas-20261222/pares-entrantes-43.csv','seed_id','citing_openalex_id'),
        ('e05-entrantes-cinco-20261226/citing-pairs.csv','seed_id','citing_openalex_id')]:
        for r in tabla(FASE+archivo):
            agregar(r[campo_s],r[campo_w])
    for linea in blob(FASE+'citas-entrantes-r2-20261218/citing_pairs.jsonl').splitlines():
        r = json.loads(linea)
        agregar(r['seed_id'],r['citing_work']['openalex_id'])
    for archivo in ['adenda-recibos-r7-completa-20261224/aristas-global-R7.json',
                    'adenda-recibos-r7-dos-I-20261224/aristas-nuevas.json',
                    'adenda-recibos-r8-dos-I-20261224/aristas-nuevas.json']:
        datos = json.loads(blob(FASE+archivo))
        assert datos['fields'][:2]==['seed','w']
        for s,w,*_ in datos['rows']:
            agregar(s,w)
    for r in tabla(FASE+'adenda-recibos-198-20261226/censo-recibos-198.csv'):
        if r['base']=='DELTA76' and r['status']=='TERMINAL':
            datos = json.loads(blob(r['path']))
            assert len(datos['results'])==int(r['results'])
            for x in datos['results']:
                w = x['id'].split('/')[-1] if 'meta' in datos else x['citing_openalex_id']
                agregar(r['w'],w)
    legitimas = {r['w_controlado'] for r in tabla(CENSO) if r['estado_recibo'] in ('TERMINAL','PARCIAL')}
    assert set.union(*pares.values()) <= legitimas
    serie = {r['semilla'] for r in tabla(PREVIO+'recibos.csv')}
    assert len(serie)==71 and serie.isdisjoint(legitimas)
    for r in tabla(PREVIO+'pares.csv'):
        assert r['semilla'] in serie
        agregar(r['semilla'],r['citante'])
    assert sum(map(len,pares.values()))==5289+1845
    for r in tabla(OCHO+"pares.csv"):
        agregar(r["semilla"],r["citante"])
    assert sum(map(len,pares.values()))==7202 and NUEVA not in set.union(*pares.values())
    return pares
def cap(p):
 b=(pub/p).read_bytes();hashes['captura/'+p]=sha(b);return b
proy=json.loads(cap('proyeccion.json'))
rec={x['archivo']:x for x in map(json.loads,cap('recibos.jsonl').splitlines())}
assert len(proy)==65 and rec.keys()==proy.keys()
seeds={r['W']:r['SRC_propuesto'] for r in t('e05-ronda-externa-6-20261227/ledger-6.csv')}
W=set(sum(proy.values(),[]));edges=defaultdict(list);links=defaultdict(list)
for fn,L in proy.items():
 s,n=fn[:-5].split('-');assert s in seeds and len(L)==len(set(L))==rec[fn]['observadas']
 for i,w in enumerate(L,1):
  assert re.fullmatch('W[0-9]+',w)
  p=(s,w) if n=='0' else (w,s)
  anch=fn+'#'+str(i)
  edges[p].append(anch);links[w].append((seeds[s],anch))
assert len(W)==5747 and len(edges)==5757 and sum(map(len,edges.values()))==5758
old=defaultdict(set)
for a,B in anteriores().items():
 for b in B:old[a,b].add('entrantes7202')
for r in t('e05-salientes-231w-20261227/entrante-tantra.csv'):old[r['citante'],r['semilla']].add('tantra')
for path,label in [('e05-salientes-231w-20261227/aristas.csv','sal231'),('e05-citas-propias-406-tres-20261227/pares.csv','406')]:
 for r in t(path):old[r['origen'],r['destino']].add(label)
prev=set(map(tuple,json.loads(cap('manifest.json'))['pares_anteriores']))
assert prev<=edges.keys() and prev<=old.keys()
neigh=defaultdict(set)
for a,b in old:neigh[a].add(b);neigh[b].add(a)
write('pares','citante citado anclas previo_fuentes previo_captura inverso_previo',[(a,b,join(edges[a,b]),join(old.get((a,b),[])),int((a,b) in prev),int((b,a) in old)) for a,b in sorted(edges)])
pi={r['id']:r['etapa2'] or r['etapa1'] for r in tabla('registro-investigacion/piloto.csv')}
cat=tabla('02-bibliografia/fuentes.csv')
camp='campana-metadata-e05-pd-1969-local-20261223/'
inv=t(camp+'inventario-pd-1969.csv')
fixed=({r['id'] for r in t('e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv')}-set('W3154360074 W4415532933 W7152552949 W7225742120'.split()))|{r['identidad'] for r in inv}
cc='conciliacion-saldo1653-20261226/'
S={r['identidad'] for r in t(cc+'saldo-1653.csv')}-{k for k,v in pi.items() if v in ('I','D','E1','E2')}
adm={r['identidad']:r for r in t('e05-registro-admin1556-401-20261227/registro-1556.csv')}
conv={r['identidad_historica']:r['identidad_piloto'] for r in t(cc+'conciliacion-96.csv')}
assert (len(pi),len(cat),len(fixed),len(S),Counter(pi.values())['I'])==(869,394,2346,1552,289)
assert S<fixed and Counter(adm[w]['estado_cientifico'] for w in S)=={'P':1541,'A':11}
assert all(pi.get(conv.get(k,k)) in ('I','D','E1','E2') for k in fixed-S)
ix=[defaultdict(set) for _ in range(3)]
def norm(d,h,y):return (re.sub('^(https?://(dx[.])?doi[.]org/|doi: *)','',(d or '').strip().casefold()),re.sub(r'\W','',(h or '').casefold()),str(y or '')[:4])
def add(group,k,w='',d='',h='',y=''):
 d,h,y=norm(d,h,y)
 for I,val in zip(ix,[w,d,h]):
  if val:I[val].add((group,k,w,d,h,y))
for k in fixed:add('F',k,k if k.startswith('W') else '',k if k.startswith('10.') else '')
for k in pi:add('PIL',k,k if k.startswith('W') else '')
for r in cat:add('CAT',r['id'],'',r['doi'],r['title'],r['year'])
for r in inv:add('F',r['identidad'],r['id_openalex'],r['doi'],r['titulo'])
for r in t(camp+'adjudicacion-semantica-1708.csv'):
 add('SEM' if r['doi_match_kind'] in ('PRIMARY_EXACT','ID_ONLY') else 'VAR',r['identidad'],r['id_openalex_respuesta'],r['doi_respuesta_primario'],r['titulo_respuesta'],r['fecha_publicacion_respuesta'])
for r in t('e05-salientes-231w-20261227/censo-279.csv'):add('C279',r['identidad'],r['w'],r['doi_observado'])
for r in t('e05-censo-recibos-278-20261226/censo-278.csv'):add('C278',r['identidad'],r['W_indice_controlado'],r['doi_historico'])
for n in (6,1):
 for r in t(f'e05-ronda-externa-{n}-20261227/ledger-{n}.csv'):add('EXT',r['SRC_propuesto'],r['W'],r['DOI'],r['titulo'],r['anio'])
for r in t('e05-gestiones-58-externas-20261227/disposiciones-58.csv'):add('A58',r['W'],r['W'],r['DOI'],r['titulo'],r['fecha_metadata'])
m={}
for grupo in ('69-terminales','71-95'):
 path=FASE+'e05-metadatos-salientes-'+grupo+'-20261227/'
 ex=set()
 for r in tabla(path+'cotejo.csv'):
  if r['estado']=='NO_EJECUTADO':continue
  w=r['W'];assert w not in m;m[w]=r
  if r['estado']=='EXACTA':ex.add(w)
 for line in blob(path+'proyeccion.jsonl').splitlines():
  for r in json.loads(line)['results']:
   w=r['id'].split('/')[-1];ex.remove(w);add('M',w,w,r['doi'],r['title'],r['publication_date'])
 assert not ex
assert Counter(x['estado'] for x in m.values())=={'EXACTA':9055,'RETENIDO_PRIVACIDAD':98,'NO_DEVUELTA_CORE':306}
r6=defaultdict(list)
for g,p in [('R1','citas-entrantes-r1-20261218/pares-semilla-citante.csv'),('R3','citas-entrantes-r3-20261220/cribado-r3.csv'),('R4','citas-entrantes-r4-20261220/cribado-r4.csv'),('R5','citas-entrantes-r5-20261221/cribado-r5.csv'),('R6','salientes-43-nuevas-20261222/pares-entrantes-43.csv')]:
 for r in t(p):
  w=r.get('citing_openalex_id',r.get('citante_id'))
  add(g,w,w,r.get('citing_doi',r.get('doi_normalizado',r.get('doi'))),r.get('citing_title',r.get('title',r.get('titulo'))),r.get('citing_publication_year',r.get('publication_year',r.get('anio'))))
  if g=='R6':r6[w].append(r)
for line in blob(FASE+'citas-entrantes-r2-20261218/citing_pairs.jsonl').splitlines():
 r=json.loads(line)['citing_work'];w=r['openalex_id'];add('R2',w,w,r.get('doi'),r.get('title'),r.get('publication_year'))
for path in [PREVIO,OCHO]:
 for r in tabla(path+'pares.csv'):add('ENT',r['citante'],r['citante'],r['doi'],r['titulo'],r['anio'])
for r in t('e05-entrantes-cinco-20261226/citing-pairs.csv'):add('ENT',r['citing_openalex_id'],r['citing_openalex_id'],r['doi'],r['title'],r['publication_year'])
for path in ['adenda-recibos-r7-completa-20261224/aristas-global-R7.json','adenda-recibos-r7-dos-I-20261224/aristas-nuevas.json','adenda-recibos-r8-dos-I-20261224/aristas-nuevas.json']:
 j=json.loads(blob(FASE+path))
 if 'doi' in j['fields'][2]:
  for s,w,d,*_ in j['rows']:add('R78',w,w,d)
for i,r in enumerate(t("e05-conciliacion-1915-20261226/cruce-1915-claves-ampliado.csv"),2):add("H1915",str(i),r["W_registradas"],r["DOI_registrados"],r["titulo_registrado"],r["anio_registro"])
def clasificar():
 hist=defaultdict(set)
 for w,k,n,h in json.loads((out/'historia.json').read_bytes())['indicios']:hist[w].add(k)
 if priv:
  raw={};rel={};members=[defaultdict(set),defaultdict(set)]
  for fn,L in proy.items():
   b=(priv/fn).read_bytes();assert sha(b)==rec[fn]['sha256_custodia']
   o=json.loads(b);rows=o.get('results',[o])
   assert ([x['id'].split('/')[-1] for x in rows] if 'results' in o else [x.split('/')[-1] for x in o['referenced_works']])==L
   for r in rows:
    w=r['id'].split('/')[-1];v=norm(r['doi'],r['title'],r['publication_year'])
    assert raw.setdefault(w,v)==v
    for i,val in enumerate(v[:2]):
     if val:members[i][val].add(w)
  for w in sorted(W):
   v=raw.get(w);flags=set();hits=set()
   if v:
    for i,key in enumerate(('DOI','TITULO','ANIO')):
     if not v[i]:flags.add('SIN_'+key)
    if v[2]=='2026':flags.add('SOLO_ANIO_CORTE')
    for i,val in enumerate(v[:2]):
     if not val:continue
     for z in members[i][val]-{w}:hits.add(('INTERNO',z,'DOI' if i==0 else 'TITULO',''))
     for g,k,z,d,h,y in ix[i+1][val]:
      if z==w or k==w:continue
      dif=join(a for a,x,l in zip(['DOI','TITULO','ANIO'],v,[d,h,y]) if x and l and x!=l)
      hits.add((g,k,'DOI' if i==0 else 'TITULO',dif))
    for g,k,z,d,h,y in ix[0][w]:
     for a,x,l in zip(['DOI','TITULO','ANIO'],v,[d,h,y]):
      if x and l and x!=l:flags.add('DIFIERE_'+g+'_'+a)
   else:flags.add('SOLO_REFERENCIA')
   rel[w]=[sorted(flags),[list(hit) for hit in sorted(hits)]]
  emit('senales.json',js(rel))
 else:rel=json.loads((out/'senales.json').read_bytes())
 assert rel.keys()==W
 rows=[];reserv=[];classes={};fixedhits=defaultdict(set)
 for w in sorted(W):
  direct=ix[0][w];flags,hits=rel[w]
  ids={k for g,k,*_ in direct if g in ('F','SEM','C279','C278','PIL') and k in fixed}
  for k in ids:fixedhits[k].add(w)
  for g,k,key,diff in hits:reserv.append([w,g,k,key,diff,int(k in S)])
  state=m.get(w,{}).get('estado','')
  cl=('FIJA_PA' if ids&S else 'FIJA_RESUELTA' if ids else 'SEMILLA' if w in seeds else 'OTRA_W_DOCUMENTADA' if direct or w in neigh or state else 'MENCION_W' if 'W' in hist[w] else 'RESERVA_INDICIO' if hist[w] or any(g!='INTERNO' for g,*_ in hits) else 'SIN_ANTECEDENTE_W')
  classes[w]=cl
  rows.append([w,cl,join(ids),join(ids&S),join(g+'='+k for g,k,*_ in direct),state,m.get(w,{}).get('lote',''),join(neigh.get(w,[])),join(hist[w]),join(flags),len(hits),join(s for s,a in links[w]),join(a for s,a in links[w])])
 write('identidades','W clase fijas saldo indices_directos estado408 lote408 vecinos_previos historia alertas pistas semillas anclas',rows)
 write('indicios','W indice clave coincidencia discordancias en_saldo',reserv)
 return fixedhits,classes,reserv,rel,raw if priv else {}
fixedhits,classes,reserv,rel,raw=clasificar()
plan={
'W2522026380':'Localizar en custodia la edición publicada. Verificar en páginas si la institución asigna un rol en contexto, con portador y condiciones distinguibles del agente.',
'W4285227395':'Falta el capítulo exacto. Verificar si el modelo socioecológico distingue al actor de su función y explicita cómo se asigna.',
'W45942704':'Cierre de acceso. Solo con copia legítima independiente y edición verificada, contrastar asignación conceptual y contexto. Omitir detalles operativos.',
'W4415322676':'Cierre de acceso. Requiere original exacto independiente y pasaje que distinga visualización jurídica de atribución de facultades.',
'W2266140952':'Mantener reserva de actas. Hace falta identificar contribución, autoría y páginas de la cita. No trasladar al volumen el mecanismo de una ponencia.'}
assert S&fixedhits.keys()==set(plan)==W&S and len(fixedhits)==19
assert len(old)==19983 and prev==edges.keys()&old.keys() and len(prev)==16
assert {r[2] for r in reserv if r[-1]}=={'W4242412395'}
assert len({r[0] for r in reserv if r[-1]})==10
ledger=[]
sem={r['identidad']:r for r in t(camp+'adjudicacion-semantica-1708.csv')}
for i,(w,nota) in enumerate(plan.items(),1):
 r=adm[w];s=sem[w];a,=r6[w];src,anch=links[w][0]
 assert len(links[w])==1 and (w,anch.split('-')[0]) not in old and r['estado_cientifico']=='P'
 if priv:assert raw[w]==norm(a['citing_doi'],a['citing_title'],a['citing_publication_year'])
 data=blob(FASE+camp+s['archivo_json']);assert sha(data)==s['sha256_respuesta']
 x,=[x for x in json.loads(data)['results'] if x['id'].endswith('/'+w)]
 pdf=join(y['version'] or '?' for y in x['locations'] if y['pdf_url'])
 label=r['ledger_historico'] or 'SEGUIMIENTO596'
 path={'ADMIN322':'saldo322-recepcion-limitada-20261225/cierres-administrativos-322.csv','GESTIONES56':'cierres-gestiones-acceso-56-20261226/gestiones.csv','SEGUIMIENTO596':'e05-tres-e1-cribado-af-20261226/seguimiento-596.csv'}[label]
 n=int(r['registro_ledger_historico'] or r['registro_596']);q=t(path)[n-2];assert q['identidad']==w
 assert q.get('tipo_limite',q.get('tipo_gestion'))==(r['codigo_limite_historico'] or r['tipo_gestion596'])
 ledger.append([i,w,'P',src,anch,a['seed_id'],a['page'],a['ordinal'],join(b for a,b in old if a==w),s['doi_match_kind'],s['archivo_json'],pdf,s['categoria_motivo_semantica'],r['resumen_asignable'],label,n,r['codigo_limite_historico'] or r['tipo_gestion596'],r['accion'],nota])
write('prioridades','orden W estado SRC ancla semilla_R6 pagina_R6 ordinal_R6 citadas_previas control archivo version_pdf_listada motivo resumen_asignable ledger fila limite accion falta',ledger)
write('cohorte','identidad estado W_directa W_indicio_titulo',[[k,adm[k]['estado_cientifico'] if k in S else pi[conv.get(k,k)],join(fixedhits.get(k,[])),join(w for w,g,z,key,dif,_ in reserv if z==k and key=='TITULO')] for k in sorted(fixed)])
summary=dict(fijas=len(fixed),saldo=len(S),pares=len(edges),previas=len(prev),aristas_anteriores=len(old),clases=Counter(classes.values()),estado408=Counter(m[w]['estado'] for w in W&m.keys()),alertas=Counter(f for x in rel.values() for f in x[0]),por_fuente={},par_duplicado=[p for p,v in edges.items() if len(v)>1],catalogo_doi=sum(g=='CAT' and k=='DOI' for _,g,_,k,*_ in reserv))
for s,id in seeds.items():
 U={w for w in W if any(src==id for src,a in links[w])}
 summary['por_fuente'][id]=dict(W=len(U),clases=Counter(classes[w] for w in U),exactas408=sum(m.get(w,{}).get('estado')=='EXACTA' for w in U),pares_previos=sum(s in p for p in prev))
emit('balance.json',js(summary));emit('insumos.json',js(hashes))
print(summary['clases'],summary['estado408'],'OK')
if '--adenda' in sys.argv:
 i=sys.argv.index('--adenda')
 pub=Path(sys.argv[i+1]);other=sys.argv[i+2]
 assert (other!='-')==bool(priv)
 priv=Path(other) if priv else None
 out=out.parent/'adenda'
 hashes={'seis/'+k:v for k,v in hashes.items() if k.startswith('captura/')}|{k:v for k,v in hashes.items() if not k.startswith('captura/')}
 prevW=W
 for a,b in edges:
  old[a,b].add('seis');neigh[a].add(b);neigh[b].add(a)
 if priv:
  for w,(d,h,y) in raw.items():add('SEIS',w,w,d,h,y)
 proy=json.loads(cap('proyeccion.json'))
 rec={x['archivo']:x for x in map(json.loads,cap('recibos.jsonl').splitlines())}
 W=set(sum(proy.values(),[]));edges=defaultdict(list);links=defaultdict(list)
 s='W326827024'
 assert rec.keys()==proy.keys()=={s+'-0.json',s+'-1.json'}
 for fn,L in proy.items():
  assert len(L)==rec[fn]['observadas']==(19 if fn.endswith('-0.json') else 33)
  for i,w in enumerate(L,1):
   p=(s,w) if fn.endswith('-0.json') else (w,s)
   anch=fn+'#'+str(i);edges[p].append(anch);links[w].append(('SRC-0411',anch))
 prev=set(map(tuple,json.loads(cap('manifest.json'))['pares_anteriores']))
 assert prev==old.keys()&edges.keys()=={('W2296564582',s)} and len(edges)==52 and not W&prevW
 write('pares','citante citado anclas previo_fuentes previo_captura inverso_previo',[(a,b,join(edges[a,b]),join(old.get((a,b),[])),int((a,b) in prev),int((b,a) in old)) for a,b in sorted(edges)])
 fixedhits,classes,reserv,rel,raw=clasificar()
 # Validar las anclas de gestión antes de emitir insumos.
 info=dict(W=len(W),pares=len(edges),previas=len(prev),clases=Counter(classes.values()),estado408=Counter(m[w]['estado'] for w in W&m.keys()),alertas=Counter(f for x in rel.values() for f in x[0]),fijas={k:sorted(v) for k,v in fixedhits.items()},coincidencias_PA=sorted(S&fixedhits.keys()),indicios_PA=sum(r[-1] for r in reserv))
 print(info)
 emit('balance.json',js(info));emit('insumos.json',js(hashes))
 # Prueba de indicio editorial sin reconstruir el texto.
 a,b,c='W2250713304','W7124158316','W2268617385'
 assert fixedhits.keys()=={a,'W2296564582'} and S&{a,b,c}=={b,c}
 assert {r[2] for r in reserv if r[-1]}=={b}
 assert next(r for r in tabla('registro-investigacion/piloto.csv') if r['id']==a)['duplicado_de']==c
 def saved(w):
  r=sem[w];data=blob(FASE+camp+r['archivo_json']);assert sha(data)==r['sha256_respuesta']
  x,=[x for x in json.loads(data)['results'] if x['id'].endswith('/'+w)]
  return x
 x,y,z=map(saved,(a,b,c))
 assert len(x['abstract_inverted_index'])==54 and x['abstract_inverted_index']==y['abstract_inverted_index']==z['abstract_inverted_index']
 assert len(x['authorships'])==4 and len({tuple(u['author']['id'] for u in item['authorships']) for item in [x,y,z]})==1
 assert norm(None,x['title'],None)==norm(None,y['title'],None)!=norm(None,z['title'],None)
 assert x['publication_date']==y['publication_date']!=z['publication_date']
 assert x['primary_location']['source']['id']==y['primary_location']['source']['id']!=z['primary_location']['source']['id']
