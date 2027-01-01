import argparse
import csv
import hashlib
import io
import json
import pathlib
import subprocess

BASE = 'de60b868f36ff7e8200086750a7cf5f58850c714'
EXPECTED_HEAD = '7152420e084f5ea14d26a54a6d46ed209963b53c'
REAL_PREDECESSOR = '82c6a0c22e264666cad20f511d30f6d5692ff4aa'
REAL_PREDECESSOR_TREE = '3616be505236a9796f51368c4f3b596fa18d045a'
REAL_CANDIDATE_TREE = 'cc9865cda25f8cb4d3f1a058dcd47864b79fa8c9'
REAL_ADDED_PILOT_IDS = {'W4307627311', 'W2346845295', 'W2401907043', 'W4281395301'}
REAL_ADDED_SOURCE_IDS = {'SRC-0454'}
W = 'W2288284502'
S = 'SRC-0453'
LATER_PILOT_IDS = {W, 'W4307627311', 'W2346845295', 'W2401907043', 'W4281395301'}
LATER_SOURCE_IDS = {S, 'SRC-0454'}
DIR = 'registro-investigacion/replicacion/fase-1-roles/e05-w2288284502-20261230'
PATHS = {
    'pilot': 'registro-investigacion/piloto.csv',
    'sources': '02-bibliografia/fuentes.csv',
    'cohort': 'registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv',
    'saldo': 'registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv',
    'semantic': 'registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv',
    'status': 'STATUS.md',
    'index': 'incidencias/indice.md',
    'log': 'registro-investigacion/bitacora-sesiones.md',
}
PDF_SHA = 'a29fc02a55bd00353bc08976f424346832d6e3bae8e1ccae6b09a07b7715025b'
PDF_BYTES = 279070

def blob_sha(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()

def rows(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8'), newline='')))

def load_base(repo):
    return {key: subprocess.check_output(['git', '-C', str(repo), 'show', f'{BASE}:{path}']) for key, path in PATHS.items()}

def validate_real_predecessor(repo, candidate, decision):
    """Check the actual #468 -> #469 transition by exact Git objects, not checkout ancestry."""
    repo = pathlib.Path(repo).resolve()
    tree = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', f'{REAL_PREDECESSOR}^{{tree}}'], text=True).strip()
    require(tree == REAL_PREDECESSOR_TREE, 'el head exacto de #468 no produce el árbol declarado')
    parents = subprocess.check_output(['git', '-C', str(repo), 'show', '-s', '--format=%P', EXPECTED_HEAD], text=True).split()
    require(REAL_PREDECESSOR in parents, 'el head publicado exacto de #469 no conserva #468 como padre')
    require(subprocess.check_output(['git', '-C', str(repo), 'rev-parse', f'{EXPECTED_HEAD}^{{tree}}'], text=True).strip() == REAL_CANDIDATE_TREE,
            'el head publicado exacto de #469 no produce el árbol declarado')
    require(decision.get('real_predecessor') == {
        'commit': REAL_PREDECESSOR,
        'tree': REAL_PREDECESSOR_TREE,
        'published_candidate_head': EXPECTED_HEAD,
        'published_candidate_tree': REAL_CANDIDATE_TREE,
        'published_candidate_parents': ['2449e664a20b25f4f6b0fd2aff3899f61bf685cc', REAL_PREDECESSOR],
        'pilot_rows': 899,
        'catalog_sources': 434,
        'added_pilot_ids': sorted(REAL_ADDED_PILOT_IDS),
        'added_source_ids': sorted(REAL_ADDED_SOURCE_IDS),
    }, 'el manifiesto no identifica el predecesor acumulado real #468')
    base_bytes = {
        key: subprocess.check_output(['git', '-C', str(repo), 'show', f'{REAL_PREDECESSOR}:{PATHS[key]}'])
        for key in ('pilot', 'sources')
    }
    exact_bytes = {
        key: subprocess.check_output(['git', '-C', str(repo), 'show', f'{EXPECTED_HEAD}:{PATHS[key]}'])
        for key in ('pilot', 'sources')
    }
    for key in ('pilot', 'sources'):
        require(candidate[key] == exact_bytes[key], f'{key} del candidato no coincide con el blob del head publicado exacto de #469')
        before, after = rows(base_bytes[key]), rows(exact_bytes[key])
        require(after[:len(before)] == before, f'{key}: el candidato #469 altera filas del predecesor real #468')
        additions = after[len(before):]
        expected = REAL_ADDED_PILOT_IDS if key == 'pilot' else REAL_ADDED_SOURCE_IDS
        require({r['id'] for r in additions} == expected and len(additions) == len(expected),
                f'{key}: altas no son el delta exacto publicado de #469 sobre #468')
    before = rows(base_bytes['pilot']); after = rows(exact_bytes['pilot'])
    require(len(before) == 899 and len(rows(base_bytes['sources'])) == 434, 'recuentos de #468 no coinciden con el predecesor real')
    pilot_additions = {r['id']: r for r in after[len(before):]}
    require({k: (pilot_additions[k]['etapa1'], pilot_additions[k]['etapa2']) for k in REAL_ADDED_PILOT_IDS} == {
        'W4307627311': ('D', ''), 'W2346845295': ('D', ''), 'W2401907043': ('D', ''), 'W4281395301': ('P', 'I')
    }, 'disposiciones añadidas por #469 no coinciden con el delta real')
    sources_before = rows(base_bytes['sources']); sources_after = rows(exact_bytes['sources'])
    source = next(r for r in sources_after[len(sources_before):] if r['id'] == 'SRC-0454')
    require(source['authors'] == 'Giray Havur; Cristina Cabanillas; Axel Polleres' and
            source['year'] == '2022' and source['doi'] == '10.1016/j.eswa.2022.117599' and
            source['status'] == 'I parcial etapa 2' and 'CC BY 4.0' in source['notes'],
            'identidad, DOI o licencia declarada de SRC-0454 no coincide')
    return True

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def validate(base, candidate, decision):
    br = rows(base['pilot']); cr = rows(candidate['pilot'])
    bs = rows(base['sources']); cs = rows(candidate['sources'])
    cohort = rows(base['cohort'])
    require(len(cohort) == 2346 and len({r['identidad'] for r in cohort}) == 2346 and W in {r['identidad'] for r in cohort}, 'identidad fuera de la cohorte fija o censo incorrecto')
    require(len(br) == 898 and sum(r['etapa2'] == 'I' for r in br) == 314, 'conteo piloto base no coincide con main')
    require(len(bs) == 433 and bs[-1]['id'] == 'SRC-0450', 'catálogo del predecesor acumulado no coincide')
    require(sum(r['id'] == W for r in br) == 0, 'W2288284502 ya aparece en piloto base')
    require(sum(r['id'] == S for r in bs) == 0, 'SRC-0453 ya aparece en catálogo base')
    saldo = [r for r in rows(base['saldo']) if r['clave'] == W]
    sem = [r for r in rows(base['semantic']) if r['identidad'] == W]
    require(len(saldo) == 1 and saldo[0]['estado_414'] == 'P', 'la identidad no conserva P única en el saldo base')
    require(len(sem) == 1 and sem[0]['decision_semantica'] == 'P', 'la adjudicación semántica base no conserva P única')
    require(candidate['saldo'] == base['saldo'], 'se modificó el saldo del candidato')
    require(candidate['semantic'] == base['semantic'], 'se modificó la adjudicación semántica del candidato')
    require(cr[:len(br)] == br and cs[:len(bs)] == bs, 'se alteró, reordenó o eliminó una fila histórica')
    pilot_additions = cr[len(br):]
    source_additions = cs[len(bs):]
    require({r['id'] for r in pilot_additions} == LATER_PILOT_IDS and len(pilot_additions) == len(LATER_PILOT_IDS), 'el acumulado contiene altas de piloto inesperadas')
    require({r['id'] for r in source_additions} == LATER_SOURCE_IDS and len(source_additions) == len(LATER_SOURCE_IDS), 'el acumulado contiene altas de catálogo inesperadas')
    require(len(cr) == 903 and len(cs) == 435, 'conteos del candidato acumulado #469 incorrectos')
    target_pilot = [r for r in pilot_additions if r['id'] == W]
    target_source = [r for r in source_additions if r['id'] == S]
    require(len(target_pilot) == len(target_source) == 1, 'alta W228/SRC-0453 ausente o duplicada')
    pr = target_pilot[0]; sr = target_source[0]
    require(pr['id'] == W and pr['etapa1'] == 'P' and pr['etapa2'] == 'I' and not pr['duplicado_de'], 'etapas o identidad propuestas incorrectas')
    require('§2.2, p. 10 impresa' in pr['motivo_etapa2'] and 'No establece identidad' in pr['motivo_etapa2'], 'alcance o límites no constan en la fila de piloto')
    require(sr['id'] == S and W in sr['notes'] and sr['status'] == 'I parcial etapa 2', 'registro bibliográfico no corresponde a W2288284502')
    require(sr['authors'] == 'Mattijs Ghijsen' and sr['year'] == '2014' and sr['title'] == 'Methods and models for the design and study of dynamic agent organizations', 'identidad bibliográfica no coincide')
    require(sr['url'] == 'https://pure.uva.nl/ws/files/2046965/137847_06.pdf', 'ruta de la manifestación no coincide')
    require(PDF_SHA in sr['notes'] and 'no se incorpora' in sr['access_level'], 'hash o límite de preservación ausente del catálogo')
    doc_sections = {
        'status': [
            ('### E-05 · W2288284502 · I parcial de etapa 2 propuesta · 30-12-2026', '### E-05 · Conciliación administrativa del saldo 1.531 · 27-12-2026 CDMX'),
            ('### 30-12-2026 UTC · E-05 · Lote de tres D y una I parcial propuesta', None),
        ],
        'index': [
            ('## E-05 · W2288284502 · #131 · propuesta parcial de etapa 2 · 30-12-2026', '## E-05 · Conciliación administrativa del saldo 1.531'),
            ('### 30-12-2026 UTC · E-05 · Cuatro disposiciones del saldo fijo (#131)', None),
        ],
        'log': [
            ('## 2026-12-30 (CDMX) · W2288284502 · lectura localizada de tesis', '## E-05 · Conciliación administrativa del saldo 1.531 · 27-12-2026 CDMX'),
        ],
    }
    for key, sections in doc_sections.items():
        text = candidate[key].decode('utf-8')
        restored = text
        for marker, end in sections:
            require(restored.count(marker) == 1, f'adenda faltante o duplicada: {key}: {marker}')
            i = restored.index(marker)
            if end:
                j = restored.index(end, i)
            else:
                j = len(restored)
                if i >= 2 and restored[i - 2:i] == '\n\n':
                    i -= 1
            restored = restored[:i] + restored[j:]
        require(restored.encode('utf-8') == base[key], f'se alteró contenido histórico en {key}')
    require('816/2.346' in candidate['status'].decode('utf-8') and '1.530 P/A' in candidate['status'].decode('utf-8'), 'proyección condicionada ausente del STATUS')
    require('no el estado integrado' in candidate['status'].decode('utf-8'), 'STATUS no distingue proyección de estado integrado')
    require('SRC-0453' in candidate['index'].decode('utf-8') and '8205862125' in candidate['index'].decode('utf-8'), 'reserva o enlace de issue ausente del índice')
    require('segunda lectura' in candidate['log'].decode('utf-8') and 'Sin cambios integrados' in candidate['log'].decode('utf-8'), 'trazabilidad de sesión o estado integrado incorrectos')
    require(decision['base_commit'] == BASE, 'base del manifiesto incorrecta')
    require(decision.get('candidate_head') == EXPECTED_HEAD, 'head acumulado del manifiesto incorrecto')
    require(decision.get('historical_snapshot') == {'base_commit': BASE, 'pilot_rows': 899, 'catalog_sources': 434, 'fixed_definitive': 816, 'integrated': False}, 'snapshot histórico incorrecto')
    require(decision.get('candidate_tree_counts') == {'pilot_rows': 903, 'catalog_sources': 435}, 'conteos acumulados del head incorrectos')
    for key in PATHS:
        require(decision['base_file_blobs'][key] == blob_sha(base[key]), f'hash Git base incorrecto: {key}')
    require(decision['decision']['fixed_identity'] == W and decision['decision']['stage1'] == 'P, conservada', 'decisión del manifiesto incorrecta')
    require(decision['source']['sha256'] == PDF_SHA and decision['source']['bytes'] == PDF_BYTES, 'huella del original incorrecta')
    require(decision['source']['physical_pages'] == 8 and decision['source']['locator'] == 'capítulo 2, §2.2, p. 10 impresa / p. 3 física', 'manifestación o localizador incorrectos')
    require(decision['projection_if_integrated']['fixed_definitive_after'] == 816 and decision['projection_if_integrated']['pending_after'] == 1530 and decision['projection_if_integrated']['integrated'] is False, 'proyección confundida con estado integrado')
    require(not any(path.lower().endswith('.pdf') for path in decision['changed_paths']), 'el manifiesto incluye una ruta de PDF')
    return True

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', required=True, type=pathlib.Path)
    parser.add_argument('--candidate-dir', required=True, type=pathlib.Path)
    parser.add_argument('--pdf', type=pathlib.Path, help='PDF privado opcional; el programa solo calcula tamaño y SHA-256')
    parser.add_argument('--pruebas', action='store_true')
    args = parser.parse_args()
    base = load_base(args.repo)
    candidate = {key: (args.candidate_dir / path).read_bytes() for key, path in PATHS.items()}
    decision = json.loads((args.candidate_dir / DIR / 'decision.json').read_text(encoding='utf-8'))
    validate(base, candidate, decision)
    validate_real_predecessor(args.repo, candidate, decision)
    if args.pdf:
        data = args.pdf.read_bytes()
        require(len(data) == PDF_BYTES and hashlib.sha256(data).hexdigest() == PDF_SHA, 'el PDF privado no coincide con el manifiesto')
        print('PDF privado verificado: bytes y SHA-256 coinciden; no se copia.')
    if args.pruebas:
        bad = dict(candidate); rows_bad = rows(bad['pilot']); target = next(i for i, row in enumerate(rows_bad) if row['id'] == W); rows_bad[target] = dict(rows_bad[target]); rows_bad[target]['etapa1'] = 'I'
        buf = io.StringIO(newline=''); w = csv.DictWriter(buf, fieldnames=rows_bad[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows_bad); bad['pilot'] = buf.getvalue().encode()
        try: validate(base, bad, decision); validate_real_predecessor(args.repo, bad, decision)
        except AssertionError: print('negativo correcto: cambio de P en etapa 1 rechazado')
        else: raise AssertionError('no se rechazó cambio de etapa 1')
        bad = dict(candidate); rows_bad = rows(bad['pilot']); target = next(row for row in rows_bad if row['id'] == W); rows_bad.append(dict(target)); buf = io.StringIO(newline=''); w = csv.DictWriter(buf, fieldnames=rows_bad[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows_bad); bad['pilot'] = buf.getvalue().encode()
        try: validate(base, bad, decision); validate_real_predecessor(args.repo, bad, decision)
        except AssertionError: print('negativo correcto: identidad duplicada rechazada')
        else: raise AssertionError('no se rechazó duplicado')
        bad = dict(candidate); bad['sources'] = bad['sources'].replace(b'W2288284502', b'W2288284503', 1)
        try: validate(base, bad, decision); validate_real_predecessor(args.repo, bad, decision)
        except AssertionError: print('negativo correcto: desvinculación de fuente e identidad rechazada')
        else: raise AssertionError('no se rechazó la desvinculación')
        for key, selector, field, label in [
            ('saldo', 'clave', 'estado_414', 'saldo'),
            ('semantic', 'identidad', 'decision_semantica', 'adjudicación semántica'),
        ]:
            bad = dict(candidate); records = rows(bad[key])
            target = [record for record in records if record[selector] == W]
            require(len(target) == 1 and target[0][field] == 'P', f'precondición de prueba negativa incumplida: {label}')
            target[0][field] = 'I'
            buf = io.StringIO(newline=''); writer = csv.DictWriter(buf, fieldnames=records[0].keys(), lineterminator='\n'); writer.writeheader(); writer.writerows(records)
            bad[key] = buf.getvalue().encode()
            try: validate(base, bad, decision); validate_real_predecessor(args.repo, bad, decision)
            except AssertionError: print(f'negativo correcto: cambio de P en {label} rechazado')
            else: raise AssertionError(f'no se rechazó cambio de P en {label}')
    print('OK: snapshot histórico de60b868 y transición real #468→#469 verificados por commits/árboles/blobs exactos; no se exige ascendencia del HEAD sintético. #469: 903 filas piloto/435 fuentes; proyección aislada 816/2346, no integrada.')

if __name__ == '__main__':
    main()
