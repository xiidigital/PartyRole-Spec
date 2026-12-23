#!/usr/bin/env python3
"""Verificación offline de decisiones manuales de título R6; sin red."""
from pathlib import Path
import csv,copy,hashlib,json
ROOT=Path(__file__).resolve().parent
EXPECTED_INITIAL_E1=76
EXPECTED_REVISED_E1=51
W720='W7204453864'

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
    assert 'formal graph/metamodel may encode reusable roles or participation' in reviews_byid[W720]['motivo_revision']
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
    return {'filas':1467,'historicas':136,'nuevas':1331,'candidatas_originales':145,'E1_originales_revisadas':76,'E1_revisadas':51,'P_candidatas_finales':94,'P_total':1280,'W7204453864':'P_PENDIENTE','negativos':[]}

def main():
    raw=(ROOT/'fuente-cruce-a4.csv').read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc'
    source=physical_rows(ROOT/'fuente-cruce-a4.csv');expanded=physical_rows(ROOT/'cruce-ampliado-1467.csv')
    rows=read(ROOT/'cribado-1467.csv');initial=read(ROOT/'propuestas-iniciales-145.csv');reviews=read(ROOT/'revision-titular-76.csv')
    res=valid(rows,source,[x for _,x in expanded],initial,reviews);neg=[]
    def must_fail(label,rr=rows,ii=initial,vv=reviews,ss=source,ee=[x for _,x in expanded]):
        try:valid(rr,ss,ee,ii,vv)
        except (AssertionError,KeyError,StopIteration):neg.append(label)
        else:raise AssertionError('aceptó control negativo: '+label)
    x=copy.deepcopy(rows);x[0]['id_openalex']='W0000000000';must_fail('sustitución de ID',rr=x)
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
