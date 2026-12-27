import sys,hashlib,io,json,csv,subprocess,re,collections
from pathlib import Path
D=Path(__file__).resolve().parent
root=Path(sys.argv[1])
assert __debug__
def git(*args):return subprocess.check_output(['git','-C',root,*args])
tree='050d68b89d30e335ed4144093a979eaee06b742f'
assert git('rev-parse','HEAD^{tree}').decode().strip()==tree
F=root/'registro-investigacion/replicacion/fase-1-roles'
ins={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 b=p.read_bytes();ins[str(p.relative_to(root))]=sha(b);return b
def rows(p):return list(csv.DictReader(io.StringIO(read(p).decode('utf-8-sig'))))
def emit(name,data):
 out=io.StringIO();w=csv.DictWriter(out,fieldnames=data[0],lineterminator='\n');w.writeheader();w.writerows(data)
 verify(name,out.getvalue())
def verify(name,s):
 if '--emitir' in sys.argv:(D/name).write_bytes(s.encode())
 else:assert (D/name).read_bytes()==s.encode(),name
def norm(t):return re.sub(r'\W','',(t or '').casefold())
def doi(t):return (t or '').lower().removeprefix('https://doi.org/')
pi={x['id']:x for x in rows(root/'registro-investigacion/piloto.csv') if x['etapa2']=='I'}
ca={x['id']:x for x in rows(root/'02-bibliografia/fuentes.csv')}
assert len(pi)==289 and len(ca)==394
base=F/'e05-salientes-231w-20261227'
a=rows(base/'censo-279.csv')
assert len(a)==279
c={x['identidad']:[x['w'],x['entrante_proyectada'],x['estado']] for x in a}
for name,count in [('406-tres',3),('405-410',6),('411',1)]:
 p=F/('e05-citas-propias-'+name+'-20261227')
 t=[json.loads(l) for l in read(p/('peticiones.jsonl' if count==3 else 'recibos.jsonl')).splitlines()]
 W={x['w'] for x in t}
 assert len(W)==count and W.isdisjoint(c)
 for w in sorted(W):
  log=[x for x in t if x['w']==w]
  assert all(x['http']==200 for x in log) and log[0]['estado']=='LISTA' and log[-1]['estado']=='TERMINAL'
  assert sum(x['observadas'] for x in log[1:])==log[-1]['declaradas']
  c[w]=[w,'TERMINAL','LISTA_NO_VACIA' if log[0]['observadas'] else 'LISTA_VACIA']
assert c.keys()==pi.keys()
E={k for k,v in c.items() if v[1]!='TERMINAL'}
S={k for k,v in c.items() if not v[2].startswith('LISTA_')}
assert len(E)==17 and len(S)==16 and E-S=={'SRC-029'} and not S-E
r={x['identidad_piloto']:x for x in rows(F/'e05-reservas-sin-w14-20261227/auditoria-reservas-14.csv')}
assert len(r)==14 and r.keys()=={k for k in E if not c[k][0]}
for x in r.values():
 b=git('cat-file','blob',x['blob_evidencia']);assert sha(b)==x['sha256_evidencia']
assert E=={x['identidad'] for x in rows(F/'e05-entrantes-8w-20261227/reservas.csv')}
hits=[]
for j in ['69-terminales','71-95']:
 p=F/('e05-metadatos-salientes-'+j+'-20261227/proyeccion.jsonl')
 for l in read(p).splitlines():
  for v in json.loads(l)['results']:
   for x in r.values():
    z=ca[x['id_catalogo']]
    if (z['doi'] and doi(z['doi'])==doi(v['doi'])) or norm(z['title'])==norm(v['title']):hits.append((z['id'],v['id'],doi(v['doi'])))
assert hits==[('SRC-0291','https://openalex.org/W187814336','10.1007/978-3-319-13704-9_18')]
assert 'Manuscrito aceptado' in ca['SRC-0291']['source_type']
ww='W4381888725';wt='W2108234081';wv='W50216991'
l=next(x for x in rows(F/'e05-relectura-0879-0799-0858-20261225/recibos-w338/ledger.csv') if x['target_w']==ww)
assert l['http_status']=='unknown' and 'cites:'+ww in l['query_without_secret'] and not l['raw_sha256']
j=json.loads(read(F/'e05-roles-tesa-cotejo-dirigido-20261226/recibos-9-estado.json'))['resultados'][0]
assert j['w']==wv and j['http']==429
p=F/'e05-entrantes-cinco-20261226'
q=json.loads(read(p/'run.json'))['queries'][4]
assert q['seed_id']==wt and q['page']==1 and q['returned_rows']==100 and q['declared_total']==1361 and q['next_page_available']
assert sha(read(p/q['projection_file']))==q['projection_sha256']
assert next(x for x in a if x['w']==wt)['referencias']=='219'
assert all(k in read(base/'base.py').decode().split('BLOQUEADAS=')[1].splitlines()[0] for k in [ww,wt,wv])
special={ww:('SRC-0293','Fallo local tras intento entrante. HTTP y cuerpo desconocidos. No transferir el recibo del capítulo W4381888338.','recibos-w338/ledger.csv'),wv:('SRC-0145','HTTP 429 al consultar citantes. Sin recibo ni cero. No reintentar.','recibos-9-estado.json · resultados[0]'),'SRC-029':('SRC-0314','Primera página 100/1361. Continuación por página fuera del alcance. Lista saliente ya archivada de 219.','e05-entrantes-cinco/run.json · queries[4]')}
out=[];cond=[]
for k in c:
 if k not in E:continue
 w,e,s=c[k]
 if k in r:
  x=r[k];src=x['id_catalogo'];note=x['motivo'];loc=x['ruta_evidencia']+' · '+x['localizador'];rel=x['W_relacionado_no_transferible']
  if src=='SRC-0291':rel='W187814336';note+=' Coincidencia de título y DOI en lote 24. Edición publicada distinta del manuscrito aceptado.'
  action='RESERVA_IDENTIDAD'
 else:
  src,note,loc=special[k];rel='';action='PARCIAL_SIN_CONTINUAR' if k=='SRC-029' else 'BLOQUEO_PREVIO'
  if k in S:cond.append(dict(W=w,SRC=src,campo='referenced_works',intento_propio='NO_LOCALIZADO',bloqueo_expreso=s,ejecutable='NO'))
 z=ca[src];out.append(dict(piloto=k,catalogo=src,titulo=z['title'],doi_catalogo=z['doi'],w_propia=w,w_no_transferir=rel,entrante=e,saliente=s,accion=action,criterio=note,ancla=loc))
assert len(cond)==2
emit('reservas-17.csv',out);emit('campos-bloqueados.csv',cond)
emit('censo-289.csv',[dict(piloto=k,w=v[0],entrante=v[1],saliente=v[2]) for k,v in c.items()])
verify('cola-ejecutable.txt','')
verify('manifest.json',json.dumps(dict(base='63ba2db6e965ffa579d300f14a7e34d1c18ec81c',arbol=tree,cabeza='19379adacd7490c4e023a47e3b04d973aad4eeae',I=len(c),terminales=len(c)-len(E),listas=len(c)-len(S),sin_W=len(r),sin_intento_saliente_acreditado_bloqueadas=2,ejecutables=0,insumos=ins),ensure_ascii=False,indent=2)+'\n')
if '--emitir' not in sys.argv:
 for l in (D/'SHA256SUMS').read_text().splitlines():
  h,n=l.split('  ');assert sha((D/n).read_bytes())==h
print('OK · 289 I, 17 sin terminal, 16 sin lista, 14 sin W, 2 bloqueadas, 1 parcial, 0 ejecutables')
