#!/usr/bin/env python3
"""Verificación offline de decisiones manuales de título R6; sin red."""
from pathlib import Path
import csv,copy,hashlib,json
ROOT=Path(__file__).resolve().parent
EXPECTED_INITIAL_E1=76
EXPECTED_REVISED_E1=51
W720='W7204453864'
EXPECTED_CANDIDATES=set('''W138903136 W1442901385 W1450349120 W1483390608 W1483696355 W1491346139 W1492932702 W1527441383 W1528877720 W1575951608 W1591008825 W1602036692 W179473293 W179644694 W1802224448 W1890627285 W1966018767 W196995118 W1977397809 W1981364207 W198268239 W1990270039 W199211904 W1992203727 W2018506819 W2019613827 W2019818855 W2020994149 W2025926965 W2036063573 W2040232584 W2041237366 W2041325404 W2042063428 W2046385309 W205117150 W2057715071 W2062421057 W2072556822 W2078788730 W2082310090 W2090252184 W2092533205 W2094537110 W2095081574 W2104589278 W2130771497 W2134606428 W2144686384 W2147241500 W2151636505 W2155481155 W2155869075 W2161275414 W2171601405 W2182197693 W2252909801 W2333310372 W2338242991 W2402249027 W2406676673 W2464251954 W2508474423 W2523970947 W2548666829 W2552935045 W2555714974 W2577367772 W2618893265 W2735165934 W2746567383 W2771275317 W2771870966 W2792053886 W2883468423 W2883853682 W2887311268 W2887843368 W2899105937 W2900166232 W2998715222 W3004736792 W3081814696 W3115246591 W3150570724 W3196590837 W4214933269 W4230066986 W4241356014 W4285255834 W4288038967 W4288040118 W4292805535 W4306290508 W4309648030 W4312091783 W4315851356 W4327798551 W4381432562 W4384405723 W4386809973 W4387319252 W4387776124 W4389238056 W4391898363 W4391951280 W4391957742 W4394769426 W4399295847 W4401702876 W4411095839 W4414843636 W4415012903 W631651997 W7092188225 W7117150036 W7117307878 W7128537679 W7134229113 W7143420464 W7146945997 W7147140136 W7147657184 W7148732515 W7148801524 W7151959846 W7152546781 W7157077791 W7160382256 W7163068672 W7165056706 W7165057550 W7166551830 W7202421567 W7203686538 W7204453864 W7211929928 W7217895781 W7220161574 W7239508244 W7239533135 W7239600163 W7239611147 W794580144 W93579860'''.split())

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def physical_rows(path):
    out=[]
    with path.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.DictReader(f)
        for row in rd:out.append((rd.line_num,row))
    return out

def valid(result,source,expanded,initial,reviews):
    assert len(result)==len(source)==len(expanded)==1467
    bysrc={r['citing_openalex_id']:(line,r) for line,r in source}
    byexp={r['citing_openalex_id']:r for r in expanded}
    assert len(bysrc)==len(byexp)==1467
    assert len({r['id_openalex'] for r in result})==1467
    assert {r['id_openalex'] for r in result}==set(bysrc)==set(byexp)
    initial_byid={r['id_openalex']:r for r in initial}
    assert len(initial)==145 and len(initial_byid)==145
    assert set(initial_byid)==EXPECTED_CANDIDATES
    assert sum(r['decision_inicial']=='E1_ETAPA1_PROPUESTA' for r in initial)==EXPECTED_INITIAL_E1
    assert sum(r['decision_inicial']=='P_PENDIENTE' for r in initial)==69
    reviews_byid={r['id_openalex']:r for r in reviews}
    initial_e1={r['id_openalex'] for r in initial if r['decision_inicial']=='E1_ETAPA1_PROPUESTA'}
    assert len(reviews)==EXPECTED_INITIAL_E1 and len(reviews_byid)==EXPECTED_INITIAL_E1
    assert set(reviews_byid)==initial_e1
    for ident,prior in initial_byid.items():
        line,raw=bysrc[ident]
        assert prior['linea_fisica_cruce']==str(line)
        assert prior['doi']==raw['citing_doi'] and prior['titulo']==raw['citing_title']
    for ident,rev in reviews_byid.items():
        line,raw=bysrc[ident];prior=initial_byid[ident]
        assert rev['linea_fisica_cruce']==prior['linea_fisica_cruce']==str(line)
        assert rev['doi']==prior['doi']==raw['citing_doi'] and rev['titulo']==prior['titulo']==raw['citing_title']
        assert rev['decision_revisada'] in ('E1_ETAPA1_PROPUESTA','P_PENDIENTE')
        assert rev['motivo_revision'].strip()
        if rev['decision_revisada']=='E1_ETAPA1_PROPUESTA':
            assert rev['objeto_fuera_de_alcance'].strip()
            assert 'El título identifica como objeto' in rev['motivo_revision']
        else:
            assert not rev['objeto_fuera_de_alcance']
    for row in result:
        ident=row['id_openalex'];line,raw=bysrc[ident];full=byexp[ident];prior=initial_byid.get(ident);rev=reviews_byid.get(ident)
        assert row['linea_fisica_cruce']==str(line)
        assert row['doi']==raw['citing_doi'] and row['titulo']==raw['citing_title'] and row['anio']==raw['citing_publication_year']
        assert row['categoria_cruce']==full['categoria_corte'] and row['decision_previa']==full['decisiones_previas']
        assert row['incluido_en_145_propuestas']==('sí' if prior else 'no')
        if full['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA':
            expected='HISTORICA_PRESERVADA'
        elif not prior:
            expected='P_PENDIENTE'
        elif rev:
            expected=rev['decision_revisada']
        else:
            expected='P_PENDIENTE'
        assert row['decision_propuesta']==expected
        if rev:assert row['motivo']==rev['motivo_revision']
    # Exact contested record: do not trust tokens or regex; keep the whole title P.
    contested=next(r for r in result if r['id_openalex']==W720)
    assert contested['doi']=='https://doi.org/10.5281/zenodo.21599370'
    assert contested['decision_propuesta']=='P_PENDIENTE'
    assert all(term in contested['titulo'] for term in ('Knowledge-Graph','SHACL','Metamodell'))
    assert 'La estructura formal podría codificar roles reutilizables o participación' in reviews_byid[W720]['motivo_revision']
    hist=[r for r in result if r['categoria_cruce']!='NUEVA_SIN_COINCIDENCIA_EXACTA']
    new=[r for r in result if r['categoria_cruce']=='NUEVA_SIN_COINCIDENCIA_EXACTA']
    assert len(hist)==136 and len(new)==1331
    assert sum(r['coincide_R1_R5']=='no' for r in hist)==14
    assert sum(r['decision_propuesta']=='E1_ETAPA1_PROPUESTA' for r in result)==EXPECTED_REVISED_E1
    assert sum(r['decision_propuesta']=='P_PENDIENTE' for r in result)==1280
    assert sum(r['incluido_en_145_propuestas']=='sí' and r['decision_propuesta']=='E1_ETAPA1_PROPUESTA' for r in result)==EXPECTED_REVISED_E1
    assert sum(r['incluido_en_145_propuestas']=='sí' and r['decision_propuesta']=='P_PENDIENTE' for r in result)==94
    extras=read(ROOT/'coincidencias-adicionales-14.csv')
    expected={r['id_openalex'] for r in hist if r['coincide_R1_R5']=='no'}
    assert {r['id_openalex'] for r in extras}==expected and len(extras)==14
    assert all(r['disposicion'].startswith('Se conserva') for r in extras)
    return {'filas':1467,'historicas':136,'nuevas':1331,'candidatas_originales':145,'E1_originales_revisadas':76,'E1_revisadas':51,'E1_revisadas_P':25,'P_candidatas_finales':94,'P_total':1280,'W7204453864':'P_PENDIENTE','negativos':[]}

def main():
    raw=(ROOT/'fuente-cruce-a4.csv').read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc'
    source=physical_rows(ROOT/'fuente-cruce-a4.csv');expanded=physical_rows(ROOT/'cruce-ampliado-1467.csv')
    rows=read(ROOT/'cribado-1467.csv');initial=read(ROOT/'propuestas-iniciales-145.csv');reviews=read(ROOT/'revision-titular-76.csv')
    res=valid(rows,source,[x for _,x in expanded],initial,reviews);neg=[]
    summary=json.loads((ROOT/'saldo.json').read_text(encoding='utf-8'))
    assert summary['reviewed_candidates_retained_P']==25
    assert summary['initial_candidates_P']==69 and summary['candidate_final_P']==94
    bad=copy.deepcopy(summary);bad['reviewed_candidates_retained_P']=94
    try:assert bad['reviewed_candidates_retained_P']==sum(r['decision_revisada']=='P_PENDIENTE' for r in reviews)
    except AssertionError:neg.append('saldo: 94 P candidatas totales no se confunden con las 25 revisiones devueltas a P')
    else:raise AssertionError('aceptó control negativo de saldo')
    def must_fail(label,rr=rows,ii=initial,vv=reviews,ss=source,ee=[x for _,x in expanded]):
        try:valid(rr,ss,ee,ii,vv)
        except (AssertionError,KeyError,StopIteration):neg.append(label)
        else:raise AssertionError('aceptó control negativo: '+label)
    x=copy.deepcopy(rows);x[0]['id_openalex']='W0000000000';must_fail('sustitución de ID',rr=x)
    ii=copy.deepcopy(initial);target=next(r for r in ii if r['id_openalex']=='W1491346139');ii.remove(target)
    replacement=copy.deepcopy(target);replacement['id_openalex']='W100123578'
    raw_new=next(r for _,r in source if r['citing_openalex_id']=='W100123578')
    replacement['linea_fisica_cruce']=str(next(line for line,r in source if r['citing_openalex_id']=='W100123578'))
    replacement['doi']=raw_new['citing_doi'];replacement['titulo']=raw_new['citing_title']
    replacement['decision_inicial']='P_PENDIENTE';replacement['motivo_inicial']='Sustitución sintética para control negativo.';ii.append(replacement)
    rr=copy.deepcopy(rows);next(r for r in rr if r['id_openalex']=='W1491346139')['incluido_en_145_propuestas']='no'
    next(r for r in rr if r['id_openalex']=='W100123578')['incluido_en_145_propuestas']='sí'
    must_fail('sustitución de candidata W1491346139 por W100123578',rr=rr,ii=ii)
    x=copy.deepcopy(rows);x.pop();must_fail('omisión de fila',rr=x)
    x=copy.deepcopy(rows);x.append(copy.deepcopy(x[0]));must_fail('duplicación de fila',rr=x)
    x=copy.deepcopy(rows);next(r for r in x if r['id_openalex']=='W2001082261')['decision_propuesta']='E1_ETAPA1_PROPUESTA';must_fail('cambio de categoría histórica',rr=x)
    x=copy.deepcopy(rows);next(r for r in x if r['id_openalex']==W720)['decision_propuesta']='E1_ETAPA1_PROPUESTA';must_fail('W7204453864 promovido desde salida',rr=x)
    x=copy.deepcopy(reviews);next(r for r in x if r['id_openalex']==W720)['decision_revisada']='E1_ETAPA1_PROPUESTA';must_fail('W7204453864 promovido en dictamen fuente',vv=x)
    x=copy.deepcopy(reviews);x.pop();must_fail('omisión de dictamen titular',vv=x)
    x=copy.deepcopy(reviews);x.append(copy.deepcopy(x[0]));must_fail('duplicación de dictamen titular',vv=x)
    x=copy.deepcopy(reviews);next(r for r in x if r['id_openalex']==W720)['id_openalex']='W0000000000';must_fail('sustitución de ID del dictamen',vv=x)
    x=copy.deepcopy(reviews);next(r for r in x if r['id_openalex']==W720)['titulo']='Knowledge Graph SHACL Metamodell';must_fail('alteración de título compuesto/SHACL/Metamodell',vv=x)
    x=copy.deepcopy(rows);next(r for r in x if r['id_openalex']=='W1450349120')['decision_propuesta']='E1_ETAPA1_PROPUESTA';must_fail('P de sistema distribuido promovido sin dictamen E1',rr=x)
    x=copy.deepcopy(reviews);next(r for r in x if r['decision_revisada']=='E1_ETAPA1_PROPUESTA')['objeto_fuera_de_alcance']='';must_fail('E1 sin objeto ajeno específico',vv=x)
    res['negativos']=neg;print(json.dumps(res,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
