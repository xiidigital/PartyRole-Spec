#!/usr/bin/env python3
"""Regenera localizadores como líneas físicas de los CSV de dictámenes."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(__file__).resolve().parents[4]
TABLES = [
    (HERE / 'adjudicacion-19.csv', 'fuente_localizada'),
    (HERE.parent / 'cobertura-recibos-salientes-22-20261222' /
     'adjudicacion-local-15-pd-y-4i-20261222.csv', 'fila_fuente_versionada'),
]


def csv_physical_rows(path):
    """Return CSV records keyed by their 1-based physical start line."""
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.reader(stream)
        try:
            header = next(reader)
        except StopIteration:
            raise ValueError(f'CSV vacío: {path}')
        previous_end = reader.line_num
        records = []
        for values in reader:
            start = previous_end + 1
            end = reader.line_num
            previous_end = end
            if len(values) != len(header):
                raise ValueError(f'registro CSV mal formado {path}:L{start}-{end}')
            records.append((start, end, dict(zip(header, values))))
        return records


def source_match(path, group, doi):
    matches = []
    for start, end, record in csv_physical_rows(path):
        if record.get('grupo') == group:
            matches.append((start, end, record))
    if len(matches) != 1:
        raise ValueError(f'{group}: esperaba una fila exacta en {path}, hallé {len(matches)}')
    start, end, record = matches[0]
    source_doi = record.get('doi', '')
    if doi and source_doi and source_doi.casefold() != doi.casefold():
        raise ValueError(f'{group}: DOI no coincide en {path}: {source_doi} != {doi}')
    return start, end, record


def source_id(record):
    for key in ('id_proveedor', 'id_openalex', 'id'):
        value = record.get(key, '')
        if value:
            return value
    raise ValueError('la fila de fuente no conserva un ID de proveedor')


def validate_locator(path, line, group, doi, expected_id):
    match = [r for r in csv_physical_rows(path) if r[0] == line]
    if len(match) != 1:
        raise ValueError('línea física no es inicio de un registro CSV')
    record = match[0][2]
    if record.get('grupo') != group or source_id(record) != expected_id:
        raise ValueError('la línea apunta a otro grupo o ID')
    source_doi = record.get('doi', '')
    if doi and source_doi and source_doi.casefold() != doi.casefold():
        raise ValueError('la línea apunta a otro DOI')
    return record


def rejects_locator(path, line, group, doi, expected_id):
    try:
        validate_locator(path, line, group, doi, expected_id)
    except ValueError:
        return True
    return False


def parse_source_path(locator):
    path, line = locator.rsplit(':L', 1)
    return ROOT / path, path


def read_table(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def write_table(path, rows):
    fields = list(rows[0])
    with path.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def regenerate():
    adjudication = read_table(TABLES[0][0])
    expected = {r['grupo']: r for r in adjudication}
    if len(expected) != len(adjudication) or len(adjudication) != 19:
        raise ValueError('adjudicacion-19 debe contener 19 grupos únicos')
    changed = 0
    multiline = 0
    source_files = set()
    for table_path, locator_field in TABLES:
        rows = read_table(table_path)
        if len(rows) != 19:
            raise ValueError(f'{table_path.name}: esperaba 19 filas')
        for row in rows:
            group = row['grupo']
            if group not in expected or row.get('doi', '').casefold() != expected[group]['doi'].casefold():
                raise ValueError(f'{table_path.name}: identidad/DOI no concilia para {group}')
            old = row[locator_field]
            source, relative = parse_source_path(old)
            start, end, source_row = source_match(source, group, row.get('doi', ''))
            if source_row.get('grupo') != group:
                raise ValueError(f'{group}: grupo de destino distinto')
            exact_id = source_id(source_row)
            validate_locator(source, start, group, row.get('doi', ''), exact_id)
            if 'id_fuente_versionada' not in row:
                row['id_fuente_versionada'] = exact_id
            elif row['id_fuente_versionada'] != exact_id:
                raise ValueError(f'{group}: ID de fuente cambió: {row["id_fuente_versionada"]} != {exact_id}')
            source_files.add(source)
            multiline += end > start
            row[locator_field] = f'{relative}:L{start}'
            changed += old != row[locator_field]
        write_table(table_path, rows)

    # Negative checks: reject a different group/ID and adjacent physical lines.
    negative_id = negative_off_by_one = multiline_checked = 0
    for source in source_files:
        records = csv_physical_rows(source)
        by_line = {start: (end, rec) for start, end, rec in records}
        for start, end, rec in records:
            if end > start:
                multiline_checked += 1
                # An interior physical line cannot resolve to a CSV record.
                assert rejects_locator(source, start + 1, rec.get('grupo'), rec.get('doi', ''), source_id(rec))
                break
        for group, adjudicated in expected.items():
            match = next(((s, e, r) for s, e, r in records if r.get('grupo') == group), None)
            if not match:
                continue
            start, _, exact = match
            wrong = next((s for s, _, r in records if r.get('grupo') and
                          (r.get('grupo') != group or source_id(r) != source_id(exact))), None)
            if wrong is not None and rejects_locator(source, wrong, group, adjudicated['doi'], source_id(exact)):
                negative_id += 1
            if rejects_locator(source, start + 1, group, adjudicated['doi'], source_id(exact)):
                negative_off_by_one += 1
    if negative_id != 19 or negative_off_by_one != 19:
        raise AssertionError(f'negativos físicos incompletos: sustitución={negative_id}, off-by-one={negative_off_by_one}')
    print(json.dumps({'ok': True, 'filas_por_tabla': 19, 'tablas': 2,
                      'localizadores_corregidos': changed,
                      'destinos_multilineales_referenciados': multiline,
                      'registros_multilineales_de_prueba': multiline_checked,
                      'negativos_sustitucion_id_rechazados': negative_id,
                      'negativos_off_by_one_rechazados': negative_off_by_one}, ensure_ascii=False))


if __name__ == '__main__':
    regenerate()
