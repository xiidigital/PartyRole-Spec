#!/usr/bin/env python3
"""Offline checks for the 22-cell reconciliation and crosswalk."""
import csv, hashlib, json, pathlib, sys
sys.dont_write_bytecode = True
from conciliar_22 import norm_doi, key

R=pathlib.Path(__file__).parent; D=R/'datos'; errors=[]
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
matrix=read(R/'matriz-22-combinaciones.csv'); rows=read(R/'cruce-filas-validas-22.csv'); page_audit=read(R/'auditoria-etiquetas-por-pagina.csv'); second=read(R/'registro-segunda-lectura.csv')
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
# Aditive, non-final secondary-read registry; original rows remain untouched.
review_cells={'Crossref-06','OpenAlex-05','OpenAlex-06','Crossref-05','Crossref-07','OpenAlex-07'}
comment_refs={
 'Crossref-06':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878426697',
 'OpenAlex-05':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878490254',
 'OpenAlex-06':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878490254',
 'Crossref-05':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878864403',
 'Crossref-07':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878864403',
 'OpenAlex-07':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878864403'}
proposal_changes={
 'Crossref-06':{n:'AJENO_TITULO' for n in [5,6,8,15,17,18,19,21,23,26,29,31,32,33,37,41,42,43,48,49,51,52,53,55,56,62,68,69,71,74,82,84,86,88,90,91,97,99,100,4,14,50,59,65,94]},
 'OpenAlex-05':{**{n:'AJENO_TITULO' for n in [1,2,3,10,11,12,41,42,44,61,99,28,33,53,55,70,73,74,78,91,93,94,95,98]},20:'DUDOSO_TITULO'},
 'OpenAlex-06':{**{n:'AJENO_TITULO' for n in [6,8,11,21,61,70,81,89,97]},86:'PERTINENTE_TITULO'},
 'Crossref-05':{8:'AJENO_TITULO',70:'AJENO_TITULO'},
 'Crossref-07':{60:'AJENO_TITULO',63:'AJENO_TITULO',69:'AJENO_TITULO',75:'PERTINENTE_TITULO'},
 'OpenAlex-07':{n:'AJENO_TITULO' for n in [2,5,6,8,14,20]}}
expected_cell_counts={'Crossref-06':77,'OpenAlex-05':57,'OpenAlex-06':32,'Crossref-05':28,'Crossref-07':18,'OpenAlex-07':14}
source_index={}
for r in rows:
 if not r['origen'].startswith('PR240@'):continue
 cell=f"{r['proveedor']}-{pathlib.Path(r['source']).stem.split('-')[1]}"
 source_index[(cell,r['pagina'],r['ordinal'])]=r
expected_keys={(cell,r['pagina'],r['ordinal']) for (cell,_,_),r in source_index.items() if cell in review_cells and (r['clasificacion']=='DUDOSO_TITULO' or int(r['ordinal'])%10==0)}
registry_keys=[(r['celda'],r['pagina'],r['ordinal']) for r in second]
if len(second)!=226:errors.append(f'registro segunda lectura tiene {len(second)} apariciones, esperadas 226')
if len(registry_keys)!=len(set(registry_keys)):errors.append('registro segunda lectura contiene clave fila duplicada')
if set(registry_keys)!=expected_keys:errors.append(f'registro segunda lectura omite/agrega claves: faltan={len(expected_keys-set(registry_keys))}, sobran={len(set(registry_keys)-expected_keys)}')
registry_counts={c:sum(r['celda']==c for r in second) for c in review_cells}
if registry_counts!=expected_cell_counts:errors.append(f'conteo por celda segunda lectura incorrecto: {registry_counts}')
for r in second:
 key=(r['celda'],r['pagina'],r['ordinal']); orig=source_index.get(key)
 if not orig:errors.append(f'registro apunta a fila inexistente {key}');continue
 dflag=orig['clasificacion']=='DUDOSO_TITULO'; tenth=int(orig['ordinal'])%10==0
 if r['etiqueta_original']!=orig['clasificacion']:errors.append(f'original cambiado en {key}')
 if r['revision_D_original']!=('sí' if dflag else 'no') or r['muestra_ordinal_10']!=('sí' if tenth else 'no'):errors.append(f'indicadores D/muestra perdidos o incorrectos en {key}')
 expected_proposal=proposal_changes[r['celda']].get(int(r['ordinal']),orig['clasificacion'])
 if r['propuesta_segunda_lectura']!=expected_proposal:errors.append(f'propuesta no coincide con comentario fijado en {key}')
 if r['estado']!='PROPUESTA_NO_FINAL':errors.append(f'estado final indebido en {key}')
 if r['referencia_comentario']!=comment_refs[r['celda']]:errors.append(f'comentario fuente incorrecto en {key}')
 for field in ('consulta_literal','id_proveedor','doi','titulo','anio','autor_inicial','filas_fuente'):
  expected=orig['source'] if field=='filas_fuente' else orig[field]
  if r[field]!=expected:errors.append(f'metadata/procedencia difiere de fila fijada ({field}) en {key}')
for c,n in expected_cell_counts.items():
 ds=[r for r in second if r['celda']==c and r['revision_D_original']=='sí']
 ts=[r for r in second if r['celda']==c and r['muestra_ordinal_10']=='sí']
 overlap=sum(r['revision_D_original']=='sí' and r['muestra_ordinal_10']=='sí' for r in second if r['celda']==c)
 if len(ds)+len(ts)-overlap!=n:errors.append(f'unión D∪décimo ordinal no cuadra en {c}')
case49=next((r for r in second if r['celda']=='Crossref-05' and r['ordinal']=='49'),None)
if not case49 or case49['etiqueta_original']!='DUDOSO_TITULO' or case49['propuesta_segunda_lectura']!='DUDOSO_TITULO':errors.append('Crossref-05 #49 debe preservar D original y propuesta D')
if errors:
 print('ERRORES:\n- '+'\n- '.join(errors));sys.exit(1)
print(f'VERIFICADO: 22 celdas; 2241 filas (1341 borrador + 900 main); P/D/A={sum(int(x["P"]) for x in matrix)}/{sum(int(x["D"]) for x in matrix)}/{sum(int(x["A"]) for x in matrix)}; deltas por página 0; propuestas secundarias no finales=226 en 6 celdas; D∪muestra ordinal 10 y ordinales únicos verificados; 1915 claves (no obras); sin sobrelecturas/400.')
