#!/usr/bin/env python3
"""Verify the frozen JSON audit and membership of the 170 historical missing lists."""
import argparse,csv,hashlib,io,json,re,subprocess
from pathlib import Path

p=argparse.ArgumentParser()
p.add_argument('--base',type=Path,help='Materialized frozen files at manifest repository paths; otherwise use local git objects.')
p.add_argument('--output',type=Path,help='Optional regenerated censo-170.csv path.')
p.add_argument('--partial',action='store_true',help='Diagnostic only: permit missing non-projection JSON blobs; explicitly does not verify whole audit.')
a=p.parse_args()
root=Path(__file__).resolve().parent
m=json.loads((root/'manifest.json').read_text(encoding='utf8'))
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def eq(act,exp,where):
 if act!=exp:raise AssertionError(f'{where}: {act!r} != {exp!r}')
def load(v,base=False):
 path=v['ruta'];expected=v['git_blob'];commit=m['corte_censo'] if base else v.get('corte')
 if a.base:
  b=(a.base/path).read_bytes()
 else:
  b=subprocess.check_output(['git','show',commit+':'+path] if commit else ['git','cat-file','blob',expected])
 eq(blob(b),expected,path+' Git blob')
 if 'sha256' in v:eq(sha(b),v['sha256'],path+' SHA-256')
 return b
def csvread(b):return list(csv.DictReader(io.StringIO(b.decode('utf8'),newline='')))
def scan(obj):
 stats={'registros_openalex':0,'campos_referenced_works':0,'arrays_vacios':0,'arrays_no_vacios':0}
 def walk(v):
  if isinstance(v,list):
   for x in v: walk(x)
  elif isinstance(v,dict):
   if isinstance(v.get('id'),str) and re.search(r'openalex\.org/W\d+$',v['id']):stats['registros_openalex']+=1
   if 'referenced_works' in v:
    stats['campos_referenced_works']+=1
    if isinstance(v['referenced_works'],list):
     stats['arrays_no_vacios' if v['referenced_works'] else 'arrays_vacios']+=1
   for x in v.values():walk(x)
 walk(obj);return stats
# A missing field, an explicit empty array and a nonempty array must remain distinguishable.
eq(scan({'results':[{'id':'https://openalex.org/W1'}]})['campos_referenced_works'],0,'negative absent')
eq(scan({'referenced_works':[]})['arrays_vacios'],1,'negative false zero')
eq(scan({'nested':[{'referenced_works':['https://openalex.org/W2']} ]})['arrays_no_vacios'],1,'negative omitted nonempty')
eq(len(m['fuentes_json']),59,'sources')
eq(len({v['ruta'] for v in m['fuentes_json']}),59,'sources unique')
eq(sum(v['pr']<=394 for v in m['fuentes_json']),52,'sources through 394')
cov=csvread(load(m['bases']['coverage'],base=True)); censo=csvread(load(m['bases']['censo220'],base=True))
eq(len(cov),198,'historical coverage');eq(len(censo),220,'receipt baseline')
C={x['identidad_piloto']:x for x in censo};eq(len(C),220,'receipt identities distinct')
proj=[];skip=[];verified=0;run=None
for v in m['fuentes_json']:
 path=v['ruta']
 try:b=load(v)
 except (FileNotFoundError,subprocess.CalledProcessError):
  if not a.partial:raise
  if '/proyeccion/' in path or path.endswith('/e05-entrantes-cinco-20261226/run.json'):raise RuntimeError('Projection or select manifest required for partial membership test: '+path)
  skip.append(path);continue
 obj=json.loads(b);stats=scan(obj)
 for k,count in stats.items(): eq(count,v[k],path+' '+k)
 eq(b.count(b'referenced_works'),v['menciones_literal'],path+' field literal')
 eq(stats['campos_referenced_works'],0,path+' no explicit field')
 verified+=1
 if v['pr']==365 and '/proyeccion/' in path:
  for j,x in enumerate(obj['results']):
   assert 'referenced_works' not in x
   proj.append({'p':path,'sha':v['git_blob'],'ordinal':j,'w':x['id'].split('/')[-1]})
 if v['pr']==365 and path.endswith('/e05-entrantes-cinco-20261226/run.json'):run=obj
assert run is not None
eq(run['select'],'id,doi,title,publication_year,authorships','365 select')
eq(len(proj),181,'projection appearances')
eq(len({x['w'] for x in proj}),173,'distinct projections W')
out=[]
for j,x in enumerate(cov,2):
 if x['metadata_status'].startswith('EXPLICIT_'):continue
 key=x['pilot_id']; rec=C[key];own=rec['w_controlado'];hits=[z for z in proj if own and z['w']==own]
 out.append({'identidad':key,'registro_coverage198':j,'estado_previo':x['metadata_status'],'w_controlado_censo220':own,'estado_recibo_entrante_censo220':rec['estado_recibo'],'proyecciones_365_con_w_exacto':'; '.join(f"{z['p']}#$.results[{z['ordinal']}]/{z['sha']}" for z in hits),'registros_referencias_post363':0,'estado':'SIN_LISTA_INDEXADA_NUEVA_ACREDITADA','limite':'Proyección entrante sin referenced_works; ausencia de campo no acredita cero.' if hits else 'Sin lista exacta nueva en fuentes posteriores y archivos locales inspeccionados; no inferir cero.'})
eq(len(out),170,'170 records');eq(len({r['identidad'] for r in out}),170,'distinct membership')
assert all(x['estado_previo']=='NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND' for x in out)
eq(sum(bool(x['w_controlado_censo220']) for x in out),159,'controlled W')
eq(sum(bool(x['proyecciones_365_con_w_exacto']) for x in out),10,'exact projection matches')
buf=io.StringIO(newline='');writer=csv.DictWriter(buf,fieldnames=list(out[0]));writer.writeheader();writer.writerows(out)
b=buf.getvalue().encode('utf8')
eq(sha(b),m['salida_sha256'],'censo SHA256');eq(b,(root/'censo-170.csv').read_bytes(),'censo bytes')
if a.output:a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_bytes(b)
if skip:
 print(f'PARCIAL: censo reproducido 170/170; {verified}/59 blobs JSON verificados, {len(skip)} no materializados. No valida la ausencia del campo en los omitidos.')
else:
 eq(verified,59,'complete versioned audit')
 print('OK: 170/170 censo y 59/59 archivos versionados, ningún campo referenced_works; no implica cero citas.')
