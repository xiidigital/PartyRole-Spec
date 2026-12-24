#!/usr/bin/env python3
"""Deterministic, offline OpenAlex transport planner."""
from pathlib import Path
import csv, json, hashlib
from urllib.parse import urlencode

PKG = Path(__file__).resolve().parent
SOURCE = PKG / 'consultas-planificadas-si-autorizacion.csv'
LOGICAL_LOTS = PKG / 'lotes-disjuntos.csv'
SELECT = 'id,doi,title,publication_date,abstract_inverted_index,authorships,primary_location,open_access,best_oa_location,type,locations'
MAX_URL_LENGTH = 8192

def read(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def write(p, rows, fields):
    with p.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def doi_filter_value(value):
    value=value.strip().lower()
    for prefix in ('https://doi.org/','http://doi.org/','https://dx.doi.org/','http://dx.doi.org/'):
        if value.startswith(prefix): value=value[len(prefix):]; break
    return 'https://doi.org/' + value

def make_list_url(endpoint, filter_value):
    return endpoint + '?' + urlencode({'filter': filter_value, 'per_page': '100', 'select': SELECT})

def build():
    rows = read(SOURCE); logical = read(LOGICAL_LOTS)
    oa = [r for r in rows if r['ruta_consulta'] == 'OPENALEX_ID']
    doi = [r for r in rows if r['ruta_consulta'] == 'DOI_EXACTO']
    assert len(rows) == 1708 and len(oa) == 1407 and len(doi) == 301
    calls, members = [], []
    for start in range(0, len(oa), 100):
        batch = oa[start:start + 100]; call = f'OPENALEX-ID-{start//100+1:02d}'
        ids = [r['id_openalex'] for r in batch]
        assert len(ids) <= 100 and len(ids) == len(set(ids))
        calls.append(dict(call_id=call, transport='OPENALEX_ID_LIST', endpoint='https://api.openalex.org/works',
                          filter_value='ids.openalex:' + '|'.join(ids), per_page=100, member_count=len(batch), request_key='', select=SELECT))
        for r in batch:
            members.append(dict(call_id=call, transport='OPENALEX_ID_LIST', cohorte=r['cohorte'], identidad=r['identidad'],
                                id_openalex=r['id_openalex'], doi=r['doi'], clave_consulta=r['clave_consulta'], titulo=r['titulo']))
    for start in range(0, len(doi), 100):
        batch = doi[start:start + 100]; call = f'DOI-LIST-{start//100+1:02d}'
        values = [doi_filter_value(r['doi']) for r in batch]
        assert len(values) <= 100 and len(values) == len(set(v.lower() for v in values))
        assert all(v and '|' not in v for v in values)
        calls.append(dict(call_id=call, transport='DOI_LIST', endpoint='https://api.openalex.org/works',
                          filter_value='doi:' + '|'.join(values), per_page=100, member_count=len(batch), request_key='', select=SELECT))
        for r in batch:
            members.append(dict(call_id=call, transport='DOI_LIST', cohorte=r['cohorte'], identidad=r['identidad'],
                                id_openalex='', doi=r['doi'], clave_consulta=r['clave_consulta'], titulo=r['titulo']))
    calls.sort(key=lambda r:r['call_id']); members.sort(key=lambda r:r['call_id'])
    write(PKG/'transport-calls.csv', calls, list(calls[0]))
    write(PKG/'transport-membership.csv', members, list(members[0]))
    url_lengths = [len(make_list_url(c['endpoint'], c['filter_value'])) for c in calls]
    assert max(url_lengths) <= MAX_URL_LENGTH
    manifest = {'mode':'OFFLINE_PLAN_ONLY', 'original_requests':len(rows), 'openalex_id_members':len(oa), 'doi_exact_members':len(doi),
                'id_list_calls':sum(r['transport']=='OPENALEX_ID_LIST' for r in calls),
                'id_call_sizes':[int(r['member_count']) for r in calls if r['transport']=='OPENALEX_ID_LIST'],
                'doi_list_calls':sum(r['transport']=='DOI_LIST' for r in calls),
                'doi_list_sizes':[int(r['member_count']) for r in calls if r['transport']=='DOI_LIST'],
                'total_transport_calls':len(calls), 'max_encoded_url_length':max(url_lengths), 'max_url_length_guard':MAX_URL_LENGTH,
                'doi_or_filter_documentation':['https://help.openalex.org/data/works/dois/','https://help.openalex.org/how-to/api-recipes/'],
                'doi_filter_semantics':'Matches primary work DOI or locations[].doi; location-only match is recorded as an edition discrepancy and never treated as an exact-edition abstract match.',
                'doi_plan':'Batch exact DOI filters in groups <=100; reconcile every requested DOI independently against primary DOI and locations DOI.',
                'logical_adjudication_batches_unchanged':len(logical),
                'source_sha256':{'requests':sha(SOURCE),'logical_lots':sha(LOGICAL_LOTS),'cohort_ledger':sha(PKG/'ledger-cohortes.json')},
                'transport_files_sha256':{'calls':sha(PKG/'transport-calls.csv'),'membership':sha(PKG/'transport-membership.csv')}}
    (PKG/'transport-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return manifest

def verify():
    source=read(SOURCE); calls=read(PKG/'transport-calls.csv'); members=read(PKG/'transport-membership.csv')
    m=json.loads((PKG/'transport-manifest.json').read_text(encoding='utf-8')); logical=read(LOGICAL_LOTS)
    assert len(source)==len(members)==1708 and len({r['clave_consulta'] for r in members})==1708
    src={r['clave_consulta']:r for r in source}; mem={r['clave_consulta']:r for r in members}
    assert set(src)==set(mem)
    for key, original in src.items():
        transported=mem[key]
        assert all(transported[k]==original[k] for k in ('cohorte','identidad','id_openalex','doi','clave_consulta','titulo'))
    idcalls=[r for r in calls if r['transport']=='OPENALEX_ID_LIST']; doicalls=[r for r in calls if r['transport']=='DOI_LIST']
    assert len(idcalls)==15 and [int(r['member_count']) for r in idcalls]==[100]*14+[7]
    assert len(doicalls)==4 and [int(r['member_count']) for r in doicalls]==[100,100,100,1]
    assert len(calls)==19 and sum(int(r['member_count']) for r in calls)==1708
    for c in idcalls:
        values=c['filter_value'].removeprefix('ids.openalex:').split('|')
        assert len(values)==int(c['member_count'])<=100 and len(values)==len(set(values))
        actual={r['id_openalex'] for r in members if r['call_id']==c['call_id']}
        assert set(values)==actual and c['select']==SELECT
    for c in doicalls:
        values=c['filter_value'].removeprefix('doi:').split('|')
        assert len(values)==int(c['member_count'])<=100 and len(values)==len(set(v.lower() for v in values))
        actual={doi_filter_value(r['doi']) for r in members if r['call_id']==c['call_id']}
        assert set(values)==actual and c['select']==SELECT
        assert all('|' not in value and value for value in values)
    lengths=[len(make_list_url(c['endpoint'],c['filter_value'])) for c in calls]
    assert max(lengths)<=MAX_URL_LENGTH and m['max_encoded_url_length']==max(lengths)
    assert len({r['call_id'] for r in calls})==len(calls)
    assert len(logical)==18 and m['logical_adjudication_batches_unchanged']==18
    assert m['source_sha256']=={'requests':sha(SOURCE),'logical_lots':sha(LOGICAL_LOTS),'cohort_ledger':sha(PKG/'ledger-cohortes.json')}
    assert m['transport_files_sha256']=={'calls':sha(PKG/'transport-calls.csv'),'membership':sha(PKG/'transport-membership.csv')}
    return {'ok':True,'original_requests':1708,'id_list_calls':15,'id_list_sizes':[int(r['member_count']) for r in idcalls],
            'doi_list_calls':4,'doi_list_sizes':[int(r['member_count']) for r in doicalls], 'transport_calls':19,
            'max_encoded_url_length':max(lengths),'logical_lots':18}

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(); p.add_argument('command',choices=['build','verify']); a=p.parse_args()
    print(json.dumps(build() if a.command=='build' else verify(),ensure_ascii=False,indent=2))
