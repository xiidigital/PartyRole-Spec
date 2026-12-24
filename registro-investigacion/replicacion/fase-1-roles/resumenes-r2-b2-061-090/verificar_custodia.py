#!/usr/bin/env python3
"""Valida cobertura de los recibos sin leer archivos privados ni acceder a red."""
import json, pathlib, re
p=pathlib.Path(__file__).resolve().parent
x=json.loads((p/'custodia-20261224.json').read_text())
rows=x['filas']
assert x['pr']==195 and len(rows)==19
assert len({r['ordinal'] for r in rows})==len(rows)
assert len({r['openalex'] for r in rows})==len(rows)
expected=[('61', 'W3001602441'), ('62', 'W2133724681'), ('63', 'W1571050595'), ('64', 'W1570349344'), ('65', 'W2030111232'), ('66', 'W2099521612'), ('68', 'W2059501804'), ('69', 'W2184012102'), ('70', 'W3096270339'), ('72', 'W2898537317'), ('73', 'W2093225385'), ('74', 'W2532695580'), ('75', 'W2105945128'), ('78', 'W1555191384'), ('82', 'W2148788051'), ('84', 'W4301373977'), ('85', 'W4389940307'), ('86', 'W4409149489'), ('87', 'W7118192412')]
assert [(r['ordinal'],r['openalex']) for r in rows]==expected
assert sum(r['custodia_privada'] for r in rows)==2
for r in rows:
    assert not r['redistribuida']
    if r['custodia_privada']:
        assert r['bytes_copia']>0 and re.fullmatch('[a-f0-9]{64}',r['sha256_copia']) and r['permiso']
    else:
        assert r['bytes_copia']==0 and r['sha256_copia'] is None
    if r['http_primero'] in (403,404,503): assert r['http_control_privado'] is None
print(json.dumps({'pr':195,'registros':len(rows),'copias_privadas':2,'copias_publicadas':0,'P1':'pendiente','consultas_tematicas_nuevas':0},sort_keys=True))
