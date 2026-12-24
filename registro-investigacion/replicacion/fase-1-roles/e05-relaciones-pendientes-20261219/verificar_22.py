#!/usr/bin/env python3
"""Offline checks for the 22-cell reconciliation and crosswalk."""
import csv, hashlib, json, pathlib, sys
sys.dont_write_bytecode = True
from conciliar_22 import norm_doi, key
from generar_sensibilidad_crossref03_p2 import render as render_sensibilidad
from regenerar_dictamen_crossref03_p2 import render as render_dictamen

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
# Additive, non-final second-read registry: keep the original 226-row prefix byte-for-byte.
registry_path=R/'registro-segunda-lectura.csv'
registry_bytes=registry_path.read_bytes()
lines=registry_bytes.splitlines(keepends=True)
if len(lines)<660:errors.append(f'registro tiene {max(0,len(lines)-1)} filas, faltan filas del prefijo de 659')
else:
 prefix_226=hashlib.sha256(b''.join(lines[:227])).hexdigest()
 prefix_659=hashlib.sha256(b''.join(lines[:660])).hexdigest()
 if prefix_226!='02e5adb1b5682bf3c485574417872323e6c232ab3075918438b7ad58ea50a965':errors.append('prefijo original de 226 filas fue alterado')
 if prefix_659!='253e869030f42973b7a5f85308ae68ed6d038e390c1f4799503dd980949c6df5':errors.append('prefijo versionado de 659 filas fue alterado')
review_cells={'Crossref-06','OpenAlex-05','OpenAlex-06','Crossref-05','Crossref-07','OpenAlex-07','Crossref-08','OpenAlex-08','Crossref-01','OpenAlex-03','Crossref-04','OpenAlex-Historico-modeling','OpenAlex-Historico-modelling','Crossref-Historico-modeling','Crossref-Historico-modelling','Crossref-02','OpenAlex-02','Crossref-03','OpenAlex-Historico-social-roles','Crossref-Historico-social-roles'}
comment_refs={
 'Crossref-06':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878426697','OpenAlex-05':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878490254','OpenAlex-06':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878490254',
 'Crossref-05':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878864403','Crossref-07':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878864403','OpenAlex-07':'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7878864403',
 **{c:'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879036393' for c in ('Crossref-08','OpenAlex-08','Crossref-01')},
 **{c:'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879095247' for c in ('OpenAlex-03','OpenAlex-Historico-modeling','OpenAlex-Historico-modelling')},
 **{c:'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879231546' for c in ('Crossref-04','Crossref-Historico-modeling','Crossref-Historico-modelling')},
 **{c:'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879597501' for c in ('Crossref-02','OpenAlex-02','Crossref-03')},
 **{c:'https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879356228' for c in ('OpenAlex-Historico-social-roles','Crossref-Historico-social-roles')}}
proposal_changes={
 'Crossref-06':{n:'AJENO_TITULO' for n in [5,6,8,15,17,18,19,21,23,26,29,31,32,33,37,41,42,43,48,49,51,52,53,55,56,62,68,69,71,74,82,84,86,88,90,91,97,99,100,4,14,50,59,65,94]},
 'OpenAlex-05':{**{n:'AJENO_TITULO' for n in [1,2,3,10,11,12,41,42,44,61,99,28,33,53,55,70,73,74,78,91,93,94,95,98]},20:'DUDOSO_TITULO'},
 'OpenAlex-06':{**{n:'AJENO_TITULO' for n in [6,8,11,21,61,70,81,89,97]},86:'PERTINENTE_TITULO'},
 'Crossref-05':{8:'AJENO_TITULO',70:'AJENO_TITULO'},'Crossref-07':{60:'AJENO_TITULO',63:'AJENO_TITULO',69:'AJENO_TITULO',75:'PERTINENTE_TITULO'},'OpenAlex-07':{n:'AJENO_TITULO' for n in [2,5,6,8,14,20]},
 'Crossref-08':{53:'AJENO_TITULO'},'OpenAlex-08':{n:'AJENO_TITULO' for n in [1,2,3,7,8,9,11,17,19,38,59,67,75,98,99]},'Crossref-01':{n:'AJENO_TITULO' for n in [21,24,28,60,63,64,66,68,88,92,94,95,96,97,98,100]},'OpenAlex-03':{3:'AJENO_TITULO',8:'AJENO_TITULO',17:'AJENO_TITULO'},
 'OpenAlex-Historico-modeling':{**{n:'AJENO_TITULO' for n in [4,5,11,13,14,17,19,23,25,28,30,35,36,39,43,48,53,55,59,60,61,62,69,70,71,73,75,78,80,84,85,86,89,93,94,100]},**{n:'AJENO_TITULO' for n in [105,109,110,111,116,117,118,120,121,123,126,131,132,139,140,144,148,150,152,154,155,156,157,165,170,172,173,176,178,179,181,183,184,191,193,198,200]},143:'PERTINENTE_TITULO',180:'PERTINENTE_TITULO'},
 'OpenAlex-Historico-modelling':{**{n:'AJENO_TITULO' for n in [4,5,11,13,14,17,19,23,25,28,30,35,36,39,43,48,53,55,59,60,61,62,69,70,71,73,75,78,80,84,85,86,89,93,94,100]},**{n:'AJENO_TITULO' for n in [105,109,110,111,116,117,118,120,121,123,126,131,132,139,140,144,148,150,152,154,155,156,157,165,170,172,173,176,178,179,181,183,184,191,193,198,200]},143:'PERTINENTE_TITULO',180:'PERTINENTE_TITULO'},
 'Crossref-Historico-modeling':{51:'AJENO_TITULO',56:'AJENO_TITULO',66:'AJENO_TITULO',87:'AJENO_TITULO',88:'AJENO_TITULO'},'Crossref-Historico-modelling':{n:'AJENO_TITULO' for n in [35,69,70,71,72,73,74,75]},'Crossref-04':{n:'AJENO_TITULO' for n in [2,4,12,13,14,20,39,40,54,55,63,67,68,70,71,78,81,84,89,95,100]},
 'Crossref-02':{60:'PERTINENTE_TITULO',**{n:'AJENO_TITULO' for n in [1,8,11,15,20,21,23,27,30,34,37,39,41,52,53,61,65,68,73,87]}},'OpenAlex-02':{88:'PERTINENTE_TITULO',**{n:'AJENO_TITULO' for n in [1,3,6,9,10,11,13,22,26,32,44,47,48,51,55,60,61,62,63,64,69,79,86,89,90,92,97,98]}},
 'Crossref-03':{**{n:'PERTINENTE_TITULO' for n in [115,118,126,127,130,190,191,196,199,200]},**{n:'AJENO_TITULO' for n in [3,4,7,18,19,22,23,25,28,42,43,46,47,49,53,56,57,71,72,77,80,82,83,85,86,90,92,93,96,97,98,99,101,102,103,104,105,106,107,112,113,141,142,144,151,152,153,158,160,161,162,163,166,167,171,172,173,174,176,177,181,186]}},
 'OpenAlex-Historico-social-roles':{**{n:'AJENO_TITULO' for n in [13,18,34,36,37,53,54,56,60,101,119,136,142,154,178]},17:'PERTINENTE_TITULO',32:'PERTINENTE_TITULO',81:'PERTINENTE_TITULO'},'Crossref-Historico-social-roles':{**{n:'AJENO_TITULO' for n in [19,62,65,89,97]},20:'PERTINENTE_TITULO',98:'PERTINENTE_TITULO'}}
expected_cell_counts={'Crossref-06':77,'OpenAlex-05':57,'OpenAlex-06':32,'Crossref-05':28,'Crossref-07':18,'OpenAlex-07':14,'Crossref-08':16,'OpenAlex-08':35,'Crossref-01':26,'OpenAlex-03':9,'Crossref-04':61,'OpenAlex-Historico-modeling':123,'OpenAlex-Historico-modelling':123,'Crossref-Historico-modeling':17,'Crossref-Historico-modelling':23,'Crossref-02':98,'OpenAlex-02':84,'Crossref-03':159,'OpenAlex-Historico-social-roles':61,'Crossref-Historico-social-roles':70}
source_index={}
for r in rows:
 if not r['origen'].startswith('PR240@'):continue
 cell=f"{r['proveedor']}-{pathlib.Path(r['source']).stem.split('-')[1]}"
 source_index[(cell,r['pagina'],r['ordinal'])]={'proveedor':r['proveedor'],'consulta_literal':r['consulta_literal'],'page':r['pagina'],'ordinal':r['ordinal'],'id_proveedor':r['id_proveedor'],'doi':r['doi'],'titulo':r['titulo'],'anio':r['anio'],'autor_inicial':r['autor_inicial'],'raw_label':r['clasificacion'],'comparison_label':r['clasificacion'],'source':r['source']}
# The historic archive keeps DUDOSO_EN_ESPERA unchanged; map it to D only in this comparison.
historical=read(D/'main-role-conceptual-decisiones.csv')
history_specs={
 'OpenAlex-Historico-modeling':('openalex','role_conceptual_modeling'),'OpenAlex-Historico-modelling':('openalex','role_conceptual_modelling'),
 'Crossref-Historico-modeling':('crossref','role_conceptual_modeling'),'Crossref-Historico-modelling':('crossref','role_conceptual_modelling')}
history_index={}
for cell,(provider,chain) in history_specs.items():
 for x in historical:
  if x['proveedor']!=provider or x['cadena_id']!=chain:continue
  local=int(x['posicion']); page=int(x['pagina']); ordinal=(page-1)*100+local
  comp='DUDOSO_TITULO' if x['decision_titulo_E05']=='DUDOSO_EN_ESPERA' else x['decision_titulo_E05']
  history_index[(cell,str(page),str(ordinal))]={'proveedor':{'openalex':'OpenAlex','crossref':'Crossref'}[provider],'consulta_literal':x['cadena_literal'],'page':str(page),'ordinal':str(ordinal),'id_proveedor':x['id_proveedor'],'doi':x['doi_normalizado'],'titulo':x['titulo'],'anio':x['anio'],'autor_inicial':x['autor_inicial_literal'],'raw_label':x['decision_titulo_E05'],'comparison_label':comp,'source':'datos/main-role-conceptual-decisiones.csv','localizador':x['localizador'],'position':local}
source_index.update(history_index)
for r in rows:
 if not r['origen'].startswith('main@') or r['consulta_literal']!='"social roles" ontology':continue
 cell=f"{r['proveedor']}-Historico-social-roles"
 source_index[(cell,r['pagina'],r['ordinal'])]={'proveedor':r['proveedor'],'consulta_literal':r['consulta_literal'],'page':r['pagina'],'ordinal':r['ordinal'],'id_proveedor':r['id_proveedor'],'doi':r['doi'],'titulo':r['titulo'],'anio':r['anio'],'autor_inicial':r['autor_inicial'],'raw_label':r['clasificacion'],'comparison_label':r['clasificacion'],'source':'datos/'+pathlib.Path(r['source']).name}
expected_keys=set()
for (cell,page,ordinal),orig in source_index.items():
 if cell in review_cells and (orig['comparison_label']=='DUDOSO_TITULO' or int(ordinal)%10==0):expected_keys.add((cell,page,ordinal))
registry_keys=[(r['celda'],r['pagina'],r['ordinal']) for r in second]
if len(second)!=1131:errors.append(f'registro tiene {len(second)} apariciones, esperadas 1131')
if len(registry_keys)!=len(set(registry_keys)):errors.append('registro contiene clave celda/página/ordinal duplicada')
if len({r['clave_fila'] for r in second})!=len(second):errors.append('registro contiene clave_fila duplicada')
if set(registry_keys)!=expected_keys:errors.append(f'registro omite/agrega filas: faltan={len(expected_keys-set(registry_keys))}, sobran={len(set(registry_keys)-expected_keys)}')
registry_counts={c:sum(r['celda']==c for r in second) for c in review_cells}
if registry_counts!=expected_cell_counts:errors.append(f'conteo por celda segunda lectura incorrecto: {registry_counts}')
if set(r['celda'] for r in second)!=review_cells:errors.append('celdas con casos no coinciden con las 20 esperadas')
for r in second:
 key=(r['celda'],r['pagina'],r['ordinal']); orig=source_index.get(key)
 if not orig:errors.append(f'registro apunta a fila inexistente {key}');continue
 if r['proveedor']!=orig['proveedor'] or r['consulta_literal']!=orig['consulta_literal']:errors.append(f'identidad proveedor/consulta incorrecta en {key}')
 if r['etiqueta_original']!=orig['raw_label']:errors.append(f'etiqueta original alterada en {key}')
 dflag=orig['comparison_label']=='DUDOSO_TITULO'; tenth=int(r['ordinal'])%10==0
 if r['revision_D_original']!=('sí' if dflag else 'no') or r['muestra_ordinal_10']!=('sí' if tenth else 'no'):errors.append(f'indicadores D/muestra incorrectos en {key}')
 expected_proposal=proposal_changes[r['celda']].get(int(r['ordinal']),orig['comparison_label'])
 if r['propuesta_segunda_lectura']!=expected_proposal:errors.append(f'etiqueta afectada/propuesta incorrecta en {key}')
 if r['estado']!='PROPUESTA_NO_FINAL':errors.append(f'estado final indebido en {key}')
 if r['referencia_comentario']!=comment_refs[r['celda']]:errors.append(f'comentario fuente incorrecto en {key}')
 fields={'id_proveedor':'id_proveedor','doi':'doi','titulo':'titulo','anio':'anio','autor_inicial':'autor_inicial'}
 for field,source_field in fields.items():
  if r[field]!=orig[source_field]:errors.append(f'identidad/procedencia difiere ({field}) en {key}')
 if r['filas_fuente']!=orig['source']:errors.append(f'archivo de origen incorrecto en {key}')
 if orig.get('localizador') and orig['localizador'] not in r['motivo_resumen']:errors.append(f'localizador histórico omitido en {key}')
for c,n in expected_cell_counts.items():
 ds=[r for r in second if r['celda']==c and r['revision_D_original']=='sí'];ts=[r for r in second if r['celda']==c and r['muestra_ordinal_10']=='sí'];overlap=sum(r['revision_D_original']=='sí' and r['muestra_ordinal_10']=='sí' for r in second if r['celda']==c)
 if len(ds)+len(ts)-overlap!=n:errors.append(f'unión D∪décimo ordinal no cuadra en {c}')
# Eight-field equivalence applies to both complete OpenAlex variants, not to DOI-only matches.
def pairing_signature(x):return tuple(x[k] for k in ('pagina','posicion','id_proveedor','doi_normalizado','titulo','autor_inicial_literal','anio','decision_titulo_E05'))
paired_variants={chain:[x for x in historical if x['proveedor']=='openalex' and x['cadena_id']==chain] for chain in ('role_conceptual_modeling','role_conceptual_modelling')}
a,b=paired_variants.values()
if len(a)!=200 or len(b)!=200 or any(pairing_signature(x)!=pairing_signature(y) for x,y in zip(a,b)):errors.append('variantes OpenAlex históricas dejaron de coincidir en los ocho campos')
paired_rows=[(r['pagina'],r['ordinal']) for r in second if r['celda']=='OpenAlex-Historico-modeling']
paired_rows_b=[(r['pagina'],r['ordinal']) for r in second if r['celda']=='OpenAlex-Historico-modelling']
if len(paired_rows)!=123 or paired_rows!=paired_rows_b:errors.append('lecturas OpenAlex históricas no conservan 123 pares y sus dos localizadores')
case49=next((r for r in second if r['celda']=='Crossref-05' and r['ordinal']=='49'),None)
if not case49 or case49['etiqueta_original']!='DUDOSO_TITULO' or case49['propuesta_segunda_lectura']!='DUDOSO_TITULO':errors.append('Crossref-05 #49 debe preservar D original y propuesta D')
# Two no-case cells count toward coverage, never as read rows or artificial zeros.
oa01=read(D/'openalex-01.csv');oa04=read(D/'openalex-04.csv')
if len(oa01)!=2 or any(x['clasificacion']!='AJENO_TITULO' for x in oa01) or any(int(x['ordinal'])%10==0 or x['clasificacion']=='DUDOSO_TITULO' for x in oa01):errors.append('OpenAlex-01 ya no es 2 A sin casos aplicables')
if oa04:errors.append('OpenAlex-04 debe conservar cero filas reales')
if any(r['celda'] in {'OpenAlex-01','OpenAlex-04'} for r in second):errors.append('celdas sin casos se mezclaron al registro')
# Separate, deterministic title-stop sensitivity; full-text evidence never increases the title numerator.
sensitivity_path=R/'sensibilidad-parada-crossref03-p2.csv'
try:
 expected_sensitivity,_=render_sensibilidad()
 actual_sensitivity=sensitivity_path.read_text(encoding='utf-8')
 if actual_sensitivity!=expected_sensitivity:errors.append('propuesta de sensibilidad Crossref-03 p2 difiere de filas/criterios fijados')
 sensitivity_rows=read(sensitivity_path)
 if len(sensitivity_rows)!=17:errors.append(f'sensibilidad debe listar 17 decisiones afectadas, halladas {len(sensitivity_rows)}')
 if sum(r['etiqueta_titular_original']=='PERTINENTE_TITULO' and r['propuesta_titular']=='PERTINENTE_TITULO' for r in sensitivity_rows)!=7:errors.append('sensibilidad no conserva siete P titulares originales')
 if sum(r['etiqueta_titular_original']=='DUDOSO_TITULO' and r['propuesta_titular']=='PERTINENTE_TITULO' for r in sensitivity_rows)!=10:errors.append('sensibilidad no conserva diez candidatas D→P')
 if any(r['texto_completo_suma_al_numerador_titular']!='no' for r in sensitivity_rows):errors.append('evidencia de texto completo se sumó al numerador titular')
except (OSError,ValueError) as exc:errors.append(f'no se pudo reproducir sensibilidad Crossref-03 p2: {exc}')
# Homogeneous title-only re-screen of all 100 saved p2 records, independent of full-text evidence.
try:
 expected_dictamen,old_counts,new_counts=render_dictamen()
 dictamen_path=R/'dictamen-titular-crossref03-p2.csv'
 actual_dictamen=dictamen_path.read_text(encoding='utf-8')
 if actual_dictamen!=expected_dictamen:errors.append('dictamen homogéneo titular p2 no coincide con fuente/rúbrica fijada')
 dictamen_rows=read(dictamen_path)
 ordinals=[int(r['ordinal']) for r in dictamen_rows]
 if len(dictamen_rows)!=100 or set(ordinals)!=set(range(101,201)) or len(set(ordinals))!=100:errors.append('dictamen titular no conserva 100 ordinales exactos de p2')
 if (old_counts,new_counts)!=(
  {'PERTINENTE_TITULO':7,'DUDOSO_TITULO':83,'AJENO_TITULO':10},
  {'P':11,'D':44,'A':45}):errors.append('recuentos de origen/dictamen homogéneo no son 7/83/10 y 11/44/45')
 if sum(r['dictamen_titular']=='PERTINENTE_TITULO' for r in dictamen_rows)!=11:errors.append('numerador titular homogéneo no es 11/100')
 if any(r['texto_completo_usado']!='no' for r in dictamen_rows):errors.append('matriz homogénea utilizó evidencia de texto completo')
 if any(r['estado']!='DICTAMEN_UNIFORME_NO_ADJUDICADO' for r in dictamen_rows):errors.append('matriz homogénea se marcó como adjudicación formal')
except (OSError,ValueError) as exc:errors.append(f'no se pudo reproducir dictamen homogéneo Crossref-03 p2: {exc}')
# Crossref-03 retains the historical stop: p1 P=20; p2 P=7, while ten D→P proposals make 17/100.
cr03_p2=next((x for x in page_audit if x['estado']=='borrador #240' and x['proveedor']=='Crossref' and x['consulta_literal']=='\"agent\" \"organizational ontology\"' and x['pagina']=='2'),None)
cr03_p2_new_p=sum(r['celda']=='Crossref-03' and r['pagina']=='2' and r['etiqueta_original']=='DUDOSO_TITULO' and r['propuesta_segunda_lectura']=='PERTINENTE_TITULO' for r in second)
if not cr03_p2 or int(cr03_p2['P_fuente'])!=7 or cr03_p2_new_p!=10 or int(cr03_p2['P_fuente'])+cr03_p2_new_p!=17:errors.append('sensibilidad Crossref-03 p2 no queda 7 original/17 propuesta')

if errors:
 print('ERRORES:\n- '+'\n- '.join(errors));sys.exit(1)
print(f'VERIFICADO: 22 celdas; 2241 filas (1341 borrador + 900 main); P/D/A={sum(int(x["P"]) for x in matrix)}/{sum(int(x["D"]) for x in matrix)}/{sum(int(x["A"]) for x in matrix)}; deltas por página 0; propuestas secundarias no finales=1131 en 20 celdas + 2 sin casos aplicables (22/22 cubiertas); Crossref-03 p2 conserva parada histórica P=7/100 frente a 17/100 propuesto (no adjudicado); sensibilidad previa 17 decisiones; dictamen homogéneo titular 11/100 no formal; D∪muestra ordinal 10 y ordinales únicos verificados; 1915 claves (no obras); sin sobrelecturas/400.')
