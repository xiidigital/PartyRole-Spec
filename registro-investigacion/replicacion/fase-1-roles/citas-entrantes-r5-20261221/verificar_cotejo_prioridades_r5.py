#!/usr/bin/env python3
import csv,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
IDS={'W115226266','W1835068889','W2008588182','W2066516484','W2110775909','W2181673868','W3011860000','W4406052262','W7138059259','W7155166244'}
rows=list(csv.DictReader((R/'cotejo-prioridades-r5.csv').open(encoding='utf-8')))
assert len(rows)==10 and {x['id'] for x in rows}==IDS and len({x['id'] for x in rows})==10
assert all(x['procedencia_r5'] and x['evidencia_local_o_primaria'] and x['mecanismo_y_limite'] and x['dato_faltante'] for x in rows)
assert hashlib.sha256((R/'cotejo-prioridades-r5.csv').read_bytes()).hexdigest()=='dda5a2b873e6b748c9f9e812b2fa15d9d00b0f8b5a70bede40dfe942a2cc4823'
print('OK: diez casos, identidad única, procedencia, límite, falta y decisiones fijadas')
