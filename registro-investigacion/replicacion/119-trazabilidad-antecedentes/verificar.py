#!/usr/bin/env python3
"""Verificación documental offline; no ejecución de ensayos de PR-10."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
REF = 'f8fe5edabc2987787e81c74a843a035237c96cc7'
EXPECTED = {'CloudEvents', 'OpenFeature', 'OpenFGA', 'Open Policy Agent (OPA)', 'SPIFFE/SPIRE', 'Keycloak'}

def require(condition, message):
    if not condition:
        raise SystemExit(message)

def read_csv(path):
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source-root', type=Path, required=True, help='raíz del checkout/artifact files del corte fijo')
    args = ap.parse_args()
    refs = read_csv(HERE / 'fuentes-fijadas.csv')
    matrix = read_csv(HERE / 'matriz-trazabilidad.csv')
    require(len(refs) == len({r['clave'] for r in refs}) == 14, 'Inventario incompleto o repetido.')
    require(len(matrix) == len({r['id'] for r in matrix}) == 15, 'Matriz incompleta o repetida.')
    original = {}
    counts = {}
    base = args.source_root.resolve()
    for r in refs:
        require(r['commit_base'] == REF, 'Corte inesperado: ' + r['ruta_repo'])
        path = (base / r['ruta_repo']).resolve()
        require(path.is_relative_to(base), 'Ruta fuera de base.')
        b = path.read_bytes()
        sha1 = hashlib.sha1(f'blob {len(b)}\0'.encode('utf-8') + b).hexdigest()
        sha256 = hashlib.sha256(b).hexdigest()
        require(sha1 == r['blob_git_sha1'] and sha256 == r['sha256'] and len(b) == int(r['bytes']),
                'Cambio de fuente: ' + r['ruta_repo'])
        n = len(b.decode('utf-8').splitlines())
        require(n == int(r['lineas']), 'Cambio de líneas: ' + r['ruta_repo'])
        original[r['clave']] = b
        counts[r['clave']] = n
    nd = [r for r in matrix if r['clase'] == 'COMPARADOR_PR11']
    old = [r for r in matrix if r['clase'] == 'ANTECEDENTE_PR10']
    require(len(nd) == 6 and len(old) == 9, 'Clases de filas inesperadas.')
    require({r['referente_edicion'].split(' · edición/version ND')[0] for r in nd} == EXPECTED, 'Comparadores incorrectos.')
    require(all(r['nivel'] == 'SIN_FUENTE_PRIMARIA_VERSIONADA_EN_CORTE' and r['resultado_h11']=='ND' for r in nd), 'Comparador no acreditado tratado como evidencia.')
    for r in matrix:
        require(r['resultado_h11'] == 'ND', 'H-11 no puede darse por demostrada: ' + r['id'])
        for locator in r['localizadores'].split(';'):
            key, lines = locator.split(':')
            start, end = map(int, lines.split('-'))
            require(key in counts and 1 <= start <= end <= counts[key], 'Localizador inválido: ' + locator)
    require(original['R160A'] == original['R160B'], 'No coinciden salidas históricas #160.')
    require(original['R173A'] == original['R173B'], 'No coinciden salidas históricas #173.')
    t160 = json.loads(original['R160A'])
    t173 = json.loads(original['R173A'])
    require(len(t160['casos']) == 2 and t160['casos'][0]['conteo_asignaciones_vigentes'] == 2
            and t160['casos'][0]['salidas_documentales_identicas'] is True
            and t160['casos'][1]['salidas_identicas'] is True, 'Cambio de conclusiones versionadas #160.')
    require(t173['assertions'] == 'PASS' and t173['case_count'] == len(t173['results']) == 7
            and len(t173['mutation_controls']) == 13
            and all(x['actual'] == x['expected'] for x in t173['mutation_controls']),
            'Cambio de conclusiones versionadas #173.')
    print(json.dumps({'commit_base':REF, 'archivos_verificados':len(refs), 'filas_antecedentes':len(old),
                      'comparadores_ND':len(nd), 'parejas_salidas_identicas':2, 'casos_historicos_160':2,
                      'casos_historicos_173':7, 'mutaciones_historicas_173':13,
                      'escenarios_h11_reproducidos_por_este_paquete':0,
                      'H11':'ND', 'puertas':{'1':'ABIERTA_ND','2':'ABIERTA_CONDICIONADA','3':'ABIERTA_CONDICIONADA'}},
                     ensure_ascii=False, sort_keys=True, indent=2))

if __name__ == '__main__':
    main()
