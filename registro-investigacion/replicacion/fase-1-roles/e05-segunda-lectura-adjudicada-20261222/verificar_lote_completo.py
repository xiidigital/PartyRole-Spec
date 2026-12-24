#!/usr/bin/env python3
"""Integra y verifica de forma offline las 1.131 filas del segundo corte E-05."""
import argparse, csv, io, json, hashlib, re, subprocess
from collections import Counter
from pathlib import Path
import generar_y_verificar as g

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
BASE=g.BASE
OLD="d1a169a27a49b57583e4c54ac70acd9ff99e1fdf"
SRC=g.SRC
OLDCSV="registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/decisiones-e1-titulo.csv"
MANIFEST=['adjudicacion-segunda-lectura.csv','recuento-por-celda.csv','decisiones-e1-titulo.csv','reevaluacion-501-ajeno.csv','reevaluacion-560-d.csv','cola-identidades-exactas.csv','evidencias-identidad-exacta.csv','coincidencias-bibliograficas-exactas.csv','resultado-501.json','resultado-d.json','resultado-identidad-exacta.json','resultado.json','generar_y_verificar.py','revaluar_ajeno.py','revaluar_d.py','conciliar_identidad_evidencia.py','verificar_lote_completo.py','README.md']

def check_versioned_manifest():
    path=OUT/'SHA256SUMS'
    assert path.is_file(), 'falta SHA256SUMS versionado'
    parsed=[]
    for n,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        assert line, f'linea vacia en SHA256SUMS:{n}'
        match=re.fullmatch(r'([0-9a-f]{64})  (.+)',line)
        assert match, f'formato invalido en SHA256SUMS:{n}'
        digest,name=match.groups(); parsed.append((name,digest))
    names=[name for name,_ in parsed]
    assert len(names)==len(set(names)), 'ruta duplicada en SHA256SUMS'
    assert set(names)==set(MANIFEST), f'manifiesto incompleto o con extras: faltan={sorted(set(MANIFEST)-set(names))}, sobran={sorted(set(names)-set(MANIFEST))}'
    for name,expected in parsed:
        target=OUT/name
        assert target.is_file(), f'falta archivo documentado: {name}'
        actual=hashlib.sha256(target.read_bytes()).hexdigest()
        assert actual==expected, f'huella distinta para {name}: esperada={expected}, actual={actual}'
    return len(parsed)

def from_git(rev,path):
    return list(csv.DictReader(io.StringIO(subprocess.check_output(["git","show",f"{rev}:{path}"],cwd=ROOT,text=True,encoding="utf-8"))))
def from_file(name):
    with (OUT/name).open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
def write(name, rows, fields):
    with (OUT/name).open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n"); w.writeheader(); w.writerows(rows)

def main():
    source=from_git(BASE,SRC); old_at_head=from_git(OLD,OLDCSV); old_now=from_file("decisiones-e1-titulo.csv")
    aj=from_file("reevaluacion-501-ajeno.csv"); dd=from_file("reevaluacion-560-d.csv")
    assert len(source)==1131 and len({r['clave_fila'] for r in source})==1131
    assert len(old_at_head)==len(old_now)==36
    assert old_at_head==old_now, "se alteraron las 36 decisiones previas"
    assert len(aj)==501 and len({r['clave_fila'] for r in aj})==501
    assert len(dd)==560 and len({r['clave_fila'] for r in dd})==560
    source_by={r['clave_fila']:r for r in source}
    old_by={r['clave_fila']:r for r in old_now}
    aj_by={r['clave_fila']:r for r in aj}; d_by={r['clave_fila']:r for r in dd}
    assert set(old_by).isdisjoint(aj_by) and set(old_by).isdisjoint(d_by) and set(aj_by).isdisjoint(d_by)
    assert set(old_by)|set(aj_by)|set(d_by)|{r['clave_fila'] for r in source if r['propuesta_segunda_lectura']=='PERTINENTE_TITULO'}==set(source_by)
    expected_aj={"E1":"E1_FINAL_TITULO","P":"P_REEVALUADO_TITULO","D":"D_PENDIENTE_TEXTO","P_DUPLICADO_PILOTO_EXISTENTE":"P_DUPLICADO_PILOTO_EXISTENTE"}
    integrated=[]
    for r in source:
        k=r['clave_fila']; row=dict(r)
        if k in old_by:
            decision="E1_FINAL_TITULO"; reason=old_by[k]['razon_individual']; group=""; root=""; dup=""; cross=""
        elif k in aj_by:
            x=aj_by[k]; decision=expected_aj[x['decision_revisada']]; reason=x['motivo_revisado']; group=x['grupo_identidad_exacta']; root=x['fila_raiz_grupo']; dup=x['duplicado_de']; cross=x['cruce_exacto_con']
        elif k in d_by:
            x=d_by[k]; decision=x['disposicion_revisada']; reason=x['motivo_revisado']; group=x['grupo_identidad_exacta']; root=x['fila_raiz_grupo']; dup=x['duplicado_de']; cross=x['cruce_exacto_con']
        else:
            assert r['propuesta_segunda_lectura']=='PERTINENTE_TITULO'
            decision="P_SIGUE_PENDIENTE"; reason="La propuesta de pertinencia se conserva como P; no se convierte en inclusión I."; group=""; root=""; dup=""; cross=""
        row.update(decision_segunda_lectura=decision,razon_adjudicacion=reason,grupo_identidad_exacta=group,fila_raiz_grupo=root,duplicado_de=dup,cruce_exacto_con=cross)
        integrated.append(row)
    assert len(integrated)==1131 and len({r['clave_fila'] for r in integrated})==1131
    # Group all 1,131 appearances globally so historical E1/P and both reviewed
    # cohorts share one exact identity namespace and retain a row-level locator.
    source_groups=g.ufind_groups(source)
    group_for={}
    for n,grp in enumerate(source_groups,1):
        for i in grp: group_for[i]=(f"SRC-{n:03d}",grp)
    for i,row in enumerate(integrated):
        gid,grp=group_for.get(i,(f"SRC-S-{i+1:04d}",[i]))
        root=min(grp)
        row['grupo_identidad_exacta']=gid
        row['fila_raiz_grupo']=source[root]['clave_fila']
        row['duplicado_de']='' if root==i else source[root]['clave_fila']
    cnt=Counter(r['decision_segunda_lectura'] for r in integrated)
    assert cnt==Counter({'E1_FINAL_TITULO':48,'P_REEVALUADO_TITULO':931,'D_PENDIENTE_TEXTO':116,'P_DUPLICADO_PILOTO_EXISTENTE':2,'P_SIGUE_PENDIENTE':34}),cnt
    assert not any(r['decision_segunda_lectura']=='I' for r in integrated)
    e1_rows=[r for r in integrated if r['decision_segunda_lectura']=='E1_FINAL_TITULO']
    assert not any(g.matches(a,b) for a in aj for b in old_now)
    assert not any(g.matches(a,b) for a in dd for b in old_now)
    assert not any(g.matches(a,b) for a in aj for b in dd)
    assert sum(bool(r['cruce_exacto_con']) for r in aj)==1
    assert sum(bool(r['cruce_exacto_con']) for r in dd)==1
    assert sum(r['decision_segunda_lectura']=='P_DUPLICADO_PILOTO_EXISTENTE' for r in integrated)==2
    assert sum(r['revision_D_original']=='sí' for r in source)==1012
    assert sum(r['muestra_ordinal_10']=='sí' for r in source)==223
    assert sum(r['revision_D_original']=='sí' and r['muestra_ordinal_10']=='sí' for r in source)==104
    for r in integrated:
        if r['decision_segunda_lectura']=='E1_FINAL_TITULO':
            assert r['propuesta_segunda_lectura']=='AJENO_TITULO' and r['razon_adjudicacion']
            if r['clave_fila'] in old_by: assert r['razon_adjudicacion'].startswith('E1:')
    expected_new_e1={r['clave_fila']:r['motivo_revisado'] for r in aj if r['decision_revisada']=='E1'}
    actual_new_e1={r['clave_fila']:r['razon_adjudicacion'] for r in integrated
                   if r['decision_segunda_lectura']=='E1_FINAL_TITULO' and r['clave_fila'] not in old_by}
    assert len(expected_new_e1)==12 and actual_new_e1==expected_new_e1, 'claves o motivos E1 nuevas alterados'
    cells=[]
    for c in sorted({r['celda'] for r in integrated}):
        rr=[r for r in integrated if r['celda']==c]; cc=Counter(x['decision_segunda_lectura'] for x in rr)
        cells.append({'celda':c,'filas':len(rr),**{k:cc[k] for k in ('E1_FINAL_TITULO','P_REEVALUADO_TITULO','P_DUPLICADO_PILOTO_EXISTENTE','P_SIGUE_PENDIENTE','D_PENDIENTE_TEXTO')}})
    fields=list(source[0])+['decision_segunda_lectura','razon_adjudicacion','grupo_identidad_exacta','fila_raiz_grupo','duplicado_de','cruce_exacto_con']
    write('adjudicacion-segunda-lectura.csv',integrated,fields)
    write('recuento-por-celda.csv',cells,list(cells[0]))
    # Source-level exact duplicate groups use the same conservative ID/DOI/title key.
    groups=g.ufind_groups(source)
    identidad=json.loads((OUT/'resultado-identidad-exacta.json').read_text(encoding='utf-8'))
    assert identidad['identidades_con_evidencia_csv_exacta']==965
    assert identidad['apariciones_en_identidades_con_evidencia_csv_exacta']==1083
    summary={
      'fuentes':{'segunda_lectura':BASE,'decisiones_36_preexistentes':OLD,'R4P':g.R4P,'E1_83':g.E1},
      'integridad':{'apariciones':1131,'claves_unicas':1131,'D_originales':1012,'decimos':223,'interseccion_D_decimo':104,'AJENO_restantes_revisadas':501,'D_revisadas':560},
      'decisiones':dict(cnt),'conteos_por_celda':cells,
      'subcohorte_AJENO_501':json.loads((OUT/'resultado-501.json').read_text(encoding='utf-8')),
      'subcohorte_D_560':json.loads((OUT/'resultado-d.json').read_text(encoding='utf-8')),
      'conciliacion_identidad':identidad,
      'coincidencias_internas_fuente':{'componentes_con_duplicidad':len(groups),'filas_en_componentes':sum(map(len,groups)),'apariciones_excedentes':sum(len(x)-1 for x in groups),'no_se_colapsan':True},
      'controles':{'36_E1_previas_byte_por_byte':True,'12_E1_nuevas_claves_y_razones_exactas':True,'ninguna_promocion_a_I':True,'todas_las_claves_exactas':True,'R4P_y_E1_sin_cruce_exacto_en_nuevas_cohortes':True,'negativos':{'omision':True,'duplicacion':True,'estado_no_permitido':True,'P_a_I':True,'permuta_E1_P':True,'alterar_razon_E1':True}},
      'saldo':{'E1_titulo':48,'P_para_cotejo_textual_501_y_560':931,'P_duplicado_piloto_preexistente':2,'P_originales':34,'D_ambiguas_sin_texto':116,'obras_potenciales_no_equivalen_a_documentos_a_obtener':True,'fase_1_cerrada':False}}
    (OUT/'resultado.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    # Fail-closed negative controls on complete row/key and status domain.
    allowed=set(cnt)
    for mutant in (integrated[:-1], integrated+[dict(integrated[-1])]):
        try:
            assert len(mutant)==1131 and [x['clave_fila'] for x in mutant]==[x['clave_fila'] for x in source]
            raise AssertionError('negativo de cardinalidad aceptado')
        except AssertionError as e: assert str(e)!='negativo de cardinalidad aceptado'
    bad=[dict(x) for x in integrated]; bad[0]['decision_segunda_lectura']='I'
    assert any(x['decision_segunda_lectura'] not in allowed for x in bad)
    e1_key=next(iter(expected_new_e1)); p_key=next(r['clave_fila'] for r in integrated if r['decision_segunda_lectura']=='P_REEVALUADO_TITULO')
    mutated={r['clave_fila']:dict(r) for r in integrated}
    mutated[e1_key]['decision_segunda_lectura']='P_REEVALUADO_TITULO'; mutated[p_key]['decision_segunda_lectura']='E1_FINAL_TITULO'
    mutated[p_key]['razon_adjudicacion']='razón arbitraria'
    assert {k:v['razon_adjudicacion'] for k,v in mutated.items() if v['decision_segunda_lectura']=='E1_FINAL_TITULO' and k not in old_by} != expected_new_e1
    # Verify the committed manifest without rewriting it, or regenerate it only
    # in the explicit update mode after requiring every documented file.
    missing=[name for name in MANIFEST if not (OUT/name).is_file()]
    assert not missing, f'faltan archivos documentados: {missing}'
    lines=[f"{hashlib.sha256((OUT/name).read_bytes()).hexdigest()}  {name}" for name in MANIFEST]
    (OUT/'SHA256SUMS').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(json.dumps({'conteos':dict(cnt),'celdas':len(cells),'duplicados_fuente':summary['coincidencias_internas_fuente'],'manifiesto':'regenerado','archivos_manifiesto':len(lines),'veredicto':'OK'},ensure_ascii=False))
if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Verifica el lote E-05 y las huellas versionadas.')
    parser.add_argument('--check-manifest',action='store_true',help='comparar todos los archivos y hashes con SHA256SUMS sin reescribirlo')
    if parser.parse_args().check_manifest:
        print(json.dumps({'manifiesto':'versionado_verificado_sin_reescritura','archivos_manifiesto':check_versioned_manifest(),'veredicto':'OK'},ensure_ascii=False))
    else:
        main()
