#!/usr/bin/env python3
"""Verifica el manifiesto de cotejo saliente sin modificar evidencia."""
from __future__ import annotations
import csv, copy, hashlib, json
from pathlib import Path

BASE = Path(__file__).resolve().parent
STEM = 'salientes-inventario-20261221'
CSV_PATH = BASE / f'{STEM}.csv'
JSON_PATH = BASE / f'{STEM}.json'
REQUIRED = {'origen','origen_id','destino_titulo','destino_doi','destino_ids','anio','localizador_bibliografia','localizador_cuerpo','tipo_coincidencia','nota'}
EXPECTED_COUNTS = {
    'Tinnemeier (2011)': 7,
    'Balzer / Rumer (2011)': 3,
    'Baldoni et al. / JADE (2008)': 5,
    'Pradel / Scala (2008)': 7,
    'Toyoshima / SRC-0012 (2019)': 15,
}
ARCHIVED = {
    'ref/pub/pdf/SRC-0012_toyoshima-2019.pdf': '7f70fce25cca9f1bbc51ac15893b53f73d150dcf231a9f59ba1c029745492768',
    'ref/pub/pdf/SRC-0178_friedrichs-sommer-2025-role-conception-change.pdf': '265d2b50da3675d6e30d43597f55db8effe6582f69a5837bbe8fe5bb34476994',
}

def load_rows(path=CSV_PATH):
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f))
    return rows

def validate(rows, manifest):
    assert rows and REQUIRED == set(rows[0]), 'esquema CSV distinto'
    assert len(rows) == manifest['filas_csv'] == 37, 'conteo de filas'
    assert sum(r['tipo_coincidencia'] == 'exacta' for r in rows) == 36
    assert sum(r['tipo_coincidencia'] == 'familia' for r in rows) == 1
    counts = {}
    for row in rows:
        counts[row['origen']] = counts.get(row['origen'], 0) + 1
        assert row['tipo_coincidencia'] in {'exacta','familia'}
        assert all(row[k].strip() for k in ('origen','origen_id','destino_titulo','localizador_bibliografia','localizador_cuerpo','nota'))
        if row['tipo_coincidencia'] == 'exacta':
            assert row['destino_ids'].strip(), 'destino exacto sin ID'
        else:
            assert row['origen_id'] == 'SRC-0012' and row['destino_doi'] == '10.1109/edoc.2008.47'
    assert counts == EXPECTED_COUNTS, f'conteo por origen: {counts}'
    keys = [(r['origen_id'], r['destino_doi'].lower().strip(), r['destino_titulo'].casefold(), r['anio']) for r in rows]
    assert len(keys) == len(set(keys)), 'arista/edición duplicada'
    assert any('W1529717444' in r['destino_ids'] and 'W2399729479' in r['destino_ids'] for r in rows), 'alias JADE perdido'
    src0178 = next(s for s in manifest['fuentes'] if s['id'] == 'SRC-0178')
    assert src0178['resultado_exacto_inventario'] == 0 and 'no significa cero citas' in manifest['interpretacion_src0178'].lower()
    for rel, expected in ARCHIVED.items():
        digest = hashlib.sha256((BASE.parents[2] / rel).read_bytes()).hexdigest()
        assert digest == expected, f'huella archivada cambió: {rel}'
    assert manifest['sin_consultas_indices'] and manifest['sin_cambios_seleccion_E05']
    return {'filas': len(rows), 'exactas': 36, 'familia_no_arista': 1, 'por_origen': counts, 'alias_jade': 'preservado', 'SRC0178': '0 coincidencias exactas; no es cero de citas', 'archivados': '2 SHA-256 correctos'}

def main():
    manifest = json.loads(JSON_PATH.read_text(encoding='utf-8'))
    rows = load_rows()
    result = validate(rows, manifest)
    # Negativos solo en memoria: no se escribe el CSV/JSON ni los PDF.
    for label, bad in (
        ('omisión', rows[:-1]),
        ('duplicación', rows + [copy.deepcopy(rows[0])]),
        ('etiqueta alterada', [{**r, 'tipo_coincidencia': 'familia'} if i == 0 else r for i,r in enumerate(rows)]),
    ):
        try:
            validate(bad, manifest)
        except AssertionError:
            result[label] = 'detectada'
        else:
            raise AssertionError(f'control negativo falló: {label}')
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
