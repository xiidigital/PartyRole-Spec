#!/usr/bin/env python3
"""Actualización del corte #430 a #456, estrictamente offline."""
import argparse,csv,hashlib,io,json,pathlib,subprocess,collections,re
P=pathlib.Path(__file__).resolve().parent
a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--inputs',type=pathlib.Path);a.add_argument('--generar',action='store_true');z=a.parse_args()
if z.generar and z.repo: a.error('--generar sólo con insumos en copia separada de trabajo')
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
rows=lambda b:list(csv.DictReader(io.StringIO(b.decode(),newline='')))
m=json.loads((P/'insumos.json').read_text())
def get(k):
 x=m[k];b=(z.inputs/x['name']).read_bytes() if z.inputs else subprocess.check_output(['git','-C',str(z.repo),'show',x['ref']+':'+x['path']]);assert blob(b)==x['sha'],k;return b
def out(name,fields,data):
 o=io.StringIO(newline='');w=csv.DictWriter(o,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(data);b=o.getvalue().encode()
 if z.generar:(P/name).write_bytes(b)
 else:assert (P/name).read_bytes()==b,name
p0=rows(get('piloto430'));p1=rows(get('piloto456'));f0=rows(get('fuentes430'));f1=rows(get('fuentes456'))
assert (len(p0),len(p1),len(f0),len(f1))==(875,898,402,428)
i0={x['id']:x for x in p0};i1={x['id']:x for x in p1};assert len(i0)==len(p0) and len(i1)==len(p1) and set(i0)<=set(i1)
delta=[x for x in p1 if x['id'] not in i0 or (x['etapa1'],x['etapa2'])!=(i0[x['id']]['etapa1'],i0[x['id']]['etapa2'])]
assert len(delta)==24 and collections.Counter(x['etapa2'] for x in delta)=={'I':22,'E1':2} and all(x['etapa1']=='P' for x in delta)
assert sum(x['id'] in i0 for x in delta)==1 and next(x['id'] for x in delta if x['id'] in i0)=='W2268617385'
co=rows(get('cohorte'));co_ids={x['identidad'] for x in co};assert len(co)==len(co_ids)==2346
dkeys={x['id'] for x in delta};fk=dkeys&co_ids;assert len(fk)==18
s0=rows(get('saldo1'));assert len(s0)==1549 and fk<={x['clave'] for x in s0}
s1=[x for x in s0 if x['clave'] not in fk];assert len(s1)==1531
s447=rows(get('saldo447'));r447=[x for x in s447 if x['clave'] not in {'W4389000967','W2282664606','W2799899844'}]
assert {x['clave'] for x in s1}=={x['clave'] for x in r447} and len(r447)==1531
counts=collections.Counter(x['estado_414'] for x in r447);assert counts=={'P':1520,'A':11}
r=collections.Counter(x['motivo_cientifico_actual'] for x in r447);r0=collections.Counter(x['motivo_cientifico_actual'] for x in s0)
out('razones.csv',['motivo','corte430','corte456'],[{'motivo':k,'corte430':r0[k],'corte456':r[k]} for k in sorted(set(r)|set(r0))])
newf=f1[len(f0):];assert f1[:len(f0)]==f0 and len(newf)==26
sc={x['notes'].split(';')[0]:x for x in newf[:24]};assert set(sc)==dkeys
assert all(sc[x['id']]['status'].startswith(x['etapa2']+' ') for x in delta)
assert [x['id'] for x in newf[-2:]]==['SRC-0444','SRC-0445'] and all('fuera E-05' in x['status'] for x in newf[-2:])
drows=[{'clave':x['id'],'capa':'fija' if x['id'] in fk else 'externa','etapa1':x['etapa1'],'etapa2':x['etapa2'],'catalogo':sc[x['id']]['id'],'rq_etiquetadas':sc[x['id']]['related_rq'],'cambio':'transicion' if x['id'] in i0 else 'alta'} for x in delta]
out('delta-24.csv',list(drows[0]),drows)
base=rows(get('corte-parcial-v1__citas.csv'));assert len(base)==292 and sum(int(x['terminal']) for x in base)==275 and sum(int(x['lista']) for x in base)==276
assert len({x['piloto'] for x in base})==292==sum(x['etapa2']=='I' for x in p0)
assert {x['piloto'] for x in base}=={x['id'] for x in p0 if x['etapa2']=='I'}
cov=rows(get('e05-citas-propias-diez-nuevas-20261227__cobertura.csv'));assert len(cov)==10
mapping={x['clave_cohorte']:x['W_indice'] for x in cov}
ri={}
for k in m:
 if not k.endswith('__recibos.jsonl'):continue
 for x in [json.loads(l) for l in get(k).decode().splitlines() if l]:
  assert x['http']==200
  w=x['w'];d=ri.setdefault(w,{'ancla':k,'sal':[],'ent':[]});assert d['ancla']==k
  if x['tipo']=='saliente':
   assert x['estado']=='LISTA';d['sal'].append(x)
  else:d['ent'].append(x)
newc=[]
for x in delta:
 if x['etapa2']!='I':continue
 k=x['id'];w=mapping.get(k,k);v=ri[w];s=v['sal'];e=sorted(v['ent'],key=lambda y:y['pagina']);assert len(s)==1 and e[-1]['estado']=='TERMINAL_TOTAL_COTEJADO' and e[-1]['total_unicos']==sum(y['observadas'] for y in e) and len(e)==e[-1]['pagina']
 newc.append({'piloto':k,'clave_fija':k if k in fk else '', 'capa':'fija' if k in fk else 'externa','W':w,'entrante':'TERMINAL','saliente':'LISTA_NO_VACIA' if s[0]['observadas'] else 'LISTA_VACIA','terminal':'1','lista':'1','ancla':v['ancla'],'n_salientes':s[0]['observadas'],'n_citantes':e[-1]['total_unicos']})
assert len(newc)==22 and len({x['W'] for x in newc})==22 and len(ri)==22
assert not {x['piloto'] for x in base}&{x['piloto'] for x in newc}
out('citas-delta-22.csv',list(newc[0]),newc)
total=base+newc;assert len(total)==314 and {x['piloto'] for x in total}=={x['id'] for x in p1 if x['etapa2']=='I'}
dist=[]
for capa,sub in [('fija',[x for x in total if x['capa']=='fija']),('externa',[x for x in total if x['capa']=='externa']),('global',total)]:
 d=collections.Counter((x['terminal'],x['lista']) for x in sub);dist.append({'capa':capa,'I':len(sub),'ambas':d['1','1'],'solo_entrada':d['1','0'],'solo_salida':d['0','1'],'ninguna':d['0','0'],'recibos':sum(int(x['terminal']) for x in sub),'listas':sum(int(x['lista']) for x in sub)})
assert [(x['I'],x['ambas'],x['solo_entrada'],x['solo_salida'],x['ninguna'],x['recibos'],x['listas']) for x in dist]==[(283,270,0,1,12,270,271),(31,27,0,0,4,27,27),(314,297,0,1,16,297,298)]
out('cobertura.csv',list(dist[0]),dist)
rq=collections.Counter(q for x in newf[:24] if x['status'].startswith('I ') for q in x['related_rq'].split(';') if q)
assert rq=={'RQ-03':22,'RQ-04':22,'RQ-05':14,'RQ-06':1,'RQ-08':1}
out('rq-delta.csv',['RQ','etiquetas_I_delta'],[{'RQ':f'RQ-{i:02}','etiquetas_I_delta':rq[f'RQ-{i:02}']} for i in range(1,10)])
sy=rows((P/'sintesis-delta-22.csv').read_bytes());assert len(sy)==22 and {x['clave'] for x in sy}=={x['id'] for x in delta if x['etapa2']=='I'} and all(sc[x['clave']]['id']==x['catalogo'] for x in sy)
print('OK: delta de 24 dictámenes (18 fijos), 22 I globales, 815/2346; 1531 P/A, 314 I, 297/298 citas, 428 fuentes.')
