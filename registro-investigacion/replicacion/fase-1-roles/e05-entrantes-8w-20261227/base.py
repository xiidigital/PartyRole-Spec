"""Anclas de identidad y de cobertura en #401."""
import csv
import io
import json
import subprocess
from acceso import D, huella

BASE = '9be31d97b38415ddd7e8750c42797b797fee62d0'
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

TANDA = FASE + 'e05-roles-tesa-cotejo-dirigido-20261226/recibos-9-estado.json'
PREVIO = FASE + 'e05-entrantes-71w-20261227/'
HISTORICO = FASE + 'e05-censo-recibos-278-20261226/censo-278.csv'
RESERVA = 'NO_EJECUTADA_TRAS_429'

def alcance():
    if not __debug__:
        raise RuntimeError('Se requieren los controles de Python')
    fichero = D/'semillas.txt'
    assert huella(fichero.read_bytes())=='7b5068508a2738ff1c4471b70ca757f3be91f7131ee7349a6ff6a4df62e50fd0'
    ws = fichero.read_text().split()
    assert len(ws)==len(set(ws))==8
    origen = json.loads(blob(TANDA))
    # Misma huella en #372 (1f8dd8cb799284fbf82ea62cf2678cfdec83537d) y #401.
    assert MANIFIESTO[TANDA]=='d959ab96526905772474e120f77a48256f0aaca25699448117c3153a54cf0ad8'
    registros = origen['resultados']
    assert origen['cutoff']=='2026-12-12' and origen['seeds']==['W50216991']+ws
    assert registros[0]['http']==429 and registros[0]['w']=='W50216991'
    assert registros[1:]==[dict(w=w,estado='NO_EJECUTADA después de 429') for w in ws]
    inicial = tabla(CENSO)
    hist = tabla(HISTORICO)
    reservas = tabla(PREVIO+'reservas.csv')
    recibos = tabla(PREVIO+'recibos.csv')
    paginas = [json.loads(s) for s in blob(PREVIO+'peticiones.jsonl').splitlines()]
    assert len(inicial)==220 and len(hist)==278 and len(reservas)==25
    assert len(paginas)==80 and all(t['http']==200 for t in paginas)
    serie = {r['semilla'] for r in recibos if r['estado']=='TERMINAL'}
    assert len(serie)==len(recibos)==71 and serie=={t['semilla'] for t in paginas}
    terminales = {x['w_controlado'] for x in inicial if x['estado_recibo']=='TERMINAL'}
    assert len(terminales)==182 and len(terminales|serie)==253
    assert not (terminales|serie).intersection(ws)
    assert [r['semilla'] for r in reservas if r['estado']==RESERVA]==ws
    assert [r['W_indice_controlado'] for r in hist if r['estado']==RESERVA]==ws
    assert [r['w_controlado'] for r in inicial if r['estado_recibo']==RESERVA]==ws
    piloto = {r['id']:i for i,r in enumerate(tabla(PILOTO),2) if r['etapa2']=='I'}
    assert len(piloto)==278 and set(piloto)=={r['identidad'] for r in hist}
    salida = {}
    for j,w in enumerate(ws,1):
        r = next(r for r in reservas if r['semilla']==w)
        n = int(r['registro_censo'])
        a = inicial[n-2]
        h = next(r for r in hist if r['identidad']==w)
        assert a['identidad_piloto']==a['w_controlado']==r['identidad']==h['W_indice_controlado']==w
        assert a['estado_recibo']==r['estado']==h['estado']==RESERVA
        assert not any([a['filas_observadas'],a['total_declarado'],h['observado'],h['declarado']])
        assert a['localizador']==f'$.resultados[{j}]' and a['localizador'] in h['traza']
        assert piloto[w]==int(a['registro_piloto'])
        salida[w]=dict(identidad=w,registro_piloto=piloto[w],registro_censo=n,
                        origen_372=a['localizador'],estado_401=RESERVA)
    return salida

if __name__=='__main__':
    print(len(alcance()),'semillas verificadas')
