#!/usr/bin/env python3
"""Verifica el corte de 15 IDs de #131 sin modificar artefactos."""
from __future__ import annotations
import csv
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[3]
I={'W7138911676','W4404868183','W7241990778','W7134900205','W4206325157','W3161906559','W2133727307','W3204449497','W1577370705'}
CONTEXT={'W2998269553'}
PENDING={'W4213032647','W2213201536','W2019546779','W2130485792','W2171475148'}
def main()->int:
    with (REPO/'registro-investigacion/piloto.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
    ids=[r['id'] for r in rows]
    assert len(ids)==len(set(ids)), 'IDs duplicados en piloto.csv'
    by={r['id']:r for r in rows}
    assert I <= by.keys()
    assert all(by[x]['etapa2']=='I' and by[x]['motivo_etapa2'] for x in I)
    assert not (CONTEXT|PENDING) & by.keys(), 'contexto/pendiente promovido al instrumento'
    assert len(I)+len(CONTEXT)+len(PENDING)==15
    doc=(ROOT/'README.md').read_text(encoding='utf-8')
    for x in I|CONTEXT|PENDING: assert x in doc,x
    assert 'no puede declararse completa' in doc
    print('VERIFICADO: cohorte de 15; 9 I trazables en piloto.csv; 1 contextual y 5 pendientes fuera de I; sin cambios a pendientes.')
    return 0
if __name__=='__main__': raise SystemExit(main())
