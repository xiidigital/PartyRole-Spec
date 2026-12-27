#!/usr/bin/env python3
"""Verifica seis blobs congelados y las siete filas adjudicadas, sin red."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import subprocess

here=Path(__file__).resolve().parent
m=json.loads((here/'manifest.json').read_text(encoding='utf-8'))
ap=argparse.ArgumentParser()
ap.add_argument('--base',type=Path,help='árbol materializado del corte indicado')
args=ap.parse_args()
actual=[]
for i in m['inputs']:
    p=i['path']
    b=(args.base/p).read_bytes() if args.base else subprocess.check_output(['git','show',f"{m['commit']}:{p}"])
    assert len(b)==i['bytes'],p
    assert hashlib.sha256(b).hexdigest()==i['sha256'],p
    assert hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()==i['git_blob'],p
    if p.endswith(('/ledger-6.csv','/ledger-1.csv')):
        actual.extend(csv.DictReader(io.StringIO(b.decode('utf-8'))))
exp=m['expected']
assert len(actual)==len(exp)==7
assert len({r['W'] for r in actual})==len({r['DOI'] for r in actual})==7
assert [r['SRC_propuesto'] for r in exp]==[f'SRC-{n:04d}' for n in range(405,412)]
actual.sort(key=lambda r:r['SRC_propuesto'])
assert [{k:r[k] for k in e} for r,e in zip(actual,exp)]==exp
assert all(r['delta_fijo']=='0' and r['lectura']=='DOBLE_COTEJO_EXACTO_RATIFICADO' and r['propuesta']=='I_PARCIAL_NUEVA_RONDA_EXTERNA' for r in actual)
rq_counts={rq:sum(rq in r['rq'].split(';') for r in actual) for rq in ('RQ-01','RQ-03','RQ-04','RQ-05','RQ-06')}
assert rq_counts=={'RQ-01':0,'RQ-03':7,'RQ-04':4,'RQ-05':6,'RQ-06':7}
print(json.dumps({'commit':m['commit'],'insumos':len(m['inputs']),'I_externas':len(actual),'RQ_explicitas':rq_counts,'delta_fijo':0,'verificacion':'OK'},ensure_ascii=False,indent=2))
