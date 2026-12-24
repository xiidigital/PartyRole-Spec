#!/usr/bin/env python3
"""Comprueba identidad y procedencia contra el CSV original fijado, sin consultar proveedores."""
import csv, hashlib, io, json, pathlib, sys
root=pathlib.Path(__file__).resolve().parent
path=pathlib.Path(sys.argv[1]) if len(sys.argv)==2 else root.parent/'citas-entrantes-r2-20261218'/'screening-batch-04.csv'
blob='b31df62a4bf27acb0f64be1fcd2a60465ff2d73b'
raw=path.read_bytes()
def gitsha(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
if gitsha(raw)!=blob: raise ValueError('Blob de origen distinto')
allrows=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
source=[r for r in allrows if 121<=int(r['canonical_ordinal'])<121+30]
records=[json.loads(l) for l in (root/'source-rows.jsonl').read_text(encoding='utf-8').splitlines() if l]
fields=('canonical_ordinal','openalex_id','doi','seed_src','seed_openalex_id','source_page','source_position','provenance_pairs','decision_stage1')
def validate(rows):
    if len(rows)!=30 or len(source)!=30: raise ValueError('Cantidad de filas distinta')
    for x,y in zip(rows,source):
        for k in fields:
            if x[k]!=y[k]: raise ValueError(f'Procedencia distinta: {k}, ordinal {y["canonical_ordinal"]}')
validate(records)
altered=[dict(x) for x in records]; altered[0]['openalex_id']='W0'
try: validate(altered)
except ValueError: pass
else: raise AssertionError('No se rechazó el ID alterado')
print(json.dumps({'blob':blob,'ordinales':[121,121+29],'filas':30,'campos_por_fila':len(fields),'comparaciones':30*len(fields),'mutacion_id':'rechazada','consultas_nuevas':0},sort_keys=True,ensure_ascii=False))
