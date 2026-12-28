#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,pathlib,subprocess
P=pathlib.Path(__file__).resolve().parent
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=lambda b:list(csv.DictReader(io.StringIO(b.decode(),newline='')))
a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--base-dir',type=pathlib.Path);a.add_argument('--original',type=pathlib.Path);z=a.parse_args()
d=json.loads((P/'decision.json').read_text());f=json.loads((P/'fuente.json').read_text())
assert d['base']=='784ec6bf23e2941f84567767accf0e4176d10bb3' and d['delta_fijo']==d['delta_I_global']==0 and d['delta_catalogo']==1
base=(z.base_dir/'fuentes.csv').read_bytes() if z.base_dir else subprocess.check_output(['git','-C',str(z.repo),'show',d['base']+':02-bibliografia/fuentes.csv'])
pilot=(z.base_dir.parent/'partyrole-452-segunda-lectura-20261228/candidato/piloto.csv').read_bytes() if z.base_dir else (z.repo/'registro-investigacion/piloto.csv').read_bytes()
new=(P/'fuentes.csv').read_bytes() if z.base_dir else (z.repo/'02-bibliografia/fuentes.csv').read_bytes()
assert blob(base)==d['base_fuentes_blob'] and blob(pilot)==d['piloto_blob_intacto']
assert new==base+d['fila_csv'].encode() and blob(new)==d['catalogo_git_blob'] and sha(new)==d['catalogo_sha256']
oldrows=rows(base);newrows=rows(new);assert len(newrows)==len(oldrows)+1 and oldrows==newrows[:-1]
assert newrows[-1]['id']=='SRC-0445' and 'fuera E-05' in newrows[-1]['status']
mat=rows((P/'matriz.csv').read_bytes());assert len(mat)==4 and len({r['clave'] for r in mat})==4
assert f['edicion_equivalente']=='ISO/IEC 19793:2015 (Common)' and f['paginas_pdf']==128 and f['delta_decisiones_fijas']==f['delta_I_global']==0
for r in mat:assert [int(i)+8 for i in r['pagina_impresa'].split(';')]==[int(i) for i in r['pagina_pdf'].split(';')]
if z.original:
 raw=z.original.read_bytes();assert len(raw)==f['bytes'] and sha(raw)==f['sha256']
print('OK: catálogo +1 normativa complementaria, piloto intacto, cuatro ejes, cero decisiones I/E-05 nuevas.')
