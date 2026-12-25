#!/usr/bin/env python3
"""Verificación offline de cuatro registros externos y dos gestiones históricas."""
import argparse,csv,hashlib,io,json,zipfile
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));a.add_argument('--raw-privado',type=Path);a=a.parse_args();r=a.raiz
d=r/'registro-investigacion/replicacion/fase-1-roles/frontera4e-admin213-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def norm(v):
    v=(v or '').strip().casefold()
    for p in ('https://openalex.org/','http://openalex.org/','https://doi.org/','http://doi.org/'):
        if v.startswith(p):return v[len(p):]
    return v
def anchor(n):
    x=m['anchors'][n];b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],n;return rows(b)
p=(r/'registro-investigacion/piloto.csv').read_bytes();s=(r/'02-bibliografia/fuentes.csv').read_bytes()
old=b''.join(p.splitlines(keepends=True)[:-1]);assert blob(old)==m['oldPilot'] and blob(s)==m['sources']
pr=rows(p);assert len(pr)==650 and len(rows(s))==241 and len({x['id'] for x in pr})==650
assert Counter(x['etapa2'] or x['etapa1'] for x in pr)==Counter(I=148,E1=473,E2=13,D=3,A=13)
rec=m['metadata']['records'];assert len(rec)==4 and len({x['w'] for x in rec})==4 and all(x['exact_doi'] for x in rec)
assert Counter(x['decision'] for x in rec)==Counter(E1=1,P=3) and sum(x['abstract_present'] for x in rec)==sum(x['substantive'] for x in rec)==2
assert pr[-1]['id']==next(x['w'] for x in rec if x['decision']=='E1') and pr[-1]['etapa1']=='E1' and not pr[-1]['etapa2']
oldf={x['w']:x for x in anchor('frontier')};front={x['w']:x for x in rows((d/'frontera-62-actualizada.csv').read_bytes())}
assert len(oldf)==len(front)==62 and set(oldf)==set(front)
assert Counter(x['estado_cientifico'] for x in front.values())==Counter(E1=20,P=42)
assert Counter(x['estado_documental'] for x in front.values() if x['estado_cientifico']=='P')==Counter(GESTION_TERMINAL_SIN_TEXTO_O_EDICION=14,RESUMEN_EXACTO_REVISADO_O_AUSENTE=16,COTEJO_TEXTUAL_P=1,SIN_ADJUDICAR=11)
for x in rec:
    assert oldf[x['w']]['estado_documental']=='SIN_ADJUDICAR' and norm(oldf[x['w']]['doi'])==norm(x['doi'])
    assert front[x['w']]['estado_cientifico']==x['decision'] and front[x['w']]['motivo']==x['analysis']
assert all(front[k]==v for k,v in oldf.items() if k not in {x['w'] for x in rec})
saldo=anchor('saldo');inv=anchor('inventory');adj=anchor('adjudicacion');assert len(saldo)==1749 and len(inv)==1969 and len(adj)==1708
hist={norm(x['identidad']) for x in saldo}
idx={norm(x['id']) for x in rows(old)}
for x in inv:
    for k in ('identidad','id_openalex','doi'):idx.add(norm(x[k]))
for x in adj:
    for k in ('identidad','id_openalex_solicitado','id_openalex_respuesta','doi_esperado','doi_respuesta_primario'):idx.add(norm(x.get(k)))
for x in rec:assert norm(x['w']) not in hist|idx and norm(x['doi']) not in idx
adm=anchor('admin');newadm=rows((d/'cierres-administrativos-213.csv').read_bytes());assert len(adm)==211 and len(newadm)==213 and newadm[:211]==adm
A={x['id']:x for x in m['administrative']};assert set(A)=={x['identidad'] for x in newadm[-2:]} and all(x['estado_cientifico']=='P' for x in newadm[-2:])
assert all(next(y for y in saldo if y['identidad']==x['id'])['categoria_documental']==x['category'] for x in A.values())
new=rows((d/'saldo-historico-1749.csv').read_bytes());assert len(new)==1749 and new==[dict(x,categoria_documental='ADMIN') if x['identidad'] in A else x for x in saldo] and Counter(x['categoria_documental'] for x in new)==Counter(m['balance'])
if a.raw_privado:
    b=a.raw_privado.read_bytes();assert len(b)==m['archive']['bytes'] and sha(b)==m['archive']['sha256']
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        raw=z.read('exact.json');assert len(raw)==m['metadata']['bytes'] and sha(raw)==m['metadata']['raw_sha256']
        rr=json.loads(raw)['results'];assert len(rr)==4
        for x in rec:
            t=rr[x['ordinal0']];assert norm(t['id'])==norm(x['w']) and norm(t['doi'])==norm(x['doi'])
            v=t.get('abstract_inverted_index');assert (v is not None)==x['abstract_present']
            if v is not None:assert sha(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==x['abstract_index_sha256']
print('OK: 1 E1 externa, 3 P; ADMIN213, 1749 históricas pendientes; 650/241 filas.')
