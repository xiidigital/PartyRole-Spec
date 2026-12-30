import argparse
import csv
import hashlib
import io
import json
import pathlib
import subprocess

BASE = '58914a5579c52c296058e235e3d99fda1e71f4d9'
W = 'W2288284502'
S = 'SRC-0453'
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

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def validate(base, candidate, decision):
    br = rows(base['pilot']); cr = rows(candidate['pilot'])
    bs = rows(base['sources']); cs = rows(candidate['sources'])
    cohort = rows(base['cohort'])
    require(len(cohort) == 2346 and len({r['identidad'] for r in cohort}) == 2346 and W in {r['identidad'] for r in cohort}, 'identidad fuera de la cohorte fija o censo incorrecto')
    require(len(br) == 898 and sum(r['etapa2'] == 'I' for r in br) == 314, 'conteo piloto base no coincide con main')
    require(len(bs) == 430 and bs[-1]['id'] == 'SRC-0447', 'catálogo base no coincide con main')
    require(sum(r['id'] == W for r in br) == 0, 'W2288284502 ya aparece en piloto base')
    require(sum(r['id'] == S for r in bs) == 0, 'SRC-0453 ya aparece en catálogo base')
    saldo = [r for r in rows(base['saldo']) if r['clave'] == W]
    sem = [r for r in rows(base['semantic']) if r['identidad'] == W]
    require(len(saldo) == 1 and saldo[0]['estado_414'] == 'P', 'la identidad no conserva P única en el saldo base')
    require(len(sem) == 1 and sem[0]['decision_semantica'] == 'P', 'la adjudicación semántica base no conserva P única')
    require(candidate['saldo'] == base['saldo'], 'se modificó el saldo del candidato')
    require(candidate['semantic'] == base['semantic'], 'se modificó la adjudicación semántica del candidato')
    require(cr[:-1] == br and cs[:-1] == bs, 'se alteró, reordenó o eliminó una fila anterior')
    require(len(cr) == 899 and sum(r['etapa2'] == 'I' for r in cr) == 315, 'conteo piloto propuesto incorrecto')
    require(len(cs) == 431, 'conteo de catálogo propuesto incorrecto')
    pr = cr[-1]; sr = cs[-1]
    require(pr['id'] == W and pr['etapa1'] == 'P' and pr['etapa2'] == 'I' and not pr['duplicado_de'], 'etapas o identidad propuestas incorrectas')
    require('§2.2, p. 10 impresa' in pr['motivo_etapa2'] and 'No establece identidad' in pr['motivo_etapa2'], 'alcance o límites no constan en la fila de piloto')
    require(sr['id'] == S and W in sr['notes'] and sr['status'] == 'I parcial etapa 2', 'registro bibliográfico no corresponde a W2288284502')
    require(sr['authors'] == 'Mattijs Ghijsen' and sr['year'] == '2014' and sr['title'] == 'Methods and models for the design and study of dynamic agent organizations', 'identidad bibliográfica no coincide')
    require(sr['url'] == 'https://pure.uva.nl/ws/files/2046965/137847_06.pdf', 'ruta de la manifestación no coincide')
    require(PDF_SHA in sr['notes'] and 'no se incorpora' in sr['access_level'], 'hash o límite de preservación ausente del catálogo')
    doc_markers = {
        'status': ('### E-05 · W2288284502 · I parcial de etapa 2 propuesta · 30-12-2026', '### E-05 · Conciliación administrativa del saldo 1.531 · 27-12-2026 CDMX'),
        'index': ('## E-05 · W2288284502 · #131 · propuesta parcial de etapa 2 · 30-12-2026', '## E-05 · Conciliación administrativa del saldo 1.531'),
        'log': ('## 2026-12-30 (CDMX) · W2288284502 · lectura localizada de tesis', '## E-05 · Conciliación administrativa del saldo 1.531 · 27-12-2026 CDMX'),
    }
    for key, (start, end) in doc_markers.items():
        text = candidate[key].decode('utf-8')
        require(text.count(start) == 1, f'adenda faltante o duplicada: {key}')
        i = text.index(start); j = text.index(end, i)
        restored_text = text[:i] + text[j:]
        if key == 'status':
            restored_text = restored_text.replace('Fecha de actualización: 2026-12-30', 'Fecha de actualización: 2026-12-27', 1)
        restored = restored_text.encode('utf-8')
        require(restored == base[key], f'se alteró contenido previo en {key}')
    require('816/2.346' in candidate['status'].decode('utf-8') and '1.530 P/A' in candidate['status'].decode('utf-8'), 'proyección condicionada ausente del STATUS')
    require('no el estado integrado' in candidate['status'].decode('utf-8'), 'STATUS no distingue proyección de estado integrado')
    require('SRC-0453' in candidate['index'].decode('utf-8') and '8205862125' in candidate['index'].decode('utf-8'), 'reserva o enlace de issue ausente del índice')
    require('segunda lectura' in candidate['log'].decode('utf-8') and 'Sin cambios integrados' in candidate['log'].decode('utf-8'), 'trazabilidad de sesión o estado integrado incorrectos')
    require(decision['base_commit'] == BASE, 'base del manifiesto incorrecta')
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
    if args.pdf:
        data = args.pdf.read_bytes()
        require(len(data) == PDF_BYTES and hashlib.sha256(data).hexdigest() == PDF_SHA, 'el PDF privado no coincide con el manifiesto')
        print('PDF privado verificado: bytes y SHA-256 coinciden; no se copia.')
    if args.pruebas:
        bad = dict(candidate); rows_bad = rows(bad['pilot']); rows_bad[-1] = dict(rows_bad[-1]); rows_bad[-1]['etapa1'] = 'I'
        buf = io.StringIO(newline=''); w = csv.DictWriter(buf, fieldnames=rows_bad[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows_bad); bad['pilot'] = buf.getvalue().encode()
        try: validate(base, bad, decision)
        except AssertionError: print('negativo correcto: cambio de P en etapa 1 rechazado')
        else: raise AssertionError('no se rechazó cambio de etapa 1')
        bad = dict(candidate); rows_bad = rows(bad['pilot']); rows_bad.append(dict(rows_bad[-1])); buf = io.StringIO(newline=''); w = csv.DictWriter(buf, fieldnames=rows_bad[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows_bad); bad['pilot'] = buf.getvalue().encode()
        try: validate(base, bad, decision)
        except AssertionError: print('negativo correcto: identidad duplicada rechazada')
        else: raise AssertionError('no se rechazó duplicado')
        bad = dict(candidate); bad['sources'] = bad['sources'].replace(b'W2288284502', b'W2288284503', 1)
        try: validate(base, bad, decision)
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
            try: validate(base, bad, decision)
            except AssertionError: print(f'negativo correcto: cambio de P en {label} rechazado')
            else: raise AssertionError(f'no se rechazó cambio de P en {label}')
    print('OK: fila P de origen preservada; una I parcial de etapa 2; 899 filas piloto, 431 fuentes; proyección 816/2346 y 1530 P/A no integrada.')

if __name__ == '__main__':
    main()
