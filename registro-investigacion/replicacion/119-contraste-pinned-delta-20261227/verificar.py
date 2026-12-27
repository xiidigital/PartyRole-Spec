#!/usr/bin/env python3
"""Verifica copias exactas, matriz delta y base #403, sin red."""
from pathlib import Path
import argparse,csv,hashlib,re,subprocess,collections,io
HERE=Path(__file__).resolve().parent
P=argparse.ArgumentParser();P.add_argument('--base',type=Path,help='checkout/materialización exacta #403');P.add_argument('--candidate',type=Path,help='raíz candidato, por defecto raíz del repositorio');a=P.parse_args();ROOT=a.candidate.resolve() if a.candidate else HERE.parents[2]
COMMIT='baf9f10286eefe51b5bfd8a7e803270cad05941c'
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline='')))
basepaths={
'02-bibliografia/fuentes.csv':('69d61975d1436fbcb2c4c63d671bfaa876489a5b','6bf27ab4ab0a58ddd9bbec5bab5e3b8fe39c570f1fbcd901c75bb5390aabd3b8'),
'registro-investigacion/replicacion/119-contraste-primario-seis-20261226/matriz-opa-spiffe-keycloak-revision.csv':('55f8b9e14905ec35e904d007db4951e237aa32a3','195ed6e84a39c4090f5010c710c30e94af871fe6aadacdafa20c50a16eb75a01')}
b={}
for path,hashes in basepaths.items():
 raw=(a.base/path).read_bytes() if a.base else subprocess.check_output(['git','show',COMMIT+':'+path])
 assert (blob(raw),sha(raw))==hashes
 b[path]=rows(raw)
catalog=b['02-bibliografia/fuentes.csv'];assert len(catalog)==380 and len({r['id'] for r in catalog})==380 and catalog[-1]['id']=='SRC-0397'
assert not any(any(k in (r['title']+' '+r['url']).lower() for k in ('spiffe','spire','keycloak','open policy agent','open-policy-agent')) for r in catalog)
cat_old=(a.base/'02-bibliografia/fuentes.csv').read_bytes() if a.base else subprocess.check_output(['git','show',COMMIT+':02-bibliografia/fuentes.csv'])
addon=(HERE/'catalog-addendum.csv').read_bytes()
cat_new=(ROOT/'02-bibliografia/fuentes.csv').read_bytes()
assert cat_new==cat_old+addon.split(b'\n',1)[1]
assert len(rows(cat_new))==384 and [r['id'] for r in rows(addon)]==['SRC-0398','SRC-0399','SRC-0400','SRC-0401']
old=b[next(k for k in b if k.endswith('revision.csv'))]
assert len(old)==18 and all(r['estado_documental']=='ND' and r['resultado_h11']=='ND' for r in old)
m=rows((HERE/'manifest-copias.csv').read_bytes());assert len(m)==47
paths={}
for r in m:
 path=(ROOT/r['ruta_copia']).resolve();assert path.is_relative_to(ROOT)
 raw=path.read_bytes();assert (len(raw),blob(raw),sha(raw))==(int(r['bytes']),r['git_blob'],r['sha256'])
 assert r['ruta_copia'] not in paths and r['licencia']=='Apache-2.0'
 assert 'Apache License' in (ROOT/r['licencia_copia']).read_text()
 paths[r['ruta_copia']]=path
assert sorted(paths)==sorted(str(p.relative_to(ROOT)) for d in ('SRC-0398_opa-v1.23.3','SRC-0399_spiffe-spec-14c9d4ff5094','SRC-0400_spire-v1.17.0','SRC-0401_keycloak-26.8.4') for p in (ROOT/'ref/pub'/d).rglob('*') if p.is_file())
assert sum(r['comparador']=='SRC-0398_opa-v1.23.3' for r in m)==2
assert not any(r['ruta_copia'].startswith('ref/pub/SRC-0398_opa-v1.23.3/docs/') for r in m)
assert 'Apache License' in (ROOT/'ref/pub/SRC-0401_keycloak-26.8.4/docs/documentation/README.md').read_text()
delta=rows((HERE/'matriz-delta.csv').read_bytes())
assert len(delta)==len({(r['comparador'],r['distincion']) for r in delta})==18
assert {(r['comparador'],r['distincion']) for r in delta}=={(r['comparador'],r['distincion']) for r in old}
assert all(r['estado_previo']=='ND' and r['resultado_h11']=='ND' for r in delta)
assert collections.Counter(r['estado_documental'] for r in delta)=={'C':8,'ND':10}
anchors=0
for r in delta:
 for segment in r['fuentes_localizadores'].split(';'):
  segment=segment.strip();p=re.match(r'^([^\s:]+)',segment).group(1);key='ref/pub/'+p
  assert key in paths,key
  loc=segment[len(p):];linecount=len(paths[key].read_text().splitlines())
  ranges=re.findall(r'(?:L|,)(\d+)[–-](\d+)',loc)
  assert ranges,segment
  for x,y in ranges:
   assert 1<=int(x)<=int(y)<=linecount,(segment,linecount)
   anchors+=1
for line in (HERE/'SHA256SUMS').read_text().splitlines():
 h,p=line.split('  ',1);assert sha((ROOT/p).read_bytes())==h
print('OK:',len(m),'copias,',sum(int(r['bytes']) for r in m),'bytes,',len(delta),'filas,',anchors,'rangos; 8 C acotadas, 10 ND, H11 todas ND')
