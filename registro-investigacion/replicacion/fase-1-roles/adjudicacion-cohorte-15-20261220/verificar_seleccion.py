#!/usr/bin/env python3
"""Verificador de solo lectura para el corte inicial y el total de I en PR-12."""
from __future__ import annotations
import csv
import io
import re
import subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parent
REPO=ROOT.parents[3]
BASE='8c9785b2907fdf7841b778afcf1a26d377f60db0'
INITIAL_I={
    'W7138911676','W4404868183','W7241990778','W7134900205',
    'W4206325157','W3161906559','W2133727307','W3204449497','W1577370705',
    'W2213201536','W2019546779','W2130485792','W2171475148',
}
HISTORICAL_I={
    'SRC-0001','SRC-0002','SRC-0003','W2121939662','W2099405401',
    'W2760571717','W2804814898',
}
LATER_I={
    'W4387492937','W4400020954','W4385073874','W4311858218','W4405376743',
    'W7140189198','W4319881075','W3199651620','W2145906432','W2160536524',
}
CONTEXT_ID='W2998269553'
ECARGO_ID='W4213032647'
HOOSHYAR_ID='W4417469616'
EXPECTED_ALL=HISTORICAL_I|INITIAL_I|LATER_I
LOCATOR=re.compile(r'(§|\bpp?\.?\s*\d|\bfig(?:ura)?\.?|\btabla\b|\bdoi\b|https?://)',re.I)

def load_csv_bytes(data:bytes):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))

def load_baseline():
    result=subprocess.run(['git','show',f'{BASE}:registro-investigacion/piloto.csv'],cwd=REPO,check=True,stdout=subprocess.PIPE)
    return load_csv_bytes(result.stdout)

def fail(message:str):
    raise ValueError(message)

def validate(rows, baseline_rows, readme:str):
    ids=[r['id'] for r in rows]
    if len(ids)!=len(set(ids)):
        fail('IDs duplicados en piloto.csv')
    by={r['id']:r for r in rows}
    baseline_i={r['id']:r for r in baseline_rows if r.get('etapa2')=='I'}
    if set(baseline_i)!=HISTORICAL_I or len(baseline_i)!=7:
        fail('la base fijada no contiene exactamente los siete I históricos esperados')
    if not HISTORICAL_I<=by.keys():
        fail('faltan I históricos en el piloto actual')
    if any(by[x]!=baseline_i[x] for x in HISTORICAL_I):
        fail('se modificó una de las siete filas I históricas')
    actual_i={r['id']:r for r in rows if r.get('etapa2')=='I'}
    if set(actual_i)!=EXPECTED_ALL:
        fail(f'I actuales no son 7 históricos + 23 nuevas; faltan={sorted(EXPECTED_ALL-set(actual_i))}; sobran={sorted(set(actual_i)-EXPECTED_ALL)}')
    if len(actual_i)!=30 or len(HISTORICAL_I&set(actual_i))!=7 or len((INITIAL_I|LATER_I)&set(actual_i))!=23:
        fail('conteo global de I no es 30 = 7 + 23')
    if not INITIAL_I<=set(actual_i) or len(INITIAL_I)!=13:
        fail('la cohorte inicial no tiene exactamente 13 I')
    if not LATER_I<=set(actual_i) or len(LATER_I)!=10:
        fail('las diez I posteriores no están separadas de la cohorte inicial')
    for ident,row in actual_i.items():
        reason=(row.get('motivo_etapa2') or '').strip()
        if not reason:
            fail(f'{ident}: motivo de etapa 2 vacío')
        if not LOCATOR.search(reason):
            fail(f'{ident}: falta un localizador de pasaje/fuente en motivo_etapa2')
    if CONTEXT_ID in by:
        fail('el comparador contextual se agregó al piloto')
    cargo=next((line for line in readme.splitlines() if ECARGO_ID in line), '')
    if not cargo or 'A por versión' not in cargo:
        fail('E-CARGO no está documentado como A por versión')
    if CONTEXT_ID not in readme or 'comparador contextual; no i directa' not in readme.casefold():
        fail('falta el estado del comparador contextual fuera de I')
    if HOOSHYAR_ID not in by or by[HOOSHYAR_ID].get('etapa2')!='A':
        fail('la reserva A posterior de Hooshyar cambió o desapareció')
    required=('13 I','contextual fuera','E-CARGO','30 I','23 nuevas I','no cierra la fase')
    if any(term.casefold() not in readme.casefold() for term in required):
        fail('README no contiene el estado consolidado de 13/15 y 30 I sin cierre de fase')
    return actual_i

def main()->int:
    pilot_path=REPO/'registro-investigacion/piloto.csv'
    readme_path=ROOT/'README.md'
    original=pilot_path.read_bytes()
    rows=load_csv_bytes(original)
    baseline=load_baseline()
    readme=readme_path.read_text(encoding='utf-8')
    actual=validate(rows,baseline,readme)
    # Two negative controls mutate only in-memory copies; source bytes must remain identical.
    checks=[]
    omitted=[dict(r) for r in rows if r['id']!='W7140189198']
    try: validate(omitted,baseline,readme)
    except ValueError: checks.append('omisión detectada')
    else: fail('control negativo de omisión no detectado')
    corrupted=[dict(r) for r in rows]
    next(r for r in corrupted if r['id']==HOOSHYAR_ID)['etapa2']='I'
    try: validate(corrupted,baseline,readme)
    except ValueError: checks.append('promoción indebida de A detectada')
    else: fail('control negativo de etiqueta A no detectado')
    if pilot_path.read_bytes()!=original:
        fail('el verificador modificó piloto.csv')
    print(f'VERIFICADO SOLO LECTURA: cohorte inicial 13 I / 1 contextual fuera / E-CARGO A; {len(HISTORICAL_I)} I históricos intactos + {len(INITIAL_I|LATER_I)} nuevas = {len(actual)} IDs I únicos; 30 motivos con localizador; negativos: {", ".join(checks)}; piloto.csv byte a byte intacto.')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
