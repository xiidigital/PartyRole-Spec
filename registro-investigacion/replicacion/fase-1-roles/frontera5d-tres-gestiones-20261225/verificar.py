#!/usr/bin/env python3
"""Validar delta de cinco identidades, tres gestiones y saldo conservado, sin red."""
import argparse,csv,hashlib,io,json,zipfile
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));a.add_argument('--raw-privado',type=Path);a=a.parse_args();r=a.raiz
d=r/'registro-investigacion/replicacion/fase-1-roles/frontera5d-tres-gestiones-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def norm(v):
    v=(v or '').strip().casefold()
    for p in ('https://openalex.org/','http://openalex.org/','https://doi.org/','http://doi.org/'):
        if v.startswith(p):return v[len(p):]
    return v
def anchor(x):
    b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],x['path'];return rows(b)
p=(r/'registro-investigacion/piloto.csv').read_bytes();s=(r/'02-bibliografia/fuentes.csv').read_bytes()
old=b''.join(p.splitlines(keepends=True)[:-4]);assert blob(old)==m['oldPilot'] and blob(s)==m['sources']
pr=rows(p);assert len(pr)==647 and len(rows(s))==241 and len({x['id'] for x in pr})==647
assert Counter(x['etapa2'] or x['etapa1'] for x in pr)==Counter(I=146,E1=472,E2=13,D=3,A=13)
rec=m['metadata']['records'];assert len(rec)==5 and len({x['w'] for x in rec})==5 and all(x['exact_doi'] for x in rec)
assert sum(x['abstract_present'] for x in rec)==sum(x['substantive'] for x in rec)==4
assert Counter(x['decision'] for x in rec)==Counter(E1=4,P=1)
assert {x['id'] for x in pr[-4:]}=={x['w'] for x in rec if x['decision']=='E1'} and all(x['etapa1']=='E1' and not x['etapa2'] for x in pr[-4:])
oldf={x['w']:x for x in anchor(m['oldFrontier'])};front={x['w']:x for x in rows((d/'frontera-62-actualizada.csv').read_bytes())}
assert len(oldf)==len(front)==62 and set(oldf)==set(front)
assert Counter(x['estado_cientifico'] for x in front.values())==Counter(E1=19,P=43)
c=Counter(x['estado_documental'] for x in front.values() if x['estado_cientifico']=='P')
assert c==Counter(GESTION_TERMINAL_SIN_TEXTO_O_EDICION=14,RESUMEN_EXACTO_REVISADO_O_AUSENTE=13,COTEJO_TEXTUAL_P=1,SIN_ADJUDICAR=15)
term=m['access_terminal'];assert len(term)==3 and len({x['w'] for x in term})==3
for x in rec:
    assert oldf[x['w']]['estado_documental']=='SIN_ADJUDICAR' and norm(oldf[x['w']]['doi'])==norm(x['doi'])
    assert front[x['w']]['estado_cientifico']==x['decision'] and front[x['w']]['motivo']==x['analysis']
for x in term:
    assert oldf[x['w']]['estado_cientifico']=='P' and oldf[x['w']]['estado_documental']=='RESUMEN_EXACTO_REVISADO_O_AUSENTE'
    assert front[x['w']]['estado_cientifico']=='P' and front[x['w']]['estado_documental']=='GESTION_TERMINAL_SIN_TEXTO_O_EDICION' and front[x['w']]['motivo']==x['reason']
assert all(front[k]==v for k,v in oldf.items() if k not in {x['w'] for x in rec+term})
saldo=anchor(m['anchors']['saldo']);inv=anchor(m['anchors']['inventory']);adj=anchor(m['anchors']['adjudicacion']);assert len(saldo)==1751 and len(inv)==1969 and len(adj)==1708
hist={norm(x['identidad']) for x in saldo}
idx={norm(x['id']) for x in rows(old)}
for x in inv:
    for k in ('identidad','id_openalex','doi'):idx.add(norm(x[k]))
for x in adj:
    for k in ('identidad','id_openalex_solicitado','id_openalex_respuesta','doi_esperado','doi_respuesta_primario'):idx.add(norm(x.get(k)))
for x in rec+term:
    assert norm(x['w']) not in hist|idx
    if x['doi']:assert norm(x['doi']) not in idx
if a.raw_privado:
    b=a.raw_privado.read_bytes();assert len(b)==m['archive']['bytes'] and sha(b)==m['archive']['sha256']
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        raw=z.read('exact.json');assert len(raw)==m['metadata']['bytes'] and sha(raw)==m['metadata']['raw_sha256']
        rr=json.loads(raw)['results'];assert len(rr)==5
        for x in rec:
            t=rr[x['ordinal0']];assert norm(t['id'])==norm(x['w']) and norm(t['doi'])==norm(x['doi'])
            v=t.get('abstract_inverted_index');assert (v is not None)==x['abstract_present']
            if v is not None:assert sha(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==x['abstract_index_sha256']
print('OK: 4 E1 externas/1 P, 3 gestiones terminales externas; 1751 históricas pendientes; 647/241 filas.')
