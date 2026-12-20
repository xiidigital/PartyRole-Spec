#!/usr/bin/env python3
"""Offline checks for the 22-cell reconciliation and crosswalk."""
import csv, hashlib, json, pathlib, sys, tempfile, shutil, subprocess
from conciliar_22 import norm_doi, key

R=pathlib.Path(__file__).parent; D=R/'datos'; errors=[]
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
matrix=read(R/'matriz-22-combinaciones.csv'); rows=read(R/'cruce-filas-validas-22.csv')
if len(matrix)!=22:errors.append(f'matriz tiene {len(matrix)} celdas, esperadas 22')
expected={(status,provider,literal) for status,queries in [('integrada en main',['"social roles" ontology','"role" "conceptual modelling"','"role" "conceptual modeling"']),('borrador #240',['"rol social" ontología','"identity" "individuation" ontology','"agent" "organizational ontology"','"identidad" "modelado conceptual"','"party relationship" model','"party role" model','"participation" "foundational ontology"','"participación" ontología'])] for provider in ('OpenAlex','Crossref') for literal in queries}
actual={(x['estado'],x['proveedor'],x['consulta_literal']) for x in matrix}
if len(actual)!=22:errors.append('celda duplicada o clave incompleta')
if actual!=expected:errors.append(f'matriz no coincide con las 22 combinaciones autorizadas; faltan={sorted(expected-actual)}; sobran={sorted(actual-expected)}')
if sum(x['estado']=='integrada en main' for x in matrix)!=6 or sum(x['estado']=='borrador #240' for x in matrix)!=16:errors.append('distribución 6 main / 16 borrador no coincide')
if len(rows)!=2241:errors.append(f'crosswalk tiene {len(rows)} filas, esperadas 2241')
labels={'PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO'}
if any(x['clasificacion'] not in labels for x in rows):errors.append('fila sin etiqueta válida')
if any(not x['source'] or not x['origen'] for x in rows):errors.append('fila sin procedencia')
for c in matrix:
 scoped=[r for r in rows if r['proveedor']==c['proveedor'] and r['consulta_literal']==c['consulta_literal'] and ((r['origen'].startswith('main@') and c['estado']=='integrada en main') or (r['origen'].startswith('PR240@') and c['estado']=='borrador #240'))]
 counts={lab:sum(r['clasificacion']==lab for r in scoped) for lab in labels}
 if len(scoped)!=int(c['bruto']) or len(scoped)!=int(c['filas_csv']):errors.append(f"{c['estado']} {c['proveedor']} {c['consulta_literal']}: bruto/filas != crosswalk")
 if (counts['PERTINENTE_TITULO'],counts['DUDOSO_TITULO'],counts['AJENO_TITULO'])!=(int(c['P']),int(c['D']),int(c['A'])):errors.append(f"{c['proveedor']} {c['consulta_literal']}: etiquetas != matriz")
 if int(c['bruto'])!=int(c['P'])+int(c['D'])+int(c['A']):errors.append(f"{c['proveedor']} {c['consulta_literal']}: subtotal no conserva bruto")
if sum(int(x['bruto']) for x in matrix if x['estado']=='borrador #240')!=1341:errors.append('lote nuevo no suma 1341')
if sum(int(x['P']) for x in matrix if x['estado']=='borrador #240')!=58:errors.append('P nuevas no suman 58')
if sum(int(x['bruto']) for x in matrix if x['estado']=='integrada en main')!=900:errors.append('main no suma 900 filas')
if sum(int(x['P']) for x in matrix if x['estado']=='integrada en main')!=66:errors.append('P integradas no suman 66')
# Normalized DOI is the primary key; exact fallback is title+initial author+year.
seen={}
for r in rows:
 computed=key(r)
 if computed!=r['clave_cruce']:errors.append(f"clave de cruce incorrecta en {r['origen']} {r['consulta_literal']} p{r['pagina']}#{r['ordinal']}")
 seen.setdefault(computed,[]).append(r)
if len(seen)!=1915:errors.append(f'{len(seen)} claves en vez de 1915')
special='doi:10.1007/978-3-642-29764-9_17'; grp=seen.get(special,[])
expected={('OpenAlex','"party relationship" model','5'),('Crossref','"party relationship" model','38')}
got={(r['proveedor'],r['consulta_literal'],r['ordinal']) for r in grp if r['origen'].startswith('PR240@') and r['clasificacion']=='PERTINENTE_TITULO'}
if len(grp)!=2 or got!=expected:errors.append('control de DOI repetido OA-05#5 / CR-05#38 no coincide')
if sum(r['origen'].startswith('PR240@') and r['clasificacion']=='PERTINENTE_TITULO' for r in rows)!=58:errors.append('número de apariciones P nuevas no es 58')
if len({r['clave_cruce'] for r in rows if r['origen'].startswith('PR240@') and r['clasificacion']=='PERTINENTE_TITULO'})!=57:errors.append('las 58 P nuevas no conservan 57 claves')
# Negative controls: alternate DOI presentation must fold, distinct DOI must not;
# excluded overreads and 400 diagnostics must never enter the valid source set.
if norm_doi('https://doi.org/10.1007/978-3-642-29764-9_17'.upper())!='10.1007/978-3-642-29764-9_17':errors.append('negativo DOI URL/mayúsculas')
if norm_doi('10.1007/other')==norm_doi('10.1007/978-3-642-29764-9_17'):errors.append('negativo DOI distinto colisiona')
if any('excedente' in r['source'] or 'preliminar' in r['source'] or 'http400' in r['source'] for r in rows):errors.append('sobrelectura/HTTP 400 aparece como fila válida')
valid_sources={f'datos/{p}-{i:02d}.csv' for p in ('openalex','crossref') for i in range(1,9)}
if any(r['source'].startswith('datos/') and r['source'] not in valid_sources for r in rows):errors.append('fuente local de fila no pertenece a CSV vigente')
# Raw valid source counts and historical copied inputs must match crosswalk counts.
for i in range(1,9):
 for p in ('openalex','crossref'):
  src=read(D/f'{p}-{i:02d}.csv'); n=sum(r['source']==f'datos/{p}-{i:02d}.csv' for r in rows)
  if len(src)!=n:errors.append(f'{p}-{i:02d}: fuente CSV != ocurrencias cruzadas')
if errors:
 print('ERRORES:\n- '+'\n- '.join(errors));sys.exit(1)
print(f'VERIFICADO: 22 celdas; 2241 filas (1341 borrador + 900 main); P=124 (58 nuevas, 66 integradas); 1915 claves, 326 ocurrencias adicionales; sin sobrelecturas/400; negativos DOI y procedencia pasan.')
