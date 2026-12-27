"""Verificación sin red. Uso: python3 verificar.py RAIZ_406 [DIRECTORIO_PRIVADO]."""
import csv, json, re, sys, hashlib
from pathlib import Path
from collections import defaultdict, Counter
D=Path(__file__).resolve().parent
W=['W2972375652','W4320492242','W7239510002']
def sha(b):return hashlib.sha256(b).hexdigest()
def csvrows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def cargar(path):return json.loads(path.read_bytes())
def unir(c):return '|'.join(sorted(set(c)-{''}))
def doi(x):return (x or '').removeprefix('https://doi.org/').lower()
def wid(x):return re.fullmatch('https://openalex.org/(W[0-9]+)',x)[1]

def reconstruir(root,priv=None):
    fase=root/'registro-investigacion/replicacion/fase-1-roles'
    base=fase/'e05-salientes-231w-20261227'
    inv=fase/'campana-metadata-e05-pd-1969-local-20261223'
    exp=fase.parent/'e05-tres-i-ccby-20261227'
    huellas={}
    def tabla(p):
        huellas[str(p.relative_to(root))]=sha(p.read_bytes())
        return csvrows(p)
    censo=tabla(base/'censo-279.csv')
    assert len(censo)==279 and not set(W)&{x['w'] for x in censo}
    assert [x['identidad'] for x in tabla(exp/'recibos-pendientes.csv') if x['estado_salientes']==x['estado_entrantes']=='NO_EJECUTADO_NUEVO']==W
    fuentes={x['identidad']:x for x in cargar(exp/'evidencias.json')['originales']}
    assert list(fuentes)==W
    for x in fuentes.values():
        p=inv/x['raw']
        assert sha(p.read_bytes())==x['raw_sha']
        raw=cargar(p)['results'][int(re.search(r'results\[(\d+)\]',x['puntero'])[1])]
        assert wid(raw['id'])==x['identidad'] and 'referenced_works' not in raw
        assert doi(raw['doi'])==x['doi'] and raw['title']==x['titulo']
    pi={x['id']:x['etapa2'] or x['etapa1'] for x in tabla(root/'registro-investigacion/piloto.csv')}
    assert len(pi)==862 and list(pi.values()).count('I')==282 and all(pi[w]=='I' for w in W)
    saldo={x['identidad'] for x in tabla(fase/'conciliacion-saldo1653-20261226/saldo-1653.csv')}
    pend=saldo-{k for k,v in pi.items() if v in ('I','D','E1','E2')}
    inventario=tabla(inv/'inventario-pd-1969.csv')
    fijos=({x['id'] for x in tabla(fase/'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv')}-{'W3154360074','W4415532933','W7152552949','W7225742120'})|{x['identidad'] for x in inventario}
    assert len(pend)==1552 and len(fijos)==2346 and pend<=fijos
    aliases=defaultdict(set);por_doi=defaultdict(set)
    for x in censo:aliases[x['w']].add(x['identidad'])
    for x in inventario:
        aliases[x['id_openalex']].add(x['identidad'])
        if x['doi']:por_doi[doi(x['doi'])].add(x['identidad'])
    for x in tabla(inv/'adjudicacion-semantica-1708.csv'):
        if x['doi_match_kind']=='PRIMARY_EXACT' and doi(x['doi_esperado'])==doi(x['doi_respuesta_primario']):
            aliases[x['id_openalex_respuesta']].add(x['identidad'])
    for x in tabla(root/'02-bibliografia/fuentes.csv'):
        if x['doi']:por_doi[doi(x['doi'])].add(x['id'])
    antiguos={(x['origen'],x['destino']) for x in tabla(base/'aristas.csv')}
    vistos={b for a,b in antiguos}
    antiguos.update((x['citante'],x['semilla']) for x in tabla(base/'entrante-tantra.csv'))
    previos=tabla(fase/'salientes-43-nuevas-20261222/pares-entrantes-43.csv')
    antiguos.update((x['citing_openalex_id'],x['seed_id']) for x in previos)
    assert len([a for a,b in antiguos if a in W])==3
    gestion={x['identidad']:x for x in tabla(fase/'e05-registro-admin1556-401-20261227/registro-1556.csv')}
    llamadas=tabla(inv/'transport-calls.csv')
    for w in W:
        anteriores=[r for r in llamadas if w in r['filter_value']]
        assert len(anteriores)==1 and 'referenced_works' not in anteriores[0]['select'] and 'cites:' not in anteriores[0]['filter_value']
        assert gestion[w]['reserva_alcance']==gestion[w]['reserva_edicion']=='0'
    cuota=cargar(D/'capacidad.json')
    assert cuota['http']==200 and cuota['autenticada'] and cuota['daily_budget_usd']==1 and cuota['daily_remaining_usd']>.02
    logs=list(map(json.loads,(D/'peticiones.jsonl').read_text().splitlines()))
    assert [(x['w'],x['tipo']) for x in logs]==[(w,t) for w in W for t in ('saliente','entrante')]
    proy=cargar(D/'proyeccion.json')
    assert set(proy)=={x['archivo'] for x in logs}
    pares=[]
    for t in logs:
        w=t['w'];sal=t['tipo']=='saliente';name=t['archivo']
        assert name==f"{t['tipo']}-{w}-1.json" and t['pagina']==1 and t['http']==200
        assert t['X-RateLimit-Cost-USD']==('0' if sal else '0.0001')
        campos='id,doi,title,publication_year'
        consulta={'select':campos+',referenced_works'} if sal else {'select':campos,'filter':f'cites:{w},to_publication_date:2026-12-12','per_page':100}
        assert t['consulta']==consulta
        if not sal:
            assert t['estado']=='TERMINAL' and t['entrada']==sha(b'*') and t['salida'] is None
            assert t['declaradas']==t['observadas']<=100
        else:assert t['estado']=='LISTA' and t['observadas']>0 and t['entrada'] is None
        if priv:
            b=(priv/name).read_bytes()
            assert sha(b)==t['sha256_custodia']
            o=json.loads(b)
            if sal:
                x=fuentes[w]
                assert wid(o['id'])==w and doi(o['doi'])==x['doi'] and o['title']==x['titulo']
                assert o['publication_year']==(2025 if w==W[2] else int(x['anio']))
                datos=[[wid(a),''] for a in o['referenced_works']]
            else:
                assert o['meta']==dict(count=t['declaradas'],cursor_sha256=None,per_page=100,timed_out=None,filtros=dict(referenced_works=w,to_publication_date='2026-12-12'))
                datos=[[wid(a['id']),doi(a['doi'])] for a in o['results']]
            assert datos==proy[name]
        assert len(proy[name])==len({a for a,b in proy[name]})==t['observadas']
        for n,(z,d) in enumerate(proy[name],1):
            assert re.fullmatch('W[0-9]+',z) and (not d if sal else re.fullmatch(r'10\.\d+/.+',d))
            a,b=(w,z) if sal else (z,w)
            claves={z}|aliases[z]
            pares.append(dict(tipo=t['tipo'],semilla=w,pagina=1,ordinal=n,origen=a,destino=b,doi_citante_recibido=d,par_previo=int((a,b) in antiguos),destino_previo_231=int(z in vistos),cohorte_w=unir(claves&fijos),pendiente_w=unir(claves&pend),gestion_pendiente=unir(gestion[k]['estado_gestion'] for k in claves&pend),piloto_w=unir(k+'='+pi[k] for k in claves&pi.keys()),pistas_doi=unir(por_doi[d])))
    assert len(pares)==len({(x['origen'],x['destino']) for x in pares})==161
    assert sum(x['par_previo'] for x in pares)==3
    assert {x['pendiente_w'] for x in pares if x['pendiente_w']}=={'W2048180810','W2972522875','W4379794476'}
    assert [x['observadas'] for x in logs]==[92,7,53,2,7,0]
    return pares,huellas

def verificar(root,priv=None):
    if not __debug__:raise RuntimeError('No utilizar -O')
    pares,huellas=reconstruir(root,priv)
    assert huellas==cargar(D/'insumos.json')
    assert csvrows(D/'pares.csv')==[{k:str(v) for k,v in r.items()} for r in pares]
    for l in (D/'SHA256SUMS').read_text().splitlines():
        h,f=l.split('  ');assert sha((D/f).read_bytes())==h
    print('OK · 152 salientes, 9 entrantes, 3 series terminales, 3 listas, 1552 pendientes', '· custodia cotejada' if priv else '')
if __name__=='__main__':verificar(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
