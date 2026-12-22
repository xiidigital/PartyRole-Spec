#!/usr/bin/env python3
"""Cruza los supervivientes E-05 con evidencia CSV local por identidad exacta.

No adjudica inclusión por título ni colapsa apariciones. Genera un registro
único por grupo exacto y una bitácora separada de cada fila de evidencia.
"""
from __future__ import annotations
import csv, hashlib, json, re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
import generar_y_verificar as g

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
IDKEY={'id','id_openalex','openalex_id','citing_openalex_id','citing_id','id_proveedor','indice_id','id_indice','citante_id','seed_id'}
DOIKEY={'doi','doi_normalizado','doi_confirmado_en_registro','doi_openalex_actual','doi_registrado','doi_r5','doi_reportado','doi_si_consta','doi_exportacion_previa'}
TITLEKEY={'titulo','title','titulo_exacto','titulo_registro','display_name'}
AUTHORKEY={'autor_inicial','author_initial','first_author','primer_autor','autor_inicial_registrado','autor_inicial_registro','primer_autor_exportacion_previa'}
YEARKEY={'anio','year','publication_year','anio_registrado','anio_r5','anio_registro'}
QFIELDS=['grupo_identidad_exacta','id_proveedor','doi','titulo','anio','autor_inicial','apariciones','claves_fila_y_localizador','estados_e05','decision_reconciliada','motivo_reconciliacion','evidencia_decision','estado_cola','proxima_accion','evidencias_exactas']
EFIELDS=['grupo_identidad_exacta','clave_representante','archivo_evidencia','fila_csv','metodo_coincidencia','id_evidencia','doi_evidencia','titulo_evidencia','campos_estado','campos_localizador']
BIBFIELDS=['archivo_corte','fila_corte','origen','destino_titulo','destino_id_o_doi','metodo','localizador_bibliografico','localizador_cuerpo','clave_e05','estado_e05','estado_piloto','alcance']

def normid(x): return str(x or '').strip().rstrip('/').rsplit('/',1)[-1].casefold()
def normdoi(x): return re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)','',str(x or '').strip(),flags=re.I).casefold()
def normtext(x):
 s=unicodedata.normalize('NFKD',str(x or ''));s=''.join(c for c in s if not unicodedata.combining(c)).casefold();return ' '.join(re.findall(r'[a-z0-9]+',s))
def get(r, keys):
 for k,v in r.items():
  if k and k.casefold() in keys and v not in ('',None): return str(v)
 return ''
def method(a,b):
 ai,bi=normid(get(a,IDKEY)),normid(get(b,IDKEY))
 if ai.startswith('w') and ai==bi:return 'ID'
 ad,bd=normdoi(get(a,DOIKEY)),normdoi(get(b,DOIKEY))
 if ad and ad==bd:return 'DOI'
 at,bt=normtext(get(a,TITLEKEY)),normtext(get(b,TITLEKEY));aa,ba=normtext(get(a,AUTHORKEY)),normtext(get(b,AUTHORKEY));ay,by=get(a,YEARKEY).strip(),get(b,YEARKEY).strip()
 if at and at==bt and aa==ba and ay and ay==by and (not ad or not bd or ad==bd):return 'TITULO_AUTOR_ANIO'
 return ''
def read_csv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def read_csv_with_physical_starts(path):
 # DictReader.line_num counts physical lines, including embedded newlines in
 # quoted fields. All scanned repository CSVs have no blank physical records;
 # assert this invariant separately below so start=end-of-prior-record+1 is exact.
 with path.open(encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f)
  _=reader.fieldnames
  prior_end=reader.line_num
  for row in reader:
   start_line=prior_end+1
   prior_end=reader.line_num
   yield start_line,row

def verify_physical_line_reader():
 # The first record spans physical lines 2-3; the second starts at line 4.
 sample='id,title\nSRC-001,\"Farewell to the\nParty Model?\"\nSRC-002,Other\n'
 reader=csv.DictReader(sample.splitlines(keepends=True))
 _=reader.fieldnames; prior_end=reader.line_num; starts=[]
 for row in reader:
  starts.append(prior_end+1); prior_end=reader.line_num
 assert starts==[2,4] and starts!=[2,3], starts
 # A blank physical record is absent from all repository CSVs scanned by build;
 # when one appears, fail rather than publish an imprecise physical locator.
 assert not any(not line.strip() for p in sorted(set(ROOT.glob('registro-investigacion/**/*.csv'))|set(ROOT.glob('02-bibliografia/**/*.csv'))) for line in p.read_text(encoding='utf-8-sig').splitlines()), 'CSV con línea física vacía: la regla de localizador requiere adaptar el lector'

def save(path, rows, fields):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)

def build():
 verify_physical_line_reader()
 source=read_csv(OUT/'adjudicacion-segunda-lectura.csv')
 survivors=[r for r in source if r['decision_segunda_lectura']!='E1_FINAL_TITULO']
 groups=defaultdict(list)
 for r in survivors:groups[r['grupo_identidad_exacta']].append(r)
 files=sorted(set(ROOT.glob('registro-investigacion/**/*.csv'))|set(ROOT.glob('02-bibliografia/**/*.csv')))
 DERIVED=OUT.parent/'resumenes-json-exactos-e05-20261222'
 files=[p for p in files if p.resolve()!= (OUT/'adjudicacion-segunda-lectura.csv').resolve() and p.resolve()!= (OUT.parent/'e05-relaciones-pendientes-20261219/registro-segunda-lectura.csv').resolve() and OUT not in p.parents and DERIVED not in p.parents]
 evidence=[]
 raw=[]
 for p in files:
  try: rows=read_csv(p)
  except (UnicodeDecodeError,csv.Error):continue
  for n,e in read_csv_with_physical_starts(p):
   if any(e.values()):raw.append((p,n,e))
 # Index all versioned CSV rows once. Following only exact ID/DOI/title keys
 # permits transitive joins through a metadata row that preserves both IDs.
 id_index=defaultdict(set);doi_index=defaultdict(set);title_index=defaultdict(set)
 for j,(p,n,e) in enumerate(raw):
  eid=normid(get(e,IDKEY));ed=normdoi(get(e,DOIKEY))
  if eid.startswith('w'):id_index[eid].add(j)
  if ed:doi_index[ed].add(j)
  et=normtext(get(e,TITLEKEY));ea=normtext(get(e,AUTHORKEY));ey=get(e,YEARKEY).strip()
  if et and ea and ey:title_index[(et,ea,ey)].add(j)
 for gid,occ in groups.items():
  rep=occ[0]; seen=set(); frontier=[]
  rid=normid(get(rep,IDKEY));rd=normdoi(get(rep,DOIKEY));rt=normtext(get(rep,TITLEKEY));ra=normtext(get(rep,AUTHORKEY));ry=get(rep,YEARKEY).strip()
  candidates=set()
  if rid.startswith('w'):candidates.update(id_index.get(rid,()))
  if rd:candidates.update(doi_index.get(rd,()))
  if rt and ra and ry:candidates.update(title_index.get((rt,ra,ry),()))
  for j in sorted(candidates):
   m=method(rep,raw[j][2])
   if m:frontier.append((j,m,'DIRECTO'))
  while frontier:
   j,m,depth=frontier.pop()
   if j in seen:continue
   seen.add(j);p,n,e=raw[j]
   evidence.append({'grupo_identidad_exacta':gid,'clave_representante':rep['clave_fila'],'archivo_evidencia':p.relative_to(ROOT).as_posix(),'fila_csv':str(n),'metodo_coincidencia':m if depth=='DIRECTO' else m+'_POR_ALIAS_EXACTO','id_evidencia':get(e,IDKEY),'doi_evidencia':get(e,DOIKEY),'titulo_evidencia':get(e,TITLEKEY),'campos_estado':' | '.join(f'{k}={v}' for k,v in e.items() if k and any(z in k.casefold() for z in ('decision','dictamen','estado','status','cribado','disposicion','elegib','etapa1','etapa2','pendiente')) and v),'campos_localizador':' | '.join(f'{k}={v}' for k,v in e.items() if k and any(z in k.casefold() for z in ('pagina','page','locator','localizador','clave_fila','fila_origen','source_row')) and v)})
   eid=normid(get(e,IDKEY));ed=normdoi(get(e,DOIKEY));et=normtext(get(e,TITLEKEY));ea=normtext(get(e,AUTHORKEY));ey=get(e,YEARKEY).strip()
   nxt=set()
   if eid.startswith('w'):nxt.update(id_index.get(eid,()))
   if ed:nxt.update(doi_index.get(ed,()))
   if et and ea and ey:nxt.update(title_index.get((et,ea,ey),()))
   for k in sorted(nxt-seen):
    mm=method(e,raw[k][2])
    if mm:frontier.append((k,mm,'ALIAS'))
 evid_by=defaultdict(list)
 for e in evidence:evid_by[e['grupo_identidad_exacta']].append(e)
 queue=[]
 for gid, occ in sorted(groups.items()):
  rep=occ[0]; states=Counter(x['decision_segunda_lectura'] for x in occ);hits=evid_by[gid]
  pilot=[x for x in hits if x['archivo_evidencia']=='registro-investigacion/piloto.csv']
  if normid(rep.get('id_proveedor',''))=='w4405883415':
   reconciled='E1_TEXTO_EXISTENTE'; why='El texto completo estudia concepciones/expectativas institucionales de rol de la UE, no asignaciones técnicas; los autores dejan el ejercicio como cuestión futura. Se excluye por objeto y ausencia de mecanismo transferible, no por «rol» ni por disciplina.'; cite='02-bibliografia/SRC-0178.md: lectura dirigida pp. 6–10 y 16–20; alcance PartyRole. DOI 10.1177/13540661241304533; versión publicada, SHA-256 265d2b50da3675d6e30d43597f55db8effe6582f69a5837bbe8fe5bb34476994.'; actionable='E1_TEXTO_EXISTENTE'; nxt='Conservar la exclusión aditiva y el texto fuente; no alterar la propuesta E-05 histórica ni el estado E-08.'
  elif normid(rep.get('id_proveedor',''))=='w4405824083':
   reconciled='E1_TEXTO_EXISTENTE'; why='El registro versionado del examen de texto completo identifica diseño, estereotipos e identidades/expectativas socioculturales y afirma que no formula asignación Party–Role ni mecanismo transferible. Se excluye por ese objeto explícito y la ausencia del mecanismo, no por género aislado.'; cite='registro-investigacion/replicacion/fase-1-roles/corte-propuesto/fuentes-corte.csv: fila física 9, campos categoria_propuesta/nivel_evidencia_registrado/mecanismo_y_RQ_registrados/limite_de_uso_en_el_corte; disposiciones-E08.json#/fuentes_s0268/10/e08/reason. La copia textual no está en el repositorio.'; actionable='E1_TEXTO_EXISTENTE'; nxt='Conservar como E1 derivada de evidencia textual ya registrada; no ratificar E-08 ni alterar la fila histórica.'
  else:
   reconciled=states.most_common(1)[0][0]; why=''; cite=''
  if pilot:
   # Preserve the exact pilot disposition; it is not a new E-05 promotion.
   states_text=' | '.join(x['campos_estado'] for x in pilot)
   if 'etapa2=I' in states_text:
    actionable='I_EXISTENTE_EN_PILOTO'; reconciled='I_EXISTENTE_EN_PILOTO'; why=states_text; cite='registro-investigacion/piloto.csv, fila '+pilot[0]['fila_csv']
    nxt='Reconciliar el P histórico de esta aparición con la I formal ya existente; no crear una inclusión adicional.'
   elif 'etapa2=A' in states_text:
    actionable='P_A_EXISTENTE_EN_PILOTO'; reconciled='P_A_EXISTENTE_EN_PILOTO'; why=states_text; cite='registro-investigacion/piloto.csv, fila '+pilot[0]['fila_csv']
    nxt='Conservar el acceso pendiente del piloto; no pedir ni inferir disponibilidad documental.'
   else:
    actionable='RECONCILIAR_CON_PILOTO_EXISTENTE'; reconciled='RECONCILIAR_CON_PILOTO_EXISTENTE'; why=states_text; cite='registro-investigacion/piloto.csv, fila '+pilot[0]['fila_csv']
    nxt='Conservar el dictamen exacto del piloto y no añadir una obra duplicada.'
  elif states.get('D_PENDIENTE_TEXTO'):
   actionable='D_INSUFICIENCIA_PENDIENTE'
   nxt='Resolver cuando haya evidencia ya autorizada de nivel textual o dictamen exacto; los títulos generales no bastan.'
  elif states.get('P_REEVALUADO_TITULO') or states.get('P_SIGUE_PENDIENTE'):
   actionable='P_COTEJO_DE_MECANISMO'
   nxt='Verificar mecanismo, transferencia y alcance con evidencia textual disponible; no promover por palabras genéricas del título.'
  else:
   actionable='PENDIENTE'
   nxt='Conciliar la procedencia conservada antes de cualquier dictamen.'
  loc=' || '.join(f"{x['clave_fila']} [{x['proveedor']}:{x['celda']} p{x['pagina']}#{x['ordinal']}]" for x in occ)
  if reconciled=='E1_TEXTO_EXISTENTE': actionable='E1_TEXTO_EXISTENTE'
  queue.append({'grupo_identidad_exacta':gid,'id_proveedor':rep['id_proveedor'],'doi':rep['doi'],'titulo':rep['titulo'],'anio':rep['anio'],'autor_inicial':rep['autor_inicial'],'apariciones':str(len(occ)),'claves_fila_y_localizador':loc,'estados_e05':json.dumps(dict(states),ensure_ascii=False,sort_keys=True),'decision_reconciliada':reconciled,'motivo_reconciliacion':why,'evidencia_decision':cite,'estado_cola':actionable,'proxima_accion':nxt,'evidencias_exactas':str(len(hits))})
 assert len(survivors)==1083 and len(groups)==965
 farewells=[e for e in evidence if e['grupo_identidad_exacta']=='SRC-001' and e['titulo_evidencia']=='Farewell to the Party Model?' and e['archivo_evidencia']=='registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv']
 assert sorted(int(e['fila_csv']) for e in farewells)==[865,1069], farewells
 exact_e1={r['id_proveedor'] for r in queue if r['decision_reconciliada']=='E1_TEXTO_EXISTENTE'}
 assert exact_e1=={'W4405824083','W4405883415'}
 assert all(r['evidencia_decision'] and r['motivo_reconciliacion'] for r in queue if r['decision_reconciliada']=='E1_TEXTO_EXISTENTE')
 assert sum(int(r['apariciones']) for r in queue)==1083
 assert len({r['grupo_identidad_exacta'] for r in queue})==965
 assert all(int(e['fila_csv'])>=2 for e in evidence), 'fila_csv debe incluir la cabecera en la numeración física'
 # Fail closed on identity negatives: conflicting DOI is not a title fallback;
 # changing an ID must remove an ID-only join.
 assert not method({'id_proveedor':'W111','doi':'10.1/a','titulo':'A','autor_inicial':'X','anio':'2020'},{'id':'W222','doi':'10.1/b','title':'A','first_author':'X','year':'2020'})
 assert method({'id_proveedor':'W111','doi':'','titulo':'A','autor_inicial':'X','anio':'2020'},{'id':'W222','doi':'','title':'A','first_author':'X','year':'2020'})=='TITULO_AUTOR_ANIO'
 evidence.sort(key=lambda e:(e['grupo_identidad_exacta'],e['clave_representante'],e['archivo_evidencia'],int(e['fila_csv']),e['metodo_coincidencia'],e['id_evidencia'],e['doi_evidencia']))
 save(OUT/'cola-identidades-exactas.csv',queue,QFIELDS)
 save(OUT/'evidencias-identidad-exacta.csv',evidence,EFIELDS)
 bydoi={normdoi(r['doi']):r for r in queue if normdoi(r['doi'])}
 byid={normid(r['id_proveedor']):r for r in queue if normid(r['id_proveedor']).startswith('w')}
 bib=[]
 inv=ROOT/'registro-investigacion/replicacion/fase-1-roles/salientes-inventario-20261221.csv'
 for n,r in enumerate(read_csv(inv),2):
  candidates=[]
  for v in (r.get('destino_ids','') or '').split(';'):
   k=normid(v)
   if k in byid:candidates.append(('ID',k,byid[k]))
  d=normdoi(r.get('destino_doi',''))
  if d in bydoi:candidates.append(('DOI',d,bydoi[d]))
  if not candidates:continue
  # One evidence row per exact destination identity, preserving whether ID and DOI agree.
  unique={x[2]['grupo_identidad_exacta']:x[2] for x in candidates}
  for gid,target in unique.items():
   methods='+'.join(sorted({m for m,k,x in candidates if x['grupo_identidad_exacta']==gid}))
   pilotrow=next((e for e in evid_by.get(gid,[]) if e['archivo_evidencia']=='registro-investigacion/piloto.csv'),None)
   bib.append({'archivo_corte':'registro-investigacion/replicacion/fase-1-roles/salientes-inventario-20261221.csv','fila_corte':str(n),'origen':r['origen'],'destino_titulo':r['destino_titulo'],'destino_id_o_doi':r['destino_ids'] or r['destino_doi'],'metodo':methods,'localizador_bibliografico':r['localizador_bibliografia'],'localizador_cuerpo':r['localizador_cuerpo'],'clave_e05':target['claves_fila_y_localizador'],'estado_e05':target['estados_e05'],'estado_piloto':pilotrow['campos_estado'] if pilotrow else 'sin cruce exacto con piloto.csv','alcance':r['nota']})
 save(OUT/'coincidencias-bibliograficas-exactas.csv',bib,BIBFIELDS)
 # Reconstruir las filas de destino explícitas de las tres adendas que,
 # junto con el CSV de 13 pares, fijan el corte de 38 aristas de #241.
 refbase='registro-investigacion/replicacion/fase-1-roles/salientes-30i-20261221/'
 refdocs=['adenda-12-pares-documentales.md','adenda-seis-origenes.md','adenda-dos-origenes-finales.md']
 pairs=[]
 for name in refdocs:
  path=ROOT/refbase/name
  for line_no,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
   m=re.search(r'\|\s*`(W\d+)`\s*\|\s*`(W\d+|SRC-[0-9]+)`',line)
   if m:pairs.append((name,line_no,m.group(1),m.group(2),line))
 matches241=[]
 for name,line_no,origin,dest,line in pairs:
  target=byid.get(dest.casefold())
  if not target:continue
  pilotrow=next((e for e in evid_by.get(target['grupo_identidad_exacta'],[]) if e['archivo_evidencia']=='registro-investigacion/piloto.csv'),None)
  matches241.append({'archivo_corte':refbase+name,'fila_corte':str(line_no),'origen':origin,'destino_titulo':target['titulo'],'destino_id_o_doi':dest,'metodo':'ID','localizador_bibliografico':line.strip(),'localizador_cuerpo':'conservar localizador transcrito en la tabla de adenda','clave_e05':target['claves_fila_y_localizador'],'estado_e05':target['estados_e05'],'estado_piloto':pilotrow['campos_estado'] if pilotrow else 'sin cruce exacto con piloto.csv','alcance':'arista exacta ya registrada; no implica bibliografía completa'})
 bib.extend(matches241)
 save(OUT/'coincidencias-bibliograficas-exactas.csv',bib,BIBFIELDS)
 # #241's 38 directed pairs and the four-comparator file are also checked by exact ID/DOI.
 r241=read_csv(ROOT/'registro-investigacion/replicacion/fase-1-roles/salientes-30i-20261221/referencias-dirigidas.csv')
 direct241=sum(1 for r in r241 if normid(r.get('destino_id','')) in byid or normdoi(r.get('destino_doi','')) in bydoi)
 four=read_csv(ROOT/'registro-investigacion/replicacion/fase-1-roles/salientes-cuatro-comparadores-20261221.csv')
 direct4=sum(1 for r in four if normid(r.get('destino_id','')) in byid or normdoi(r.get('destino_doi','')) in bydoi)
 assert len(r241)==13 and direct241==0 and direct4==0
 grupos_con_evidencia=[r for r in queue if int(r['evidencias_exactas'])>0]
 assert len(grupos_con_evidencia)==965
 assert sum(int(r['apariciones']) for r in grupos_con_evidencia)==1083
 summary={'apariciones_supervivientes':len(survivors),'identidades_exactas_unicas':len(groups),'identidades_con_evidencia_csv_exacta':len(grupos_con_evidencia),'apariciones_en_identidades_con_evidencia_csv_exacta':sum(int(r['apariciones']) for r in grupos_con_evidencia),'filas_evidencia_exacta':len(evidence),'estados_por_aparicion':dict(Counter(r['decision_segunda_lectura'] for r in survivors)),'estados_cola_por_identidad':dict(Counter(r['estado_cola'] for r in queue)),'conteos_apariciones_por_estado_cola':dict(Counter({k:sum(int(x['apariciones']) for x in queue if x['estado_cola']==k) for k in sorted({x['estado_cola'] for x in queue})})),'bibliografia':{'inventario_37_filas':37,'coincidencias_destino_exactas':len(bib),'coincidencias_por_id_y_doi':sum('DOI+ID'==r['metodo'] for r in bib),'referencias_dirigidas_241_filas':len(r241),'adendas_pares_241':len(pairs),'pares_241_totales':len(r241)+len(pairs),'cruces_exactos_241_csv':direct241,'cruces_exactos_241_total':len(matches241),'comparadores_cuatro_filas':len(four),'cruces_exactos_comparadores':direct4},'negativos':{'doi_conflictivo_no_fusiona':True,'fallback_titulo_autor_anio_sin_doi':True,'sin_omision_ni_colapso':True},'decisiones_texto_reutilizadas':2,'E1_aditivas_fuera_de_matriz_original':2,'fase_1_cerrada':False}
 (OUT/'resultado-identidad-exacta.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 return summary
if __name__=='__main__': print(json.dumps(build(),ensure_ascii=False,sort_keys=True))
