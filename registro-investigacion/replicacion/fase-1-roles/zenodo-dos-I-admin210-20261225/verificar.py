#!/usr/bin/env python3
"""Verificación offline de dos versiones, inclusión parcial y partición histórica."""
import argparse,csv,hashlib,io,json,re
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument('--raiz',type=Path,default=Path('.'));r=a.parse_args().raiz
d=r/'registro-investigacion/replicacion/fase-1-roles/zenodo-dos-I-admin210-20261225';m=json.loads((d/'matriz.json').read_text())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def anchor(x):
    b=(r/x['path']).read_bytes();assert blob(b)==x['sha'],x['path'];return rows(b)
p=(r/'registro-investigacion/piloto.csv').read_bytes();f=(r/'02-bibliografia/fuentes.csv').read_bytes()
oldp=b''.join(p.splitlines(keepends=True)[:-2]);assert blob(oldp)==m['oldPilot']
oldf=f
for x in m['sourcePreviousLines']:
    pattern=rb'^'+x['src'].encode()+rb',[^\r\n]+(?:\r?\n)'
    oldf,n=re.subn(pattern,lambda _:x['line'].encode(),oldf,flags=re.M);assert n==1
assert blob(oldf)==m['oldSources']
pr=rows(p);fr=rows(f);assert len(pr)==649 and len(fr)==241 and len({x['id'] for x in pr})==649 and len({x['id'] for x in fr})==241
assert Counter(x['etapa2'] or x['etapa1'] for x in pr)==Counter(I=148,E1=472,E2=13,D=3,A=13)
srcs={x['id']:x for x in fr};prevsrc={x['id']:x for x in rows(oldf)}
assert set(srcs)==set(prevsrc) and all(srcs[k]==v for k,v in prevsrc.items() if k not in {'SRC-0176','SRC-0177'})
inv=anchor(m['prior']['inventory']);adj=anchor(m['prior']['adjudicacion']);assert len(inv)==1969 and len(adj)==1708
md=(r/m['versionMetadata']['path']).read_bytes();assert blob(md)==m['versionMetadata']['sha'];v=json.loads(md)
for x in m['selected']:
    a=inv[x['inventory_row']-2];b=adj[x['adjud_row']-2]
    assert a['identidad']==b['identidad']==x['id'] and a['id_openalex']==b['id_openalex_respuesta']==x['w'] and a['doi']==b['doi_respuesta_primario']==x['concept']
    vv=next(y for y in v['registros'] if y['doi_version']==x['version'])
    assert vv['doi_discovery']==x['concept'] and any(y['relationType']=='IsVersionOf' and y['relatedIdentifier']==x['concept'] for y in vv['related_identifiers'])
    assert vv['zenodo_license']['id']=='cc-by-4.0'
    original=next(y for y in v['archivos'] if y['path']==x['file']);assert original['doi_version']==x['version'] and original['sha256']==x['sha256'] and original['publicada_cc_by_4_0']
    raw=(r/x['file']).read_bytes();assert len(raw)==x['bytes'] and sha(raw)==x['sha256'] and blob(raw)==x['blob']
    q=next(y for y in pr[-2:] if y['id']==x['id']);assert q['etapa1']=='P' and q['etapa2']=='I' and not q['duplicado_de']
    assert srcs[x['src']]['doi']==prevsrc[x['src']]['doi']==x['version'] and srcs[x['src']]['status']=='Incluida etapa 2' and prevsrc[x['src']]['status']=='Contraste dirigido'
oldadmin=anchor(m['prior']['admin']);newadmin=rows((d/'cierres-administrativos-210.csv').read_bytes())
assert len(oldadmin)==206 and len(newadmin)==210 and oldadmin==newadmin[:206]
assert {x['identidad'] for x in newadmin[-4:]}=={x['id'] for x in m['administrative']} and all(x['estado_cientifico']=='P' for x in newadmin[-4:])
saldo=anchor(m['prior']['saldo']);new=rows((d/'saldo-historico-1749.csv').read_bytes())
assert len(saldo)==1751 and len(new)==1749
I={x['id'] for x in m['selected']};A={x['id'] for x in m['administrative']}
expected=[dict(x, categoria_documental='ADMIN') if x['identidad'] in A else x for x in saldo if x['identidad'] not in I]
assert [x for x in saldo if x['identidad'] in I|A and x['categoria_documental']!='MATRIZ']==[]
assert new==expected
assert Counter(x['categoria_documental'] for x in new)==Counter(m['balance'])
assert len(anchor(m['prior']['frontier']))==62
print('OK: 2 I históricas, 4 gestiones terminales administrativas, 1749 históricas pendientes; 649/241 filas.')
