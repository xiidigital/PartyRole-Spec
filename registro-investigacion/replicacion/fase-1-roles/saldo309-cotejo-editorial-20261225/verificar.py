#!/usr/bin/env python3
"""Verificación offline de cinco gestiones documentales, sin alterar decisiones."""
import argparse,csv,hashlib,json,io
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));a.add_argument('--pdf-privado',type=Path);a=a.parse_args()
r=a.raiz;d=r/'registro-investigacion/replicacion/fase-1-roles/saldo309-cotejo-editorial-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def anch(k):
 x=m['anchors'][k];b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],k;return b
old_admin=anch('admin');old_saldo=rows(anch('saldo'));old=rows(old_admin)
pilot=rows(anch('pilot'));sources=rows(anch('sources'));adj=rows(anch('adjudicacion'))
assert len(pilot)==650 and len(sources)==241 and len(adj)==1708
assert Counter(x['etapa2'] or x['etapa1'] for x in pilot)==Counter(m['global_counts'])
new_admin=(d/'cierres-administrativos-309.csv').read_bytes();assert new_admin.startswith(old_admin)
new=rows(new_admin);assert len(old)==304 and len(new)==309 and old==new[:304]
ids={x['id']:x for x in m['admin']};assert len(ids)==5 and len({x['identidad'] for x in new})==309
assert set(ids)=={x['identidad'] for x in new[-5:]} and all(x['estado_cientifico']=='P' for x in new[-5:])
idx={x['identidad']:x for x in adj}
for e in new[-5:]:
 x=ids[e['identidad']];v=idx[e['identidad']]
 assert e['w']==x['w']==v['id_openalex_respuesta'] and e['doi']==x['doi']==v['doi_respuesta_primario']
 assert e['tipo_limite']==x['limit'] and v['doi_match_kind']=='PRIMARY_EXACT'
s={x['identidad']:x for x in old_saldo}
assert all(s[k]['categoria_documental']==v['old_category'] for k,v in ids.items())
saldo=rows((d/'saldo-historico-1749.csv').read_bytes())
assert len(saldo)==len(old_saldo)==1749 and saldo==[dict(x,categoria_documental='ADMIN') if x['identidad'] in ids else x for x in old_saldo]
assert Counter(x['categoria_documental'] for x in saldo)==Counter(m['balance'])
assert m['universo']-m['historicas_definitivas']==len(saldo)==m['pendientes']
for v in [m['cotejo_p'],m['mismatch']]:
 assert v['id'] in s and v['id'] not in ids and v['decision']=='P' and idx[v['id']]['id_openalex_respuesta']==v['w'] and idx[v['id']]['doi_respuesta_primario']==v['doi']
assert m['cotejo_p']['second_reader']=='PENDIENTE'
if a.pdf_privado:
 b=a.pdf_privado.read_bytes();assert b.startswith(b'%PDF') and len(b)==m['cotejo_p']['bytes'] and hashlib.sha256(b).hexdigest()==m['cotejo_p']['sha256']
print('OK: 5 gestiones, ADMIN309, 1749 pendientes; piloto/fuentes intactos.')
