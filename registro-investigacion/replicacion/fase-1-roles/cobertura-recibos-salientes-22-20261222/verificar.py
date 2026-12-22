#!/usr/bin/env python3
"""Valida expediente reproducido sin consultar servicios externos."""
import csv, json, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
subprocess.run([sys.executable,'-B',str(HERE/'auditar.py')],check=True,cwd=HERE)
with (HERE/'cotejo-22-recibos-y-salientes.csv').open(encoding='utf8',newline='') as f:
    rows=list(csv.DictReader(f))
with (HERE/'resumen.json').open(encoding='utf8') as f: summary=json.load(f)
assert len(rows)==22 and len({r['grupo'] for r in rows})==22
assert sum(r['origen_formalizacion'].startswith('#248') for r in rows)==16
assert sum(r['origen_formalizacion'].startswith('#246') for r in rows)==6
assert sum(r['recibo_propio']=='RECIBO_PROPIO_COMPLETO' for r in rows)==5
assert sum(r['recibo_propio']=='SIN_RECIBO_PROPIO_EN_R1_R5' for r in rows)==17
assert sum(r['recibo_propio']=='RECIBO_PROPIO_PARCIAL_O_NO_VALIDADO' for r in rows)==0
assert sum(int(r['apariciones_incidentales']) for r in rows)==9
assert sum(int(r['apariciones_incidentales'])>0 for r in rows)==6
assert all(r['traza_saliente']=='SIN_ARISTA_SALIENTE_LOCALIZADA_EN_ARCHIVOS_VERSIONADOS' for r in rows)
assert summary['works_with_located_outgoing_trace']==0
for r in rows:
    if r['recibo_propio']=='RECIBO_PROPIO_COMPLETO':
        assert r['localizador_recibo_propio'] and r['estado_integridad_recibo'].startswith('yes')
    else:
        assert not r['localizador_recibo_propio']
print('OK: 22 identidades; 5 recibos propios completos; 17 sin recibo dirigido en R1–R5; 9 apariciones incidentales; 0 aristas salientes localizadas.')
