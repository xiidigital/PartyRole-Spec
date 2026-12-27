"""Comprobación local del último lote R4. No hace peticiones."""
import json,sys,re
from pathlib import Path
from collections import Counter
import control
from control import sha,tabla
D=control.D
RES={406,409,416,417,419,423,431,438,443,447,450,451,461,463,472,473,475,477,478,484}
ORDEN=[456,408,445,481,469,457,462,449,458]
def verificar(root,priv=None):
    control.D=D
    ids,idx=control.previo(root,priv)
    q=json.loads((D/'capacidad.json').read_bytes())
    assert q['autenticada'] and q['http']==200 and q['daily_budget_usd']==1 and q['lista_usd']==.0001 and q['daily_remaining_usd']>=.0001
    t=json.loads((D/'recibos.jsonl').read_bytes())
    assert t['ids']==ids and t['http']==200 and t['lote']==5 and t['n']==90 and t['n_alias']==0 and t['estado']=='TERMINAL'
    assert t['X-RateLimit-Cost-USD']=='0.0001'
    campos='id,doi,title,publication_date,publication_date_precision,abstract_inverted_index'
    req=('GET https://api.openalex.org/works?filter=ids.openalex:'+'|'.join(ids)+'&per_page=100&page=1&corpus=core&select='+campos).encode()
    assert sha(req)==t['sha256_peticion']
    if priv:
        assert (priv/'5.request').read_bytes()==req
        assert {p.name for p in priv.iterdir()}=={'5.json','5.request','previos.jsonl','lote4.jsonl','cola-223.txt','cola-490-W.txt','SHA256SUMS'}
        b=(priv/'5.json').read_bytes()
        assert sha(b)==t['sha256_original']=='7a9df32a183b7482dd639ce04d1abe4825de58c682f7d71fe162673d00f87e82' and len(b)==t['bytes_original']==147337
        data=json.loads(b);m=data['meta']
        assert m['page']==1 and m['per_page']==100 and m['count']==len(data['results'])==90
        assert not m.get('next_cursor') and not m.get('merged_ids') and not m.get('timed_out')
    rows=tabla(D/'criba.csv')
    assert [r['W'] for r in rows]==ids and sorted(int(r['indice']) for r in rows)==list(range(90))
    assert Counter(r['estado'] for r in rows)==dict(NULO=32,RESERVA=20,COTEJADO=38)
    assert Counter(r['prioridad'] for r in rows)=={'':52,'A':9,'B':22,'C':7}
    for n,r in enumerate(rows,401):
        assert int(r['orden'])==n and r['decision']=='NINGUNA'
        assert (n in RES)==(r['estado']=='RESERVA')
        assert (n in ORDEN)==(r['prioridad']=='A')
        assert r['orden_original']==(str(ORDEN.index(n)+1) if n in ORDEN else '')
        assert (r['estado']=='COTEJADO')==bool(r['nota'])==bool(r['prioridad'])
        assert re.fullmatch('[a-f0-9]{64}',r['sha256_campo'])
        assert (r['estado']=='NULO')==(r['sha256_campo']==sha(b'null'))
        if priv:
            o=data['results'][int(r['indice'])]
            assert set(o)==set(campos.split(','))
            assert all(o[k]==idx[r['W']][k] for k in o if k!='abstract_inverted_index')
            a=o['abstract_inverted_index']
            assert sha(json.dumps(a,ensure_ascii=False,sort_keys=True).encode())==r['sha256_campo']
            if a is not None:
                posiciones=[j for l in a.values() for j in l]
                assert posiciones and sorted(posiciones)==list(range(len(posiciones)))
    for d in [D]+([priv] if priv else []):
        for line in (d/'SHA256SUMS').read_text().splitlines():
            h,p=line.split('  ');assert sha((d/p).read_bytes())==h
if __name__=='__main__':
    verificar(Path(sys.argv[1]),Path(sys.argv[2]) if len(sys.argv)>2 else None)
    print('OK · lote 5 · 90 exactas, 32 nulos, 20 reservas, 38 notas y 9 prioridades altas')
