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
outgoing=[r for r in rows if r['traza_saliente']=='TRAZA_SALIENTE_LOCALIZADA']
assert {r['id_openalex_o_proveedor'] for r in outgoing}=={'W4311858218','W4385073874','W4387492937','W4400020954','W4405376743'}
expected_edges={'W4400020954':'W3199651620','W4385073874':'W3161906559','W4405376743':'W3161906559','W4311858218':'W3161906559','W4387492937':'W3161906559'}
for row in outgoing:
    assert expected_edges[row['id_openalex_o_proveedor']] in row['localizador_o_limite_saliente']
assert summary['works_with_located_outgoing_trace']==5
assert summary['historical_30_exact_identity_overlap']==sorted({'W4311858218','W4385073874','W4387492937','W4400020954','W4405376743'})
assert (summary['historical_30_count'],summary['current_22_count'],summary['union_30_and_22_count'],summary['net_new_identities_beyond_historical_30'])==(30,22,47,17)
with (HERE/'adjudicacion-local-15-pd-y-4i-20261222.csv').open(encoding='utf8',newline='') as f:
    local=list(csv.DictReader(f))
assert len(local)==19 and len({r['grupo'] for r in local})==19
assert sum(r['decision_local_propuesta']=='E1' for r in local)==8
assert sum(r['decision_local_propuesta']=='P' for r in local)==7
assert sum(r['decision_local_propuesta']=='I' for r in local)==4
assert {r['grupo'] for r in local if r['decision_local_propuesta']=='I'}=={'SRC-S-0704','SRC-S-0774','SRC-S-0779','SRC-S-0894'}
assert all(r['fila_fuente_versionada'] and r['fuente_exacta'] and r['motivo_local'] for r in local)
assert next(r for r in local if r['grupo']=='SRC-S-0704')['dictamen_local_propuesto']=='I_PROPUESTA_RETENIDA_NO_FORMALIZADA'
for r in rows:
    if r['recibo_propio']=='RECIBO_PROPIO_COMPLETO':
        assert r['localizador_recibo_propio'] and r['estado_integridad_recibo'].startswith('yes')
    else:
        assert not r['localizador_recibo_propio']
print('OK: 22 identidades; 5 recibos propios completos; 17 sin recibo dirigido en R1–R5; 9 apariciones incidentales; 5 aristas salientes de #241 reconciliadas; unión histórica exacta 47 (17 nuevas); 19 notas locales (8 E1, 7 P, 4 I propuestas).')
