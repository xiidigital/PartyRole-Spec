"""Reconstrucción sin conexión de recibos, apariciones y candidatos. Python 3.10+."""
import argparse
from collections import Counter, defaultdict
import csv
import datetime as dt
from decimal import Decimal
import io
import json
import re
from pathlib import Path

from acceso import D, huella
from base import BASE, PREVIO, HISTORICO, MANIFIESTO, alcance, tabla
from capturar import LIBRO, PAGINAS, CORTE, parametros, sello, proyectar, serializar
from cotejar import cotejar

def comprobar(trazas, semillas, custodia=None):
    por_w = defaultdict(list)
    archivos = set()
    anterior = None
    for t in trazas:
        assert t['estado']=='terminal' and t['cursor_salida_sha256'] is None
        assert t['sha256_original']==t['sha256_custodia']
        assert t['base']==BASE and t['http']==200 and not t['incompleta']
        s = t['semilla']
        assert t['consulta']==parametros(s)
        assert t['pagina']==1+len(por_w[s])
        assert t['archivo']==f"{s}-{t['pagina']:04d}.json"
        assert t['archivo'] not in archivos
        archivos.add(t['archivo'])
        ini,fin = (dt.datetime.fromisoformat(t[k]) for k in ('inicio_utc','fin_utc'))
        assert ini<=fin and (anterior is None or anterior<=ini)
        anterior = fin
        assert Decimal(t['X-RateLimit-Cost-USD'])==Decimal('0.0001')
        assert Decimal(t['X-RateLimit-Remaining-USD'])>0
        for k in ('sha256_original','sha256_custodia','sha256_proyeccion','cursor_entrada_sha256'):
            assert re.fullmatch('[0-9a-f]{64}',t[k])
        por_w[s].append(t)
    assert list(por_w)==list(semillas)
    assert archivos=={f.name for f in PAGINAS.iterdir()}
    assert len(archivos)==len(trazas)==8
    if custodia:
        assert archivos=={f.name for f in custodia.glob('*.json')}
    recibos,pares,grupos = [],[],defaultdict(list)
    for s,serie in por_w.items():
        cursor = sello('*')
        vistos, cursores = set(),set()
        for t in serie:
            assert cursor and t['cursor_entrada_sha256']==cursor and cursor not in cursores
            cursores.add(cursor)
            cursor = t['cursor_salida_sha256']
            assert t['estado']==('continua' if cursor else 'terminal')
            assert t['declaradas']==serie[0]['declaradas']
            b = (PAGINAS/t['archivo']).read_bytes()
            assert huella(b)==t['sha256_proyeccion']
            filas = json.loads(b)
            assert len(filas)==t['observadas']<=100 and (not cursor or filas)
            if custodia:
                inicio = json.loads((custodia/(t['archivo']+'.inicio')).read_bytes())
                assert inicio=={k:t[k] for k in ['base','semilla','pagina','consulta','cursor_entrada_sha256','inicio_local_utc']}
                original = (custodia/t['archivo']).read_bytes()
                assert huella(original)==t['sha256_custodia']
                if not cursor:
                    assert huella(original)==t['sha256_original'] and len(original)==t['bytes_original']
                else:
                    assert len(original)<t['bytes_original'] and huella(original)!=t['sha256_original']
                assert not re.search(rb'(?i)(api_key|authorization|bearer )',original)
                datos = json.loads(original)
                meta = datos['meta']
                filtros = meta['x_query']['oqo']['filter_rows']
                assert len(filtros)==2 and {a['column_id']:a['value'] for a in filtros}=={
                    'referenced_works':s,'to_publication_date':CORTE}
                assert meta['count']==t['declaradas'] and meta['per_page']==100
                assert meta['next_cursor'] is None and not meta.get('timed_out')
                assert Decimal(str(meta['cost_usd']))==Decimal(t['X-RateLimit-Cost-USD'])
                assert serializar(proyectar(datos))==b
            for i,r in enumerate(filas,1):
                w = r['w']
                assert re.fullmatch('W[0-9]+',w) and w not in vistos
                assert set(r)=={'w','doi','anio','titulo','autores'}
                vistos.add(w)
                fila = dict(semilla=s,citante=w,pagina=t['pagina'],ordinal=i,archivo=t['archivo'],
                    doi=r['doi'],titulo=r['titulo'],anio=r['anio'],
                    autores=json.dumps(r['autores'],ensure_ascii=False))
                pares.append(fila)
                grupos[w].append(fila)
        assert cursor is None and len(vistos)==serie[0]['declaradas']
        recibos.append(dict(semilla=s,**semillas[s],estado='TERMINAL',paginas=len(serie),
            declaradas=serie[0]['declaradas'],observadas=len(vistos),inicio_utc=serie[0]['inicio_utc'],
            fin_utc=serie[-1]['fin_utc'],ultima_pagina=serie[-1]['archivo']))
    assert len(pares)==len({(r['semilla'],r['citante']) for r in pares})==68
    assert len(grupos)==66 and sum(r['observadas']==0 for r in recibos)==0
    for filas in grupos.values():
        assert len({(r['doi'],r['titulo'],r['anio'],r['autores']) for r in filas})==1
    return recibos,pares,grupos

def csv_bytes(filas):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf,fieldnames=list(filas[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(filas)
    return buf.getvalue().encode()

def informe(d):
    return (json.dumps(d,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()

def reconstruir(custodia):
    semillas = alcance()
    trazas = [json.loads(l) for l in LIBRO.read_text().splitlines()]
    recibos,pares,grupos = comprobar(trazas,semillas,custodia)
    candidatos,cruce = cotejar(grupos,semillas)
    assert len(candidatos)==len(grupos)
    reservas = [r for r in tabla(PREVIO+'reservas.csv') if r['semilla'] not in semillas]
    assert len(reservas)==17 and len({r['identidad'] for r in reservas})==17
    assert {r['semilla'] for r in reservas if r['semilla']}=={'W50216991','W2108234081','W4381888725'}
    historial = tabla(HISTORICO)
    altas = {r['identidad']:r for r in tabla(PREVIO+'recibos.csv')+recibos}
    assert len(altas)==79
    censo = []
    for i,r in enumerate(historial,2):
        k,w = r['identidad'],r['W_indice_controlado']
        alta = altas.get(k)
        if alta:
            assert alta['semilla']==w and r['estado']!='TERMINAL' and alta['estado']=='TERMINAL'
        censo.append(dict(identidad=k,semilla=w,registro_censo278=i,estado_original=r['estado'],
            estado_401='TERMINAL' if alta and w not in semillas else r['estado'],
            estado_proyectado='TERMINAL' if alta else r['estado'],
            ancla='recibos.csv' if w in semillas else (PREVIO+'recibos.csv' if alta else HISTORICO),
            observadas=alta['observadas'] if alta else r['observado'],
            declaradas=alta['declaradas'] if alta else r['declarado']))
    assert {r['identidad'] for r in censo if r['estado_proyectado']!='TERMINAL'}=={r['identidad'] for r in reservas}
    assert len({r['semilla'] for r in censo if r['estado_proyectado']=='TERMINAL'})==261
    assert sum(r['estado_401']=='TERMINAL' for r in censo)==253
    q = json.loads((D/'capacidad.json').read_text())
    assert q['http']==200 and q['autenticada'] and q['daily_remaining_usd']>0
    assert q['fin_utc']<trazas[0]['inicio_utc']
    resumen = dict(base=BASE,corte_publicacion=CORTE,inicio_utc=trazas[0]['inicio_utc'],
        fin_utc=trazas[-1]['fin_utc'],paginas=len(trazas),terminales=len(recibos),
        coste_cuota_diaria_usd=str(sum(Decimal(t['X-RateLimit-Cost-USD']) for t in trazas)),
        ceros=sum(r['observadas']==0 for r in recibos),pares=len(pares),citantes=len(grupos),
        multiplicidad=dict(Counter(len(g) for g in grupos.values())),
        doi_distintos=len({r['doi_normalizado'] for r in candidatos if r['doi_normalizado']}),
        citantes_sin_doi=sum(not r['doi_normalizado'] for r in candidatos),cruce=cruce,
        reservas=dict(Counter(r['estado'] for r in reservas)),terminales_proyectados=253+len(recibos))
    return {'recibos.csv':csv_bytes(recibos),'reservas.csv':csv_bytes(reservas),
            'pares.csv':csv_bytes(pares),'citantes.csv':csv_bytes(candidatos),
            'proyeccion-278.csv':csv_bytes(censo),'resumen.json':informe(resumen),
            'insumos.json':informe(dict(base=BASE,sha256=MANIFIESTO))}

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('No desactivar los controles')
    p = argparse.ArgumentParser()
    p.add_argument('--custodia',type=Path,help='Directorio de cuerpos saneados en custodia privada')
    p.add_argument('--destino',type=Path,help='Generar en carpeta nueva en vez de comparar')
    args = p.parse_args()
    resultados = reconstruir(args.custodia)
    if args.destino:
        args.destino.mkdir()
        for nombre,b in resultados.items():
            (args.destino/nombre).write_bytes(b)
    else:
        for nombre,b in resultados.items():
            assert (D/nombre).read_bytes()==b,nombre
        for linea in (D/'SHA256SUMS').read_text().splitlines():
            valor,nombre = linea.split('  ',1)
            assert huella((D/nombre).read_bytes())==valor,nombre
    print(resultados['resumen.json'].decode())
