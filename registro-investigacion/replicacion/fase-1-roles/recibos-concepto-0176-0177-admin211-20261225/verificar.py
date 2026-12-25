#!/usr/bin/env python3
"""Verificar dos recibos propios por W de concepto y conciliación documental, sin red."""
import argparse,csv,hashlib,io,json
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));r=a.parse_args().raiz
d=r/'registro-investigacion/replicacion/fase-1-roles/recibos-concepto-0176-0177-admin211-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def anchor(x):
    b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],x['path'];return rows(b)
p=(r/'registro-investigacion/piloto.csv').read_bytes();f=(r/'02-bibliografia/fuentes.csv').read_bytes()
assert blob(p)==m['pilot'] and blob(f)==m['sources']
pr=rows(p);fr=rows(f);assert len(pr)==649 and len(fr)==241
assert Counter(x['etapa2'] or x['etapa1'] for x in pr)==Counter(I=148,E1=472,E2=13,D=3,A=13)
for x in m['files']:assert sha((d/x['name']).read_bytes())==x['sha256']
out=set()
for x in m['receipts']:
    mm=json.loads((d/(x['W']+'-metadata.json')).read_text());pg=json.loads((d/(x['W']+'-p1.json')).read_text())
    assert mm['http_status']==pg['http_status']==200 and mm['pilot_id']==pg['pilot_id']==x['src']
    assert mm['metadata']['id']=='https://openalex.org/'+x['W'] and mm['metadata']['doi']=='https://doi.org/'+x['concept']
    assert x['concept']!=x['version'] and next(y for y in fr if y['id']==x['src'])['doi']==x['version']
    assert next(y for y in pr if y['id']==x['historical'])['etapa2']=='I'
    assert pg['filter']=='cites:'+x['W']+',to_publication_date:2026-12-12' and pg['declared_total']==pg['returned_rows']==x['incoming']==0 and pg['results']==[] and not pg['has_more']
    o={y.rsplit('/',1)[-1] for y in mm['metadata']['referenced_works']};assert len(o)==mm['metadata']['referenced_works_count']==x['outgoing_index'];out|=o
assert len(out)==15 and not out&{x['id'] for x in pr}
inv=anchor(m['anchors']['inventory']);adj=anchor(m['anchors']['adjudicacion']);assert len(inv)==1969 and len(adj)==1708
x=m['outgoing_match'];assert {y['id_openalex_respuesta'] for y in adj if y['id_openalex_respuesta'] in out}=={x['w']}
b=adj[x['adjud_row']-2];a=inv[x['inventory_row']-2];assert a['identidad']==b['identidad']==x['identity'] and b['id_openalex_respuesta']==x['w'] and a['doi']==b['doi_respuesta_primario']==x['doi']
assert not out&{y['identidad'] for y in inv} and not out&{y['id_openalex'] for y in inv}
oldadmin=anchor(m['anchors']['admin']);newadmin=rows((d/'cierres-administrativos-211.csv').read_bytes());assert len(oldadmin)==210 and len(newadmin)==211 and newadmin[:210]==oldadmin
x=m['admin'];a=inv[x['inventory_row']-2];assert a['identidad']==x['id'] and a['doi']==x['doi'] and a['tipo_impedimento']==x['prior']
assert newadmin[-1]['identidad']==x['id'] and newadmin[-1]['estado_cientifico']=='P'
saldo=anchor(m['anchors']['saldo']);new=rows((d/'saldo-historico-1749.csv').read_bytes())
assert len(saldo)==len(new)==1749 and next(y for y in saldo if y['identidad']==m['outgoing_match']['identity'])['categoria_documental']=='MATRIZ'
assert next(y for y in saldo if y['identidad']==x['id'])['categoria_documental']=='OTRAS'
assert [dict(y,categoria_documental='ADMIN') if y['identidad']==x['id'] else y for y in saldo]==new
assert Counter(y['categoria_documental'] for y in new)==Counter(m['balance'])
assert len(anchor(m['anchors']['frontier']))==62
print('OK: 2 W terminales 0/0, 147/148 recibos; ADMIN211, histórico 1749 intacto.')
