"""Captura única de la ronda E-05, cerrada después de ejecutar."""
import datetime as dt
import json
import os
import re
import sys
import time
from decimal import Decimal
from urllib.parse import urlencode
from acceso import D, ahora, huella, obtener
from base import alcance, BASE

PRIVADA = D.parents[4] / 'custodia-e05-8w-20261227'
PAGINAS = D/'paginas'
LIBRO = D/'peticiones.jsonl'
CAMPOS = 'id,doi,title,publication_year,authorships'
CORTE = '2026-12-12'

def serializar(d):
    return (json.dumps(d,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()

def parametros(w):
    return {'filter':f'cites:{w},to_publication_date:{CORTE}', 'per_page':100, 'select':CAMPOS}

def sello(c):
    return huella(c.encode()) if c else None

def proyectar(datos):
    filas = []
    for r in datos['results']:
        w = re.fullmatch(r'https://openalex.org/(W[0-9]+)',r['id']).group(1)
        filas.append(dict(w=w,doi=r['doi'],titulo=r['title'],anio=r['publication_year'],
                     autores=[a['author']['display_name'] for a in r['authorships']]))
    return filas

def guardar(destino, b):
    with destino.open('xb') as f:
        f.write(b)
    return huella(b)

def capturar():
    semillas = alcance()
    q = json.loads((D/'capacidad.json').read_text())
    assert q['autenticada'] and q['http']==200 and q['daily_budget_usd']==1
    assert q['lista_usd']==0.0001
    resto = Decimal(str(q['daily_remaining_usd']))
    assert (dt.datetime.fromisoformat(ahora())-dt.datetime.fromisoformat(q['fin_utc'])).total_seconds()<900
    assert not LIBRO.exists() and not PAGINAS.exists() and not PRIVADA.exists()
    os.umask(0o077)
    PRIVADA.mkdir()
    PAGINAS.mkdir()
    with LIBRO.open('x',encoding='utf8') as libro:
        for w in semillas:
            cursor, consultados, vistos, total = '*', set(), set(), None
            while cursor:
                if resto < Decimal('0.001') or len(consultados)>=500 or cursor in consultados:
                    return 'parada preventiva'
                consultados.add(cursor)
                n = len(consultados)
                nombre = f'{w}-{n:04d}.json'
                t = dict(base=BASE, semilla=w, pagina=n, consulta=parametros(w),
                         cursor_entrada_sha256=sello(cursor), inicio_local_utc=ahora())
                guardar(PRIVADA/(nombre+'.inicio'),serializar(t))
                try:
                    ruta = '/works?'+urlencode({**parametros(w),'cursor':cursor})
                    cab, datos, raw = obtener(ruta)
                    t.update(cab)
                    if datos is None:
                        t['estado'] = 'no_terminal'
                        return 'parada de acceso o respuesta'
                    meta = datos['meta']
                    siguiente = meta['next_cursor']
                    t['cursor_salida_sha256'] = sello(siguiente)
                    # El cuerpo en custodia privada conserva la estructura y los campos
                    # bibliográficos originales. Extraer únicamente el cursor opaco.
                    assert not re.search(rb'(?i)(api_key|authorization|bearer )',raw)
                    assert os.environ['OPENALEX_API_KEY'].encode() not in raw
                    saneado = re.sub(rb'("next_cursor"\s*:\s*)"(?:[^"\\]|\\.)*"',rb'\g<1>null',raw)
                    if siguiente:
                        meta['next_cursor'] = None
                        assert siguiente.encode() not in saneado
                    assert json.loads(saneado)==datos
                    t['sha256_custodia'] = guardar(PRIVADA/nombre,saneado)
                    filas = proyectar(datos)
                    t.update(archivo=nombre, declaradas=meta['count'], observadas=len(filas),
                             incompleta=bool(meta.get('timed_out')))
                    t['sha256_proyeccion'] = guardar(PAGINAS/nombre,serializar(filas))
                    if total is None:
                        total = meta['count']
                    assert isinstance(total,int) and total>=0 and total==meta['count']
                    assert not t['incompleta'] and len(filas)<=100
                    claves = [r['w'] for r in filas]
                    assert len(set(claves))==len(claves) and vistos.isdisjoint(claves)
                    vistos.update(claves)
                    assert len(vistos)<=total and (siguiente or len(vistos)==total)
                    assert not siguiente or (filas and siguiente not in consultados)
                    t['estado'] = 'continua' if siguiente else 'terminal'
                    assert Decimal(t['X-RateLimit-Cost-USD'])<=Decimal('0.0001')
                    resto = min(resto-Decimal('0.0001'),Decimal(t['X-RateLimit-Remaining-USD']))
                    cursor = siguiente
                except Exception as exc:
                    t['estado'] = 'no_terminal'
                    t['incidencia'] = type(exc).__name__
                    return 'parada de integridad'
                finally:
                    libro.write(serializar(t).decode())
                    libro.flush()
                    os.fsync(libro.fileno())
                    print(w,n,t.get('http'),t.get('observadas'),t.get('declaradas'),t.get('estado'),flush=True)
                time.sleep(0.3)
    return 'fin'

if __name__ == '__main__':
    if sys.argv[1:] != ['--captura-unica']:
        sys.exit('Sin ejecución. El libro existente bloquea una segunda captura.')
    print(capturar())
