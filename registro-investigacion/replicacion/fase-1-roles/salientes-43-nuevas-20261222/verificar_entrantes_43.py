#!/usr/bin/env python3
"""Verificación offline de identidad, integridad, cobertura y pendientes entrantes."""
from __future__ import annotations
import csv, hashlib, json, re, subprocess, sys
from pathlib import Path
from collections import Counter

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'citas-entrantes-43'
def readcsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def fail_if(cond,msg):
    if cond: raise AssertionError(msg)
def validate_page(d,seed_id,pagenum):
    assert d['seed_id']==seed_id and d['page']==pagenum
    assert d['http_status']==200 and d['filter']==f"cites:{seed_id},to_publication_date:2026-12-12"
    assert d['per_page']==100 and d['returned_rows']==len(d['results'])
    blob=json.dumps({'meta':{'count':d['declared_total']},'results':d['results']},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
    assert hashlib.sha256(blob).hexdigest()==d['sanitized_page_sha256']
    assert 'Authorization' not in d['request_url_without_credentials'] and 'api_key' not in d['request_url_without_credentials']
    assert '[cursor opaco redactado]' not in d['request_url_without_credentials'] or pagenum>1
def negative_checks(sample, wid):
    tests=[]
    x=dict(sample);x['seed_id']='W0000000000'
    try:validate_page(x,wid,sample['page'])
    except AssertionError:tests.append('sustitución de ID de semilla')
    else:raise AssertionError('negativo no detectó ID sustituido')
    x=dict(sample);x['page']=sample['page']+1
    try:validate_page(x,wid,sample['page'])
    except AssertionError:tests.append('número de página off-by-one')
    else:raise AssertionError('negativo no detectó página off-by-one')
    x=dict(sample);x['sanitized_page_sha256']='0'*64
    try:validate_page(x,wid,sample['page'])
    except AssertionError:tests.append('sustitución de huella')
    else:raise AssertionError('negativo no detectó huella sustituida')
    return tests
def main():
    subprocess.run([sys.executable,str(ROOT/'consolidar_entrantes_43.py')],check=True,cwd=ROOT.parents[3],stdout=subprocess.DEVNULL)
    seeds=readcsv(ROOT/'semillas-43.csv'); assert len(seeds)==43 and len({x['pilot_id'] for x in seeds})==43
    manifest=json.loads((DATA/'manifest.json').read_text(encoding='utf-8'))
    assert manifest['identities']==43 and manifest['complete']==43 and manifest['partial_or_error']==0 and manifest['resolutions']==11
    resolutions=json.loads((DATA/'resoluciones-doi.json').read_text(encoding='utf-8'))['records']
    assert len(resolutions)==11 and len({x['doi_requested'] for x in resolutions})==11
    for x in resolutions:
        assert x['http_status']==200 and x['identity_exact'] is True
        assert re.fullmatch(r'W\d+',x['returned_openalex_id'])
        response={'id':'https://openalex.org/'+x['returned_openalex_id'],'doi':x['doi_returned'],'title':x['title'],'publication_year':x['publication_year']}
        h=hashlib.sha256(json.dumps(response,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        assert h==x['response_sha256']
        assert 'api_key' not in x['request_url_without_credentials'] and 'Authorization' not in x['request_url_without_credentials']
    pages=[]
    for rec in manifest['receipts']:
        assert rec['status']=='complete' and rec['pages']
        for x in rec['pages']:
            d=json.loads((DATA/f"{rec['seed_id']}-p{x['page']}.json").read_text(encoding='utf-8'))
            validate_page(d,rec['seed_id'],x['page']);pages.append(d)
    assert len(pages)==53 and all(x['http_status']==200 for x in pages)
    assert sum(x['returned_rows'] for x in pages)==1497
    assert sum(1 for x in manifest['receipts'] if len(x['pages'])>1)==2
    assert [x['page'] for x in pages if x['seed_id']=='W2039048406']==list(range(1,10))
    assert [x['page'] for x in pages if x['seed_id']=='W4200230695']==[1,2,3]
    pairs=readcsv(ROOT/'pares-entrantes-43.csv'); coverage=readcsv(ROOT/'cobertura-entrante-43.csv'); cross=readcsv(ROOT/'cruce-identidades-entrantes.csv')
    assert len(pairs)==1497 and len(coverage)==43 and all(x['status']=='completa' for x in coverage)
    assert len({(x['seed_id'],x['citing_openalex_id']) for x in pairs})==1497
    assert len(cross)==1467 and len({x['citing_openalex_id'] for x in cross})==1467
    assert sum(x['exact_pilot_id_match']=='sí' for x in cross)==37
    assert sum(x['exact_prior_citation_id_match']=='sí' for x in cross)==122
    assert sum(x['disposition'].startswith('candidato pendiente') for x in cross)==1345
    assert all(x['disposition']!='incluido por cita' for x in cross)
    test=negative_checks(pages[0],pages[0]['seed_id'])
    s=json.loads((ROOT/'saldo-entrante-43.json').read_text(encoding='utf-8'))
    assert s['seed_identities']==43 and s['pages_http_200']==53 and s['incoming_directed_pairs']==1497
    print(json.dumps({'resultado':'OK','doi_exact_resolutions':11,'seed_receipts_complete':'43/43','http_200_pages':53,'incoming_pairs':1497,'unique_citing_ids':1467,'pilot_exact_id_matches':37,'prior_R1_R5_exact_id_matches':122,'new_exact_ids_pending':1345,'negative_controls':test},ensure_ascii=False,sort_keys=True))
if __name__=='__main__':main()
