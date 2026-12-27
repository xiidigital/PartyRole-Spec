"""Cotejo documental cerrado en #401. No cambia decisiones de selección."""
from collections import Counter, defaultdict
import json
import re
from base import PREVIO, FASE, PILOTO, CENSO, blob, tabla

def anteriores():
    pares = defaultdict(set)
    def agregar(semilla, citante):
        assert re.fullmatch('W[0-9]+', semilla) and re.fullmatch('W[0-9]+', citante)
        assert semilla not in pares[citante]
        pares[citante].add(semilla)

    for archivo, campo_s, campo_w in [
        ('citas-entrantes-r1-20261218/pares-semilla-citante.csv','seed_openalex_id','citing_openalex_id'),
        ('citas-entrantes-r3-20261220/cribado-r3.csv','seed_id','citing_openalex_id'),
        ('citas-entrantes-r4-20261220/cribado-r4.csv','seed_id','citing_openalex_id'),
        ('citas-entrantes-r5-20261221/cribado-r5.csv','semilla_id','citante_id'),
        ('salientes-43-nuevas-20261222/pares-entrantes-43.csv','seed_id','citing_openalex_id'),
        ('e05-entrantes-cinco-20261226/citing-pairs.csv','seed_id','citing_openalex_id')]:
        for r in tabla(FASE+archivo):
            agregar(r[campo_s],r[campo_w])
    for linea in blob(FASE+'citas-entrantes-r2-20261218/citing_pairs.jsonl').splitlines():
        r = json.loads(linea)
        agregar(r['seed_id'],r['citing_work']['openalex_id'])
    for archivo in ['adenda-recibos-r7-completa-20261224/aristas-global-R7.json',
                    'adenda-recibos-r7-dos-I-20261224/aristas-nuevas.json',
                    'adenda-recibos-r8-dos-I-20261224/aristas-nuevas.json']:
        datos = json.loads(blob(FASE+archivo))
        assert datos['fields'][:2]==['seed','w']
        for s,w,*_ in datos['rows']:
            agregar(s,w)
    for r in tabla(FASE+'adenda-recibos-198-20261226/censo-recibos-198.csv'):
        if r['base']=='DELTA76' and r['status']=='TERMINAL':
            datos = json.loads(blob(r['path']))
            assert len(datos['results'])==int(r['results'])
            for x in datos['results']:
                w = x['id'].split('/')[-1] if 'meta' in datos else x['citing_openalex_id']
                agregar(r['w'],w)
    legitimas = {r['w_controlado'] for r in tabla(CENSO) if r['estado_recibo'] in ('TERMINAL','PARCIAL')}
    assert set.union(*pares.values()) <= legitimas
    serie = {r['semilla'] for r in tabla(PREVIO+'recibos.csv')}
    assert len(serie)==71 and serie.isdisjoint(legitimas)
    for r in tabla(PREVIO+'pares.csv'):
        assert r['semilla'] in serie
        agregar(r['semilla'],r['citante'])
    assert sum(map(len,pares.values()))==5289+1845
    return pares

def doi(valor):
    return re.sub(r'^https?://(?:dx\.)?doi\.org/', '', (valor or '').strip().casefold())

def lista(valores):
    return '|'.join(sorted(set(valores)))

def cotejar(grupos, semillas):
    previo = anteriores()
    assert set(semillas).isdisjoint(set.union(*previo.values()))
    inventario = tabla(FASE+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')
    archivo = FASE+'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv'
    posteriores = {'W3154360074','W4415532933','W7152552949','W7225742120'}
    fijos = {r['id'] for r in tabla(archivo)} - posteriores
    fijos.update(r['identidad'] for r in inventario)
    assert len(inventario)==1969 and len(fijos)==2346
    piloto = {r['id']:r['etapa2'] or r['etapa1'] for r in tabla(PILOTO)}
    saldo = {r['identidad'] for r in tabla(FASE+'conciliacion-saldo1653-20261226/saldo-1653.csv')}
    definitivas = {k for k,v in piloto.items() if v in ('I','D','E1','E2')}
    assert len(piloto)==858 and len(saldo)==1653 and saldo<=fijos
    pendientes = saldo-definitivas
    assert len(fijos)-len(pendientes)==790
    inv_w,inv_d,cat,alias = (defaultdict(set) for _ in range(4))
    for r in inventario:
        inv_w[r['id_openalex']].add(r['identidad'])
        inv_d[doi(r['doi'])].add(r['identidad'])
    for r in tabla('02-bibliografia/fuentes.csv'):
        cat[doi(r['doi'])].add(r['id'])
    for r in tabla(CENSO):
        if r['w_controlado']:
            alias[r['w_controlado']].add(r['identidad_piloto'])
    for r in tabla(PREVIO+'recibos.csv'):
        alias[r['semilla']].add(r['identidad'])
    for w,r in semillas.items():
        alias[w].add(r['identidad'])
    # Señalar vínculos auxiliares sin extender por similitud ni por ubicaciones.
    respuesta = defaultdict(set)
    for r in tabla(FASE+'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'):
        if r['doi_match_kind']=='PRIMARY_EXACT' and doi(r['doi_esperado'])==doi(r['doi_respuesta_primario']):
            respuesta[r['id_openalex_respuesta']].add(r['identidad'])
    candidatos = []
    for w,filas in sorted(grupos.items()):
        ds = {doi(r['doi']) for r in filas} - {''}
        catalogo = set().union(*(cat[d] for d in ds))
        por_doi = set().union(*(inv_d[d] for d in ds))
        ids = {w} | ds | catalogo | inv_w[w] | por_doi | alias[w] | respuesta[w]
        actuales = piloto.keys() & ids
        cohorte = fijos & ids
        capas = [etiqueta for etiqueta,valor in [
            ('cohorte',cohorte),('piloto',actuales),('catalogo',catalogo),('citante_previo',previo.get(w))] if valor]
        r = filas[0]
        candidatos.append(dict(citante=w,doi_normalizado=lista(ds),titulo=r['titulo'],anio=r['anio'],
            autores=r['autores'],apariciones=len(filas),semillas=lista(x['semilla'] for x in filas),
            semillas_previas=lista(previo.get(w,[])),inventario_w=lista(inv_w[w]),inventario_doi=lista(por_doi),
            respuesta_w_doi_primario=lista(respuesta[w]),catalogo_doi=lista(catalogo),
            identidad_w_controlada=lista(alias[w]),cohorte_2346=lista(cohorte),
            pendiente_401=lista(cohorte & pendientes),piloto_401=lista(k+'='+piloto[k] for k in actuales),capas=lista(capas) or 'sin_enlace_en_capas',
            cotejo='pendiente'))
    resumen = dict(pares_historicos=sum(map(len,previo.values())),citantes_historicos=len(previo),
                   capas=dict(Counter(r['capas'] for r in candidatos)))
    for k in ['cohorte_2346','pendiente_401','piloto_401','catalogo_doi','semillas_previas']:
        resumen[k] = sum(bool(r[k]) for r in candidatos)
    return candidatos,resumen
