"""Contraste offline de las colas fijadas en #409."""
from pathlib import Path
import json,hashlib,csv
D=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def tabla(p):
    with p.open(newline='',encoding='utf8') as f:return list(csv.DictReader(f))
def previo(root,priv=None):
    if not __debug__:raise RuntimeError('Ejecutar sin -O')
    f=root/'registro-investigacion/replicacion/fase-1-roles'
    d=f/'e05-cribado-salientes-8094-20261227'
    m=f/'e05-metadatos-salientes-69-terminales-20261227'
    n=f/'e05-metadatos-salientes-71-95-20261227'
    cola=(d/'R3-cola-W.txt').read_bytes()+(d/'R4-cola-W.txt').read_bytes()
    assert sha(cola)=='a1f86d9e071674fd177412ef43581cced93a72c2b72615c821e08ba2235b3aca'
    w=cola.decode().splitlines()
    a=(d/'R1R2-cola-W.txt').read_bytes()
    b=(d/'71-95-cola-W.txt').read_bytes()
    assert sha(a)=='0c1cf903f0b3e1203fe4ee2cdb1e148cf47c390944d6d1263bfd46a27ef4fa81'
    assert sha(b)=='5c76e6ce39c46b208f42b479c01d86e10fac40901aef4e98775d67c17b492400'
    assert len(a.splitlines())==223 and len(b.splitlines())==155
    assert len(set(w+a.decode().splitlines()+b.decode().splitlines()))==868
    ids=(D/'cola-90.txt').read_text().splitlines()
    assert ids==w[400:] and len(ids)==90 and w[327]=='W1986429088'
    ext=(n/'recibos.jsonl').read_bytes()
    assert sha(ext)=='44f2424342e6faf663b24e6f2c73df92097d9c3c43d367e4a0fcd2882f6626e0'
    padres={k for t in ext.splitlines() for k in json.loads(t)['ids']}
    assert len(padres)==2476 and not padres.intersection(ids) and set(b.decode().splitlines())<=padres
    if priv:
        r=(priv/'previos.jsonl').read_bytes()
        s=(priv/'lote4.jsonl').read_bytes()
        assert sha(r)=='1054016df1cdc73ce189d568753524e6aa936b25e25ee4b0abfee3745579e481'
        assert sha(s)=='aaef1eab3f2f40b0cdb6f4230f4c52cbdaebe5d0b422453cece70cbd40c2800a'
        prev=[json.loads(l) for l in r.splitlines()]+[json.loads(s)]
        assert [x['estado'] for x in prev]==['TERMINAL','TERMINAL','PRIVACIDAD','PRIVACIDAD']
        assert sum([x['ids'] for x in prev],[])==w[:327]+w[328:400]
        assert (priv/'cola-490-W.txt').read_bytes()==cola and (priv/'cola-223.txt').read_bytes()==a
    rows=tabla(d/'R4-cola-condicional.csv')[-90:]
    assert [r['W'] for r in rows]==ids
    proy=(m/'proyeccion.jsonl').read_bytes()
    assert sha(proy)=='5b3d4e8c18d48e46c80c7347a5612c12cd8822493c4d7aa539f2273f6c948230'
    lineas=proy.splitlines()
    idx={}
    for r in rows:
        k=r['W']
        o=json.loads(lineas[int(r['linea_proyeccion'])-1])['results'][int(r['indice_resultado'])]
        assert o['id']=='https://openalex.org/'+k and o['doi']=='https://doi.org/'+r['doi']
        assert o['publication_date']==r['fecha']<='2026-12-12' and o['publication_date_precision']==r['precision']
        assert r['bandera_reserva_sensible']=='NO' and r['decision_E05']=='NINGUNA'
        idx[k]=o
    return ids,idx
