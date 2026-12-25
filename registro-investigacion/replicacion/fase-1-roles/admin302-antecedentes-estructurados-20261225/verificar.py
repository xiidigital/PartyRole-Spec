#!/usr/bin/env python3
"""Conciliar gestiones históricas documentales, sin red ni adjudicación científica."""
import argparse,csv,hashlib,io,json
from collections import Counter,defaultdict
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));r=a.parse_args().raiz
d=r/'registro-investigacion/replicacion/fase-1-roles/admin302-antecedentes-estructurados-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def norm(v):return (v or '').strip().casefold().removeprefix('https://doi.org/').removeprefix('https://openalex.org/')
def anchor(x):
    b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],x['path'];return rows(b)
p=(r/'registro-investigacion/piloto.csv').read_bytes();f=(r/'02-bibliografia/fuentes.csv').read_bytes()
assert blob(p)==m['pilot'] and blob(f)==m['sources']
pr=rows(p);fr=rows(f);assert len(pr)==650 and len(fr)==241
assert Counter(x['etapa2'] or x['etapa1'] for x in pr)==Counter(I=148,E1=473,E2=13,D=3,A=13)
old=anchor(m['prior']['saldo']);oldadm=anchor(m['prior']['admin']);assert len(old)==1749 and len(oldadm)==213
idx={x['identidad']:x for x in old};oldids={x['identidad'] for x in oldadm}
rec=m['records'];assert len(rec)==89 and len({x['identidad'] for x in rec})==89 and not {x['identidad'] for x in rec}&oldids
assert all(idx[x['identidad']]['categoria_documental']=='MATRIZ' and x['categoria_original']=='MATRIZ' and x['estado_cientifico']=='P' for x in rec)
assert Counter(x['tipo_limite'] for x in rec)==Counter(m['delta']['counts'])
assert 'SRC-S-0851' not in {x['identidad'] for x in rec}
dois=[norm(x['doi']) for x in rec if x['doi']];assert len(dois)==len(set(dois)) and not set(dois)&{norm(x['doi']) for x in oldadm if x['doi']}
ws=defaultdict(set)
for x in rec:
    if x['w']:ws[x['w']].add(x['identidad'])
assert {k:v for k,v in ws.items() if len(v)>1}=={'W4402610959':{'SRC-S-0012','SRC-S-0013'}}
assert not set(ws)&{x['w'] for x in oldadm if x['w']}
cache={}
for path,x in m['anchors'].items():
    b=(r/path).read_bytes();assert len(b)==x['bytes'] and sha(b)==x['sha256'] and blob(b)==x['blob'],path
    cache[path]=json.loads(b) if path.endswith('.json') else rows(b)
assert len(cache)==8
for x in rec:
    if not x['archivo']:continue
    loc=x['localizador'];i=loc['ordinal_json_0'] if 'ordinal_json_0' in loc else loc['fila_fisica_CSV']-2
    y=cache[x['archivo']][i];assert y['id']==x['identidad'] and norm(y.get('doi'))==norm(x['doi'])
    assert y.get('propuesta')=='P' or y.get('estado_propuesto')=='P_CONSERVADA'
    assert y.get('motivo')
newadm=rows((d/'cierres-administrativos-302.csv').read_bytes());assert len(newadm)==302 and oldadm==newadm[:213]
mapping={x['identidad']:x for x in rec};assert {x['identidad'] for x in newadm[-89:]}==set(mapping)
for y in newadm[-89:]:
    x=mapping[y['identidad']];assert y['w']==x['w'] and y['doi']==x['doi'] and y['tipo_limite']==x['tipo_limite'] and y['motivo']==x['motivo'] and y['estado_cientifico']=='P' and y['accion']==x['accion']
new=rows((d/'saldo-historico-1749.csv').read_bytes())
assert len(new)==1749 and new==[dict(x,categoria_documental='ADMIN') if x['identidad'] in mapping else x for x in old] and Counter(x['categoria_documental'] for x in new)==Counter(m['balance'])
inv=anchor(m['prior']['inventory']);adj=anchor(m['prior']['adjudicacion']);assert len(inv)==1969 and len(adj)==1708
assert any(x['identidad']=='W2987447877' and norm(x['doi_respuesta_primario'])=='10.57938/84f3eb4b-b71e-4b1d-a7e8-3d43ee74eb60' for x in adj)
assert len(anchor(m['prior']['frontier']))==62
print('OK: 89 gestiones documentales conciliadas, ADMIN302; 1749 pendientes científicas intactas.')
