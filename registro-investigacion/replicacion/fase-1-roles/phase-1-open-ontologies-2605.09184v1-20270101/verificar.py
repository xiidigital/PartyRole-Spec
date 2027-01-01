#!/usr/bin/env python3
import argparse
import csv
import hashlib
import io
import json
import pathlib
import subprocess

BASE = '0498893659c6c6902c9e68d26f0ab86e7dd92849'
PACKAGE = pathlib.Path('registro-investigacion/replicacion/fase-1-roles/phase-1-open-ontologies-2605.09184v1-20270101')
SOURCES = pathlib.Path('02-bibliografia/fuentes.csv')
BIB = pathlib.Path('02-bibliografia/referencias.bib')
PILOT = pathlib.Path('registro-investigacion/piloto.csv')
PDF = pathlib.Path('ref/pub/SRC-0477_rovai-open-ontologies-2605.09184v1.pdf')
ATTRIBUTION = pathlib.Path('ref/pub/SRC-0477_rovai-open-ontologies-2605.09184v1-attribution.txt')
TITLE = 'Open Ontologies: Tool-Augmented Ontology Engineering with Stable Matching Alignment'
DOI = '10.48550/arXiv.2605.09184'
PDF_SHA256 = 'bf1198a5017b310512ae6648c597dda6bab61f1119cda469a3581025de7713c6'
UPSTREAM_COMMIT = '4be779dadc18a57eb6853c9c7558e9ccd8be5335'


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def git_show(repo, spec):
    return subprocess.check_output(['git', '-C', str(repo), 'show', spec])


def csv_rows(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8'), newline='')))


def check_sources(base_bytes, candidate_bytes):
    base = csv_rows(base_bytes)
    candidate = csv_rows(candidate_bytes)
    require(len(base) == 433, f'fuentes.csv base esperado 433 filas, recibido {len(base)}')
    require(len(candidate) == 434, f'fuentes.csv candidato esperado 434 filas, recibido {len(candidate)}')
    require(candidate[:-1] == base, 'fuentes.csv alteró, reordenó o eliminó una fila previa')
    added = candidate[-1]
    require(added.get('id') == 'SRC-0477', 'el identificador añadido no es SRC-0477')
    require(added.get('authors') == 'Fabio Rovai' and added.get('title') == TITLE, 'autor o título del registro nuevo incorrecto')
    require(added.get('doi') == DOI, 'DOI del registro nuevo incorrecto')
    require(sum(row.get('id') == 'SRC-0477' for row in candidate) == 1, 'SRC-0477 no es globalmente único en fuentes.csv')
    require(not any(row.get('doi', '').casefold() == DOI.casefold() for row in base), 'el DOI ya existía en la base exacta')
    require(not any(row.get('title', '').casefold() == TITLE.casefold() for row in base), 'el título ya existía en la base exacta')
    return candidate


def check_masters(repo, root):
    for rel in [pathlib.Path('STATUS.md'), pathlib.Path('incidencias/indice.md'), pathlib.Path('registro-investigacion/bitacora-sesiones.md')]:
        before = git_show(repo, f'{BASE}:{rel.as_posix()}')
        after = (root / rel).read_bytes()
        require(after.startswith(before), f'{rel} no conserva íntegro el predecesor')
        suffix = after[len(before):].decode('utf-8')
        require('SRC-0477' in suffix and 'Open Ontologies' in suffix, f'{rel} no documenta la adenda SRC-0477 al final')
        suffix_lower = suffix.casefold()
        for marker in ['borrador', '#479', '#478', 'Responsable de seguimiento', 'Siguiente paso', 'El orden depende', 'no está integrado']:
            require(marker.casefold() in suffix_lower, f'{rel} no aclara el estado de propuesta: falta {marker!r}')


def check_pdf(root, evidence):
    pdf = root / PDF
    data = pdf.read_bytes()
    require(len(data) == 280746, f'tamaño PDF inesperado: {len(data)} bytes')
    require(hashlib.sha256(data).hexdigest() == PDF_SHA256, 'SHA-256 del PDF no coincide con arXiv v1 fijado')
    info = subprocess.check_output(['pdfinfo', str(pdf)], text=True)
    pages = next((line.split(':', 1)[1].strip() for line in info.splitlines() if line.startswith('Pages:')), None)
    require(pages == '10', f'el PDF debe tener 10 páginas, recibió {pages!r}')
    first_page = subprocess.check_output(['pdftotext', '-f', '1', '-l', '1', '-layout', str(pdf), '-'], text=True)
    require('Fabio Rovai' in first_page and '2605.09184v1' in first_page, 'portada no fija autor y versión arXiv v1')
    require(TITLE in ' '.join(first_page.split()), 'título de portada no coincide')
    require(evidence['license']['manuscript'] == 'CC BY 4.0', 'licencia del manuscrito no queda registrada')
    require(evidence['license']['evidence_text'] == 'License: CC BY 4.0', 'texto de licencia cotejado no coincide')
    require(evidence['pdf']['sha256'] == PDF_SHA256 and evidence['pdf']['pages'] == 10, 'evidence.json difiere del PDF local')


def validate(repo, root, overrides=None):
    overrides = overrides or {}
    source_base = git_show(repo, f'{BASE}:{SOURCES.as_posix()}')
    source_candidate = overrides.get(SOURCES, (root / SOURCES).read_bytes())
    rows = check_sources(source_base, source_candidate)

    bib_base = git_show(repo, f'{BASE}:{BIB.as_posix()}')
    bib_candidate = overrides.get(BIB, (root / BIB).read_bytes())
    require(bib_candidate.startswith(bib_base), 'referencias.bib no conserva íntegro el predecesor')
    bib_text = bib_candidate.decode('utf-8')
    require(bib_text.count('@misc{SRC0477,') == 1, 'se esperaba una sola entrada BibTeX SRC0477')
    require(f'doi = {{{DOI}}}' in bib_text and 'eprint = {2605.09184v1}' in bib_text, 'BibTeX no fija DOI y versión v1')

    pilot_base = git_show(repo, f'{BASE}:{PILOT.as_posix()}')
    pilot_candidate = overrides.get(PILOT, (root / PILOT).read_bytes())
    require(pilot_candidate == pilot_base, 'piloto.csv cambió; SRC-0477 no debe agregar una fila')

    evidence = json.loads((root / PACKAGE / 'evidence.json').read_text(encoding='utf-8'))
    decision = json.loads((root / PACKAGE / 'decision.json').read_text(encoding='utf-8'))
    require(evidence['preflight']['main_commit'] == BASE, 'preflight no está fijado al main de esta rama')
    require(evidence['preflight']['main_fuentes_rows_before'] == 433, 'conteo base de fuentes incorrecto')
    require(evidence['source']['source_id'] == 'SRC-0477' and evidence['source']['doi'] == DOI, 'identidad de fuente incorrecta')
    require(decision.get('integrated') is False and evidence['classification'].get('integrated') is False, 'la propuesta debe seguir marcada como no integrada')
    require('no informó coincidencias de DOI o título' in evidence['preflight']['repository_wide_remote_search'], 'la nota de búsqueda de repositorio no está en español')
    require(decision['fixed_cohort_decision'] is False and decision['pilot_row_added'] is False and decision['phase2_started'] is False, 'clasificación viola el alcance solicitado')
    require(evidence['classification']['fixed_cohort_decision'] is False and evidence['classification']['pilot_row_added'] is False and evidence['classification']['phase2_started'] is False, 'evidence.json altera la cohorte o fase')
    check_masters(repo, root)
    check_pdf(root, evidence)

    note = (root / PACKAGE / 'adenda-metodologica-upstream-4be779d.md').read_text(encoding='utf-8')
    require(UPSTREAM_COMMIT in note and UPSTREAM_COMMIT in json.dumps(evidence), 'adenda no fija el commit upstream')
    upstream = 'https://github.com/fabio-rovai/open-ontologies/blob/' + UPSTREAM_COMMIT + '/'
    for path in ['docs/benchmarks.md', 'docs/determinism.md', 'benchmark/oaei/README.md']:
        require(upstream + path in note, f'el enlace upstream no apunta al repositorio y commit fijados: {path}')
    require('github.com/xiidigital/PartyRole-Spec/blob/' + UPSTREAM_COMMIT not in note, 'hay un enlace upstream con el repositorio incorrecto')
    attribution = (root / ATTRIBUTION).read_text(encoding='utf-8')
    for marker in ['Atribución:', 'Fuente:', 'Licencia: CC BY 4.0', 'PDF fijado: 10 páginas']:
        require(marker in attribution, f'la atribución en español no contiene {marker!r}')
    require('note = {Versión v1, 9 de mayo de 2026; manuscrito con licencia CC BY 4.0}' in bib_text, 'la nota bibliográfica no está en español')
    for marker in ['0.829', '0.960', '0.730', '0.833', '0.438', '0.451', '0.768', '0.713', '0.397', '0.686', '0.717']:
        require(marker in note, f'falta cifra metodológica posterior {marker}')
    require('benchmark_reproduced_here' in evidence['post_v1_methodological_update'] and evidence['post_v1_methodological_update']['benchmark_reproduced_here'] is False, 'el suplemento atribuye una reproducción inexistente')
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description='Verifica localmente el expediente arXiv v1 y su adenda metodológica fijada.')
    parser.add_argument('--repo', type=pathlib.Path, default=pathlib.Path('.'))
    parser.add_argument('--pruebas', action='store_true')
    args = parser.parse_args()
    root = args.repo.resolve()
    require(subprocess.call(['git', '-C', str(root), 'cat-file', '-e', f'{BASE}^{{commit}}'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) == 0, 'no está disponible el commit base local exacto')
    count = validate(root, root)
    if args.pruebas:
        original_sources = (root / SOURCES).read_bytes()
        duplicate_source = original_sources.replace(b'SRC-0477,Fabio Rovai', b'SRC-0450,Fabio Rovai', 1)
        try:
            validate(root, root, {SOURCES: duplicate_source})
        except AssertionError:
            print('negativo correcto: identificador de fuente duplicado o alterado rechazado')
        else:
            raise AssertionError('no se rechazó SRC-0477 alterado')
        changed_pilot = (root / PILOT).read_bytes() + b'\n'
        try:
            validate(root, root, {PILOT: changed_pilot})
        except AssertionError:
            print('negativo correcto: cambio de piloto rechazado')
        else:
            raise AssertionError('no se rechazó el cambio de piloto')
    print(f'OK: base {BASE}; {count} fuentes; una SRC-0477; piloto idéntico a main; PDF v1 10 páginas y SHA-256 correcto; suplemento upstream separado; sin benchmark reproducido.')


if __name__ == '__main__':
    main()
