#!/usr/bin/env python3
"""Registra evidencia local sobre el cotejo saliente de cuatro comparadores; no consulta red."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'salientes-cuatro-comparadores-20261221.csv'
REPORT = ROOT / 'salientes-cuatro-comparadores-20261221.json'
READING = ROOT / 'pasada-textual-r4-p-d-pendientes-20261221.md'
DETAIL = ROOT / 'verificar_pasada_textual_p_d_r4.py'
SOURCES = [
    {
        'origen_id': 'W1495712467', 'doi_normalizado': '',
        'obra_version': 'Nick A. M. Tinnemeier (2011), tesis doctoral, Utrecht; versión institucional; sin DOI registrado.',
        'copia_completa_local': 'no localizada en el checkout; solo nota de lectura y metadatos',
        'pasajes_mecanismo_cuerpo': '§2.5; §§5.1–5.1.3; pp. 49–58 y 120–125. Roles organizacionales, posición/jugador, enactment y semántica operacional.',
        'destino_id': '', 'destino_doi': '', 'localizador_cita_cuerpo': 'no cotejado',
        'localizador_bibliografia': 'no cotejado', 'coincidencia_exacta': 'no evaluada',
        'coincidencia_familia_tema': 'no evaluada', 'bibliografia_sola': 'no evaluada',
        'doble_registro': 'no identificado en evidencia guardada',
        'estado': 'BLOQUEADO_SIN_BIBLIOGRAFIA_GUARDADA',
        'limite': 'Las notas conservan mecanismos y páginas de lectura, pero no la lista de referencias ni páginas de bibliografía; no es posible formar aristas salientes.'
    },
    {
        'origen_id': 'W2790823473', 'doi_normalizado': '10.3929/ethz-a-007086593',
        'obra_version': 'Stephanie Balzer (2011), Rumer: A Programming Language and Modular Verification Technique Based on Relationships, Diss. ETH 19851; tesis institucional.',
        'copia_completa_local': 'no localizada en el checkout; solo nota de lectura y metadatos',
        'pasajes_mecanismo_cuerpo': '§3.2.1, pp. 42–44 (dentro de pp. 39–50). Instancias de relación, participantes tipados e invariantes mult objeto.',
        'destino_id': '', 'destino_doi': '', 'localizador_cita_cuerpo': 'no cotejado',
        'localizador_bibliografia': 'no cotejado', 'coincidencia_exacta': 'no evaluada',
        'coincidencia_familia_tema': 'no evaluada', 'bibliografia_sola': 'no evaluada',
        'doble_registro': 'no identificado en evidencia guardada',
        'estado': 'BLOQUEADO_SIN_BIBLIOGRAFIA_GUARDADA',
        'limite': 'La nota identifica versión, sección y mecanismo, pero no conserva referencias ni páginas de bibliografía; no se puede confirmar una obra citada.'
    },
    {
        'origen_id': 'W2399729479', 'doi_normalizado': '10.4230/dagsemproc.08361.4',
        'obra_version': 'Baldoni et al. (2008), Adding Organizations and Roles as Primitives to the JADE Framework, Dagstuhl Seminar Proceedings 08361, pp. 1–17; DOI editorial.',
        'copia_completa_local': 'no localizada en el checkout; solo nota de lectura y metadatos',
        'pasajes_mecanismo_cuerpo': '§§3–4, pp. 3–14. Organización, rol y jugador como agentes separados; enlace AID/tipo/jugador, estados del rol, requisitos y poderes de software.',
        'destino_id': '', 'destino_doi': '', 'localizador_cita_cuerpo': 'no cotejado',
        'localizador_bibliografia': 'no cotejado', 'coincidencia_exacta': 'no evaluada',
        'coincidencia_familia_tema': 'no evaluada', 'bibliografia_sola': 'no evaluada',
        'doble_registro': 'W1529717444 es un registro alternativo de la misma obra según la adjudicación ya guardada; se preservan ambos IDs/procedencias y una sola obra. No se elimina ni se añade una arista.',
        'estado': 'BLOQUEADO_SIN_BIBLIOGRAFIA_GUARDADA',
        'limite': 'El duplicado conocido es entre registros de esta fuente, no una referencia saliente. La bibliografía del texto no está archivada, por lo que no se derivan destinos.'
    },
    {
        'origen_id': 'W2189000686', 'doi_normalizado': '',
        'obra_version': 'Michael Pradel (2008), Roles and Collaborations in Scala, tesis de diploma, Technische Universität Dresden; sin DOI registrado.',
        'copia_completa_local': 'no localizada en el checkout; solo nota de lectura y metadatos',
        'pasajes_mecanismo_cuerpo': '§§3.1–3.3, pp. 21–31; pp. 39–46. Rol como vista contextual de objeto; binding/transferencia y colaboración como relación entre roles.',
        'destino_id': '', 'destino_doi': '', 'localizador_cita_cuerpo': 'no cotejado',
        'localizador_bibliografia': 'no cotejado', 'coincidencia_exacta': 'no evaluada',
        'coincidencia_familia_tema': 'no evaluada', 'bibliografia_sola': 'no evaluada',
        'doble_registro': 'no identificado en evidencia guardada',
        'estado': 'BLOQUEADO_SIN_BIBLIOGRAFIA_GUARDADA',
        'limite': 'La extracción local contiene pasajes técnicos, no la bibliografía ni páginas donde aparezcan obras citadas; no se puede confirmar arista saliente.'
    },
]
FIELDS = list(SOURCES[0])
EXPECTED = {'W1495712467', 'W2790823473', 'W2399729479', 'W2189000686'}

def validate(rows):
    ids = [r['origen_id'] for r in rows]
    if len(rows) != 4 or set(ids) != EXPECTED or len(set(ids)) != 4:
        raise ValueError('deben permanecer exactamente los cuatro orígenes, una fila por ID')
    if any(r['estado'] != 'BLOQUEADO_SIN_BIBLIOGRAFIA_GUARDADA' for r in rows):
        raise ValueError('sin bibliografía cotejable no se acepta estado de arista')
    if any(r['copia_completa_local'] != 'no localizada en el checkout; solo nota de lectura y metadatos' for r in rows):
        raise ValueError('no se ha comprobado la copia completa y su bibliografía en el checkout')
    if any(r['destino_id'] or r['destino_doi'] for r in rows):
        raise ValueError('no se permiten destinos inferidos sin evidencia bibliográfica')
    if any(r['localizador_cita_cuerpo'] != 'no cotejado' or r['localizador_bibliografia'] != 'no cotejado' for r in rows):
        raise ValueError('no se permiten localizadores inventados')
    if any(r['coincidencia_exacta'] != 'no evaluada' or r['coincidencia_familia_tema'] != 'no evaluada' or r['bibliografia_sola'] != 'no evaluada' for r in rows):
        raise ValueError('no se puede clasificar coincidencia sin leer bibliografía')
    if sum(r['origen_id'] == 'W2399729479' and 'W1529717444' in r['doble_registro'] for r in rows) != 1:
        raise ValueError('se debe conservar el registro alternativo JADE conocido')
    return Counter(r['estado'] for r in rows)

def main():
    counts = validate(SOURCES)
    with OUT.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator='\n')
        w.writeheader(); w.writerows(SOURCES)
    negatives = []
    for test in ('omision', 'duplicacion', 'destino_inventado'):
        altered = [dict(r) for r in SOURCES]
        if test == 'omision': altered.pop()
        elif test == 'duplicacion': altered.append(dict(altered[0]))
        else:
            altered[0]['destino_id'] = 'W0000000000'
            altered[0]['localizador_bibliografia'] = 'p. 999'
        try: validate(altered)
        except ValueError: negatives.append(test + ' detectado')
        else: raise ValueError('falló control negativo: ' + test)
    report = {
        'origen_csv_sha256': hashlib.sha256(OUT.read_bytes()).hexdigest(),
        'evidencia_lectura_sha256': hashlib.sha256(READING.read_bytes()).hexdigest(),
        'evidencia_verificador_previo_sha256': hashlib.sha256(DETAIL.read_bytes()).hexdigest(),
        'origenes': sorted(EXPECTED), 'origenes_unicos': len(EXPECTED),
        'aristas_salientes_confirmadas': 0,
        'estado_de_cotejo': dict(counts),
        'interpretacion_cero': 'cero aristas confirmadas por falta de bibliografía local; no es resultado de cero citas ni de bibliografía exhaustivamente cribada',
        'alias_jade': 'W1529717444 -> W2399729479; procedencias preservadas, una obra; no es una cita saliente',
        'control_negativo': negatives,
        'sin_busqueda_red': True,
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
