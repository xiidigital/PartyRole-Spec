#!/usr/bin/env python3
"""Offline response reconciliation and abstract reconstruction; never calls HTTP."""
import csv, hashlib, io, json, sys
from pathlib import Path

PKG=Path(__file__).resolve().parent
def read(name):
    with (PKG/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def csv_bytes(rows,fields):
    out=io.StringIO(newline='')
    w=csv.DictWriter(out,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
    return out.getvalue().encode('utf-8')
def sha(data):return hashlib.sha256(data).hexdigest()
def abstract_text(index):
    if not isinstance(index,dict) or not index:return ''
    tokens={}
    for word,positions in index.items():
        if not isinstance(positions,list):continue
        for pos in positions:
            if isinstance(pos,int):tokens[pos]=word
    return ' '.join(tokens[pos] for pos in sorted(tokens))
def author_text(work):
    names=[]
    for item in work.get('authorships',[]) or []:
        author=item.get('author',{}) if isinstance(item,dict) else {}
        name=author.get('display_name','') if isinstance(author,dict) else ''
        if name:names.append(name)
    return '; '.join(names)
def main(verify=False):
    src=read('consultas-planificadas-si-autorizacion.csv')
    membership=read('transport-membership.csv')
    ledger=read('response-ledger.csv')
    assert len(src)==len(membership)==len(ledger)==1708
    source={r['clave_consulta']:r for r in src}
    member={r['clave_consulta']:r for r in membership}
    result={r['cohorte']+'|'+r['identidad']:r for r in ledger}
    assert len(source)==len(member)==len(result)==1708
    rows=[];rawhash_by_call={}
    for key,base in source.items():
        m=member[key]; ident=m['cohorte']+'|'+m['identidad']; receipt=result[ident]
        assert m['cohorte']==base['cohorte'] and m['identidad']==base['identidad'] and m['doi']==base['doi'] and m['titulo']==base['titulo']
        raw_path=PKG/receipt['archivo_json'] if receipt['archivo_json'] else None
        payload=None;work=None;abstract=''
        if raw_path:
            raw=raw_path.read_bytes(); actual=sha(raw)
            assert actual==receipt['sha256_respuesta'],f'response digest mismatch {key}'
            if receipt['call_id'] in rawhash_by_call:assert rawhash_by_call[receipt['call_id']]==actual
            rawhash_by_call[receipt['call_id']]=actual
            payload=json.loads(raw.decode('utf-8'))
            returned=receipt['id_openalex_respuesta']
            if returned:
                found=[w for w in payload.get('results',[]) if w.get('id','').rstrip('/').split('/')[-1]==returned]
                assert len(found)==1,f'work identity missing/ambiguous {key}: {returned}'
                work=found[0];abstract=abstract_text(work.get('abstract_inverted_index'))
        assignable='no' if receipt['estado']=='DOI_LOCATION_ONLY_NOT_EQUIVALENT' else ('si' if abstract and receipt['estado'] in ('MATCHED','ALIAS_TO_SURVIVOR') else 'no')
        if receipt['estado']=='MATCHED_NO_ABSTRACT':assert not abstract
        if receipt['estado']=='DOI_LOCATION_ONLY_NOT_EQUIVALENT':assert assignable=='no'
        rows.append({
            'cohorte':base['cohorte'],'lote':base['lote'],'identidad':base['identidad'],'id_grupo':base['id_grupo'],
            'clave_consulta':key,'id_openalex_solicitado':base['id_openalex'],'doi_esperado':base['doi'],
            'titulo_capturado':base['titulo'],'decision_origen':base['decision_origen'],'decision_actual':base['decision_actual'],
            'fuente_fila':base['fuente_fila'],'localizador_previo':base['localizador'],'call_id':receipt['call_id'],
            'estado_respuesta':receipt['estado'],'http':receipt['http'],'id_openalex_respuesta':receipt['id_openalex_respuesta'],
            'doi_respuesta_primario':receipt['doi_respuesta'],'dois_locations_respuesta':receipt['dois_locations_respuesta'],
            'doi_match_kind':receipt['doi_match_kind'],'alias_a_superviviente':receipt['alias_a_superviviente'],
            'dois_solicitados_convergentes':receipt['dois_solicitados_convergentes'],
            'ids_solicitados_convergentes':receipt['ids_solicitados_convergentes'],
            'titulo_respuesta':work.get('title','') if work else '', 'fecha_publicacion_respuesta':work.get('publication_date','') if work else '',
            'tipo_respuesta':work.get('type','') if work else '', 'autores_respuesta':author_text(work) if work else '',
            'resumen_presente':'si' if abstract else 'no','resumen_asignable_a_edicion':assignable,
            'resumen_reconstruido':abstract,'sha256_resumen_utf8':sha(abstract.encode('utf-8')) if abstract else '',
            'archivo_json':receipt['archivo_json'],'sha256_respuesta':receipt['sha256_respuesta'],
            'puntero_resumen':'$.results[*].abstract_inverted_index' if abstract else '',
            'inicio_cdmx':receipt['inicio_cdmx'],'fin_cdmx':receipt['fin_cdmx']})
    rows.sort(key=lambda r:(r['lote'],r['clave_consulta']))
    fields=list(rows[0])
    csv_content=csv_bytes(rows,fields)
    manifest={'mode':'OFFLINE_RECONSTRUCTION_ONLY','source_requests':len(src),'ledger_rows':len(ledger),
              'unique_raw_call_bodies':len(rawhash_by_call),'http_200_rows':sum(r['http']=='200' for r in ledger),
              'summary_present_rows':sum(r['resumen_presente']=='si' for r in rows),
              'summary_assignable_rows':sum(r['resumen_asignable_a_edicion']=='si' for r in rows),
              'location_only_rows':sum(r['estado_respuesta']=='DOI_LOCATION_ONLY_NOT_EQUIVALENT' for r in rows),
              'missing_rows':sum(r['estado_respuesta']=='MISSING' for r in rows),
              'logical_lots':len({r['lote'] for r in rows}),
              'raw_call_hashes':dict(sorted(rawhash_by_call.items())),
              'output_sha256':sha(csv_content)}
    manifest_content=(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
    csv_path=PKG/'respuestas-reconstruidas-1708.csv'
    manifest_path=PKG/'respuestas-reconstruidas-manifest.json'
    if verify:
        assert csv_path.read_bytes()==csv_content,'reconstructed CSV differs from frozen artifact'
        assert manifest_path.read_bytes()==manifest_content,'reconstruction manifest differs from frozen artifact'
    else:
        csv_path.write_bytes(csv_content)
        manifest_path.write_bytes(manifest_content)
    print(json.dumps(manifest,ensure_ascii=False,indent=2))
if __name__=='__main__':
    args=sys.argv[1:]
    if args not in ([],['verify']):raise SystemExit('usage: reconstruir_respuestas.py [verify]')
    main(verify=bool(args))
