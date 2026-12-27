"""Cotejo documental cerrado en #402. No cambia decisiones de selección."""
from collections import Counter, defaultdict
import json
import re
from base import OCHO, NUEVA, CAT, INV, doi, PREVIO, FASE, PILOTO, CENSO, blob, tabla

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
    for r in tabla(OCHO+"pares.csv"):
        agregar(r["semilla"],r["citante"])
    assert sum(map(len,pares.values()))==7202 and NUEVA not in set.union(*pares.values())
    return pares

def lista(it):
    return '|'.join(sorted(set(it)-{''}))

def fichas(indices):
    inv=tabla(INV+'inventario-pd-1969.csv')
    fr=tabla(FASE+'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv')
    posteriores={'W3154360074','W4415532933','W7152552949','W7225742120'}
    fijos=({r['id'] for r in fr}-posteriores)|{r['identidad'] for r in inv}
    piloto={r['id']:r['etapa2'] or r['etapa1'] for r in tabla(PILOTO)}
    saldo={r['identidad'] for r in tabla(FASE+'conciliacion-saldo1653-20261226/saldo-1653.csv')}
    pendientes=saldo-{w for w,v in piloto.items() if v in ('I','D','E1','E2')}
    assert len(piloto)==859 and len(fijos)==2346 and len(pendientes)==1555 and pendientes<=fijos
    por_w=defaultdict(set)
    por_doi=defaultdict(set)
    cat_doi=defaultdict(set)
    for w,r in indices.items():por_w[w].add(r['identidad'])
    for r in inv:
        if r['id_openalex']:por_w[r['id_openalex']].add(r['identidad'])
        if r['doi']:por_doi[doi(r['doi'])].add(r['identidad'])
    for r in tabla(INV+'adjudicacion-semantica-1708.csv'):
        if (r['doi_match_kind']=='PRIMARY_EXACT' and r['id_openalex_respuesta']
            and doi(r['doi_esperado'])==doi(r['doi_respuesta_primario'])):
            por_w[r['id_openalex_respuesta']].add(r['identidad'])
    cat=tabla(CAT)
    for r in cat:
        if r['doi']:cat_doi[doi(r['doi'])].add(r['id'])
    def enlace(w,d=''):
        claves={w}|por_w[w]
        if d:claves|={d}|por_doi[d]|cat_doi[d]
        return dict(identidades_w=lista(por_w[w]),catalogo_doi=lista(cat_doi[d]),
            cohorte=lista(claves&fijos),pendientes=lista(claves&pendientes),
            piloto=lista(k+'='+piloto[k] for k in claves&piloto.keys()))
    return enlace,cat

def cotejo_doi(w,identidad,d,indice,cat):
    # Las menciones en notas se mantienen separadas de la asignación de identidad.
    candidatos=[r for r in cat if r['id']==identidad or re.search(r'\b'+w+r'\b',r['notes'])]
    ds={doi(r['doi']) for r in candidatos if r['doi']}
    if not d:estado='SIN_DOI_RESPUESTA'
    elif indice:estado='COINCIDE_INDICE' if indice==d else 'DISCREPA_INDICE'
    elif not ds:estado='SIN_COMPARADOR'
    elif d in ds:estado='COINCIDE_DOI_CANDIDATO'
    else:estado='REVISAR_CANDIDATO'
    limites={'W7168253532':'DOI de concepto Zenodo sin atribuir lista a la versión individual',
             'W7203450224':'DOI de concepto Zenodo sin atribuir lista a la versión individual',
             'W4386998813':'DOI editorial del índice, sin traslado al preprint Research Square v1',
             'W7124251163':'DOI retrospectivo del índice, sin traslado a arXiv v1 o al acta',
             'W2056265290':'Discrepancia editorial .03334 e índice .00041, conservar solo W',
             'W7152552949':'arXiv sin resolución de cita por versión',
             'W2166117557':'Manuscrito sin equivalencia editorial',
             'W3135312249':'Preprint arXiv sin atribuir versión numerada',
             'W4381888338':'Capítulo independiente del W del libro'}
    return dict(doi_previo=indice,doi_observado=d,cotejo_doi=estado,
        catalogo_posible=lista(r['id'] for r in candidatos),doi_catalogo_posible=lista(ds),
        limite=limites.get(w,'Alcance del índice por W, sin equivalencia de edición'))
