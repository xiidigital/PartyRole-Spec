from pathlib import Path
import csv,json,hashlib,re
root=Path(__file__).resolve().parents[4]
out=Path(__file__).resolve().parent
src=out/'fuente-cruce-a4.csv'
reduction=out/'cruce-ampliado-1467.csv'
raw=src.read_bytes(); source_sha=hashlib.sha256(raw).hexdigest()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc'
candidate_ids='''W138903136 W1442901385 W1450349120 W1483390608 W1483696355 W1491346139 W1492932702 W1527441383 W1528877720 W1575951608 W1591008825 W1602036692 W179473293 W179644694 W1802224448 W1890627285 W1966018767 W196995118 W1977397809 W1981364207 W198268239 W1990270039 W199211904 W1992203727 W2018506819 W2019613827 W2019818855 W2020994149 W2025926965 W2036063573 W2040232584 W2041237366 W2041325404 W2042063428 W2046385309 W205117150 W2057715071 W2062421057 W2072556822 W2078788730 W2082310090 W2090252184 W2092533205 W2094537110 W2095081574 W2104589278 W2130771497 W2134606428 W2144686384 W2147241500 W2151636505 W2155481155 W2155869075 W2161275414 W2171601405 W2182197693 W2252909801 W2333310372 W2338242991 W2402249027 W2406676673 W2464251954 W2508474423 W2523970947 W2548666829 W2552935045 W2555714974 W2577367772 W2618893265 W2735165934 W2746567383 W2771275317 W2771870966 W2792053886 W2883468423 W2883853682 W2887311268 W2887843368 W2899105937 W2900166232 W2998715222 W3004736792 W3081814696 W3115246591 W3150570724 W3196590837 W4214933269 W4230066986 W4241356014 W4285255834 W4288038967 W4288040118 W4292805535 W4306290508 W4309648030 W4312091783 W4315851356 W4327798551 W4381432562 W4384405723 W4386809973 W4387319252 W4387776124 W4389238056 W4391898363 W4391951280 W4391957742 W4394769426 W4399295847 W4401702876 W4411095839 W4414843636 W4415012903 W631651997 W7092188225 W7117150036 W7117307878 W7128537679 W7134229113 W7143420464 W7146945997 W7147140136 W7147657184 W7148732515 W7148801524 W7151959846 W7152546781 W7157077791 W7160382256 W7163068672 W7165056706 W7165057550 W7166551830 W7202421567 W7203686538 W7204453864 W7211929928 W7217895781 W7220161574 W7239508244 W7239533135 W7239600163 W7239611147 W794580144 W93579860'''.split()
assert len(candidate_ids)==len(set(candidate_ids))==145
rows=[]
with src.open(encoding='utf-8-sig',newline='') as f:
    reader=csv.DictReader(f)
    for r in reader:
        rows.append((reader.line_num,r))
assert len(rows)==1467
reduced={r['citing_openalex_id']:r for r in csv.DictReader(reduction.open(encoding='utf-8-sig',newline=''))}
assert set(reduced)=={r['citing_openalex_id'] for _,r in rows}
for _,r in rows:r.update(reduced[r['citing_openalex_id']])
byid={r['citing_openalex_id']: (line,r) for line,r in rows}
assert len(byid)==1467
historic=[r for _,r in rows if r['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA']
new=[r for _,r in rows if r['categoria_corte']=='NUEVA_SIN_COINCIDENCIA_EXACTA']
assert len(historic)==136 and len(new)==1331
extra=[(line,r) for line,r in rows if r['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA' and r['coincide_R1_R5']=='no']
assert len(extra)==14
signals=re.compile(r'\b(agent\w*|multi-agent|multiagent\w*|role\w*|party|parties|actor\w*|identit\w*|ontolog\w*|organiz\w*|organisation\w*|social|stakeholder\w*|participant\w*|participat\w*|relational|relation\w*|relationship\w*|collaborat\w*|cooperat\w*|negotiat\w*|contract\w*|governance|context\w*|swarm\w*|service composition|human-centred|human-centered|access control|modeling|modelling|conceptual|semantic\w*|knowledge graph|knowledge-based|\bBDI\b)\b',re.I)
result=[]
for line,r in rows:
    id=r['citing_openalex_id']; iscand=id in set(candidate_ids)
    if r['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA':
        decision='HISTORICA_PRESERVADA'
        reason='Coincidencia exacta ya presente en el cruce ampliado; no emitir una decisión nueva ni sustituir la disposición previa.'
    elif not iscand:
        decision='P_PENDIENTE'
        reason='No forma parte de las 145 propuestas recibidas; conservar sin cribado en este lote.'
    elif signals.search(r['citing_title']):
        decision='P_PENDIENTE'
        reason='El título conserva una posible señal de agente, rol, ontología, actor, organización, relación o modelado; R6 no trae resumen. No se excluye por palabras clave ni se infiere mecanismo.'
    else:
        decision='E1_ETAPA1_PROPUESTA'
        reason='El título exacto nombra un objeto de dominio/algoritmo sin señal explícita de identidad, participación, rol, actor, agente, relación u organización. Decisión limitada al título; R6 no incluye resumen ni texto, así que no se presenta como lectura de contenido.'
    result.append({'linea_fisica_cruce':line,'id_openalex':id,'doi':r['citing_doi'],'titulo':r['citing_title'],'anio':r['citing_publication_year'],'categoria_cruce':r['categoria_corte'],'decision_propuesta':decision,'incluido_en_145_propuestas':'sí' if iscand else 'no','coincide_R1_R5':r['coincide_R1_R5'],'coincide_piloto326':r['coincide_piloto326'],'coincide_907':r['coincide_907'],'coincide_364':r['coincide_364'],'coincide_E05_2241':r['coincide_E05_2241'],'decision_previa':r['decisiones_previas'],'referencias_fuente':r['referencias_fuente'],'nivel_evidencia':'título exacto capturado; sin abstract_inverted_index','motivo':reason})
fields=list(result[0])
with (out/'cribado-1467.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(result)
fields2=['linea_fisica_cruce','id_openalex','doi','titulo','categoria_cruce','coincide_R1_R5','incluido_en_145_propuestas','decision_previa','referencias_fuente','disposicion']
with (out/'coincidencias-adicionales-14.csv').open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields2,lineterminator='\n')
 w.writeheader()
 for line,r in extra:
  w.writerow({'linea_fisica_cruce':line,'id_openalex':r['citing_openalex_id'],'doi':r['citing_doi'],'titulo':r['citing_title'],'categoria_cruce':r['categoria_corte'],'coincide_R1_R5':r['coincide_R1_R5'],'incluido_en_145_propuestas':'sí' if r['citing_openalex_id'] in set(candidate_ids) else 'no','decision_previa':r['decisiones_previas'],'referencias_fuente':r['referencias_fuente'],'disposicion':'Se conserva el estado previo; la coincidencia ampliada no suma una nueva decisión.'})
counts={}
for r in result:counts[r['decision_propuesta']]=counts.get(r['decision_propuesta'],0)+1
candidate_counts={}
for r in result:
 if r['incluido_en_145_propuestas']=='sí':candidate_counts[r['decision_propuesta']]=candidate_counts.get(r['decision_propuesta'],0)+1
summary={'source_sha256':source_sha,'source_blob_git_oid':'a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc','source_rows':1467,'historical_exact_matches':136,'new_exact_ids':1331,'additional_matches_beyond_R1_R5':14,'proposed_title_candidates':145,'candidate_decisions':candidate_counts,'all_cut_decisions':counts,'overlap_additional_matches_with_145':sum(r['citing_openalex_id'] in set(candidate_ids) for _,r in extra),'limits':['R6 capture contains title, author, year, DOI and OpenAlex ID but no abstract_inverted_index or full text.','E1 proposals use only an exact captured title and do not claim text/abstract reading.','Candidate titles with explicit structural signals remain P; this is not a thematic search or citation-based eligibility inference.','The 136 historic matches are not added to the 1,331 new identities; exact ID is the join key.','The source cursor chain has the ten previously documented continuity gaps; this pass does not repair them.']}
(out/'saldo.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
