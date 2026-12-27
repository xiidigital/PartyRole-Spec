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

PRIVADA = D.parents[4] / 'custodia-salientes-231w-20261227'
PAGINAS = D/'proyecciones'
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

from base import NUEVA,DOI,doi,wid
CAMPOS_SAL='id,doi,title,publication_year,referenced_works'

def saliente(obj,w):
    resp=wid(obj.get('id'))
    refs=obj.get('referenced_works')
    if resp!=w:
        estado='W_DISCORDANTE'
    elif 'referenced_works' not in obj:
        estado='AUSENTE'
    elif not isinstance(refs,list):
        estado='CAMPO_INVALIDO'
    elif not all(wid(r) for r in refs):
        estado='REFERENCIA_INVALIDA'
    else:
        estado='LISTA_NO_VACIA' if refs else 'LISTA_VACIA'
    return dict(w=resp,doi=doi(obj.get('doi')),titulo=obj.get('title'),anio=obj.get('publication_year'),
                estado=estado,destinos=[wid(r) for r in refs] if estado.startswith('LISTA_') else None)

def capturar():
    ws,_,_,_=alcance()
    q=json.loads((D/'capacidad.json').read_text())
    assert q['autenticada'] and q['http']==200 and q['daily_budget_usd']==1
    assert q['unitario_usd']==0 and q['lista_usd']==0.0001
    assert (dt.datetime.fromisoformat(ahora())-dt.datetime.fromisoformat(q['fin_utc'])).total_seconds()<900
    resto=Decimal(str(q['daily_remaining_usd']))
    assert resto>Decimal('0.001')
    assert not LIBRO.exists() and not PAGINAS.exists() and not PRIVADA.exists()
    os.umask(0o077)
    PRIVADA.mkdir()
    PAGINAS.mkdir()
    pendientes=[('saliente',NUEVA),('entrante',NUEVA)]+[('saliente',w) for w in ws if w!=NUEVA]
    cursor='*'
    vistos=set()
    entradas=set()
    total=None
    with LIBRO.open('x') as libro:
        while pendientes:
            tipo,w=pendientes.pop(0)
            if resto<Decimal('0.001'):return 'cuota insuficiente'
            es_sal=tipo=='saliente'
            if es_sal:
                ruta=f'/works/{w}?select={CAMPOS_SAL}'
                consulta={'path':f'/works/{w}','select':CAMPOS_SAL}
                n=1
            else:
                assert w==NUEVA and cursor and cursor not in entradas
                entradas.add(cursor)
                n=len(entradas)
                consulta=parametros(w)
                ruta='/works?'+urlencode({**consulta,'cursor':cursor})
            nombre=f'{tipo}-{w}-{n:04d}.json'
            t=dict(base=BASE,tipo=tipo,w=w,archivo=nombre,pagina=n,consulta=consulta,
                entrada=sello(cursor) if not es_sal else None)
            guardar(PRIVADA/(nombre+'.inicio'),serializar(t))
            try:
                cab,obj,raw=obtener(ruta)
                t.update(cab)
                if obj is None:
                    t['estado']='NO_TERMINAL'
                    if cab.get('http')==404 and es_sal and w!=NUEVA:
                        time.sleep(0.25)
                        continue
                    return 'parada de acceso'
                assert not re.search(rb'(?i)(api_key|authorization|bearer )',raw)
                assert os.environ['OPENALEX_API_KEY'].encode() not in raw
                b=raw
                if not es_sal:
                    m=obj['meta']
                    cursor=m['next_cursor']
                    t['salida']=sello(cursor)
                    if cursor:
                        b=re.sub(rb'("next_cursor"\s*:\s*)"(?:[^"\\]|\\.)*"',rb'\g<1>null',raw)
                        m['next_cursor']=None
                        assert cursor.encode() not in b and json.loads(b)==obj
                t['sha256_custodia']=guardar(PRIVADA/nombre,b)
                if es_sal:
                    proy=saliente(obj,w)
                    t['estado']=proy['estado']
                    t['observadas']=len(proy['destinos']) if proy['destinos'] is not None else None
                    if w==NUEVA and (proy['w']!=w or proy['doi']!=DOI):
                        pendientes.remove(('entrante',NUEVA))
                else:
                    proy=proyectar(obj)
                    if total is None:total=m['count']
                    assert m['count']==total and not m.get('timed_out')
                    filtros={a['column_id']:a['value'] for a in m['x_query']['oqo']['filter_rows']}
                    assert filtros==dict(referenced_works=w,to_publication_date=CORTE)
                    claves={r['w'] for r in proy}
                    assert len(claves)==len(proy)<=100 and claves.isdisjoint(vistos)
                    vistos.update(claves)
                    assert len(vistos)<=total and (cursor or len(vistos)==total)
                    if cursor:
                        assert proy and cursor not in entradas
                        pendientes.insert(0,('entrante',NUEVA))
                    t.update(declaradas=total,observadas=len(proy),estado='CONTINUA' if cursor else 'TERMINAL')
                t['sha256_proyeccion']=guardar(PAGINAS/nombre,serializar(proy))
                coste=Decimal(t.get('X-RateLimit-Cost-USD','0' if es_sal else '0.0001'))
                resto=min(resto-coste,Decimal(t.get('X-RateLimit-Remaining-USD',str(resto))))
                if coste>Decimal('0' if es_sal else '0.0001'):return 'coste inesperado'
            except Exception as exc:
                t.update(estado='NO_TERMINAL',incidencia=type(exc).__name__)
                return 'parada de integridad'
            finally:
                libro.write(serializar(t).decode())
                libro.flush()
                os.fsync(libro.fileno())
                if len(pendientes)%20==0 or w==NUEVA or t.get('http')!=200:
                    print(len(pendientes),w,t.get('http'),t.get('estado'),t.get('observadas'),flush=True)
            time.sleep(0.21)
    return 'fin'

if __name__=='__main__':
    if sys.argv[1:]!=['--captura-unica']:sys.exit('Captura cerrada. Usar verificar.py.')
    print(capturar())
