#!/usr/bin/env python3
"""Cotejo documental P1, sin red, sin ejecución de producto."""
import csv, json, hashlib, collections, re
from pathlib import Path
from urllib.parse import urlparse, unquote

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
IDS={'SRC-0393','SRC-0394','SRC-0395','SRC-0396'}
def need(condition,message):
    if not condition:raise SystemExit(message)
def read(name):
    with (HERE/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def repo_path(relative):
    p=(ROOT/relative).resolve()
    need(p.is_relative_to(ROOT),'Ruta fuera del checkout: '+relative)
    return p

m=read('manifest-copias-aptas.csv')
need(len(m)==len({r['ruta_copia_repo'] for r in m})==13,'Inventario de copia incompleto/duplicado')
need({r['catalogo_id'] for r in m}==IDS,'IDs documentales inesperados')
need(collections.Counter(r['tipo'] for r in m)=={'FUENTE_CONSULTADA_2026-12-26_CDMX':8,'LICENCIA':4,'ATRIBUCION':1},'Clases de copia inesperadas')
bysha={r['blob_git_sha1']:r for r in m}
bytes_of={}
for r in m:
    p=repo_path(r['ruta_copia_repo'])
    need(p.is_file() and p.is_relative_to(ROOT/'ref/pub'),'Copia fuera de ref/pub o ausente')
    need(p.relative_to(ROOT/'ref/pub').parts[0].startswith(r['catalogo_id']+'_'),'ID/ruta no coinciden')
    b=p.read_bytes()
    need(hashlib.sha256(b).hexdigest()==r['sha256'] and hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==r['blob_git_sha1'] and len(b)==int(r['bytes']),'Copia no exacta: '+r['ruta_copia_repo'])
    need(re.fullmatch('[0-9a-f]{40}',r['commit']) is not None and r['licencia']=='Apache-2.0' and r['commit'] in r['origen'],'Commit/licencia inválido')
    need(r['modificacion']=='NINGUNA; bytes exactos blob','Modificación declarada')
    lic=repo_path(r['licencia_ruta_repo'])
    need(lic.is_file() and lic.parent==ROOT/'ref/pub'/p.relative_to(ROOT/'ref/pub').parts[0],'LICENSE no corresponde a ID')
    text=lic.read_text(encoding='utf-8')
    need(all(x in text for x in ['Apache License','Version 2.0','Grant of Copyright License','Redistribution']),'LICENSE no identificable')
    if r['catalogo_id']=='SRC-0396':
        no=repo_path(r['notice_ruta_repo'])
        need(no.is_file() and no.parent==lic.parent and 'Copyright 2022 Okta, Inc.' in no.read_text(encoding='utf-8'),'NOTICE.txt ausente/incorrecto')
    bytes_of[r['ruta_copia_repo']]=b
# No se permiten archivos ajenos a los 13 bajo las cuatro carpetas del expediente.
actual=set()
for d in (ROOT/'ref/pub').iterdir():
    if any(d.name.startswith(i+'_') for i in IDS):
        actual.update(str(p.relative_to(ROOT)) for p in d.rglob('*') if p.is_file())
need(actual==set(bytes_of),'Archivos no contemplados bajo IDs de PR-11')

src=read('fuentes-primarias.csv');srcmap={r['id']:r for r in src}
need(len(src)==len(srcmap)==20,'Inventario fuente incompleto/duplicado')
for r in src:
    if r['disposicion_custodia']=='COPIA_EXACTA_APTA_CON_LICENSE_NOTICE':
        mrow=bysha[r['blob_sha1_declarado']]
        need(mrow['ruta_copia_repo']==r['ruta_copia_repo'] and mrow['sha256']==r['sha256_recalculado'] and mrow['catalogo_id']==r['catalogo_id'] and mrow['commit']==r['commit_exacto'],'Fuente/manifest no corresponden')
    else:
        need(r['disposicion_custodia']=='NO_ARCHIVADA_OBSERVACION_HISTORICA_NO_EVIDENCIA_REPRODUCIBLE' and not r['ruta_copia_repo'] and not r['sha256_recalculado'],'Observación sin copia no puede enlazar material')
a=read('matriz-documental.csv')
b=read('matriz-opa-spiffe-keycloak-revision.csv')
need(len(a)==len(b)==18,'Matrices incompletas')
need(collections.Counter(r['comparador'] for r in a)=={'CE':6,'OF':6,'FGA':6},'Comparadores CE/OF/FGA incorrectos')
need(collections.Counter(r['comparador'] for r in b)=={'OPA':6,'SPIFFE/SPIRE':6,'Keycloak':6},'Comparadores complemento incorrectos')
for r in a:
    current=None
    for loc in r['fuentes_localizadores'].split(';'):
        if not loc.startswith('L'):
            key,loc=loc.split(':',1)
            current=srcmap[key]
            need(current['disposicion_custodia']=='COPIA_EXACTA_APTA_CON_LICENSE_NOTICE','Fuente no archivada sustenta matriz')
        need(current is not None and re.fullmatch(r'L\d+-\d+',loc),'Localizador inválido')
        start,end=map(int,loc[1:].split('-'))
        n=len(bytes_of[current['ruta_copia_repo']].decode('utf-8').splitlines())
        need(1<=start<=end<=n,'Localizador fuera de fuente')
    need(r['resultado_h11']=='ND','H-11 no demostrada')
o1=read('observaciones-ce-of-fga-no-copiadas.csv')
o2=read('observaciones-opa-spiffe-keycloak-no-copiadas.csv')
need(len(o1)==7 and {r['id'] for r in o1}=={r['id'] for r in src if not r['ruta_copia_repo']},'Observaciones primera matriz no cuadran')
need(len(o2)==len({r['id'] for r in o2}) and all(not r['sha256'] and not r['bytes'] for r in o2),'Observación sin copia no puede tener huella/bytes')
need(not read('manifest-copias-aptas-opa-spiffe-keycloak.csv'),'Complemento afirma copia no acreditada')
anchors={r['id'] for r in o2}
for r in b:
    need(r['estado_documental']==r['resultado_h11']=='ND','Complemento fuera de ND')
    tokens=r['fuentes_localizadores'].removeprefix('Antecedente excluido: ').split(';')
    need(all(x in anchors for x in tokens),'Ancla histórica complemento desconocida')
counts=collections.Counter(r['estado_documental'] for r in a)
need(counts=={'C':9,'ND':7,'NA':2},'Estados primera matriz inesperados')
tot=collections.Counter(r['estado_documental'] for r in a+b)
need(tot=={'C':9,'ND':25,'NA':2},'Estados conjunto inesperados')
cat=read('catalogo-propuesto.csv')
need(len(cat)==4 and {r['id'] for r in cat}==IDS and all(r['status']=='documental complementario PR-11 (fuera E-05)' and not r['related_rq'] for r in cat),'Catálogo propuesto incorrecto')
# Se coteja la navegación de documentos propios, no los enlaces de los
# originales externos, que permanecen intactos aunque sean de un subconjunto.
for name in ['README.md','lectura-ce-of-fga.md','matriz-opa-spiffe-keycloak.md']:
    text=(HERE/name).read_text()
    for href in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)',text):
        if urlparse(href).scheme or href.startswith('#'):continue
        p=(HERE/unquote(href.split('#',1)[0])).resolve()
        need(p.is_relative_to(ROOT) and p.is_file(),'Enlace local inexistente: '+href)
print(json.dumps(dict(copias_exactas=13,fuentes_consultadas=8,licencias=4,notice=1,ids_catalogo=sorted(IDS),comparadores_documentales_reproducibles=3,comparadores_nd_sin_copia=3,filas_ce_of_fga=18,filas_complemento=18,estados_ce_of_fga=dict(counts),estados_total=dict(tot),observaciones_ce_of_fga_no_archivadas=len(o1),observaciones_complemento_no_archivadas=len(o2),H11='ND',escenarios_h11_nuevos=0,ejecucion=False,publicacion=False),ensure_ascii=False,sort_keys=True,indent=2))
