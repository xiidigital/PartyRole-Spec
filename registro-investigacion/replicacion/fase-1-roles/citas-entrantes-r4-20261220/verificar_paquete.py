#!/usr/bin/env python3
"""Verificador offline, read-only, de las cinco consultas de citas entrantes R4."""
from __future__ import annotations
import csv, json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
EXPECTED={"W4206325157":(14,14),"W3161906559":(86,86),"W2998269553":(0,0),"W2133727307":(53,53),"W3204449497":(1,1)}
def main()->int:
    pairs=[]
    for seed,(total,count) in EXPECTED.items():
        f=ROOT/'datos'/f'{seed}-p1.json'; d=json.loads(f.read_text(encoding='utf-8'))
        assert d['seed_id']==seed and d['http_status']==200
        assert d['declared_total']==total and d['returned_rows']==count==len(d['results'])
        assert d['has_more'] is False and d['page']==1 and d['per_page']==100
        assert d['filter']==f'cites:{seed},to_publication_date:2026-12-12'
        blob=json.dumps(d,ensure_ascii=False)
        assert 'next_cursor' not in blob and 'Authorization' not in blob and 'OPENALEX_API_KEY' not in blob
        assert len(d['results'])<100
        for n,r in enumerate(d['results'],1):
            assert set(r)=={'citing_openalex_id','doi','title','publication_year','authors'}
            assert r['citing_openalex_id'].startswith('W') and r['title'] and r['publication_year'] and r['authors']
            pairs.append((seed,n,r['citing_openalex_id']))
    with (ROOT/'cribado-r4.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    assert len(rows)==len(pairs)==154
    assert {(r['seed_id'],int(r['ordinal']),r['citing_openalex_id']) for r in rows}==set(pairs)
    assert all(r['page']=='1' and r['reason'] and r['stage2_status'] and r['formal_inclusion']=='no decidida' for r in rows)
    assert all(r['stage1_decision'] in {'P','E1','D'} for r in rows)
    from collections import Counter
    counts=Counter(r['stage1_decision'] for r in rows)
    assert counts=={'P':111,'E1':23,'D':20},counts
    ids=Counter(r['citing_openalex_id'] for r in rows)
    assert sum(ids.values())==154 and len(ids)==153
    assert [(k,v) for k,v in ids.items() if v>1]==[('W3199651620',2)]
    assert sum(r['prior_match']=='sí' for r in rows)==20
    print('VERIFICADO: 5 HTTP 200; 154/154 apariciones y locators; 153 IDs (1 repetido entre semillas); 111 P, 23 E1, 20 D previos; sin continuación ni inclusión formal.')
    return 0
if __name__=='__main__': raise SystemExit(main())
