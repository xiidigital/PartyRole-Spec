"""Reproducir las dos proyecciones públicas con las bases Git congeladas."""
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import Counter
import csv, hashlib, io, json, subprocess, sys

if not __debug__:
    raise RuntimeError("Ejecutar sin optimización")
D = Path(__file__).resolve().parent
BASE = 'ba4ab822fb7ab71119496634a7ad15169383a3fd'
CAPTURA = '63ba2db6e965ffa579d300f14a7e34d1c18ec81c'
REVISION = '5bf28263ab22bfaa89b0d5ab9ed3a6dbfcbfd217'
F = 'registro-investigacion/replicacion/fase-1-roles/'
SEIS = F + 'e05-citas-propias-405-410-20261227/'
UNA = F + 'e05-citas-propias-411-20261227/'
PILOTO = 'registro-investigacion/piloto.csv'
CATALOGO = '02-bibliografia/fuentes.csv'

def git(*args):
    return subprocess.check_output(['git', '-C', D, *args])

def fuente(commit, ruta):
    return git('show', commit + ':' + ruta)

def filas(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))

def sha(b):
    return hashlib.sha256(b).hexdigest()

def ejecutar(nombre, *args):
    subprocess.run([sys.executable, '-B', D/'salida'/nombre, *args], check=True)

def comprobar_adenda(pares, registros, originales):
    assert len(pares) == len(registros) == 52
    ids = {x['W'] for x in registros}
    assert len(ids) == 52 and not ids & originales
    aristas = {(x['citante'], x['citado']) for x in pares}
    assert len(aristas) == 52
    assert {(x['citante'], x['citado']) for x in pares if x['previo_captura']=='1'} == {('W2296564582', 'W326827024')}
    assert sum(x['estado408']=='EXACTA' for x in registros) == 9
    assert not any(x['saldo'] for x in registros)
    for x in registros:
        archivo, ordinal = x['anclas'].split('#')
        assert archivo in ['W326827024-0.json', 'W326827024-1.json']
        assert 1 <= int(ordinal) <= (19 if archivo.endswith('-0.json') else 33)
        par = ('W326827024', x['W']) if archivo.endswith('-0.json') else (x['W'], 'W326827024')
        assert par in aristas and any((r['citante'], r['citado']) == par and r['anclas'] == x['anclas'] for r in pares)

def main():
    for folder in ('salida', 'adenda'):
        for line in (D/folder/'SHA256SUMS').read_text().splitlines():
            h, name = line.split('  ', 1)
            assert Path(name).name == name and sha((D/folder/name).read_bytes()) == h
    ejecutar('controles.py')
    assert git('rev-parse', BASE+'^{tree}') == git('rev-parse', '3b5507b787d6cfa843d1ace1bcec9f7a6a1de010^{tree}')
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        for folder, n in [('salida', 104), ('adenda', 107)]:
            inputs = json.loads((D/folder/'insumos.json').read_bytes())
            assert len(inputs) == n
            for name, h in inputs.items():
                assert not Path(name).is_absolute() and '..' not in Path(name).parts
                if name.startswith(('captura/', 'seis/captura/')):
                    ruta = (SEIS if folder=='salida' or name.startswith('seis/') else UNA) + Path(name).name
                    b = fuente(CAPTURA, ruta)
                else:
                    ruta = name
                    b = fuente(BASE, name)
                    assert b == fuente(CAPTURA, name)
                assert sha(b) == h
                p = root/ruta
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(b)
        assert len([x for x in root.rglob('*') if x.is_file()]) == 107
        ejecutar('cruzar.py', root, root/SEIS, '-', '--adenda', root/UNA, '-')
    tabla = lambda grupo, nombre: filas((D/grupo/(nombre+'.csv')).read_bytes())
    orig = {x['W'] for x in tabla('salida','identidades')}
    pr = tabla('adenda', 'pares')
    rg = tabla('adenda', 'identidades')
    comprobar_adenda(pr, rg, orig)
    for data, campo, valor in [(pr,'citante','W0'),(pr,'anclas','W0-0.json#0'),(rg,'saldo','P'),(rg,'W',rg[1]['W'])]:
        antes = data[0][campo]
        data[0][campo] = valor
        try:
            comprobar_adenda(pr, rg, orig)
        except AssertionError:
            pass
        else:
            raise AssertionError(campo)
        finally:
            data[0][campo] = antes
    b = fuente(REVISION, PILOTO)
    assert b.startswith(fuente(BASE, PILOTO))
    assert sha(b) == '11a1757a1bbc523213f282ea616b3a7e4940709eb20baf317ba59b53371b0345'
    assert fuente(BASE, CATALOGO) == fuente(REVISION, CATALOGO)
    piloto = filas(b)
    assert len(piloto) == 872 and sum(x['etapa2']=='I' for x in piloto) == 289
    pendientes = {x['identidad']:x['estado'] for x in tabla('salida','cohorte') if x['estado'] in ('P','A')}
    assert {x['id']:x['etapa2'] or x['etapa1'] for x in piloto[869:]} == {'SRC-S-0234':'E2','SRC-S-0910':'P','W2408441917':'D'}
    for k in ['SRC-S-0234','W2408441917']:
        assert pendientes.pop(k) == 'P'
    assert Counter(pendientes.values()) == {'P':1539,'A':11}
    assert all(pendientes[x['W']]=='P' for x in tabla('salida','prioridades'))
    print('OK. Cuatro negativos de la adenda. Corte de #414 con 796 decisiones y 1550 pendientes.')

if __name__ == '__main__':
    main()
