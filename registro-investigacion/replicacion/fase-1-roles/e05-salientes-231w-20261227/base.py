"""Reconstrucción de la cola y de las listas explícitas del corte #402."""
import csv, io, json, re, subprocess
from collections import defaultdict,Counter
from acceso import D, huella
BASE='d953011b64d44888d5013fecb64ba4bb2c3372fb'
FASE='registro-investigacion/replicacion/fase-1-roles/'
PILOTO='registro-investigacion/piloto.csv'
CAT='02-bibliografia/fuentes.csv'
CENSO=FASE+'e05-censo-recibos-220-20261226/recibos-220.csv'
PREVIO=FASE+'e05-entrantes-71w-20261227/'
OCHO=FASE+'e05-entrantes-8w-20261227/'
HIST=FASE+'e05-censo-recibos-278-20261226/censo-278.csv'
INV=FASE+'campana-metadata-e05-pd-1969-local-20261223/'
NUEVA='W3135312249'
DOI='10.48550/arxiv.2102.04206'
BLOQUEADAS={'W50216991','W4381888725','W2108234081'}
MANIFIESTO={}
def git(*args):
    return subprocess.check_output(['git',*args],cwd=D.parents[3])
def blob(path):
    b=git('show',BASE+':'+path)
    MANIFIESTO[path]=huella(b)
    return b.decode('utf-8-sig')
def tabla(path):
    return list(csv.DictReader(io.StringIO(blob(path),newline='')))
def doi(s):
    return re.sub(r'^https?://(?:dx\.)?doi\.org/', '', (s or '').strip().casefold())
def wid(s):
    m=re.fullmatch(r'(?:https://openalex.org/)?(W[0-9]+)',str(s))
    return m[1] if m else ''
def buscar():
    f=git('grep','-Il','-F','"referenced_works"',BASE,'--','*.json','*.jsonl','*.ndjson')
    return sorted(s.split(':',1)[1] for s in f.decode().splitlines())
def registros(obj,ruta='$'):
    if isinstance(obj,dict):
        if isinstance(obj.get('referenced_works'),list):
            yield ruta,obj
        for k,v in obj.items():
            if isinstance(v,(dict,list)):
                yield from registros(v,ruta+'.'+k)
    elif isinstance(obj,list):
        for i,v in enumerate(obj):
            if isinstance(v,(dict,list)):
                yield from registros(v,ruta+f'[{i}]')
def alcance():
    if not __debug__:raise RuntimeError('No desactivar controles')
    cola=(D/'cola.txt').read_bytes()
    assert huella(cola)=='6f69f423ce950c0c960884b8b3f0845398935516324afaf57a2a98a85f12ca74'
    ws=cola.decode().split()
    assert len(ws)==len(set(ws))==230 and not BLOQUEADAS.intersection(ws)
    p={r['id']:i for i,r in enumerate(tabla(PILOTO),2) if r['etapa2']=='I'}
    hist=tabla(HIST)
    prev=tabla(OCHO+'proyeccion-278.csv')
    assert len(p)==279 and len(hist)==len(prev)==278
    assert set(p)-{NUEVA}=={r['identidad'] for r in prev}
    assert sum(r['estado_proyectado']=='TERMINAL' for r in prev)==261
    assert sum(not r['semilla'] for r in prev)==14
    assert [r['semilla'] for r in prev]==[r['W_indice_controlado'] for r in hist]
    assert len({r['semilla'] for r in prev if r['semilla']})==264
    assert all(r['semilla']!=NUEVA for r in prev)
    altas=tabla(FASE+'e05-tantra-citantes70-20261227/catalog-addendum.csv')
    assert len(altas)==1 and doi(altas[0]['doi'])==DOI and altas[0]['id']=='SRC-0397'
    assert altas[0] in tabla(CAT)
    inv={r['identidad']:r for r in tabla(INV+'inventario-pd-1969.csv')}
    assert inv[NUEVA]['id_openalex']==NUEVA and doi(inv[NUEVA]['doi'])==DOI
    for carpeta in (PREVIO,OCHO):
        assert all(json.loads(l)['semilla']!=NUEVA for l in blob(carpeta+'peticiones.jsonl').splitlines())
    # Comprobar el registro de la obra nueva, con DOI y título, a nivel de objeto.
    raw=json.loads(blob(INV+'responses/raw/OPENALEX-ID-08.json'))
    exactos=[o for o in raw['results'] if wid(o['id'])==NUEVA]
    assert len(exactos)==1 and doi(exactos[0]['doi'])==DOI and 'referenced_works' not in exactos[0]
    # Revisar el campo exacto en los objetos completos, incluidos los de consultas históricas.
    indices={r['W_indice_controlado']:r for r in hist if r['W_indice_controlado']}
    indices[NUEVA]=dict(identidad=NUEVA,doi_historico=DOI)
    listas=defaultdict(list)
    for path in buscar():
        texto=blob(path)
        objetos=[json.loads(texto)] if path.endswith('.json') else map(json.loads,texto.splitlines())
        for obj in objetos:
            for loc,o in registros(obj):
                w=wid(o.get('id') or o.get('openalex_id'))
                if w not in indices:continue
                referencias=[wid(t) for t in o['referenced_works']]
                assert all(referencias)
                listas[w].append(dict(path=path,loc=loc,doi=doi(o.get('doi')),referencias=referencias))
    assert len(listas)==34 and sum(not a[0]['referencias'] for a in listas.values())==3
    extra={'W3029173285':28,'W1972567977':13}
    for w,n in extra.items():
        assert len(listas[w])==2 and len(listas[w][0]['referencias'])==n
        assert all(r['doi']==doi(indices[w]['doi_historico']) and r['referencias']==listas[w][0]['referencias'] for r in listas[w])
    antiguas=tabla(FASE+'e05-salientes-indexadas-198-20261226/coverage-i198.csv')
    delta=tabla(FASE+'e05-salientes-indexadas-58-20261226/censo-salientes-58.csv')
    k_w={r['identidad']:r['semilla'] for r in prev}
    cubiertas={k_w[r['pilot_id']] for r in antiguas if r['metadata_status'].startswith('EXPLICIT_')}
    assert len(cubiertas)==28
    cubiertas.update(r['W_indice'] for r in delta if r['estado_campo'].startswith('LISTA_EXPLICITA'))
    cubiertas.update({'W3003391406','W2108234081'})
    assert len(cubiertas)==32 and cubiertas==set(listas)-extra.keys()
    assert [w for w in indices if w not in (set(listas)-extra.keys())|BLOQUEADAS|{NUEVA}]==ws
    assert set(ws)&listas.keys()==extra.keys()
    assert NUEVA not in listas
    consultar=[w for w in ws+[NUEVA] if w not in listas]
    assert len(consultar)==229 and set(consultar).isdisjoint(BLOQUEADAS)
    return consultar,indices,listas,prev
if __name__=='__main__':
    consultas,indices,listas,prev=alcance()
    print(len(consultas),len(listas),len(buscar()),len(MANIFIESTO))
    print([(w,len(r[0]['referencias'])) for w,r in listas.items() if len(r)>1])
