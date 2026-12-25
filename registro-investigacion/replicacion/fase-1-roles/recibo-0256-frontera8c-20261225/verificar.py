#!/usr/bin/env python3
"""Verifica recibo propio, cruce exacto y delta externo; sin red."""
import argparse,csv,hashlib,io,json,zipfile
from collections import Counter
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--raiz',type=Path,default=Path('.'));ap.add_argument('--raw-privado',type=Path);a=ap.parse_args();r=a.raiz
d=r/'registro-investigacion/replicacion/fase-1-roles/recibo-0256-frontera8c-20261225'
m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def norm(v):
    v=(v or '').strip().casefold()
    for p in ('https://openalex.org/','http://openalex.org/','https://doi.org/','http://doi.org/'):
        if v.startswith(p):return v[len(p):]
    return v
def anchor(name):
    x=m['anchors'][name];b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],name;return rows(b)
p=(r/'registro-investigacion/piloto.csv').read_bytes();f=(r/'02-bibliografia/fuentes.csv').read_bytes()
old=b''.join(p.splitlines(keepends=True)[:-2]);assert blob(old)==m['oldPilot'] and blob(f)==m['sources']
pr=rows(p);assert len(pr)==643 and len(rows(f))==241
assert len({x['id'] for x in pr})==len(pr)
assert Counter(x['etapa2'] or x['etapa1'] for x in pr)==Counter(I=146,E1=468,E2=13,D=3,A=13)
rec=m['metadata']['records'];assert len(rec)==8 and len({x['w'] for x in rec})==8 and all(x['exact_doi'] for x in rec)
assert Counter(x['decision'] for x in rec)==Counter(E1=2,P=6)
assert sum(x['abstract_present'] for x in rec)==6 and sum(x['substantive'] for x in rec)==5
assert {x['id'] for x in pr[-2:]}=={x['w'] for x in rec if x['decision']=='E1'}
assert all(x['etapa1']=='E1' and not x['etapa2'] for x in pr[-2:])
oldf={x['w']:x for x in anchor('frontier')};front={x['w']:x for x in rows((d/'frontera-62-actualizada.csv').read_bytes())}
assert len(oldf)==61 and len(front)==62 and set(front)-set(oldf)=={'W7248788820'}
assert Counter(x['estado_cientifico'] for x in front.values())==Counter(E1=15,P=47)
assert Counter(x['estado_documental'] for x in front.values() if x['estado_cientifico']=='P')==Counter(GESTION_TERMINAL_SIN_TEXTO_O_EDICION=11,RESUMEN_EXACTO_REVISADO_O_AUSENTE=15,COTEJO_TEXTUAL_P=1,SIN_ADJUDICAR=20)
for x in rec:
    assert oldf[x['w']]['estado_documental']=='SIN_ADJUDICAR' and norm(oldf[x['w']]['doi'])==norm(x['doi'])
    assert front[x['w']]['estado_cientifico']==x['decision'] and front[x['w']]['motivo']==x['analysis']
assert all(front[k]==v for k,v in oldf.items() if k not in {x['w'] for x in rec})
saldo=anchor('saldo');inv=anchor('inventory');adj=anchor('adjudicacion');assert len(saldo)==1751 and len(inv)==1969 and len(adj)==1708
pid={norm(x['id']):x for x in rows(old)}
hist={norm(x['identidad']) for x in saldo}
idx=set()
for x in inv:
    for k in ('identidad','id_openalex','doi'):idx.add(norm(x[k]))
for x in adj:
    for k in ('identidad','id_openalex_solicitado','id_openalex_respuesta','doi_esperado','doi_respuesta_primario'):idx.add(norm(x.get(k)))
for x in rec:assert norm(x['w']) not in hist|idx|set(pid) and norm(x['doi']) not in idx
meta=(d/'W7239627625-metadata.json').read_bytes();page=(d/'W7239627625-p1.json').read_bytes()
assert sha(meta)==m['receipt']['metadata_sha256'] and sha(page)==m['receipt']['page_sha256'];mm=json.loads(meta);pg=json.loads(page)
assert mm['metadata']['id']=='https://openalex.org/W7239627625' and not mm['metadata']['doi'] and mm['http_status']==200 and pg['http_status']==200
assert pg['declared_total']==pg['returned_rows']==len(pg['results'])==2 and not pg['has_more'] and pg['filter']=='cites:W7239627625,to_publication_date:2026-12-12'
out={norm(w) for w in mm['metadata']['referenced_works']};assert len(out)==mm['metadata']['referenced_works_count']==20
assert out&set(pid)=={'w4200230695'} and not out&hist and not out&idx
assert pid['w4200230695']['etapa2']==pid['w7239473325']['etapa2']=='I'
assert [x['citing_openalex_id'] for x in pg['results']]==['W7239473325','W7248788820']
new=pg['results'][1];assert norm(new['citing_openalex_id']) not in hist|idx|set(pid) and norm(new['doi']) not in idx
assert all(norm(x['doi'])!=norm(new['doi']) for x in rows(f))
assert front['W7248788820']['estado_cientifico']=='P'
if a.raw_privado:
    b=a.raw_privado.read_bytes();assert len(b)==m['archive']['bytes'] and sha(b)==m['archive']['sha256']
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        raw=z.read('exact.json');assert len(raw)==m['metadata']['bytes'] and sha(raw)==m['metadata']['raw_sha256']
        rr=json.loads(raw)['results'];assert len(rr)==8
        for x in rec:
            t=rr[x['ordinal0']];assert norm(t['id'])==norm(x['w']) and norm(t['doi'])==norm(x['doi'])
            v=t.get('abstract_inverted_index');assert (v is not None)==x['abstract_present']
            if v is not None:assert sha(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode())==x['abstract_index_sha256']
print('OK: 2 E1 externas, 6 P; recibo W 145/146; 1751 históricas pendientes; 643/241 filas.')
