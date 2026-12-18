#!/usr/bin/env python3
"""Offline structural and E-05 checks for this local candidate."""
import csv, json
from collections import defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parent
m=json.loads((ROOT/'execution_manifest.json').read_text(encoding='utf-8'))
assert m['cutoff']=='2026-12-12'
assert 'value not read' in m.get('openalex_secret','')
assert len(m['queries'])==6 and all(e['http_status']==200 for e in m['queries'])
assert all(not any(k.lower() in ('cursor','next_cursor','cursor_value') for k in e) for e in m['queries'])
assert all('omitted' in e.get('pagination','').lower() for e in m['queries'])
pages=[]
for e in m['queries']:
    raw=json.loads((ROOT/e['response_file']).read_text(encoding='utf-8'))
    if e['provider']=='openalex':
        got=raw.get('results',[]); total=raw.get('meta',{}).get('count'); nxt=bool(e.get('next_page_available'))
    else:
        got=raw.get('message',{}).get('items',[]); total=raw.get('message',{}).get('total-results'); nxt=bool(e.get('next_page_available'))
    def has_cursor_key(obj):
        if isinstance(obj,dict): return any('cursor' in k.lower() or has_cursor_key(v) for k,v in obj.items())
        if isinstance(obj,list): return any(has_cursor_key(v) for v in obj)
        return False
    assert not has_cursor_key(raw), 'opaque cursor key/value remains in saved response'
    assert len(got)==e['rows_returned']==100 and total==e['total_declared'] and nxt==e['next_page_available']
    pages.append((e['provider'],e['query_id'],e['page']))
assert set(pages)=={('openalex','role_conceptual_modelling',1),('openalex','role_conceptual_modelling',2),('openalex','role_conceptual_modeling',1),('openalex','role_conceptual_modeling',2),('crossref','role_conceptual_modelling',1),('crossref','role_conceptual_modeling',1)}
with (ROOT/'decisiones_titulo.csv').open(encoding='utf-8',newline='') as f: decisions=list(csv.DictReader(f))
with (ROOT/'resumen_paginas.csv').open(encoding='utf-8',newline='') as f: summaries=list(csv.DictReader(f))
with (ROOT/'deduplicacion_trazable.csv').open(encoding='utf-8',newline='') as f: cross=list(csv.DictReader(f))
assert len(decisions)==600 and len(summaries)==6
assert all(r['texto_completo_cotejado']=='no' and r['decision_final_corpus']=='pendiente; E-08 no ratificada' for r in decisions)
assert sum(bool(r['doi_normalizado']) for r in decisions)==532
assert len({r['doi_normalizado'] for r in decisions if r['doi_normalizado']})==349
assert sum(not r['doi_normalizado'] for r in decisions)==68
by={(r['proveedor'],r['cadena_id'],int(r['pagina'])):r for r in summaries}
expected=[('openalex','role_conceptual_modelling',1,12),('openalex','role_conceptual_modeling',1,12),('openalex','role_conceptual_modelling',2,4),('openalex','role_conceptual_modeling',2,4),('crossref','role_conceptual_modelling',1,1),('crossref','role_conceptual_modeling',1,4)]
for provider,q,p,want in expected: assert int(by[(provider,q,p)]['pertinentes_titulo'])==want
for q in ('role_conceptual_modelling','role_conceptual_modeling'):
    assert 'continuar' in by[('openalex',q,1)]['decision_parada']
    assert '<10%' in by[('openalex',q,2)]['decision_parada']
    assert '<10%' in by[('crossref',q,1)]['decision_parada']
groups=defaultdict(list)
for r in cross: groups[r['clave_dedup']].append(r)
assert len(groups)==383
assert sum(len(v)>1 for v in groups.values())==204
assert sum(len(v)-1 for v in groups.values() if len(v)>1)==217
doi_groups={k:v for k,v in groups.items() if k.startswith('doi:')}
assert sum(len({r['proveedor'] for r in v})>1 for v in doi_groups.values())==13
assert sum(len({r['cadena_id'] for r in v})>1 for v in doi_groups.values())==170
print('verify_package: PASS; 600 rows, 6 pages, E-05 stops, DOI crosswalk, and pending-only decisions verified')
