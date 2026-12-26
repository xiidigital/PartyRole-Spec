#!/usr/bin/env python3
"""Read-only integrity checks for the archived referenced_works census."""
import argparse, csv, json, hashlib, pathlib, collections
ROOT=pathlib.Path(__file__).resolve().parent
DEFAULT_SNAP=pathlib.Path('.')
SNAP=DEFAULT_SNAP
def csvrows(name):
    with (ROOT/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def state(field):
    if field is ABSENT:return 'NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND'
    if not isinstance(field,list):return 'EXPLICIT_FIELD_NONLIST'
    return 'EXPLICIT_EMPTY_LIST' if not field else 'EXPLICIT_NONEMPTY_LIST'
ABSENT=object()
def exact_resolve(w, wmap, doimap, doi=''):
    out=set(wmap.get(w,set()))
    if doi:out.update(doimap.get(doi,set()))
    return out

def main(snapshot_dir=None):
    global SNAP
    if snapshot_dir is not None: SNAP=pathlib.Path(snapshot_dir).resolve()
    im=json.loads((ROOT/'inputs-sha256.json').read_text(encoding='utf-8'))
    for x in im:
        p=SNAP/x['path']; data=p.read_bytes()
        assert len(data)==x['bytes'] and hashlib.sha256(data).hexdigest()==x['sha256'], f'input hash mismatch: {x["path"]}'
    cov=csvrows('coverage-i198.csv'); occ=csvrows('metadata-occurrences.csv'); edges=csvrows('matches-i-p-exact.csv'); historical=csvrows('historical-crosscheck.csv'); full=csvrows('full-intersection-w1241.csv'); fullsum=json.loads((ROOT/'full-intersection-summary.json').read_text(encoding='utf-8'))
    phase=SNAP/'registro-investigacion/replicacion/fase-1-roles'
    hmanifest=json.loads((phase/'disposicion-saldo-historico-1791-20261224/manifiesto.json').read_text(encoding='utf-8'))
    assert hmanifest['conteos']['universo']==2346 and hmanifest['conteos']['pendientes_historicos']==1791
    assert hmanifest['anclas']['PILOTO_CONGELADO']['blob']=='a7a5369a95c78b47ab14dc11ddc3f26adcfc6010'
    assert hmanifest['anclas']['INVENTARIO1969']['blob']=='f281d75879a8c94e7334468c3f952f7e4f6a0953'
    invbytes=(phase/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv').read_bytes()
    gitblob=hashlib.sha1(b'blob '+str(len(invbytes)).encode()+b'\0'+invbytes).hexdigest()
    assert gitblob==hmanifest['anclas']['INVENTARIO1969']['blob']

    summ=json.loads((ROOT/'summary.json').read_text(encoding='utf-8'))
    assert len(cov)==198 and len({x['pilot_id'] for x in cov})==198
    c=collections.Counter(x['metadata_status'] for x in cov)
    assert c=={'NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND':170,'EXPLICIT_NONEMPTY_LIST':26,'EXPLICIT_EMPTY_LIST':2},c
    assert len(occ)==30 and len({x['source_identity'] for x in occ})==28
    assert collections.Counter(x['response_type'] for x in occ)=={'direct-metadata-response':26,'search-response-record':4}
    # Every repeated metadata occurrence for one I must preserve the identical list cardinality.
    for ident in {x['source_identity'] for x in occ}:
        rr=[x for x in occ if x['source_identity']==ident]
        assert len({(x['field_type'],x['referenced_works_count']) for x in rr})==1, f'conflicting list for {ident}'
    assert sum(int(x['referenced_works_count'] or 0) for x in {r['source_identity']:r for r in occ}.values())==1300
    assert len(edges)==20 and len({(x['source_i_id'],x['referenced_openalex_id'],x['target_pilot_id']) for x in edges})==20
    assert len(historical)==20 and len({x['referenced_openalex_id'] for x in historical})==7
    hp=[x for x in historical if x['historical_status_from_archived_anchor']=='PENDIENTE_EN_CORTE_2346']
    hd=[x for x in historical if x['historical_status_from_archived_anchor']=='DEFINITIVA_EN_PILOTO_HISTORICO_326']
    assert len(hp)==3 and len({x['referenced_openalex_id'] for x in hp})==3
    assert len(hd)==17 and len({x['referenced_openalex_id'] for x in hd})==4
    assert {x['referenced_openalex_id'] for x in hp}=={'W2338556835','W4379801496','W7239627625'}
    assert {x['historical_canonical_key'] for x in hp}=={'SRC-S-1032','W4379801496','W7239627625'}
    assert collections.Counter(x['target_stage'] for x in edges)=={'I':20}
    assert collections.Counter(x['match_basis'] for x in edges)=={'exact_W_id':19,'exact_DOI_alias':1}
    assert summ['cohort_i']==198 and summ['unique_i_identities_with_explicit_field']==28
    assert summ['explicit_nonempty_i_identities']==26 and summ['explicit_empty_i_identities']==2
    assert summ['i_without_explicit_field']==170 and summ['total_reference_entries_after_source_dedup']==1300
    assert summ['distinct_reference_ids_global']==1241 and summ['unique_directed_exact_matches_to_i_or_p']==20
    assert summ['historical_crosscheck_unique_targets']==7 and summ['historical_pending_unique_targets']==3
    assert summ['historical_pending_edges']==3 and summ['historical_definitive_unique_targets']==4
    assert summ['historical_definitive_edges']==17
    assert len(full)==1241 and len({x['referenced_work_id'] for x in full})==1241
    assert sum(int(x['indexed_reference_appearances']) for x in full)==1300
    fc=collections.Counter(x['current_official_status'] for x in full)
    fa=collections.Counter(); hc=collections.Counter(); ha=collections.Counter()
    for x in full:
        fa[x['current_official_status']]+=int(x['indexed_reference_appearances'])
        hc[x['historical_membership_status']]+=1
        ha[x['historical_membership_status']]+=int(x['indexed_reference_appearances'])
    assert fc=={'UNMATCHED_NO_EXACT_ALIAS':1211,'P':23,'I':7},fc
    assert fa=={'UNMATCHED_NO_EXACT_ALIAS':1253,'P':27,'I':20},fa
    assert hc=={'NOT_ESTABLISHED_FROM_ARCHIVED_ANCHORS':1211,'PENDING_DISPOSITION_1791':26,'DEFINITIVE_OR_RECORDED_IN_PILOT_HISTORIC_326':4},hc
    assert ha=={'NOT_ESTABLISHED_FROM_ARCHIVED_ANCHORS':1253,'PENDING_DISPOSITION_1791':30,'DEFINITIVE_OR_RECORDED_IN_PILOT_HISTORIC_326':17},ha
    assert not any(x['current_official_status'] in {'E1','E2','D','A','AMBIGUOUS_EXACT_KEYS'} for x in full)
    assert fullsum['unique_reference_W']==1241 and fullsum['reference_appearances']==1300
    assert fullsum['current_status_unique']==dict(sorted(fc.items()))
    assert fullsum['current_status_appearances']==dict(sorted(fa.items()))
    assert fullsum['historical_relation_unique']==dict(sorted(hc.items()))
    assert fullsum['historical_relation_appearances']==dict(sorted(ha.items()))
    fby={x['referenced_work_id']:x for x in full}
    assert fby['W2338556835']['matched_canonical_key']=='SRC-S-1032' and fby['W2338556835']['current_official_status']=='I'
    assert fby['W4379801496']['matched_canonical_key']=='W4379801496' and fby['W4379801496']['current_official_status']=='I'
    assert 'Alias DOI exacto normalizado enlaza SRC-0232;SRC-S-1032' in fby['W2338556835']['exact_match_basis']
    assert 'Alias DOI exacto normalizado enlaza SRC-0254;W4379801496' in fby['W4379801496']['exact_match_basis']
    assert fby['W2108234081']['indexed_reference_appearances']=='4' and fby['W2108234081']['matched_canonical_key']=='SRC-029'
    assert all(not x['matched_canonical_key'] for x in full if x['current_official_status']=='UNMATCHED_NO_EXACT_ALIAS')
    # Negative controls: missing != explicit empty; duplicate search result does not create a second source list;
    # an unrecognized title is not a key and cannot resolve to an I/P identity.
    assert state(ABSENT)=='NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND'
    assert state([])=='EXPLICIT_EMPTY_LIST' and state(['W1'])=='EXPLICIT_NONEMPTY_LIST'
    assert state(ABSENT)!=state([])
    two=[x for x in occ if x['source_identity']=='SRC-0001']
    assert len(two)==2 and two[0]['referenced_works_count']==two[1]['referenced_works_count']=='50'
    assert len({x['source_identity'] for x in two})==1
    wmap={'W1':{'I-1'}}; doimap={'10.example/x':{'I-2'}}
    assert exact_resolve('W-UNKNOWN',wmap,doimap)==set() # title text is not accepted by the resolver
    assert exact_resolve('W1',wmap,doimap)=={'I-1'}
    # Historical negative: a current I edge without an archived pending-row match is not relabeled pending.
    assert not any(x['referenced_openalex_id']=='W4200230695' and x['historical_status_from_archived_anchor']=='PENDIENTE_EN_CORTE_2346' for x in historical)
    print('OK: hashes verified; 198 I; 28 explicit sources (26 nonempty, 2 empty), 170 absent; 1,300 refs; 20 exact I edges; full intersection 1,241 W/1,300 appearances: 30 mapped (23 P, 7 I), 1,211 unresolved; 26 pending-cut and 4 definitive; inventory blob verified; negatives passed.')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--snapshot-dir',default=str(DEFAULT_SNAP),help='snapshot root containing registro-investigacion and 02-bibliografia')
    main(ap.parse_args().snapshot_dir)
