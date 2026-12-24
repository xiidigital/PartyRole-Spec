#!/usr/bin/env python3
"""Conciliación local de las 320 propuestas y piloto de todas las 125 E1 semánticas."""
import csv,hashlib,io,json
from pathlib import Path
PKG=Path(__file__).resolve().parent
ROOT=PKG.parents[3]

def read(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(data):return hashlib.sha256(data).hexdigest()
def write(path,rows,fields=None):
    if fields is None:fields=list(rows[0])
    o=io.StringIO(newline=''); w=csv.DictWriter(o,fieldnames=fields,lineterminator='\n',extrasaction='raise');w.writeheader();w.writerows(rows);Path(path).write_bytes(o.getvalue().encode())
def main():
    old61=read(PKG/'propuestas-e1-61-historicas-entrada.csv')
    new259=read(PKG/'propuestas-e1-259-entrada.csv')
    old88=read(PKG/'validacion-subconjunto-propuestas-e1.csv')
    rev259=read(PKG/'revision-propuestas-e1-259.csv')
    sem=read(PKG/'adjudicacion-semantica-1708.csv')
    previous=read(PKG/'adjudicacion-semantica-1708-antes-259.csv')
    base=read(PKG/'piloto-base-379-snapshot.csv')
    keys61={(r['lote'],r['identidad']) for r in old61}
    keys259={(r['lote'],r['identidad']) for r in new259}
    by61={(r['lote'],r['identidad']):r for r in old61}
    by259={(r['lote'],r['identidad']):r for r in new259}
    assert len(old61)==61 and len(keys61)==61
    assert len(new259)==259 and len(keys259)==259
    assert not keys61 & keys259
    by88={r['identidad_candidata']:r for r in old88}
    assert len(old88)==88 and len(by88)==88
    semantic={r['identidad']:r for r in sem}
    assert len(sem)==1708 and len(semantic)==1708
    semantic_prev={r['identidad']:r for r in previous}
    assert len(semantic_prev)==1708
    rev={r['identidad']:r for r in rev259}
    assert len(rev)==259 and set(rev)=={r['identidad'] for r in new259}
    cross=[]
    for entry in old61:
        key=(entry['lote'],entry['identidad']); assert entry['identidad'] in by88
        prior=by88[entry['identidad']]; row=semantic[entry['identidad']]
        assert row['lote']==entry['lote'] and prior['identidad_campana']==entry['identidad']
        assert row['decision_semantica']==prior['decision_revisada']
        cross.append({'bloque':'61_HISTORICAS','lote':entry['lote'],'identidad':entry['identidad'],'id_openalex':row['id_openalex_solicitado'],'doi_esperado':row['doi_esperado'],'titulo':row['titulo_capturado'],'decision_del_bloque':prior['decision_revisada'],'decision_semantica_actual':row['decision_semantica'],'motivo':prior['motivo_revisado'],'sha256_resumen_utf8':row['sha256_resumen_utf8'],'localizador':row['localizador_semantico'] or row['localizador_previo']})
    for entry in new259:
        row=semantic[entry['identidad']]; decision=rev[entry['identidad']]['decision_revisada']
        assert row['lote']==entry['lote'] and row['decision_semantica']==decision
        cross.append({'bloque':'259_NUEVAS','lote':entry['lote'],'identidad':entry['identidad'],'id_openalex':row['id_openalex_solicitado'],'doi_esperado':row['doi_esperado'],'titulo':row['titulo_capturado'],'decision_del_bloque':decision,'decision_semantica_actual':row['decision_semantica'],'motivo':rev[entry['identidad']]['motivo_revisado'],'sha256_resumen_utf8':row['sha256_resumen_utf8'],'localizador':row['localizador_semantico'] or row['localizador_previo']})
    assert len(cross)==320 and len({r['identidad'] for r in cross})==320
    assert sum(r['decision_del_bloque']=='E1' for r in cross)==89
    assert sum(r['decision_del_bloque']=='P' for r in cross)==231
    extras=[r for r in old88 if r['identidad_candidata'] not in {x['identidad'] for x in old61}]
    assert len(extras)==27
    assert sum(r['decision_revisada']=='E1' for r in extras)==21
    assert sum(r['decision_revisada']=='P' for r in extras)==6
    e1=[r for r in sem if r['decision_semantica']=='E1']
    assert len(e1)==125
    prev_e1={r['identidad'] for r in previous if r['decision_semantica']=='E1'}
    curr_e1={r['identidad'] for r in e1}
    assert len(prev_e1)==66 and prev_e1 <= curr_e1
    assert len(curr_e1-prev_e1)==59
    # Identity, DOI and exact version checks; no title-based deduplication.
    base_ids={r['id'] for r in base}
    assert len(base)==379 and not (base_ids & curr_e1)
    doi_seen={}
    for r in e1:
        doi=r['doi_esperado'].strip().lower()
        if doi:
            assert doi not in doi_seen,(doi,doi_seen.get(doi),r['identidad'])
            doi_seen[doi]=r['identidad']
        assert not r['alias_a_superviviente'],f"unresolved alias {r['identidad']}"
    append=[]
    for r in e1:
        append.append({'fecha':'2026-12-23','responsable':'César Benjamín','id':r['identidad'],'etapa1':'E1','motivo':r['motivo_semantico'],'etapa2':'','pendiente':'','duplicado_de':'','motivo_etapa2':''})
    fields=list(base[0]); out=io.StringIO(newline=''); writer=csv.DictWriter(out,fieldnames=fields,lineterminator='\n',extrasaction='raise')
    for r in append:writer.writerow(r)
    base_path=PKG/'piloto-base-379-snapshot.csv'
    prefix=base_path.read_bytes(); result=prefix+out.getvalue().encode()
    proposed=PKG/'piloto-propuesto-504.csv'; proposed.write_bytes(result)
    proposed_rows=read(proposed)
    assert result.startswith(prefix) and len(proposed_rows)==504 and len({r['id'] for r in proposed_rows})==504
    assert {r['id'] for r in proposed_rows[-125:]}==curr_e1
    write(PKG/'propuestas-e1-320-reconciliacion.csv',cross)
    extra_rows=[]
    for r in extras:
        extra_rows.append({'identidad':r['identidad_candidata'],'id_openalex':r['id_openalex_solicitado'],'doi_esperado':r['doi_esperado'],'decision_revisada':r['decision_revisada'],'motivo':r['motivo_revisado'],'base_evidencia':r['base_evidencia'],'sha256_resumen_utf8':r['sha256_resumen_utf8']})
    write(PKG/'propuestas-e1-88-extra-27.csv',extra_rows)
    incl=[]
    for r in e1:
        incl.append({'identidad':r['identidad'],'id_openalex':r['id_openalex_solicitado'],'doi_esperado':r['doi_esperado'],'titulo':r['titulo_capturado'],'propuesta_fuente':r['decision_propuesta'],'decision_semantica':'E1','en_bloque_320':'si' if r['identidad'] in {x['identidad'] for x in cross} else 'no','sha256_resumen_utf8':r['sha256_resumen_utf8'],'base_evidencia':r['base_evidencia_semantica'],'motivo':r['motivo_semantico'],'localizador':r['localizador_semantico'] or r['localizador_previo']})
    write(PKG/'e1-semanticas-validas-125.csv',incl)
    formal_path=ROOT/'registro-investigacion/piloto.csv'
    formal_bytes=formal_path.read_bytes()
    formal=read(formal_path)
    counts={'I':sum(r['etapa2']=='I' for r in formal),'E1':sum(r['etapa1']=='E1' for r in formal)+sum(r['etapa2']=='E1' for r in formal),'E2':sum(r['etapa2']=='E2' for r in formal),'D':sum(bool(r['duplicado_de']) or r['etapa1']=='D' for r in formal),'A':sum(r['etapa2']=='A' for r in formal)}
    if formal_bytes==result:
        assert len(formal)==504 and counts=={'I':75,'E1':406,'E2':7,'D':3,'A':13}
        formal_status='MATCHES_PROPOSED_504'
    else:
        formal_status='NOT_YET_INSTALLED'
    manifest={'modo':'PR254_INSTRUMENTO_PROPUESTO_E05_504','input_61':{'file':'propuestas-e1-61-historicas-entrada.csv','sha256':sha((PKG/'propuestas-e1-61-historicas-entrada.csv').read_bytes())},'input_259':{'file':'propuestas-e1-259-entrada.csv','sha256':sha((PKG/'propuestas-e1-259-entrada.csv').read_bytes())},'crosswalk_88_sha256':sha((PKG/'validacion-subconjunto-propuestas-e1.csv').read_bytes()),'semantic_current_sha256':sha((PKG/'adjudicacion-semantica-1708.csv').read_bytes()),'historical_61':{'rows':61,'E1':30,'P':31},'new_259':{'rows':259,'E1':59,'P':200},'combined_320':{'rows':320,'unique_identities':320,'E1':89,'P':231},'outside_27':{'rows':27,'E1':21,'P':6},'semantic_all':{'rows':1708,'E1':125,'P':1583,'previous_e1_preserved':66,'new_e1':59,'corrected_previous_e1_to_p':0},'priorities_274':{'rows':274,'previous_shortlist_overlap':14,'new_priorities':20,'not_immediate':240,'previous_shortlist_outside_274':6},'pilot':{'base_rows':379,'proposed_rows':504,'added_e1':125,'prefix_preserved':result.startswith(prefix),'base_sha256':sha(prefix),'proposed_sha256':sha(result),'base_snapshot_file':base_path.name,'formal_instrument_status':formal_status,'formal_instrument_sha256':sha(formal_bytes),'formal_counts':counts,'decisions_in_pr_branch':491,'global_pending_after_integration':1855},'doi_duplicates':0,'unresolved_aliases':0,'reproducibility':{'builder_sha256':sha(Path(__file__).read_bytes()),'verifier_sha256':sha((PKG/'verificar_piloto_propuesto_504.py').read_bytes()),'historical_259_builder_sha256':sha((PKG/'adjudicar_propuestas_e1_259.py').read_bytes()),'historical_259_verifier_sha256':sha((PKG/'verificar_propuestas_259_y_prioridades_274.py').read_bytes())},'files':{}}
    for f in ['piloto-base-379-snapshot.csv','propuestas-e1-61-historicas-entrada.csv','propuestas-e1-320-reconciliacion.csv','propuestas-e1-88-extra-27.csv','e1-semanticas-validas-125.csv','piloto-propuesto-504.csv','README.md','bitacora.md']:
        manifest['files'][f]=sha((PKG/f).read_bytes())
    (PKG/'piloto-propuesto-504-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
