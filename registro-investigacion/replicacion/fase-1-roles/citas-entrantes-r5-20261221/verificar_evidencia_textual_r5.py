#!/usr/bin/env python3
"""Verificador read-only de integridad y saldo de evidencia editorial R5."""
import csv,hashlib,json,re
from collections import Counter
from pathlib import Path

R=Path(__file__).resolve().parent
ROOT=R.parents[3]
EXPECTED_PRIOR={'W7130622159','W7138059259','W7155166244'}

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def check(rows):
    ids=[x['citante_id'] for x in rows]
    assert len(rows)==383 and len(set(ids))==383,'omisión o duplicación de candidato'
    assert {x['citante_id'] for x in rows if x['saldo_unico']!='PENDIENTE_UNICO'}==EXPECTED_PRIOR,'match previo exacto omitido/duplicado'
    pending=[x for x in rows if x['saldo_unico']=='PENDIENTE_UNICO']
    assert len(pending)==380
    assert Counter(x['decision_titular_existente'] for x in pending)==Counter({'E1_TITULAR_PROPUESTA':66,'P_TITULAR_A_RESUMEN':29,'AMBIGUA_A_RESUMEN_TEXTO':277,'MECANISMO_TECNICO_POTENCIAL':8})
    assert all(x['resumen_textual_candidato_guardado']!='sí' for x in rows)
    assert all(x['texto_completo_candidato_local']=='no identificado por ID/DOI en el archivo versionado' for x in rows)
    assert sum(x['coincide_id_en_resumenes_r4']=='sí' for x in rows)==0
    r5_source=read(R/'cribado-r5.csv')
    expected_locs={}
    for r in r5_source:
        expected_locs.setdefault(r['citante_id'],set()).add(f"datos/{r['semilla_id']}-p{r['pagina']}.json:results[{r['ordinal']}]")
    for x in rows:
        assert x['locators_r5_metadata'],f"sin locator R5: {x['citante_id']}"
        actual_locs=set(x['locators_r5_metadata'].split(' ; '))
        assert actual_locs==expected_locs[x['citante_id']],f"apariciones R5 omitidas/duplicadas: {x['citante_id']}"
        for item in actual_locs:
            m=re.fullmatch(r'datos/(W\d+)-p(\d+)\.json:results\[(\d+)\]',item)
            assert m,f"locator R5 no interpretable: {item}"
            f=R/'datos'/f'{m.group(1)}-p{m.group(2)}.json'
            receipt=json.loads(f.read_text(encoding='utf-8'))
            assert receipt['results'][int(m.group(3))-1]['citing_openalex_id']==x['citante_id'],f"locator R5 apunta a otra obra: {item}"
        if x['decision_titular_existente'] in ('P_TITULAR_A_RESUMEN','AMBIGUA_A_RESUMEN_TEXTO'):
            assert x['elemento_preciso_faltante'] and x['titulo']
        if x['citante_id'] in EXPECTED_PRIOR:
            assert x['locators_match_id_previo'] and x['locators_r4_etapa1']
            r4=read(R.parent/'citas-entrantes-r4-20261220'/'cribado-r4.csv')
            assert any(z['citing_openalex_id']==x['citante_id'] and z['stage1_decision']=='E1' for z in r4),f"no se acreditó E1 R4 histórico: {x['citante_id']}"
        if x['citante_id']=='W7130622159': assert not x['doi_r5']
    return True

def main():
    data=read(R/'inventario-evidencia-textual-r5.csv');check(data)
    summary=json.loads((R/'resumen-evidencia-textual-r5.json').read_text(encoding='utf-8'))
    assert summary['inventario']['saldo_unico_pendiente']==380
    assert summary['inventario']['resumenes_textuales_guardados_en_candidatos']==0
    assert summary['inventario']['textos_completos_candidatos_locales']==0
    assert summary['inventario']['IDs_en_lotes_resumen_R4']==0
    assert summary['inventario']['IDs_con_registro_primario_local_solo_metadatos']==8
    assert summary['inventario']['menciones_bibliograficas_sin_texto']==1
    assert (summary['inventario']['captura_r5_apariciones'],summary['inventario']['captura_r5_ids_unicos'],summary['inventario']['IDs_fuera_de_383_con_D_historica'],summary['inventario']['apariciones_fuera_de_383_con_D_historica'])==(464,445,62,67)
    d_rows=read(R/'D-fuera-universo-editorial-r5.csv')
    d_ids=[x['citante_id'] for x in d_rows]
    assert len(d_rows)==62 and len(set(d_ids))==62 and set(d_ids).isdisjoint({x['citante_id'] for x in data}),'universo D fuera de matriz omitido/duplicado'
    source=read(R/'cribado-r5.csv')
    assert len(source)==464 and len({x['citante_id'] for x in source})==445
    assert all(x['decision_titular']=='D' for x in source if x['citante_id'] in set(d_ids))
    assert sum(len(x['locators_r5_metadata'].split(' ; ')) for x in data)==397,'apariciones editoriales R5 perdidas o duplicadas'
    assert sum(int(x['apariciones']) for x in d_rows)==67,'apariciones D fuera del universo editorial perdidas'
    assert sum(len(x['locators'].split(' ; ')) for x in d_rows)==67
    assert all(x['decision_original']=='D' and x['motivos_originales'] and x['locators'] for x in d_rows)
    for item in summary['fuentes_auditadas']:
        p=ROOT/item['archivo']
        assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256'],f"fuente cambió o locator inválido: {item['archivo']}"
    for bad in (data[:-1],data+[data[0]]):
        try:check(bad)
        except AssertionError:pass
        else:raise AssertionError('negativo de omisión/duplicación no detectado')
    bad_d=[dict(x) for x in d_rows];bad_d[0]['decision_original']='P'
    try:assert all(x['decision_original']=='D' for x in bad_d)
    except AssertionError:pass
    else:raise AssertionError('negativo de etiqueta D histórica no detectado')
    altered=[dict(x) for x in data];altered[0]['resumen_textual_candidato_guardado']='sí'
    try:check(altered)
    except AssertionError:pass
    else:raise AssertionError('negativo de evidencia textual alterada no detectado')
    print('OK: 383 IDs editoriales/397 locators; 62 IDs D históricos fuera de matriz/67 apariciones; 464 apariciones/445 IDs reconcilian; 3 exactos ya vistos y 380 obras únicas pendientes (66 E1 propuesta, 29 P, 277 ambiguas, 8 mecanismo); 0 resumen textual/0 texto completo identificado; 0 IDs en enriquecimiento R4; 8 filas de registro primario solo metadata; 1 mención bibliográfica; negativos de omisión, duplicidad, etiqueta D y evidencia detectados; fuentes y hashes íntegros; solo lectura.')

if __name__=='__main__':main()
