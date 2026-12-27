"""Anclas de identidad y de cobertura en #397."""
import csv
import io
import re
import subprocess
from acceso import D, huella

BASE = '12bcb17bc62a86b36b8c3f4afd27f86570d311ca'
FASE = 'registro-investigacion/replicacion/fase-1-roles/'
PILOTO = 'registro-investigacion/piloto.csv'
CENSO = FASE + 'e05-censo-recibos-220-20261226/recibos-220.csv'
MANIFIESTO = {}

def blob(path):
    datos = subprocess.check_output(['git','show',BASE+':'+path], cwd=D)
    MANIFIESTO[path] = huella(datos)
    return datos.decode('utf-8-sig')

def tabla(path):
    return list(csv.DictReader(io.StringIO(blob(path), newline='')))

def alcance():
    if not __debug__:
        raise RuntimeError('Se requieren los controles de Python')
    fichero = D / 'semillas.txt'
    assert huella(fichero.read_bytes()) == '6b77ead78a9ecb06a31eb487ea453aa0700e769717276f5f2534e7f7c631c551'
    semillas = fichero.read_text().split()
    assert len(semillas) == len(set(semillas)) == 71
    censo = {r['identidad_piloto']: r for r in tabla(CENSO)}
    incluidas = {r['id']: (i,r) for i,r in enumerate(tabla(PILOTO),2) if r['etapa2']=='I'}
    assert len(censo) == 220 and len(incluidas) == 278 and censo.keys() <= incluidas.keys()
    terminales = [r['w_controlado'] for r in censo.values() if r['estado_recibo']=='TERMINAL']
    assert len(terminales) == len(set(terminales)) == 182
    excluidas = [r for r in censo.values() if r['estado_recibo']!='SIN_RECIBO_ACREDITADO'
                 or not r['w_controlado']]
    assert len(excluidas) == 182+25
    assert set(semillas).isdisjoint(r['w_controlado'] for r in excluidas)
    origen = {}
    for i,r in enumerate(censo.values(),2):
        if r not in excluidas:
            origen[r['w_controlado']] = (r['identidad_piloto'], i)
    assert list(origen) == semillas[:13]
    for k,(i,r) in incluidas.items():
        if k in censo:
            continue
        w = semillas[len(origen)]
        if k != w:
            ids = re.findall(r'\bW\d+\b', r['motivo'])
            assert ids[0] == w and (set(ids)=={w} or
                (k=='SRC-S-1029' and set(ids)=={'W4381888338','W4381888725'}))
        origen[w] = (k,'')
    assert list(origen) == semillas
    return {w:dict(identidad=k, registro_piloto=incluidas[k][0], registro_censo=j)
            for w,(k,j) in origen.items()}

if __name__ == '__main__':
    print(len(alcance()), 'semillas verificadas')
