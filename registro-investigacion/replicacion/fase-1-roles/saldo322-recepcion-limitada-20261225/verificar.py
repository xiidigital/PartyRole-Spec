#!/usr/bin/env python3
"""Comprueba conciliación administrativa y recepción incompleta, sin red."""
import argparse,hashlib,io,csv,json
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));a.add_argument('--respuesta-privada',type=Path);a=a.parse_args()
r=a.raiz;d=r/'registro-investigacion/replicacion/fase-1-roles/saldo322-recepcion-limitada-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def anchor(k):
 v=m['anchors'][k];b=(r/v['path']).read_bytes();assert blob(b)==v['sha'],k;return b
p=rows(anchor('pilot'));s=rows(anchor('sources'));assert len(p)==650 and len(s)==241 and Counter(x['etapa2'] or x['etapa1'] for x in p)==Counter(m['global_counts'])
adj={x['identidad']:x for x in rows(anchor('adjudicacion'))};assert len(adj)==1708
old=rows(anchor('saldo'));idx={x['identidad']:x for x in old};ad=anchor('admin');old_ad=rows(ad);new_ad=(d/'cierres-administrativos-322.csv').read_bytes();assert new_ad.startswith(ad)
new=rows(new_ad);assert len(old_ad)==309 and len(new)==322 and old_ad==new[:309];ids=set(m['admin_ids']);assert len(ids)==13 and ids=={x['identidad'] for x in new[-13:]}
assert len({x['identidad'] for x in new})==322
for x in new[-13:]:
 k=x['identidad'];z=adj[k];assert idx[k]['categoria_documental']=='NO_ASIGNABLE' and x['estado_cientifico']=='P' and x['tipo_limite']=='HERRAMIENTA_NO_ACCEDE'
 assert z['doi_match_kind']=='PRIMARY_EXACT' and x['doi']==z['doi_respuesta_primario'] and x['w']==z['id_openalex_respuesta']
 assert not any(y['doi']==x['doi'] for y in old_ad)
new_s=rows((d/'saldo-historico-1749.csv').read_bytes());assert len(new_s)==len(old)==1749 and new_s==[dict(x,categoria_documental='ADMIN') if x['identidad'] in ids else x for x in old] and Counter(x['categoria_documental'] for x in new_s)==Counter(m['balance'])
assert m['universo']-m['historicas_definitivas']==len(new_s)==m['pendientes']
rec=m['metadata']['receipts'];assert len(rec)==32 and len({x['id'] for x in rec})==len({x['doi'] for x in rec})==32
assert [x['http'] for x in rec[:2]]==[200,429] and rec[0]['resultado']=='DOI_EXACTO_SIN_ABSTRACT' and rec[1]['resultado']=='HTTP429_SIN_CUERPO' and rec[1]['bytes']==0
assert all(x['http'] is None and x['sha256'] is None and x['bytes'] is None and x['resultado']=='NO_CONSULTADO' for x in rec[2:])
assert set(m['metadata']['unattempted_other_route_admin'])=={x['id'] for x in rec[2:] if x['id'] in ids} and not any(x['id'] in ids for x in rec[:2])
assert all(idx[x['id']]['categoria_documental']=='NO_ASIGNABLE' and adj[x['id']]['doi_esperado']==x['doi'] and adj[x['id']]['estado_respuesta']=='MATCHED_NO_ABSTRACT' for x in rec)
assert all(v['state']=='P' and set(v['ids'])<=ids for v in m['duplicates'])
assert all(any(y['w']==adj[k]['id_openalex_respuesta'] and y['doi']!=adj[k]['doi_respuesta_primario'] for y in old_ad) for k in m['shared_w_versions'])
if a.respuesta_privada:
 b=a.respuesta_privada.read_bytes();assert len(b)==rec[0]['bytes'] and hashlib.sha256(b).hexdigest()==rec[0]['sha256']
 z=json.loads(b)['message'];assert z['DOI'].lower()==rec[0]['doi'].lower() and not z.get('abstract')
print('OK: ADMIN322; 2 Crossref (200,429); 30 no consultados; 1749 pendientes y piloto/fuentes intactos.')
