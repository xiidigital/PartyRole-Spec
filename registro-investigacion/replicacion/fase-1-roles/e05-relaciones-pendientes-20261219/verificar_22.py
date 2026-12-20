#!/usr/bin/env python3
"""Offline checks for the 22-cell reconciliation and crosswalk."""
import csv, hashlib, json, pathlib, sys
sys.dont_write_bytecode = True
from conciliar_22 import norm_doi, key

R=pathlib.Path(__file__).parent; D=R/'datos'; errors=[]
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
matrix=read(R/'matriz-22-combinaciones.csv'); rows=read(R/'cruce-filas-validas-22.csv'); page_audit=read(R/'auditoria-etiquetas-por-pagina.csv')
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
 if (counts['PERTINENTE_TITULO'],counts['DUDOSO_TITULO'],counts['AJENO_TITULO'])!=(int(c['P_cruce']),int(c['D_cruce']),int(c['A_cruce'])):errors.append(f"{c['proveedor']} {c['consulta_literal']}: corte cruce != filas")
 if (int(c['P']),int(c['D']),int(c['A']))!=(int(c['P_cruce']),int(c['D_cruce']),int(c['A_cruce'])):errors.append(f"{c['proveedor']} {c['consulta_literal']}: corte resumen != corte cruce")
 if int(c['bruto'])!=int(c['P'])+int(c['D'])+int(c['A']):errors.append(f"{c['proveedor']} {c['consulta_literal']}: subtotal no conserva bruto")
if sum(int(x['bruto']) for x in matrix if x['estado']=='borrador #240')!=1341:errors.append('lote nuevo no suma 1341')
if sum(int(x['P']) for x in matrix if x['estado']=='borrador #240')!=58:errors.append('P nuevas no suman 58')
if sum(int(x['bruto']) for x in matrix if x['estado']=='integrada en main')!=900:errors.append('main no suma 900 filas')
if sum(int(x['P']) for x in matrix if x['estado']=='integrada en main')!=66:errors.append('P integradas no suman 66')
if (sum(int(x['P']) for x in matrix),sum(int(x['D']) for x in matrix),sum(int(x['A']) for x in matrix))!=(124,1012,1105):errors.append('agregado global de conteos de página incorrecto')
for state,expected_counts in [('integrada en main',(66,367,467)),('borrador #240',(58,645,638))]:
 actual_counts=tuple(sum(int(x[k]) for x in matrix if x['estado']==state) for k in ('P','D','A'))
 if actual_counts!=expected_counts:errors.append(f'{state}: subtotal P/D/A {actual_counts} != {expected_counts}')
# Page-level provenance/crosswalk reconciliation, including both historical cuts.
if len(page_audit)!=sum(int(x['paginas']) for x in matrix):errors.append('filas de auditoría por página != páginas en matriz')
for artifact,refs in [('matriz',[(r.get(k,'') for k in ('recibo_ref','fuente_conteos_ref','fuente_lectura_ref')) for r in matrix]),('páginas',[(r.get(k,'') for k in ('recibo_ref','fuente_conteos_ref','fuente_lectura_ref')) for r in page_audit])]:
 for refrow in refs:
  for ref in refrow:
   if not ref or ' + ' in ref or ref.count('https://')>1:errors.append(f'{artifact}: referencia vacía o concatena más de un archivo')
for p in page_audit:
 page_rows=[r for r in rows if r['proveedor']==p['proveedor'] and r['consulta_literal']==p['consulta_literal'] and int(r['pagina'])==int(p['pagina']) and ((r['origen'].startswith('main@') and p['estado']=='integrada en main') or (r['origen'].startswith('PR240@') and p['estado']=='borrador #240'))]
 got=tuple(sum(r['clasificacion']==lab for r in page_rows) for lab in ('PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO'))
 source=tuple(int(p[x]) for x in ('P_fuente','D_fuente','A_fuente'))
 if len(page_rows)!=int(p['bruto']) or got!=source:errors.append(f"página {p['proveedor']} {p['consulta_literal']} p{p['pagina']}: fuente por página != filas")
 if tuple(int(p[x]) for x in ('P_cruce','D_cruce','A_cruce'))!=got:errors.append(f"página {p['proveedor']} {p['consulta_literal']} p{p['pagina']}: cruce no cuadra")
 if tuple(int(p[x]) for x in ('delta_P','delta_D','delta_A'))!=(got[0]-source[0],got[1]-source[1],got[2]-source[2]):errors.append('delta por página incorrecto')
# Negative control: a D/A exchange on a non-symmetric page must be detected.
control=next((p for p in page_audit if p['estado']=='integrada en main' and p['proveedor']=='OpenAlex' and p['consulta_literal']=='"social roles" ontology' and p['pagina']=='1'),None)
if not control:errors.append('falta control histórico OpenAlex social roles p1')
else:
 src=(int(control['P_fuente']),int(control['D_fuente']),int(control['A_fuente']))
 swapped=(src[0],src[2],src[1]); cross=(int(control['P_cruce']),int(control['D_cruce']),int(control['A_cruce']))
 if src!=(22,33,45) or cross!=src:errors.append('control base social roles OA p1 no es 22/33/45')
 if swapped==cross:errors.append('control negativo D/A no detecta intercambio')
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
print(f'VERIFICADO: 22 celdas; 2241 filas (1341 borrador + 900 main); etiquetas P/D/A={sum(int(x["P"]) for x in matrix)}/{sum(int(x["D"]) for x in matrix)}/{sum(int(x["A"]) for x in matrix)}; dos cortes y delta por página coinciden; intercambio D/A detectado; 1915 claves (no obras), 326 ocurrencias adicionales; sin sobrelecturas/400.')
