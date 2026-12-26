#!/usr/bin/env python3
"""Offline inventory of explicit OpenAlex referenced_works fields for the 198-I cut."""
import argparse, csv, json, pathlib, re, collections
ROOT=pathlib.Path(__file__).resolve().parent
DEFAULT_SNAP=pathlib.Path('.')
SNAP=DEFAULT_SNAP
REG=SNAP/'registro-investigacion'
PHASE=REG/'replicacion/fase-1-roles'
PILOT=REG/'piloto.csv'
FUENTES=SNAP/'02-bibliografia/fuentes.csv'
SEM=PHASE/'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'

def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def normdoi(x):
    x=(x or '').strip().casefold()
    x=re.sub(r'^https?://(?:dx\.)?doi\.org/|^doi\s*:\s*','',x)
    return x.strip(' .;,')
def workid(x):
    if not isinstance(x,str):return ''
    x=x.strip().rsplit('/',1)[-1]
    return x.upper() if re.fullmatch(r'W\d+',x,re.I) else ''
def open_json_records(path):
    try:
        if path.suffix.casefold()=='.jsonl':
            return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
        return [json.loads(path.read_text(encoding='utf-8'))]
    except (OSError,ValueError,UnicodeError):return []
def exact_maps(I,P):
    w_to_ids=collections.defaultdict(set); doi_to_ids=collections.defaultdict(set)
    for ident in I|P:
        w=workid(ident)
        if w:w_to_ids[w].add(ident)
        d=normdoi(ident)
        if d.startswith('10.') and '/' in d:doi_to_ids[d].add(ident)
    for r in readcsv(FUENTES):
        if r.get('id') in I|P:
            d=normdoi(r.get('doi'))
            if d:doi_to_ids[d].add(r['id'])
    for r in readcsv(SEM):
        ident=r.get('identidad','')
        if ident not in I|P:continue
        w=workid(r.get('id_openalex_respuesta'))
        if w:w_to_ids[w].add(ident)
        d=normdoi(r.get('doi_respuesta_primario'))
        if d:doi_to_ids[d].add(ident)
    return w_to_ids,doi_to_ids

def load_records(I,P,w_to_ids,doi_to_ids):
    records=[]
    for path in PHASE.rglob('*'):
        if not path.is_file() or path.suffix.casefold() not in {'.json','.jsonl'}:continue
        docs=open_json_records(path)
        for docno,doc in enumerate(docs):
            stack=[(doc,f'root[{docno}]')]
            while stack:
                obj,loc=stack.pop()
                if isinstance(obj,dict):
                    w=workid(obj.get('id'))
                    refs=obj.get('referenced_works','__ABSENT__')
                    if w and refs!='__ABSENT__':
                        d=normdoi(obj.get('doi'))
                        identities=set(w_to_ids.get(w,set())) | set(doi_to_ids.get(d,set()))
                        # Reject P source records: this report inventories lists for the 198-I source cohort only.
                        identities &= I
                        if identities:
                            rel=str(path.relative_to(PHASE))
                            wrapper=doc if isinstance(doc,dict) else {}
                            provider='OpenAlex' if 'openalex' in rel.casefold() or 'api.openalex.org' in str(wrapper.get('request_url_without_credentials','')) else 'OpenAlex'
                            completed=wrapper.get('completed_cdmx','')
                            response_type='work-metadata-object'
                            query='';started=''
                            if isinstance(wrapper.get('request_url_without_credentials'),str):response_type='direct-metadata-response'
                            else:
                                response_type='search-response-record'
                                manifest=path.parent/'execution_manifest.json'
                                if manifest.exists():
                                    try:
                                        m=json.loads(manifest.read_text(encoding='utf-8'))
                                        q=next((x for x in m.get('queries',[]) if x.get('response_file')==path.name),{})
                                        started=q.get('started_cdmx','');completed=q.get('completed_cdmx','');query=q.get('literal_query','')
                                    except Exception:pass
                            if not completed and wrapper.get('metadata') is obj:completed=wrapper.get('completed_cdmx','')
                            count=obj.get('referenced_works_count','')
                            refs_valid=isinstance(refs,list)
                            for ident in sorted(identities):
                                basis=[]
                                if ident in w_to_ids.get(w,set()):basis.append('exact_archived_W_id_crosswalk')
                                if d and ident in doi_to_ids.get(d,set()):basis.append('exact_archived_DOI_alias')
                                if wrapper.get('pilot_id')==ident:basis.append('exact_wrapper_pilot_id')
                                records.append({'identity':ident,'identity_match_basis':';'.join(basis),'openalex_work_id':w,'doi':obj.get('doi') or '',
                                  'refs':refs if refs_valid else None,'field_present':True,'refs_valid':refs_valid,
                                  'declared_count':count,'provider':provider,'response_type':response_type,
                                  'started_cdmx':started,'completed_cdmx':completed,'query_literal':query,
                                  'source_file':rel,'object_locator':loc,'http_status':wrapper.get('http_status','')})
                    for k,v in obj.items():stack.append((v,loc+'/'+str(k)))
                elif isinstance(obj,list):
                    for i,v in enumerate(obj):stack.append((v,loc+f'/{i}'))
    return records

def main(snapshot_dir=None):
    global SNAP, REG, PHASE, PILOT, FUENTES, SEM
    if snapshot_dir is not None:
        SNAP=pathlib.Path(snapshot_dir).resolve()
        REG=SNAP/'registro-investigacion'
        PHASE=REG/'replicacion/fase-1-roles'
        PILOT=REG/'piloto.csv'
        FUENTES=SNAP/'02-bibliografia/fuentes.csv'
        SEM=PHASE/'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'
    pilot=readcsv(PILOT)
    I={r['id'] for r in pilot if r.get('etapa2')=='I'}
    P={r['id'] for r in pilot if r.get('etapa1')=='P' and r.get('etapa2')!='I'}
    if len(I)!=198:raise SystemExit(f'Expected 198 I in local snapshot, got {len(I)}')
    w_to_ids,doi_to_ids=exact_maps(I,P)
    records=load_records(I,P,w_to_ids,doi_to_ids)
    records.sort(key=lambda r:(r['identity'],r['source_file'],r['object_locator']))
    byid=collections.defaultdict(list)
    for r in records:byid[r['identity']].append(r)
    coverage=[]
    for row in pilot:
        ident=row['id']
        if ident not in I:continue
        rr=byid.get(ident,[])
        if not rr:
            status='NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND'
            counts='';declared='';paths='';provider='';dates='';resp_count=0;empty=0;nonempty=0
        else:
            arrays=[tuple(x['refs']) if x['refs_valid'] else None for x in rr]
            distinct={a for a in arrays if a is not None}
            if any(a is None for a in arrays):status='EXPLICIT_FIELD_NONLIST'
            elif len(distinct)>1:status='MULTIPLE_DIFFERENT_LISTS'
            else:
                arr=next(iter(distinct),tuple())
                status='EXPLICIT_EMPTY_LIST' if len(arr)==0 else 'EXPLICIT_NONEMPTY_LIST'
            counts=';'.join(str(len(x['refs'])) if x['refs_valid'] else 'non-list' for x in rr)
            declared=';'.join(str(x['declared_count']) for x in rr)
            paths=';'.join(f"{x['source_file']}#{x['object_locator']}" for x in rr)
            provider=';'.join(sorted({x['provider'] for x in rr}))
            dates=';'.join(sorted({x['completed_cdmx'] or x['started_cdmx'] for x in rr if x['completed_cdmx'] or x['started_cdmx']}))
            resp_count=len(rr);empty=sum(1 for a in arrays if a==());nonempty=sum(1 for a in arrays if a and a is not None)
        coverage.append({'pilot_id':ident,'etapa1':row.get('etapa1',''),'etapa2':row.get('etapa2',''),
          'metadata_status':status,'provider':provider,'response_occurrences':resp_count,'explicit_empty_occurrences':empty,
          'explicit_nonempty_occurrences':nonempty,'referenced_works_count_by_response':counts,
          'declared_count_by_response':declared,'completed_or_started_cdmx':dates,'source_locators':paths,
          'interpretation':'Solo el campo de metadatos referenced_works de OpenAlex; no es bibliografía impresa ni decisión E-05.'})
    fields=list(coverage[0])
    with (ROOT/'coverage-i198.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(coverage)
    record_rows=[]
    unique_sources={}
    for r in records:
        refs=r['refs'] if r['refs_valid'] else []
        record_rows.append({'source_identity':r['identity'],'source_identity_match_basis':r['identity_match_basis'],'openalex_work_id':r['openalex_work_id'],'doi':r['doi'],
          'provider':r['provider'],'response_type':r['response_type'],'http_status':r['http_status'],
          'started_cdmx':r['started_cdmx'],'completed_cdmx':r['completed_cdmx'],'query_literal':r['query_literal'],
          'field_present':'yes','field_type':'list' if r['refs_valid'] else 'non-list',
          'referenced_works_count':len(refs) if r['refs_valid'] else '', 'declared_count':r['declared_count'],
          'unique_ref_ids':len(set(refs)) if r['refs_valid'] else '',
          'source_file':r['source_file'],'object_locator':r['object_locator']})
        unique_sources.setdefault(r['identity'],[]).append(r)
    with (ROOT/'metadata-occurrences.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(record_rows[0]));w.writeheader();w.writerows(record_rows)
    # One outgoing list per identity; identical duplicate query results remain in metadata-occurrences.csv.
    canon={}
    for ident,rr in unique_sources.items():
        lists={tuple(r['refs']) if r['refs_valid'] else None for r in rr}
        if len(lists)!=1:raise SystemExit(f'Different reference lists for same I identity {ident}')
        canon[ident]=rr[0]
    edges=[]
    for source,rec in sorted(canon.items()):
        if not rec['refs_valid']:continue
        for ordinal,raw_target in enumerate(rec['refs'],1):
            target_w=workid(raw_target)
            target_ids=set(w_to_ids.get(target_w,set()))
            target_doi_matches=set()
            # Map a cited W to a pilot identity only through a preserved exact response ID/DOI.
            for s in records:
                if s['openalex_work_id']==target_w and s['doi']:
                    target_doi_matches.update(doi_to_ids.get(normdoi(s['doi']),set()))
            target_ids.update(target_doi_matches)
            target_ids &= (I|P)
            for target in sorted(target_ids):
                match='exact_W_id' if target_w in I|P and target==target_w else 'exact_DOI_alias'
                edges.append({'source_i_id':source,'source_openalex_id':rec['openalex_work_id'],
                  'reference_ordinal':ordinal,'referenced_openalex_id':target_w,'target_pilot_id':target,
                  'target_stage':'I' if target in I else 'P','match_basis':match,
                  'source_metadata_file':rec['source_file'],'alias_evidence':'ID de obra registrado de forma exacta' if match=='exact_W_id' else 'DOI de OpenAlex archivado == DOI exacto del piloto o cruce semántico'})
    edges.sort(key=lambda x:(x['source_i_id'],int(x['reference_ordinal']),x['target_pilot_id']))
    with (ROOT/'matches-i-p-exact.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(edges[0]) if edges else ['source_i_id']);w.writeheader();w.writerows(edges)
    # Reconcile each target against the exact historical pending disposition, 1969 inventory,
    # and a versioned earlier pilot snapshot. Do not infer a decision from a citation.
    inventory_path=PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
    disposition_path=PHASE/'disposicion-saldo-historico-1791-20261224/disposicion-1791.csv'
    histpilot_path=PHASE/'formalizacion-r6-51-e1-etapa1-20261223/piloto-historico-326.csv'
    inventory=readcsv(inventory_path); disposition=readcsv(disposition_path); histpilot=readcsv(histpilot_path)
    disp_by_key={r.get('clave',''):r for r in disposition}
    inv_by_w={workid(r.get('id_openalex','')):r for r in inventory if workid(r.get('id_openalex',''))}
    hist_by_id={r.get('id',''):r for r in histpilot if r.get('id')}
    historical=[]
    for edge in edges:
        target_w=edge['referenced_openalex_id']; pilot_id=edge['target_pilot_id']
        inv=inv_by_w.get(target_w,{})
        canonical=inv.get('identidad','') or (target_w if target_w in disp_by_key else '')
        disp=disp_by_key.get(canonical,{}) or disp_by_key.get(target_w,{})
        hist=hist_by_id.get(target_w,{})
        if disp:
            status='PENDIENTE_EN_CORTE_2346' if disp.get('estado_piloto_congelado')=='SIN_FILA' and disp.get('marca_inventario_historica')=='P' else 'EN_DISPOSICION_1791_OTRO_ESTADO'
            evidence='disposicion-saldo-historico-1791-20261224/disposicion-1791.csv:'+str(disp.get('fila_csv',''))
            if inv: evidence+='; inventario-pd-1969.csv identidad='+canonical
        elif hist:
            status='DEFINITIVA_EN_PILOTO_HISTORICO_326'
            evidence='formalizacion-r6-51-e1-etapa1-20261223/piloto-historico-326.csv id='+target_w+' etapa2='+str(hist.get('etapa2',''))
        elif inv:
            status='INVENTARIO_PRESENTE_SIN_DISPOSICION_MATCH'
            evidence='campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv identidad='+canonical
        else:
            status='NO_LOCALIZADO_EN_ANCLAS_HISTORICAS_COMPROBADAS'
            evidence='Sin fila W exacta en el inventario de 1969 ni en la disposición histórica; ancla del piloto anterior no materializada'
        historical.append({**edge,'historical_canonical_key':canonical or pilot_id,
            'historical_status_from_archived_anchor':status,'historical_evidence_locator':evidence,
            'interpretation':'Una arista de referenced_works no es decisión de selección; el estado histórico procede solo del ancla archivada citada.'})
    with (ROOT/'historical-crosscheck.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(historical[0]));w.writeheader();w.writerows(historical)
    counts=collections.Counter(x['metadata_status'] for x in coverage)
    nonempty=[]
    for ident,r in canon.items():
        if r['refs_valid']:nonempty.append(r)
    refs_total=sum(len(r['refs']) for r in nonempty)
    refs_distinct=sum(len(set(r['refs'])) for r in nonempty)
    summary={'cohort_i':len(I),'cohort_p':len(P),'metadata_occurrences_with_explicit_field':len(records),
      'unique_i_identities_with_explicit_field':len(byid),'explicit_nonempty_i_identities':counts['EXPLICIT_NONEMPTY_LIST'],
      'explicit_empty_i_identities':counts['EXPLICIT_EMPTY_LIST'],'i_without_explicit_field':counts['NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND'],
      'unique_i_source_lists':len(canon),'total_reference_entries_after_source_dedup':refs_total,
      'unique_reference_ids_within_source_lists_sum':refs_distinct,'distinct_reference_ids_global':len({v for r in nonempty for v in r['refs']}),
      'unique_directed_exact_matches_to_i_or_p':len({(x['source_i_id'],x['referenced_openalex_id'],x['target_pilot_id']) for x in edges}),
      'match_edges_to_i':sum(x['target_stage']=='I' for x in edges),'match_edges_to_p':sum(x['target_stage']=='P' for x in edges),
      'exact_w_edges':sum(x['match_basis']=='exact_W_id' for x in edges),'exact_doi_alias_edges':sum(x['match_basis']=='exact_DOI_alias' for x in edges),
      'source_identity_list_conflicts':0,'historical_crosscheck_unique_targets':len({x['referenced_openalex_id'] for x in historical}),'historical_pending_unique_targets':len({x['referenced_openalex_id'] for x in historical if x['historical_status_from_archived_anchor']=='PENDIENTE_EN_CORTE_2346'}),'historical_pending_edges':sum(x['historical_status_from_archived_anchor']=='PENDIENTE_EN_CORTE_2346' for x in historical),'historical_definitive_unique_targets':len({x['referenced_openalex_id'] for x in historical if x['historical_status_from_archived_anchor']=='DEFINITIVA_EN_PILOTO_HISTORICO_326'}),'historical_definitive_edges':sum(x['historical_status_from_archived_anchor']=='DEFINITIVA_EN_PILOTO_HISTORICO_326' for x in historical),'note':'referenced_works de OpenAlex es una lista indexada de identificadores de referencias. No es una bibliografía completa o impresa ni una ronda de cribado por citas.'}
    (ROOT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--snapshot-dir',default=str(DEFAULT_SNAP),help='snapshot root containing registro-investigacion and 02-bibliografia')
    main(ap.parse_args().snapshot_dir)
