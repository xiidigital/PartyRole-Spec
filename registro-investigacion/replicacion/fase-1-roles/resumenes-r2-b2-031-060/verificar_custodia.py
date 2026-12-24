#!/usr/bin/env python3
"""Valida cobertura de los recibos sin leer archivos privados ni acceder a red."""
import json, pathlib, re
p=pathlib.Path(__file__).resolve().parent
x=json.loads((p/'custodia-20261224.json').read_text())
rows=x['filas']
assert x['pr']==194 and len(rows)==17
assert len({r['ordinal'] for r in rows})==len(rows)
assert len({r['openalex'] for r in rows})==len(rows)
expected=[('32', 'W2007302162'), ('35', 'W2295312476'), ('37', 'W170139977'), ('38', 'W1525204959'), ('39', 'W2987414798'), ('40', 'W4206810595'), ('45', 'W2790467147'), ('46', 'W2040528165'), ('49', 'W2771375446'), ('50', 'W3215456155'), ('51', 'W1970170971'), ('52', 'W61593507'), ('54', 'W1608883502'), ('55', 'W2506795153'), ('56', 'W3214796074'), ('57', 'W2162150048'), ('58', 'W2140036915')]
assert [(r['ordinal'],r['openalex']) for r in rows]==expected
assert sum(r['custodia_privada'] for r in rows)==2
for r in rows:
    assert not r['redistribuida']
    if r['custodia_privada']:
        assert r['bytes_copia']>0 and re.fullmatch('[a-f0-9]{64}',r['sha256_copia']) and r['permiso']
    else:
        assert r['bytes_copia']==0 and r['sha256_copia'] is None
    if r['http_primero'] in (403,404,503): assert r['http_control_privado'] is None
print(json.dumps({'pr':194,'registros':len(rows),'copias_privadas':2,'copias_publicadas':0,'P1':'pendiente','consultas_tematicas_nuevas':0},sort_keys=True))
