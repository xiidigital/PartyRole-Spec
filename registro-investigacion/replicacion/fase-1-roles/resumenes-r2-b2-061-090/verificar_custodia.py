#!/usr/bin/env python3
"""Valida recibos y, opcionalmente, copias privadas autorizadas, sin red."""
import argparse, hashlib, json, pathlib, re, stat
p=pathlib.Path(__file__).resolve().parent
x=json.loads((p/'custodia-20261224.json').read_text())
rows=x['filas']
assert x['pr']==195 and len(rows)==19
assert len({r['ordinal'] for r in rows})==len(rows)
assert len({r['openalex'] for r in rows})==len(rows)
expected=[('61', 'W3001602441'), ('62', 'W2133724681'), ('63', 'W1571050595'), ('64', 'W1570349344'), ('65', 'W2030111232'), ('66', 'W2099521612'), ('68', 'W2059501804'), ('69', 'W2184012102'), ('70', 'W3096270339'), ('72', 'W2898537317'), ('73', 'W2093225385'), ('74', 'W2532695580'), ('75', 'W2105945128'), ('78', 'W1555191384'), ('82', 'W2148788051'), ('84', 'W4301373977'), ('85', 'W4389940307'), ('86', 'W4409149489'), ('87', 'W7118192412')]
assert [(r['ordinal'],r['openalex']) for r in rows]==expected
assert sum(r['custodia_privada'] for r in rows)==2
for r in rows:
    assert not r['redistribuida']
    if r['custodia_privada']:
        assert r['bytes_copia']>0 and re.fullmatch('[a-f0-9]{64}',r['sha256_copia']) and r['permiso']
    else:
        assert r['bytes_copia']==0 and r['sha256_copia'] is None
    if r['http_primero'] in (403,404,503): assert r['http_control_privado'] is None

# Nombres lógicos anclados al registro; no se permite redirigir a otro archivo.
expected_paths = {
    '63': 'r2-pr194-195/pr195-63-W1571050595-resumen-privado.json',
    '86': 'r2-pr194-195/pr195-86-W4409149489-resumen.json',
}
private = [r for r in rows if r['custodia_privada']]
assert {r['ordinal']: r['localizador_logico'] for r in private} == expected_paths
assert all('localizador_logico' not in r for r in rows if not r['custodia_privada'])
inv = x['inventario_privado']
assert inv['identificador_logico'] == 'partyrole-custodia-20261224'
assert inv['inventario_logico'] == 'inventario-verificado-20261224.csv'
assert inv['sha256_inventario_verificado'] == '59413f1081d9faebf76f524e94ecb232e4e91d7d03f046e1cc34bc2934b7a375'
assert inv['responsable'] and inv['procedimiento_acceso']
manifest = json.loads((p/'manifest.json').read_text())
loc = manifest['localizacion_custodia_privada']
assert loc['registro'] == 'custodia-20261224.json'
for key in ('identificador_logico', 'inventario_logico', 'sha256_inventario_verificado'):
    assert loc[key] == inv[key]
assert loc['ordinales'] == ['63', '86']

def fail(label):
    # No imprimir ruta del sistema, contenido ni excepción original.
    raise SystemExit('ERROR: custodia privada no verificable: ' + label)

def check_private_file(root, logical, label, sha, size=None):
    try:
        f = root / logical
        actual = f.resolve(strict=True)
        if actual != f or not actual.is_relative_to(root) or not actual.is_file():
            fail(label)
        if any(stat.S_IMODE(d.stat().st_mode) & 0o077 for d in (root, f.parent, f)):
            fail(label)
        data = actual.read_bytes()
        if (size is not None and len(data) != size) or hashlib.sha256(data).hexdigest() != sha:
            fail(label)
    except (OSError, ValueError, RuntimeError):
        fail(label)

def check_private(root_path):
    try:
        root = pathlib.Path(root_path).resolve(strict=True)
        if not root.is_dir() or stat.S_IMODE(root.stat().st_mode) & 0o077:
            fail('raíz autorizada')
    except (OSError, ValueError, RuntimeError):
        fail('raíz autorizada')
    check_private_file(root, inv['inventario_logico'], 'inventario', inv['sha256_inventario_verificado'])
    for r in private:
        check_private_file(root, r['localizador_logico'], 'ordinal ' + r['ordinal'], r['sha256_copia'], r['bytes_copia'])
    return len(private)

def main():
    parser = argparse.ArgumentParser(description='Control offline de recibos y, opcionalmente, archivos privados autorizados.')
    parser.add_argument('--raiz-privada', help='Raíz local de custodia facilitada por el titular; no se imprime ni se guarda.')
    args = parser.parse_args()
    checked = check_private(args.raiz_privada) if args.raiz_privada is not None else 0
    print(json.dumps({'pr':195,'registros':len(rows),'copias_privadas_declaradas':2,
        'copias_privadas_verificadas':checked,'inventario_comprobado':args.raiz_privada is not None,
        'copias_publicadas':0,'P1_general':'pendiente','consultas_tematicas_nuevas':0},sort_keys=True))

if __name__ == '__main__':
    main()

