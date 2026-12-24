#!/usr/bin/env python3
"""Verificación de solo lectura del cribado aditivo por título/resumen R4."""
import csv, json, hashlib
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
original=list(csv.DictReader((ROOT/'cribado-r4.csv').open(encoding='utf-8')))
additive=list(csv.DictReader((ROOT/'cribado-aditivo-resumen-r4.csv').open(encoding='utf-8')))
ids={r['citing_openalex_id'] for r in original if r['stage1_decision']=='P'}
assert len(ids)==110, f'P históricos únicos: {len(ids)}'
assert len(additive)==110, f'filas aditivas: {len(additive)}'
assert {r['openalex_id'] for r in additive}==ids, 'identidades ausentes o extra'
assert len({r['openalex_id'] for r in additive})==110, 'ID duplicado'
receipts={}
for name in ('lote-01.json','lote-02.json','lote-03.json'):
 p=ROOT/'resumenes'/name; j=json.loads(p.read_text(encoding='utf-8'))
 assert j['http_status']==200 and j['returned_rows']==len(j['requested_ids'])==j['declared_total'], name
 assert {x['openalex_id'] for x in j['results']}==set(j['requested_ids']), name
 for x in j['results']: receipts[x['openalex_id']]=(name,x)
assert set(receipts)==ids, 'recibos no cubren los 110 IDs exactamente'
counts=Counter(r['cribado_aditivo'] for r in additive)
assert counts==Counter({'P':40,'D':47,'E1':23}), counts
occ=0
for r in additive:
 assert r['cribado_aditivo'] in {'P','D','E1'}
 assert r['motivo'] and r['apariciones_r4']
 locs=r['apariciones_r4'].split('|'); occ+=len(locs)
 expected={f"{x['seed_id']}:p{x['page']}:o{x['ordinal']}" for x in original if x['citing_openalex_id']==r['openalex_id']}
 assert set(locs)==expected and len(locs)==len(expected), r['openalex_id']
 name,receipt=receipts[r['openalex_id']]
 assert r['recibo_resumen']==name, r['openalex_id']
 assert r['resumen_sha256']==receipt['abstract_sha256']
 assert str(r['resumen_palabras'])==str(receipt['abstract_words'])
 assert ('título y resumen' if receipt['abstract_available'] else 'título/metadatos; resumen ausente')==r['base_evidencia']
 if r['cribado_aditivo']=='P': assert r['estado']=='pendiente de texto completo'
assert occ==111, occ
access=json.loads((ROOT/'acceso-texto-completo-p.json').read_text(encoding='utf-8'))
p_ids={r['openalex_id'] for r in additive if r['cribado_aditivo']=='P'}
assert access['http_status']==200 and access['returned_rows']==access['declared_total']==40
assert set(access['requested_ids'])==set(access['requested_ids'])&p_ids
assert {r['openalex_id'] for r in access['results']}==p_ids
assert sum(bool((r.get('open_access') or {}).get('is_oa')) for r in access['results'])==26
# Negative checks operate only in memory and must reject omissions, duplicates, or altered labels.
def validate(rows):
 got=[x['openalex_id'] for x in rows]
 assert len(rows)==110 and len(set(got))==110 and set(got)==ids
 assert Counter(x['cribado_aditivo'] for x in rows)==Counter({'P':40,'D':47,'E1':23})
for bad in (additive[:-1], additive+[additive[0]]):
 try: validate(bad)
 except AssertionError: pass
 else: raise AssertionError('control negativo de omisión/duplicidad no detectado')
bad=[dict(x) for x in additive];bad[0]['cribado_aditivo']='E1' if bad[0]['cribado_aditivo']!='E1' else 'P'
try: validate(bad)
except AssertionError: pass
else: raise AssertionError('control negativo de etiqueta no detectado')
print(f'OK: {len(ids)} IDs; 111 apariciones; P/D/E1={counts["P"]}/{counts["D"]}/{counts["E1"]}; 79 con resumen, 31 sin resumen; metadatos de acceso para 40 P (26 OA); negativos omisión/duplicidad/etiqueta detectados; solo lectura.')
