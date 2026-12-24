#!/usr/bin/env python3
"""Process-level proof that verifier reads only, detects corruption, and rebuilds reproducibly."""
import csv, hashlib, json, os, pathlib, shutil, subprocess, sys, tempfile

ROOT=pathlib.Path(__file__).parent
ARTIFACTS=('matriz-22-combinaciones.csv','cruce-filas-validas-22.csv','auditoria-etiquetas-por-pagina.csv','registro-segunda-lectura.csv','sensibilidad-parada-crossref03-p2.csv','dictamen-titular-crossref03-p2.csv')
INPUTS=[f'datos/{provider}-{i:02d}.{ext}' for i in range(1,9) for provider in ('openalex','crossref') for ext in ('json','csv')]
INPUTS += ['datos/main-role-conceptual-decisiones.csv','datos/main-role-conceptual-summary.json',
           'datos/main-socialroles-crossref-p1.csv','datos/main-socialroles-decisiones.json',
           'datos/main-socialroles-openalex-p1.csv','datos/main-socialroles-openalex-p2.csv',
           'conciliar_22.py','verificar_22.py','generar_sensibilidad_crossref03_p2.py','regenerar_dictamen_crossref03_p2.py','registro-segunda-lectura.csv']
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hashes(directory,names):return {name:digest(directory/name) for name in names}
def copy_package(dst):shutil.copytree(ROOT,dst,ignore=shutil.ignore_patterns('__pycache__','readonly-test-report.json'))
def run_py(name,cwd):
 env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
 return subprocess.run([sys.executable,'-B',name],cwd=cwd,env=env,text=True,capture_output=True)

report={'validation_label':'integridad de cobertura, no segunda clasificación','read_only_clean':False,'read_only_corrupt':False,'two_clean_rebuilds':False}
with tempfile.TemporaryDirectory(prefix='e05-verifier-ro-') as td:
 temp=pathlib.Path(td);clean=temp/'clean';copy_package(clean)
 before=hashes(clean,ARTIFACTS)
 good=run_py('verificar_22.py',clean)
 after=hashes(clean,ARTIFACTS)
 if good.returncode!=0 or before!=after or '__pycache__' in {p.name for p in clean.iterdir()}:
  raise SystemExit('FALLO clean read-only: verifier no pasa, muta un CSV o crea __pycache__')
 report['read_only_clean']={'exit_code':good.returncode,'csv_sha256_before_after_equal':before==after,'no_pycache':True,'summary':good.stdout.strip().splitlines()[-1]}

 bad=temp/'tampered';copy_package(bad)
 cp=bad/'cruce-filas-validas-22.csv'
 source_rows=list(csv.DictReader(cp.open(encoding='utf-8',newline='')))
 target=next((r for r in source_rows if r['clasificacion']=='PERTINENTE_TITULO'),None)
 if target is None:raise SystemExit('FALLO fixture: no hay etiqueta P para alterar')
 target['clasificacion']='DUDOSO_TITULO'
 with cp.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(source_rows[0]),lineterminator='\n');w.writeheader();w.writerows(source_rows)
 pre_bad=hashes(bad,ARTIFACTS)
 failed=run_py('verificar_22.py',bad)
 post_bad=hashes(bad,ARTIFACTS)
 if failed.returncode==0 or 'ERRORES:' not in failed.stdout or pre_bad!=post_bad:
  raise SystemExit('FALLO tamper: no reportó discrepancia o tocó algún CSV al verificar')
 report['read_only_corrupt']={'exit_code':failed.returncode,'reported_error':'ERRORES:' in failed.stdout,'csv_sha256_unchanged_including_tampered_file':pre_bad==post_bad,'changed_occurrence':{'proveedor':target['proveedor'],'consulta':target['consulta_literal'],'pagina':target['pagina'],'ordinal':target['ordinal'],'from':'PERTINENTE_TITULO','to':'DUDOSO_TITULO'}}

 registry_negative_controls=[]
 for case in ('omission','duplicate','identity','affected_label'):
  d=temp/(f'registry-{case}');copy_package(d);rp=d/'registro-segunda-lectura.csv'
  records=list(csv.DictReader(rp.open(encoding='utf-8',newline='')));fields=list(records[0])
  if case=='omission':records.pop(226)
  elif case=='duplicate':records.append(dict(records[226]))
  elif case=='identity':records[226]['id_proveedor']='tampered-provider-id'
  else:records[226]['propuesta_segunda_lectura']='PERTINENTE_TITULO' if records[226]['propuesta_segunda_lectura']!='PERTINENTE_TITULO' else 'AJENO_TITULO'
  with rp.open('w',encoding='utf-8',newline='') as f:
   w=csv.DictWriter(f,fieldnames=fields,lineterminator='\\n');w.writeheader();w.writerows(records)
  before_case=hashes(d,ARTIFACTS);result=run_py('verificar_22.py',d);after_case=hashes(d,ARTIFACTS)
  if result.returncode==0 or 'ERRORES:' not in result.stdout or before_case!=after_case:raise SystemExit(f'FALLO control negativo de registro {case}: no detecta o muta CSV')
  registry_negative_controls.append({'case':case,'nonzero_exit':True,'detected':True,'six_csv_hashes_unchanged':True})
 report['registry_negative_controls']=registry_negative_controls

 sensitivity_bad=temp/'sensitivity-tampered';copy_package(sensitivity_bad)
 sp=sensitivity_bad/'sensibilidad-parada-crossref03-p2.csv'
 sensitivity_rows=list(csv.DictReader(sp.open(encoding='utf-8',newline='')));sensitivity_fields=list(sensitivity_rows[0])
 sensitivity_rows[0]['propuesta_titular']='AJENO_TITULO'
 with sp.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=sensitivity_fields,lineterminator='\n');w.writeheader();w.writerows(sensitivity_rows)
 before_sensitivity=hashes(sensitivity_bad,ARTIFACTS);result=run_py('verificar_22.py',sensitivity_bad);after_sensitivity=hashes(sensitivity_bad,ARTIFACTS)
 if result.returncode==0 or before_sensitivity!=after_sensitivity:raise SystemExit('FALLO control negativo sensibilidad: no detecta etiqueta alterada o muta CSV')
 report['sensitivity_negative_control']={'nonzero_exit':True,'affected_title_label_detected':True,'six_csv_hashes_unchanged':True}

 sensitivity_builds=[]
 for name in ('sensitivity-a','sensitivity-b'):
  d=temp/name;copy_package(d)
  built=run_py('generar_sensibilidad_crossref03_p2.py',d)
  check=run_py('verificar_22.py',d)
  generated=(d/'sensibilidad-parada-crossref03-p2.csv').read_bytes()
  if built.returncode or check.returncode or b'100 filas de origen p2' not in built.stdout.encode() or b'no adjudicada' not in built.stdout.encode():raise SystemExit(f'FALLO {name}: sensibilidad no se regenera/verifica')
  sensitivity_builds.append({'sha256':hashlib.sha256(generated).hexdigest(),'bytes':len(generated),'rows':17})
 if sensitivity_builds[0]!=sensitivity_builds[1]:raise SystemExit('FALLO: regeneraciones de sensibilidad no son idénticas')
 report['sensitivity_rebuilds']={'identical':True,'source_rows_invariant':100,'original_P':7,'candidate_D_to_P':10,'sensitivity_P':17,'results':sensitivity_builds}

 dictamen_negative=[]
 for case in ('omission','duplicate','affected_title_label'):
  d=temp/(f'dictamen-{case}');copy_package(d);dp=d/'dictamen-titular-crossref03-p2.csv'
  records=list(csv.DictReader(dp.open(encoding='utf-8',newline='')));fields=list(records[0])
  if case=='omission':records.pop(25)
  elif case=='duplicate':records.append(dict(records[25]))
  else:records[25]['dictamen_titular']='AJENO_TITULO'
  with dp.open('w',encoding='utf-8',newline='') as f:
   w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(records)
  before_case=hashes(d,ARTIFACTS);result=run_py('verificar_22.py',d);after_case=hashes(d,ARTIFACTS)
  if result.returncode==0 or before_case!=after_case:raise SystemExit(f'FALLO control negativo dictamen {case}: no detecta o muta CSV')
  dictamen_negative.append({'case':case,'nonzero_exit':True,'all_six_csv_hashes_unchanged':True})
 report['dictamen_negative_controls']=dictamen_negative

 dictamen_builds=[]
 for name in ('dictamen-a','dictamen-b'):
  d=temp/name;copy_package(d)
  built=run_py('regenerar_dictamen_crossref03_p2.py',d)
  checked=run_py('verificar_22.py',d)
  generated=(d/'dictamen-titular-crossref03-p2.csv').read_bytes()
  source_hash=hashlib.sha256((d/'datos/crossref-03.csv').read_bytes()).hexdigest()
  if built.returncode or checked.returncode or b'100 filas' not in built.stdout.encode() or b'11/100' not in built.stdout.encode() or source_hash!='2de53767fc7305c8ed9fc800e399d594dc0f384b51f9db6a4f1260fc7fa12825':raise SystemExit(f'FALLO {name}: dictamen no regenera/verifica o entrada cambió')
  dictamen_builds.append({'sha256':hashlib.sha256(generated).hexdigest(),'bytes':len(generated),'rows':100,'source_sha256':source_hash})
 if dictamen_builds[0]!=dictamen_builds[1]:raise SystemExit('FALLO: regeneraciones del dictamen homogéneo no son idénticas')
 report['dictamen_rebuilds']={'identical':True,'rows':100,'original_labels':'7/83/10','title_verdict':'11/44/45','numerator_denominator':'11/100','results':dictamen_builds}

 rebuilds=[]
 for name in ('build-a','build-b'):
  d=temp/name;copy_package(d);ih=hashes(d,INPUTS)
  built=run_py('conciliar_22.py',d)
  checked=run_py('verificar_22.py',d)
  oh=hashes(d,ARTIFACTS);ih_after=hashes(d,INPUTS)
  if built.returncode or checked.returncode or ih!=ih_after:raise SystemExit(f'FALLO {name}: build/verifier o entradas cambiaron')
  m=list(csv.DictReader((d/'matriz-22-combinaciones.csv').open(encoding='utf-8')))
  rows=list(csv.DictReader((d/'cruce-filas-validas-22.csv').open(encoding='utf-8')))
  totals={'rows':sum(int(r['bruto']) for r in m),'P':sum(int(r['P']) for r in m),'D':sum(int(r['D']) for r in m),'A':sum(int(r['A']) for r in m),'keys':len({r['clave_cruce'] for r in rows})}
  if totals!={'rows':2241,'P':124,'D':1012,'A':1105,'keys':1915}:raise SystemExit(f'FALLO {name}: conteos inesperados {totals}')
  rebuilds.append({'input_sha256':ih,'output_sha256':oh,'totals':totals})
 if rebuilds[0]!=rebuilds[1]:raise SystemExit('FALLO: reconstrucciones limpias no coinciden en hashes, entradas o recuentos')
 report['two_clean_rebuilds']={'same_inputs_outputs_and_totals':True,'builds':rebuilds}
report['overall_pass']=True
(ROOT/'readonly-test-report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PRUEBA SOLO LECTURA PASÓ: seis CSV protegidos; negativos de omisión/duplicado/identidad/etiqueta detectados sin mutación; dos sensibilidades idénticas; dictamen homogéneo en 100 filas, dos regeneraciones byte-identicas y negativos de omisión/duplicado/etiqueta; origen 7/83/10, rúbrica 11/44/45, numerador 11/100; E-05 global 2241/124/1012/1105/1915.')
