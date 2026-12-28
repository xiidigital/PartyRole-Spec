#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,pathlib,subprocess
p=pathlib.Path(__file__).resolve().parent
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=lambda b:list(csv.DictReader(io.StringIO(b.decode(),newline='')))
a=argparse.ArgumentParser();a.add_argument('--repo',type=pathlib.Path);a.add_argument('--base-catalogo',type=pathlib.Path);a.add_argument('--catalogo',type=pathlib.Path);a.add_argument('--piloto',type=pathlib.Path);a.add_argument('--x902',type=pathlib.Path);a.add_argument('--x903',type=pathlib.Path);z=a.parse_args()
d=json.loads((p/'decision.json').read_text());f=json.loads((p/'fuentes-normativas.json').read_text())
assert d['base']=='ce295663664db0706fd6da21c711f79836e3de43' and d['delta_fijo']==d['delta_I_global']==0 and d['delta_catalogo']==2
if z.repo:
 assert not any([z.base_catalogo,z.catalogo,z.piloto])
 base=subprocess.check_output(['git','-C',str(z.repo),'show',d['base']+':02-bibliografia/fuentes.csv'])
 new=(z.repo/'02-bibliografia/fuentes.csv').read_bytes();pilot=(z.repo/'registro-investigacion/piloto.csv').read_bytes()
else:
 assert all([z.base_catalogo,z.catalogo,z.piloto])
 base=z.base_catalogo.read_bytes();new=z.catalogo.read_bytes();pilot=z.piloto.read_bytes()
assert blob(base)==d['base_catalogo_blob'] and blob(pilot)==d['piloto_blob']
assert new==base+d['filas_csv'].encode() and blob(new)==d['catalogo_blob'] and sha(new)==d['catalogo_sha256']
old=rows(base);candidate=rows(new);assert len(old)==428 and len(candidate)==430 and candidate[:-2]==old
assert [r['id'] for r in candidate[-2:]]==['SRC-0446','SRC-0447'] and len({r['id'] for r in candidate})==430
assert all('fuera E-05' in r['status'] for r in candidate[-2:])
assert len(rows(pilot))==898
assert f[0]['edicion_iso_pdf']==f[0]['edicion_iso_ficha']=='ISO/IEC 10746-2:2010'
assert f[1]['edicion_iso_ficha']=='ISO/IEC 10746-3:2009' and f[1]['edicion_iso_pdf']=='ISO/IEC 10746-3:2010 (E)'
assert all(r['delta_E05']==r['delta_I_global']==0 for r in f)
m=rows((p/'matriz.csv').read_bytes());assert len(m)==9 and len({r['clave'] for r in m})==9
lookup={r['id']:r for r in f};assert {r['fuente'] for r in m}==set(lookup)
for r in m:
 q=lookup[r['fuente']]
 assert all(r[k] for k in ('clausula','rq','mecanismo','limite'))
 assert [int(i)+q['desfase'] for i in r['pagina_impresa'].split(';')]==[int(i) for i in r['pagina_pdf'].split(';')]
 assert max(map(int,r['pagina_pdf'].split(';')))<=q['paginas_pdf']
for q,path in zip(f,[z.x902,z.x903]):
 if path:
  raw=path.read_bytes();assert len(raw)==q['bytes'] and sha(raw)==q['sha256']
print('OK: 428→430 fuentes normativas +2, piloto 898 intacto, nueve ejes, cero decisiones fijas/I globales nuevas.')
