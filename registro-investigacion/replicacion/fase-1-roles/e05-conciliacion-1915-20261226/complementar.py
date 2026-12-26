#!/usr/bin/env python3
"""Adenda de alias comprobados y segunda lectura; conserva el corte primario."""
import argparse,csv,collections,io,json,re,subprocess
from pathlib import Path
from conciliar import FILES,BASE_356,OUTSIDE,parse,blob,doi,wid,build,validate
EXTRAS={
 'fuentes':('02-bibliografia/fuentes.csv','fuentes.csv','52f30cc87319d946ad06ce63b41c419af9c153d0'),
 'cruce364':('registro-investigacion/replicacion/fase-1-roles/cruce-historicos-364-20261222/cruce-364.csv','cruce-364.csv','bea40bd227a787525771af0dda9c517fa8bf1cad'),
 'segunda':('registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/registro-segunda-lectura.csv','segunda-lectura.csv','16ef426f19377fbf5b3ba49949d19d66e4989e52'),
 'r2':('registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl','citing_pairs.jsonl','79875855b25c73aecfe463475dea9e38cecc441e')
}
def read(a,base,path,filename,bh):
    b=(a.insumos/filename).read_bytes() if a.insumos else subprocess.check_output(['git','-C',str(a.raiz),'show',f'{base}:{path}'])
    if blob(b)!=bh:raise ValueError('blob '+filename)
    return b
def norm_query(s):return ' '.join(s.replace('"','').lower().split())
def loc(x):return (x['proveedor'].lower(),norm_query(x['consulta_literal']),x['pagina'],x['ordinal'],x['id_proveedor'])
def main():
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True);g.add_argument('--raiz',type=Path);g.add_argument('--insumos',type=Path);p.add_argument('--salida',type=Path,required=True);a=p.parse_args()
    source={k:parse(read(a,base,path,filename,bh)) for k,(base,path,filename,bh) in FILES.items()}
    z={k:read(a,BASE_356,*x) for k,x in EXTRAS.items()}
    data={k:parse(v) for k,v in z.items() if k!='r2'}
    baseline,u=build(source);validate(baseline,u)
    cs={x['id']:x for x in data['fuentes']};pilot={x['id']:x for x in source['piloto_vigente']}
    prior=collections.defaultdict(set)
    for x in data['cruce364']:
        if x['openalex_id'] in u and doi(x['doi']):prior[doi(x['doi'])].add(x['openalex_id'])
    catid=collections.defaultdict(set)
    for x in data['fuentes']:
        if x['id'] in u and doi(x['doi']):catid[doi(x['doi'])].add(x['id'])
    catdoi=collections.defaultdict(set)
    for x in data['fuentes']:
        if doi(x['doi']):catdoi[doi(x['doi'])].add(x['id'])
    r2=[json.loads(x) for x in z['r2'].decode().splitlines() if x.strip()]
    w300=[x for x in r2 if x.get('citing_work',{}).get('openalex_id')=='W3003391406']
    assert len(w300)==1
    w3=w300[0]['citing_work']; assert w3['publication_year']==2019 and w3['authors']==['Fumiaki Toyoshima'] and w3['landing_page_url'].endswith('Vol-2518/paper-SOLEE6.pdf')
    assert cs['SRC-0012']['url'].endswith('Vol-2518/paper-SOLEE6.pdf') and cs['SRC-0012']['title'].lower()==w3['title'].rstrip('.').lower()
    group157={x['clave_recuperacion'] for x in baseline if not x['clave_universo_candidata'] and x['etiquetas_titulo_historicas']!='AJENO_TITULO'}
    assert len(group157)==157
    joins={loc(x):x for x in data['segunda']}
    assert len(joins)==len(data['segunda'])
    matched_second=[]
    for x in source['cruce']:
        if x['clave_cruce'] not in group157:continue
        y=joins.get(loc(x))
        if not y:continue
        assert y['estado']=='PROPUESTA_NO_FINAL'
        matched_second.append({'clave_cruce':x['clave_cruce'],'proveedor':x['proveedor'],'consulta_literal':x['consulta_literal'],'pagina':x['pagina'],'ordinal':x['ordinal'],'id_proveedor':x['id_proveedor'],'propuesta':y['propuesta_segunda_lectura'],'estado':y['estado'],'localizador_segunda':y['clave_fila'],'referencia':y['referencia_comentario']})
    second=collections.defaultdict(list)
    for x in matched_second:second[x['clave_cruce']].append(x)
    assert len(matched_second)==71 and len(second)==39
    assert collections.Counter(';'.join(sorted({y['propuesta'] for y in x})) for x in second.values())=={'AJENO_TITULO':35,'DUDOSO_TITULO':3,'PERTINENTE_TITULO':1}
    rows=[];proposals=[];aliased=[]
    for row in baseline:
        x=dict(row);key=x['clave_recuperacion'];ds=[y for y in x['DOI_registrados'].split(';') if y]
        cats=sorted(set().union(*(catdoi[y] for y in ds))) if ds else []
        if 'W3003391406' in x['W_registradas'].split(';'):cats=sorted(set(cats)|{'SRC-0012'})
        extra=set().union(*(prior[y]|catid[y] for y in ds)) if ds else set()
        basis=x['base_del_cruce']
        # Add only if key was unmapped and a frozen identifier occurs in exact archived metadata.
        if not x['clave_universo_candidata'] and len(extra)==1:
            k=next(iter(extra))
            x['clave_universo_candidata']=k
            x['estado_actual_de_clave_conciliada']=(pilot[k]['etapa2'] or pilot[k]['etapa1']) if k in pilot else 'SIN_FILA'
            x['base_del_cruce']='DOI_EXACTO_CATALOGO_A_PILOTO' if k=='SRC-0001' else 'DOI_W_EXACTO_CRUCE364'
            x['limite']='Correspondencia documental de identidad; no sustitución de manifestación ni nueva decisión.'
            aliased.append((key,k))
        x['fuentes_catalogo_exactas']=';'.join(cats)
        x['propuestas_segunda_lectura_solo_bloque157']=';'.join(sorted({y['propuesta'] for y in second.get(key,[])}))
        x['apariciones_segunda_lectura_solo_bloque157']=len(second.get(key,[]))
        x['dentro_bloque157_previo']='sí' if key in group157 else 'no'
        rows.append(x)
        if key in group157:proposals.append(x)
    assert set(aliased)=={('doi:10.1007/11961536_6','W1577370705'),('doi:10.1016/s0169-023x(00)00023-9','SRC-0001')}
    assert len(rows)==1915 and sum(x['apariciones'] for x in rows)==2241 and len(proposals)==157
    states=collections.Counter(x['base_del_cruce'] for x in rows)
    assert states=={'W_DOI_EXACTO_INVENTARIO_O_CLAVE':917,'MOTIVO_PILOTO_DOI_EXACTO_EXPLICITO':1,'DOI_W_EXACTO_CRUCE364':1,'DOI_EXACTO_CATALOGO_A_PILOTO':1,'NO_CONCILIADO_PASO_DIRECTO':995},states
    pending=[x for x in proposals if not x['clave_universo_candidata']]
    assert len(pending)==155
    catalog_only=[x for x in pending if x['fuentes_catalogo_exactas']]
    assert len(catalog_only)==5,[(x['clave_recuperacion'],x['fuentes_catalogo_exactas']) for x in catalog_only]
    assert {x['fuentes_catalogo_exactas'] for x in catalog_only}=={'SRC-0012','SRC-0173','SRC-0174','SRC-0175','SRC-0178'}
    second_unmapped=[x for x in matched_second if x['clave_cruce'] not in dict(aliased)]
    assert len(second_unmapped)==70 and len({x['clave_cruce'] for x in second_unmapped})==38
    assert all(x['propuesta']!='PERTINENTE_TITULO' for x in second_unmapped)
    # The sole relevant second-read proposal belongs to Boella, not Steimann.
    assert {x['clave_cruce'] for x in matched_second if x['propuesta']=='PERTINENTE_TITULO'}=={'doi:10.1007/11961536_6'}
    summary={'apariciones':2241,'claves':1915,'universo_fijo':2346,'con_match_documentado':920,'sin_match_en_paso_verificado':995,'desglose':dict(states),'bloque_previo':157,'I_previas_adicionales':2,'sin_cruce_bloque':155,'catalogo_identificado_sin_cruce_universo':5,'sin_identidad_catalogo_en_bloque':150,
             'segunda_lectura':{'apariciones':71,'claves':39,'propuestas_no_finales_por_clave':{'AJENO_TITULO':35,'DUDOSO_TITULO':3,'PERTINENTE_TITULO':1},'clave_del_P':'doi:10.1007/11961536_6','P_ya_I':'W1577370705','pendientes_apariciones':70,'pendientes_claves':38},
             'decisiones_nuevas':0,'consultas_nuevas':0}
    a.salida.mkdir(parents=True,exist_ok=True)
    for name,rr in [('cruce-1915-claves-ampliado.csv',rows),('bloque-157-con-segunda-lectura.csv',proposals),('segunda-lectura-71-apariciones.csv',matched_second)]:
        with (a.salida/name).open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=rr[0]);w.writeheader();w.writerows(rr)
    (a.salida/'resumen-ampliado.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
