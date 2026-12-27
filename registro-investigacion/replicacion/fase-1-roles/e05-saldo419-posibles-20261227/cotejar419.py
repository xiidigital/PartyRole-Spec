"""Cotejo sin red contra los blobs de la fusión de #419."""
from pathlib import Path as P
import csv, json, re, hashlib, collections, subprocess
if not __debug__:
    raise RuntimeError('Se requieren aserciones activas')

def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def sha(b):
    return hashlib.sha256(b).hexdigest()
H = P(__file__).resolve().parent
r = 'registro-investigacion/replicacion/fase-1-roles/'
base = 'ab1cab4c319399e546dabf5b7e5d8e89a6699bb2'

def git_bytes(path):
    data = subprocess.check_output(['git', '-C', str(H), 'show', base + ':' + path])
    return data

def frozen(path):
    return list(csv.DictReader(git_bytes(path).decode().splitlines(keepends=True)))
pilot = frozen('registro-investigacion/piloto.csv')
cat = frozen('02-bibliografia/fuentes.csv')
assert len(pilot) == 875 and len(cat) == 398 and (sum((x['etapa2'] == 'I' for x in pilot)) == 292)
s = {x['identidad'] for x in frozen(r + 'conciliacion-saldo1653-20261226/saldo-1653.csv')}
d = {x['id'] for x in pilot if x['etapa1'] in ('E1', 'D') or x['etapa2'] in ('I', 'E1', 'E2', 'D')}
assert len(s) == 1653 and len(s & d) == 104
u = rows(next((H / 'saldo').glob('proyeccion*.csv')))
assert len(u) == 1549 and {x['clave'] for x in u} == s - d and (2346 - len(u) == 797)
assert collections.Counter((x['estado_414'] for x in u)) == {'P': 1538, 'A': 11}
print('419: 1653 - 104 = 1549 exactas, 797/2346, piloto875 I292 cat398')
b = frozen(r + 'e05-saldo1552-gestiones4-20261227/saldo-1552.csv')
a = rows(next((H / 'saldo').glob('ledger-base*')))
assert {(x['clave'], x['estado']) for x in b} == {(x['clave'], x['estado_base']) for x in a}
assert collections.Counter((x['cierre_acceso_actual'] for x in u)) == {'NO_CIERRE_ACCESO': 1148, 'CERRADA_RUTA_O_GESTION_SIN_NUEVA_VIA_ACREDITADA': 359, 'CIERRE_DOCUMENTAL_HISTORICO_OTRO_LIMITE': 25, 'NO_NUEVO_CIERRE_A': 11, 'CERRADA_RUTA_LITERAL_HTTP_TERMINAL_NUEVA': 6}
print('1552 claves y estados previos cotejados. Cierres', collections.Counter((x['cierre_acceso_actual'] for x in u)))

def lines(n):
    return {x['lote']: x for x in map(json.loads, git_bytes(r + 'e05-metadatos-salientes-69-terminales-20261227/' + n).splitlines())}
pr = lines('proyeccion.jsonl')
rc = lines('recibos.jsonl')
screen = {x['W'] for p in ('R1R2', 'R3', 'R4', '71-95') for x in frozen(r + 'e05-cribado-salientes-8094-20261227/' + p + '-cribado.csv') if x['clasificacion'] == 'POSIBLE' and int(x['origenes']) >= 2}
l = rows(H / 'posible513/ledger-513.csv')
assert len(l) == 513 and screen == {x['W'] for x in l}
five = rows(H / 'posible513/prioridades-5.csv')
capture = {x['W']: x for x in rows(H / 'posible5/lectura.csv')}
assert [x['W'] for x in five] == list(capture) and len(capture) == 5
for x in l:
    i, j = map(int, re.search('(\\d+)\\.json#\\$\\.results\\[(\\d+)\\]', x['ancla']).groups())
    a = pr[i]['results'][j]
    w = x['W']
    assert a['id'] == 'https://openalex.org/' + w and a['publication_date'][:4] == x['anio'] and (x['sha256_raw'] == rc[i]['sha256_original']) and rc[i]['terminal']
    assert 'abstract_inverted_index' not in a
    if w in capture:
        c = capture[w]
        assert sha(a['title'].encode()) == c['titulo_sha256'] and a['publication_date'] == c['fecha'] and (a['doi'] == 'https://doi.org/' + c['DOI'])
        assert next((z for z in five if z['W'] == w))['DOI'] == c['DOI']
print('513/513 W y fechas en proyecciones de metadata y huellas en recibos. Cinco W/DOI/fecha/título compatibles.')
