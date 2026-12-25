#!/usr/bin/env python3
"""Verifica identidad, corte, huella y terminalidad de los dos recibos públicos."""
import hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parent
expected={'W7239473325':('SRC-0236','Exploring the Ontology of Pandemic',28),'W7225471760':('SRC-0237','The Ontology of Fields as a Foundation for Conceptual Modeling',14)}
refs=[]
for w,(src,title,n) in expected.items():
    m=json.loads((P/f'{w}-metadata.json').read_text()); r=json.loads((P/f'{w}-p1.json').read_text())
    assert m['http_status']==r['http_status']==200 and m['seed_id']==r['seed_id']==w and m['pilot_id']==r['pilot_id']==src
    assert m['metadata']['id']=='https://openalex.org/'+w and m['metadata']['title']==title and m['metadata']['doi'] is None
    assert m['metadata']['publication_year']==2024 and m['metadata']['cited_by_count']==0
    out=m['metadata']['referenced_works']; assert m['metadata']['referenced_works_count']==len(out)==len(set(out))==n
    refs.extend(out)
    assert r['filter']==f'cites:{w},to_publication_date:2026-12-12' and r['auth']=='sin credenciales' and r['page']==1 and r['per_page']==100
    assert r['has_more'] is False and r['declared_total']==r['returned_rows']==0 and r['results']==[]
    stored=r.pop('sanitized_page_sha256'); assert stored==hashlib.sha256(json.dumps(r,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    assert all('api_key' not in x and 'mailto' not in x for x in (r['request_url_without_credentials'],m['request_url_without_credentials']))
assert len(refs)==42 and len(set(refs))==41
print('OK: dos recibos terminales, cero entrantes, 42 pares salientes de índice, 41 W distintas')
