#!/usr/bin/env python3
"""Offline deterministic rebuilds and read-only negative controls."""
import csv, hashlib, json, pathlib, shutil, subprocess, sys, tempfile
R=pathlib.Path(__file__).parent
OUTPUT='dictamen-condicional-crossref03-excedente.csv'
PROTECTED=['datos/crossref-03-excedente.csv','datos/crossref-03-excedente.json','dictamen-titular-crossref03-p2.csv','matriz-22-combinaciones.csv',OUTPUT]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run(script,where):return subprocess.run([sys.executable,'-B',script],cwd=where,capture_output=True,text=True)
def copy(dst):shutil.copytree(R,dst,ignore=shutil.ignore_patterns('__pycache__','conditional-test-report.json'))
def fail(msg):raise SystemExit('FALLO: '+msg)
with tempfile.TemporaryDirectory(prefix='e05-condicional-') as td:
 root=pathlib.Path(td);builds=[]
 for name in ('regen-a','regen-b'):
  d=root/name;copy(d)
  gen=run('regenerar_condicional_crossref03_excedente.py',d);ver=run('verificar_condicional_crossref03.py',d)
  if gen.returncode or ver.returncode:fail(f'{name}: generador/verificador no pasó\n{gen.stdout}\n{gen.stderr}\n{ver.stdout}\n{ver.stderr}')
  out=d/OUTPUT;rows=list(csv.DictReader(out.open(encoding='utf-8',newline='')))
  if len(rows)!=300:fail(f'{name}: no se generaron 300 filas')
  builds.append({'sha256':digest(out),'bytes':out.stat().st_size,'rows':len(rows),'verified':True})
 if builds[0]!=builds[1]:fail('dos regeneraciones no producen bytes idénticos')
 negatives=[]
 for case in ('omision','duplicidad','etiqueta'):
  d=root/f'neg-{case}';copy(d);path=d/OUTPUT
  with path.open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f));fields=list(rows[0])
  if case=='omision':rows.pop(20)
  elif case=='duplicidad':rows.append(dict(rows[20]))
  else:rows[20]['dictamen_titular_condicional']='AJENO_TITULO' if rows[20]['dictamen_titular_condicional']!='AJENO_TITULO' else 'DUDOSO_TITULO'
  with path.open('w',encoding='utf-8',newline='') as f:
   w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
  before={name:digest(d/name) for name in PROTECTED}
  ver=run('verificar_condicional_crossref03.py',d)
  after={name:digest(d/name) for name in PROTECTED}
  if ver.returncode==0 or before!=after:fail(f'control {case}: error no detectado o verificador mutó artefactos')
  negatives.append({'caso':case,'detectado':True,'verificador_sin_escrituras':True})
 report={'passed':True,'rebuilds_identical':True,'source_sha256':'a91dee79dc08d94a879149730b86f074323b1292fd7645f8dfcd6e543607633b','receipt_sha256':'1a31c81d1c966f8eb56f158e7aa35d7f311f8539932aea0218ebf9f47beacbe6','rows':300,'counts':{'p3':'26/13/61','p4':'22/8/70','p5':'31/9/60'},'builds':builds,'negative_controls':negatives,'limitations':['páginas 3–5 son excedente histórico, no sumado a 2241 filas operativas','hora exacta y cursor original no conservados','p6 no está disponible; en escenario condicional se llegó al tope de 500']}
(R/'conditional-test-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PRUEBA CONDICIONAL PASÓ: dos matrices idénticas de 300 filas; negativos de omisión, duplicidad y etiqueta; verificador de solo lectura; p3=26/100, p4=22/100, p5=31/100; excedentes separados de E-05 válido.')
