#!/usr/bin/env python3
"""Reproduce the #394 metadata-only citation crosswalk; no network."""
import argparse,csv,re,json,hashlib,subprocess,io
from pathlib import Path
from collections import Counter,defaultdict
p=argparse.ArgumentParser()
p.add_argument('--base',type=Path,help='Materialized repository root matching frozen manifest; otherwise git show at frozen commit.')
p.add_argument('--output',type=Path,help='Optional directory for regenerated two tables.')
args=p.parse_args()
w=Path(__file__).resolve().parent
manifest=json.loads((w/'manifest.json').read_text(encoding='utf8'))
def assert_equal(a,b,label):
 if a!=b:raise AssertionError(f'{label}: {a!r} != {b!r}')
def digest(b):return hashlib.sha256(b).hexdigest()
def git_blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def decode(b):return list(csv.DictReader(io.StringIO(b.decode('utf8'),newline='')))
B={}
for k,v in manifest['insumos'].items():
 b=(args.base/v['ruta']).read_bytes() if args.base else subprocess.check_output(['git','show',manifest['corte']+':'+v['ruta']])
 assert_equal(digest(b),v['sha256'],k+' sha256')
 assert_equal(git_blob(b),v['git_blob'],k+' git blob')
 B[k]=b
T={k:decode(b) for k,b in B.items() if k!='protocol'}
def state(x):
 if x['etapa1'] in ('E1','E2','D'):return x['etapa1']
 if x['etapa2'] in ('I','E1','E2','A'):return x['etapa2']
 return 'A' if x['pendiente'] and x['etapa2']=='A' else 'P'
P={x['id']:(j,state(x)) for j,x in enumerate(T['pilot'],2)}
assert len(P)==855 and sum(v[1]=='I' for v in P.values())==278
def norm(s):return re.sub(r'^(https?://(?:dx\.)?doi\.org/|doi:|https?://openalex\.org/(?:works/)?)','',(s or '').strip().lower()).rstrip('/')
I=defaultdict(list); IK={}
for j,x in enumerate(T['inv'],2):
 IK[x['identidad']]=(j,x['identidad'],x['doi'])
 if x['id_openalex']:I[x['id_openalex']].append((j,x['identidad'],x['doi']))
# association of catalog W or SRC first token only, not citations in notes.
C=defaultdict(list)
for j,x in enumerate(T['catalog'],2):
 prefix=x['notes'].split(';',1)[0].strip()
 for m in re.findall(r'(?<![\w-])(?:W\d+|SRC(?:-S)?-\d+)(?![\w-])',prefix):
  if len(prefix)<80:C[m].append((j,x['id'],x['doi']))
R={x['identidad_piloto']:x for x in T['censo']}
D={x['w_controlado']:x for x in T['censo'] if x['w_controlado']}
res=[]
for layer,wkey,oldkey,statekey,origin in [('sal','referenced_work_id','matched_canonical_key','current_official_status','citing_i_ids'),('ent','citing_openalex_id','current_pilot_identity','current_pilot_status','seed_ids')]:
 for j,x in enumerate(T[layer],2):
  k=x[wkey]; old=x.get(oldkey,''); invlinks=list(I[k]);
  if old in IK and IK[old] not in invlinks:invlinks.append(IK[old]);
  direct={k}|({old} if old and old in P else set())|{a[1] for a in invlinks}; anchors=sorted((a,*P[a]) for a in direct if a in P); states={a[2] for a in anchors}
  st='CONFLICTO' if len(states)>1 else next(iter(states),'P_COHORTE_SIN_PILOTO' if invlinks else 'SIN_ENLACE_EXACTO')
  if not anchors and C[k]: # only metadata anchor, no status assignment
   st='CATALOGO_SIN_PILOTO' if not invlinks else st
  origins=x[origin].split(';')
  # retain receipt distinction per source, not imply salientes list terminal.
  receipt=';'.join(f"{a}:{(R.get(a) or D.get(a) or {}).get('estado_recibo','SIN_CRUCE_CENSO220')}" for a in re.split(r'[;|, ]+',x[origin]) if a)
  res.append(dict(capa=layer,fila=j,w=k,origenes=x[origin],origen_recibo_censo220=receipt,estado_anterior=x[statekey],clave_anterior=old,inv=';'.join(f'{n}:{v}/{d}' for n,v,d in invlinks),piloto394=';'.join(f'{n}:{v}/{s}' for v,n,s in anchors),catalogo394=';'.join(f'{n}:{v}/{d}' for n,v,d in C[k]),estado394=st,dictamen='NO_NUEVA_ELEGIBILIDAD_ACREDITADA'))

# Regenerate tables exactly, then compare byte-for-byte to manifest and committed CSV.
def encode(rows):
 stream=io.StringIO(newline='')
 d=csv.DictWriter(stream,fieldnames=list(rows[0]));d.writeheader();d.writerows(rows)
 return stream.getvalue().encode('utf8')
def verify_output(name,rows):
 b=encode(rows)
 assert_equal(digest(b),manifest['salidas_sha256'][name],name+' SHA256')
 assert_equal(b,(w/name).read_bytes(),name+' bytes')
 if args.output:
  args.output.mkdir(parents=True,exist_ok=True);(args.output/name).write_bytes(b)
verify_output('cruce-citas-394.csv',res)
census={a:dict(Counter(x['estado394'] for x in res if x['capa']==a)) for a in ['sal','ent']}
assert_equal(census,{'sal':{'SIN_ENLACE_EXACTO':1211,'P_COHORTE_SIN_PILOTO':20,'I':10},'ent':{'SIN_ENLACE_EXACTO':154,'I':13,'E1':3,'A':1,'P_COHORTE_SIN_PILOTO':2}},'census')
assert_equal(len(res),1414,'rows')
sal_w={x['w'] for x in res if x['capa']=='sal'};ent_w={x['w'] for x in res if x['capa']=='ent'}
assert_equal(len(sal_w & ent_w),16,'W common')
assert_equal(len(sal_w | ent_w),1398,'W union')
assert_equal(len(R),220,'receipt baseline rows')
assert_equal(sum(x['estado_recibo']=='TERMINAL' for x in T['censo']),182,'terminal baseline')
assert_equal(sum(v[1]=='I' for v in P.values())-182,96,'receipt gap')
assert_equal(len([k for k,v in P.items() if v[1]=='I' and k not in R]),58,'delta I')
assert_equal(sum(x['metadata_status'].startswith('EXPLICIT_') for x in T['coverage']),28,'indexed lists 198')
a={x['work_id']:x for x in T['sal_abstract']};e={x['citing_openalex_id']:x for x in T['ent_abstract']};p1={x['referenced_work_id']:x for x in T['priority']}; inv={x['identidad']:x for x in T['inv']}
L=[]
for x in res:
 if x['estado394']!='P_COHORTE_SIN_PILOTO':continue
 k=x['w']; ids=[t.split(':',1)[1].split('/')[0] for t in x['inv'].split(';')];assert len(ids)==1
 y=inv[ids[0]]; q=a.get(k,e.get(k,{})); z=p1.get(k,{})
 L.append(dict(capa=x['capa'],w=k,clave=ids[0],doi=y['doi'],origenes=x['origenes'],estado_recibo_origen=x['origen_recibo_censo220'],nivel_archivado=z.get('archived_evidence_level',''),sha_resumen=q.get('abstract_sha256',''),localizador_resumen=q.get('source_path',q.get('source_file','')),puntero=q.get('response_record_json_pointer',q.get('json_pointer','')),consulta_historica=y['consulta_previa'],impedimento_historico=y['tipo_impedimento'],accion='Conservar P; conciliar gestiones posteriores exactas antes de segundo cotejo. No consultar de nuevo ni inferir elegibilidad.'))
verify_output('lote-22-P.csv',L)
assert_equal(len(L),22,'P lot')
assert_equal(sum(bool(x['sha_resumen']) for x in L),13,'archived abstract hash')
# The dispositions are records of the two offline agent review passes; verify metadata joins,
# provenance and no new decisions, not re-perform the reviewers' material judgment.
db=(w/'disposiciones-22.csv').read_bytes()
assert_equal(digest(db),manifest['salidas_sha256']['disposiciones-22.csv'],'dispositions SHA256')
D22=decode(db)
assert_equal(len(D22),22,'dispositions rows')
assert_equal(len({x['w'] for x in D22}),22,'distinct disposition targets')
assert_equal(dict(Counter(x['frente'] for x in D22)),{'1':11,'2':11},'two review batches')
for a1,b1 in zip(L,D22):
 assert_equal(a1,{k:b1[k] for k in a1},a1['w']+' metadata join')
 assert b1['dictamen']=='P' and b1['traza_preexistente'] and b1['fundamento']
assert all('TERMINAL' in x['estado_recibo_origen'] for x in L if x['capa']=='sal')
assert all('PARCIAL' in x['estado_recibo_origen'] for x in L if x['capa']=='ent')
assert 'ronda completa sin nuevas obras elegibles' in B['protocol'].decode('utf8')
print('OK: 1414 destinos por capa / 22 P (20 salientes + 2 entrantes) / 13 huellas / 22 P conservadas / 182 de 278 terminales / 96 sin terminal / saturación no acreditada')
