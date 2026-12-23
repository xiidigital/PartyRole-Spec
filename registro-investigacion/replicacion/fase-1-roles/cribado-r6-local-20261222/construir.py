from pathlib import Path
import csv,json,hashlib
out=Path(__file__).resolve().parent
src=out/'fuente-cruce-a4.csv'; reduction=out/'cruce-ampliado-1467.csv'
initial_path=out/'propuestas-iniciales-145.csv'; review_path=out/'revision-titular-76.csv'
raw=src.read_bytes(); source_sha=hashlib.sha256(raw).hexdigest()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc'
CANDIDATES=set('''W138903136 W1442901385 W1450349120 W1483390608 W1483696355 W1491346139 W1492932702 W1527441383 W1528877720 W1575951608 W1591008825 W1602036692 W179473293 W179644694 W1802224448 W1890627285 W1966018767 W196995118 W1977397809 W1981364207 W198268239 W1990270039 W199211904 W1992203727 W2018506819 W2019613827 W2019818855 W2020994149 W2025926965 W2036063573 W2040232584 W2041237366 W2041325404 W2042063428 W2046385309 W205117150 W2057715071 W2062421057 W2072556822 W2078788730 W2082310090 W2090252184 W2092533205 W2094537110 W2095081574 W2104589278 W2130771497 W2134606428 W2144686384 W2147241500 W2151636505 W2155481155 W2155869075 W2161275414 W2171601405 W2182197693 W2252909801 W2333310372 W2338242991 W2402249027 W2406676673 W2464251954 W2508474423 W2523970947 W2548666829 W2552935045 W2555714974 W2577367772 W2618893265 W2735165934 W2746567383 W2771275317 W2771870966 W2792053886 W2883468423 W2883853682 W2887311268 W2887843368 W2899105937 W2900166232 W2998715222 W3004736792 W3081814696 W3115246591 W3150570724 W3196590837 W4214933269 W4230066986 W4241356014 W4285255834 W4288038967 W4288040118 W4292805535 W4306290508 W4309648030 W4312091783 W4315851356 W4327798551 W4381432562 W4384405723 W4386809973 W4387319252 W4387776124 W4389238056 W4391898363 W4391951280 W4391957742 W4394769426 W4399295847 W4401702876 W4411095839 W4414843636 W4415012903 W631651997 W7092188225 W7117150036 W7117307878 W7128537679 W7134229113 W7143420464 W7146945997 W7147140136 W7147657184 W7148732515 W7148801524 W7151959846 W7152546781 W7157077791 W7160382256 W7163068672 W7165056706 W7165057550 W7166551830 W7202421567 W7203686538 W7204453864 W7211929928 W7217895781 W7220161574 W7239508244 W7239533135 W7239600163 W7239611147 W794580144 W93579860'''.split())
assert len(CANDIDATES)==145

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def physical_rows(path):
    out=[]
    with path.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.DictReader(f)
        for row in rd:out.append((rd.line_num,row))
    return out
source=physical_rows(src); expanded=read(reduction); old=read(initial_path); reviews=read(review_path)
assert len(source)==1467 and len(expanded)==1467 and len(old)==145 and len(reviews)==76
byid={r['citing_openalex_id']:(line,r) for line,r in source}
assert set(byid)=={r['citing_openalex_id'] for r in expanded}
exp_byid={r['citing_openalex_id']:r for r in expanded}
old_byid={r['id_openalex']:r for r in old}
assert set(old_byid)==CANDIDATES
review_byid={r['id_openalex']:r for r in reviews}
assert len(review_byid)==76 and set(review_byid)=={i for i in CANDIDATES if old_byid[i]['decision_inicial']=='E1_ETAPA1_PROPUESTA'}
for ident,prior in old_byid.items():
    line,rawrow=byid[ident]
    assert prior['linea_fisica_cruce']==str(line)
    assert prior['doi']==rawrow['citing_doi'] and prior['titulo']==rawrow['citing_title']
for ident,rev in review_byid.items():
    prior=old_byid[ident]; line,rawrow=byid[ident]
    assert rev['linea_fisica_cruce']==prior['linea_fisica_cruce']==str(line)
    assert rev['doi']==prior['doi']==rawrow['citing_doi'] and rev['titulo']==prior['titulo']==rawrow['citing_title']
    assert rev['decision_revisada'] in ('E1_ETAPA1_PROPUESTA','P_PENDIENTE') and rev['motivo_revision'].strip()
    if rev['decision_revisada']=='E1_ETAPA1_PROPUESTA':assert rev['objeto_fuera_de_alcance'].strip()
    else:assert not rev['objeto_fuera_de_alcance']
result=[]
for line,rawrow in source:
    full=exp_byid[rawrow['citing_openalex_id']];ident=rawrow['citing_openalex_id']; prior=old_byid.get(ident);rev=review_byid.get(ident)
    if full['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA':
        decision='HISTORICA_PRESERVADA';reason='Coincidencia exacta ya presente en el cruce ampliado; no emitir una decisión nueva ni sustituir la disposición previa.'
    elif ident not in CANDIDATES:
        decision='P_PENDIENTE';reason='No forma parte de las 145 propuestas recibidas; conservar sin cribado en este lote.'
    elif rev:
        decision=rev['decision_revisada'];reason=rev['motivo_revision']
    else:
        decision='P_PENDIENTE';reason=prior['motivo_inicial']
    result.append({'linea_fisica_cruce':str(line),'id_openalex':ident,'doi':rawrow['citing_doi'],'titulo':rawrow['citing_title'],'anio':rawrow['citing_publication_year'],'categoria_cruce':full['categoria_corte'],'decision_propuesta':decision,'incluido_en_145_propuestas':'sí' if prior else 'no','coincide_R1_R5':full['coincide_R1_R5'],'coincide_piloto326':full['coincide_piloto326'],'coincide_907':full['coincide_907'],'coincide_364':full['coincide_364'],'coincide_E05_2241':full['coincide_E05_2241'],'decision_previa':full['decisiones_previas'],'referencias_fuente':full['referencias_fuente'],'nivel_evidencia':'título exacto capturado; sin abstract_inverted_index','motivo':reason})
fields=list(result[0])
with (out/'cribado-1467.csv').open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(result)
extra=[(line,r) for line,r in source if exp_byid[r['citing_openalex_id']]['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA' and exp_byid[r['citing_openalex_id']]['coincide_R1_R5']=='no']
with (out/'coincidencias-adicionales-14.csv').open('w',encoding='utf-8',newline='') as f:
    fields2=['linea_fisica_cruce','id_openalex','doi','titulo','categoria_cruce','coincide_R1_R5','incluido_en_145_propuestas','decision_previa','referencias_fuente','disposicion'];w=csv.DictWriter(f,fieldnames=fields2,lineterminator='\n');w.writeheader()
    for line,r in extra:
        x=exp_byid[r['citing_openalex_id']];w.writerow({'linea_fisica_cruce':line,'id_openalex':r['citing_openalex_id'],'doi':r['citing_doi'],'titulo':r['citing_title'],'categoria_cruce':x['categoria_corte'],'coincide_R1_R5':x['coincide_R1_R5'],'incluido_en_145_propuestas':'sí' if r['citing_openalex_id'] in CANDIDATES else 'no','decision_previa':x['decisiones_previas'],'referencias_fuente':x['referencias_fuente'],'disposicion':'Se conserva el estado previo; la coincidencia ampliada no suma una nueva decisión.'})
from collections import Counter
all_counts=Counter(r['decision_propuesta'] for r in result);cand_counts=Counter(r['decision_propuesta'] for r in result if r['incluido_en_145_propuestas']=='sí')
summary={'source_sha256':source_sha,'source_blob_git_oid':'a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc','source_rows':1467,'historical_exact_matches':136,'new_exact_ids':1331,'additional_matches_beyond_R1_R5':14,'initial_candidate_set_preserved':145,'initial_title_E1_proposals_preserved':76,'reviewed_title_candidates':76,'reviewed_E1_proposals':cand_counts['E1_ETAPA1_PROPUESTA'],'reviewed_candidates_retained_P':sum(r['decision_revisada']=='P_PENDIENTE' for r in reviews),'initial_candidates_P':sum(r['decision_inicial']=='P_PENDIENTE' for r in old),'candidate_final_P':cand_counts['P_PENDIENTE'],'all_cut_decisions':dict(all_counts),'overlap_additional_matches_with_145':sum(r['citing_openalex_id'] in CANDIDATES for _,r in extra),'limits':['La captura R6 contiene título, autor, año, DOI e ID OpenAlex, pero no resumen ni texto completo.','Se conservan por separado las 145 candidatas iniciales y sus motivos; las 76 E1 iniciales se revisaron una por una contra el título exacto.','Las E1 finales se apoyan en un objeto fuera de alcance nombrado específicamente en el título; los títulos estructurales o ambiguos permanecen P.','Ninguna expresión regular determina elegibilidad ni genera dictámenes E1.','Las 136 coincidencias históricas no se suman a las 1.331 identidades nuevas; la clave de unión es el ID OpenAlex exacto.','La cadena de cursores conserva las diez discontinuidades ya documentadas; esta pasada no las repara.']}
(out/'saldo.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
