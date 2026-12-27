"""Comprobación sin red. Python 3.9 o posterior."""
import csv,json,sys,hashlib,re
from pathlib import Path
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def leer(p):return json.loads(p.read_bytes())
def tabla(p):
    with p.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def comprobar(root,priv=None):
    if not __debug__:raise RuntimeError('Ejecutar sin -O')
    f=root/'registro-investigacion/replicacion/fase-1-roles'
    m=f/'e05-metadatos-salientes-69-terminales-20261227'
    n=f/'e05-metadatos-salientes-71-95-20261227'
    c=leer(D/'control.json')
    assert c['base']=='213b5c8cf1b9898c1d9b85dbdf78455d4f577ac7'
    b=(D/'cola-190.txt').read_bytes()
    assert sha(b)=='242162fb4689aa981fabef1d49365d213caa4a810a5744adf25b7462c2611da0'
    ws=b.decode().splitlines()
    assert len(ws)==len(set(ws))==190 and ws[27]==c['reserva_328']=='W1986429088'
    lotes=(n/'recibos.jsonl').read_bytes()
    assert sha(lotes)==c['sha_2476']
    extra={w for t in lotes.splitlines() for w in json.loads(t)['ids']}
    assert len(extra)==2476 and not extra.intersection(ws)
    def proy(p):
        return {o['id'].split('/')[-1]:o for t in (p/'proyeccion.jsonl').read_bytes().splitlines() for o in json.loads(t)['results']}
    x=proy(m);y=proy(n)
    assert all(w in x and x[w]['publication_date']<='2026-12-12' for w in ws)
    assert not {x[w]['doi'] for w in ws}&{o.get('doi') for o in y.values()}
    assert x[ws[27]]['title']==y['W3160304260']['title']
    assert x[ws[27]]['doi']=='https://doi.org/10.1145/1082960.1082970'
    assert y['W3160304260']['doi']=='https://doi.org/10.1145/1082983.1082970'
    assert [(r['W'],r['claves_titulo']) for r in tabla(n/'cotejo.csv') if r['claves_titulo'] in ws]==[('W3160304260',ws[27])]
    q=leer(D/'capacidad.json')
    assert q['autenticada'] and q['http']==200 and q['daily_budget_usd']==1 and q['daily_remaining_usd']>=.0002 and q['lista_usd']==.0001
    t=leer(D/'recibos.jsonl')
    assert t['lote']==4 and t['estado']=='PRIVACIDAD' and t['http']==200 and t['X-RateLimit-Cost-USD']=='0.0001'
    assert t['ids']==ws[:27]+ws[28:100] and not set(t)&{'n','alias','results','body','abstract_inverted_index'}
    assert t['bytes_original']==144954 and t['sha256_original']=='ebae6d1704f322e5a1bac9590fcb9b5fcd1c3d57aa0f0153993d90d97c93b1a6'
    ruta=('GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(t['ids'])+'&per_page=100&page=1&corpus=core&select=id,doi,title,publication_date,publication_date_precision,abstract_inverted_index').encode()
    assert sha(ruta)==t['sha256_peticion']
    rows=tabla(D/'estado.csv')
    assert len(rows)==190
    for i,(w,r) in enumerate(zip(ws,rows),301):
        assert r==dict(orden=str(i),W=w,lote='4' if i<=400 else '5',estado='RESERVA_IDENTIDAD' if i==328 else 'RETENIDO_PRIVACIDAD' if i<=400 else 'SIN_CONSULTA',decision='NINGUNA')
    if priv:
        assert {p.name for p in priv.iterdir()}=={'4.request','previos.jsonl','cola-490-W.txt','cola-223.txt','SHA256SUMS'}
        assert (priv/'4.request').read_bytes()==ruta
        for name,key in [('previos.jsonl','sha_anteriores'),('cola-490-W.txt','sha_490'),('cola-223.txt','sha_223')]:
            assert sha((priv/name).read_bytes())==c[key]
        allw=(priv/'cola-490-W.txt').read_text().split()
        prev=[json.loads(line) for line in (priv/'previos.jsonl').read_bytes().splitlines()]
        assert [r['estado'] for r in prev]==['TERMINAL','TERMINAL','PRIVACIDAD']
        assert allw==sum([r['ids'] for r in prev],[])+ws
        assert len(set(allw+(priv/'cola-223.txt').read_text().split()))==713
    for folder in [D]+([priv] if priv else []):
        for line in (folder/'SHA256SUMS').read_text().splitlines():
            h,name=line.split('  ');assert sha((folder/name).read_bytes())==h
if __name__=='__main__':
    comprobar(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
    print('OK · 99 retenidas, 1 reserva de identidad, 90 sin consulta, 0 decisiones')
