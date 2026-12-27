"""Cotejo offline con la raíz del árbol #407 y opcionalmente la custodia privada."""
import csv,hashlib,json,re,sys
from pathlib import Path
from collections import Counter
D=Path(__file__).resolve().parent
BASE='8a750b10946e8b1dd3d6d0451fa25c44fb12d4de'
CAMPOS='id,doi,title,publication_date,publication_date_precision,abstract_inverted_index'
RES={28,32,49,65,68,73,77,90,91,123,126,132,133,134,136,137,160}
def sha(b):return hashlib.sha256(b).hexdigest()
def tabla(p):
    with p.open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def lineas(p):return list(map(json.loads,p.read_bytes().splitlines()))
def consulta(ids):
    return ('GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(ids)+'&per_page=100&page=1&corpus=core&select='+CAMPOS).encode()
def cotejar(m,priv=None):
    if not __debug__:raise RuntimeError('Ejecutar sin -O')
    ws=(D/'cola-490-W.txt').read_bytes()
    assert sha(ws)=='a1f86d9e071674fd177412ef43581cced93a72c2b72615c821e08ba2235b3aca'
    W=ws.decode().splitlines()
    assert len(W)==len(set(W))==490
    historia=json.loads((D/'historia.json').read_bytes())
    assert historia['base']==BASE and not historia['reservas'] and len(historia['blobs'])==211
    assert sha((m/'proyeccion.jsonl').read_bytes())=='5b3d4e8c18d48e46c80c7347a5612c12cd8822493c4d7aa539f2273f6c948230'
    z={r['W']:r for r in tabla(m/'cotejo.csv')}
    for f in ['reserva-70.txt','no-devueltas-core.txt','no-ejecutadas-71-95.txt','previos-censo-206.txt']:
        assert not set(W)&set((m/f).read_text().split())
    pre={o['id'].split('/')[-1]:(l['lote'],j,o) for l in lineas(m/'proyeccion.jsonl') for j,o in enumerate(l['results'])}
    if priv:
        assert sha((priv/'cola-490.csv').read_bytes())=='fe69adf5faf9b65fe733e9143b0e348702169a65ac7d3de62b4ae154d14bc5b5'
        a=tabla(priv/'cola-490.csv')
        assert [r['W'] for r in a]==W
        b=(priv/'cola-223.txt').read_bytes()
        assert sha(b)=='0c1cf903f0b3e1203fe4ee2cdb1e148cf47c390944d6d1263bfd46a27ef4fa81'
        assert len(set(b.decode().split())|set(W))==713
        assert sorted(p.name for p in priv.glob('*.json'))==['1.json','2.json']
    recibos=lineas(D/'recibos.jsonl')
    assert len(recibos)==3
    q=json.loads((D/'capacidad.json').read_bytes())
    assert q['autenticada'] and q['http']==200 and q['daily_budget_usd']==1 and q['daily_remaining_usd']>=.0005 and q['lista_usd']==.0001
    raw={}
    for j,t in enumerate(recibos,1):
        ids=W[(j-1)*100:j*100]
        assert t['lote']==j and t['ids']==ids and t['http']==200 and t['X-RateLimit-Cost-USD']=='0.0001'
        assert sha(consulta(ids))==t['sha256_peticion']
        if priv:assert (priv/f'{j}.request').read_bytes()==consulta(ids)
        if j==3:
            assert t['estado']=='PRIVACIDAD' and 'n' not in t
            continue
        assert (t['estado'],t['n'],t['n_alias'])==('TERMINAL',100,0)
        if priv:
            b=(priv/f'{j}.json').read_bytes()
            assert sha(b)==t['sha256_original'] and len(b)==t['bytes_original']
            data=json.loads(b);meta=data['meta']
            assert meta['page']==1 and meta['count']==meta['per_page']==len(data['results'])==100 and not meta.get('next_cursor') and not meta.get('merged_ids')
            assert {o['id'].split('/')[-1] for o in data['results']}==set(ids)
            for k,o in enumerate(data['results']):
                w=o['id'].split('/')[-1]
                assert set(o)==set(CAMPOS.split(','))
                assert all(o[key]==pre[w][2][key] for key in o if key!='abstract_inverted_index')
                raw[w]=(k,o['abstract_inverted_index'])
    filas=tabla(D/'criba.csv')
    assert [r['W'] for r in filas]==W
    for n,r in enumerate(filas,1):
        w=r['W'];l,k,o=pre[w];y=z[w]
        assert int(r['orden'])==n and int(r['lote'])==(n-1)//100+1
        assert 1<=l<=69 and o['doi']=='https://doi.org/'+y['doi'] and y['doi']
        assert o['publication_date']==y['fecha']<='2026-12-12' and o['publication_date_precision']==y['precision']
        assert y['estado']=='EXACTA' and y['cruce']=='SIN_CRUCE_LOCAL' and y['prioridad']==r['grupo']
        assert not any(y[key] for key in ['cohorte','piloto','pendientes','otras_W_mismo_DOI','alias','alertas','claves_DOI','claves_titulo'])
        if priv:
            ref=a[n-1]
            assert int(ref['indice_resultado'])==k and int(ref['linea_proyeccion'])==l and ref['doi']==y['doi'] and ref['fecha']==y['fecha'] and ref['precision']==y['precision'] and ref['bandera_reserva_sensible']=='NO'
        if n>200:
            assert r['estado']==('RETENIDO' if n<=300 else 'SIN_CONSULTA') and not r['indice'] and not r['huella']
        else:
            assert r['estado'] in ('NULO','RESERVA','COTEJADO')
            assert (n in RES)==(r['estado']=='RESERVA')
            if priv:
                k,x=raw[w]
                assert str(k)==r['indice']
                assert sha(json.dumps(x,ensure_ascii=False,sort_keys=True).encode())==r['huella']
                assert (x is None)==(r['estado']=='NULO')
                if x is not None:
                    pos=[i for indices in x.values() for i in indices]
                    assert pos and sorted(pos)==list(range(len(pos)))
        assert r['decision']=='NINGUNA'
        if r['estado']=='COTEJADO':assert r['nota'] and r['prioridad'] in ('A','B','C')
        else:assert not r['nota'] and not r['prioridad']
    assert Counter(r['estado'] for r in filas)==dict(NULO=108,RESERVA=17,COTEJADO=75,RETENIDO=100,SIN_CONSULTA=190)
    assert Counter(r['prioridad'] for r in filas)=={'':415,'A':18,'B':47,'C':10}
    for line in (D/'SHA256SUMS').read_text().splitlines():
        h,f=line.split('  ');assert sha((D/f).read_bytes())==h
if __name__=='__main__':
    m=Path(sys.argv[1])/'registro-investigacion/replicacion/fase-1-roles/e05-metadatos-salientes-69-terminales-20261227'
    cotejar(m,Path(sys.argv[2]) if len(sys.argv)>2 else None)
    print('OK · 490 W, 200 exactas, 92 índices, 108 nulos, 100 retenidas, 190 sin consulta')
