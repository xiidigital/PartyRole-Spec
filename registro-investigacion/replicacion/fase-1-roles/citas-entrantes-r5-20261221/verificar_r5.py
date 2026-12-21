#!/usr/bin/env python3
"""Valida recibos, filas, locators y agregados de R5 sin modificar evidencia."""
import csv,json,glob,os,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
IDS=['W1577370705','W2213201536','W2019546779','W2130485792','W2171475148','W4387492937','W4400020954','W4385073874','W4311858218','W4405376743','W7140189198','W4319881075','W3199651620','W2145906432','W2160536524']
files=list((R/'datos').glob('W*-p*.json')); pages={}; total=0
for p in files:
 d=json.loads(p.read_text()); assert d['http_status']==200 and d['error'] is None
 assert d['page']>=1 and d['per_page']==100 and d['filter']==f"cites:{d['seed_id']},to_publication_date:2026-12-12"
 assert d['returned_rows']==len(d['results'])
 assert p.name==f"{d['seed_id']}-p{d['page']}.json"
 pages.setdefault(d['seed_id'],[]).append(d); total+=len(d['results'])
assert set(pages)==set(IDS) and len(files)==17
for seed,ps in pages.items():
 ps.sort(key=lambda x:x['page']); assert [x['page'] for x in ps]==list(range(1,len(ps)+1))
 assert all(x['declared_total']==ps[0]['declared_total'] for x in ps)
 assert sum(x['returned_rows'] for x in ps)==ps[0]['declared_total'], (seed,ps[0]['declared_total'],sum(x['returned_rows'] for x in ps))
 assert ps[-1]['has_more'] is False
rows=list(csv.DictReader((R/'cribado-r5.csv').open(encoding='utf-8')))
keys=[(x['semilla_id'],int(x['pagina']),int(x['ordinal'])) for x in rows]
assert len(rows)==total==464 and len(keys)==len(set(keys))
assert all(x['decision_titular'] in {'D','P','E1'} and x['motivo'] for x in rows)
assert {k:sum(x['decision_titular']==k for x in rows) for k in ('D','P','E1')}=={'D':67,'P':94,'E1':303}
assert hashlib.sha256((R/'cribado-r5.csv').read_bytes()).hexdigest()=='470af74a2709e53a268330231acb49563c7d0b4b59c65d6e1b6f0d97cd19ccc5'
s=json.loads((R/'resumen-r5.json').read_text());assert s['appearances']==464 and s['pages']==17 and s['seed_count']==15
print(json.dumps({'status':'OK','pages':len(files),'appearances':len(rows),'seeds':len(pages),'checks':['HTTP/error','page identity','declared totals exhausted','locator uniqueness','decision/motive','summary consistency']},ensure_ascii=False))
