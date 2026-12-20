#!/usr/bin/env python3
"""Build a provenance-preserving row crosswalk and 22-cell matrix, offline."""
import csv, hashlib, json, pathlib, re, unicodedata

ROOT = pathlib.Path(__file__).parent
D = ROOT / 'datos'
OUT_ROWS = ROOT / 'cruce-filas-validas-22.csv'
OUT_MATRIX = ROOT / 'matriz-22-combinaciones.csv'
Q = {
 1:'"rol social" ontología', 2:'"identity" "individuation" ontology',
 3:'"agent" "organizational ontology"', 4:'"identidad" "modelado conceptual"',
 5:'"party relationship" model', 6:'"party role" model',
 7:'"participation" "foundational ontology"', 8:'"participación" ontología'}
OLD = {
 'social_oa': ('OpenAlex','"social roles" ontology',270,'p2: 0/100 pertinentes; parada umbral E-05'),
 'social_cr': ('Crossref','"social roles" ontology',1690366,'p1: 7/100 pertinentes; parada umbral E-05'),
 'role_modelling_oa': ('OpenAlex','"role" "conceptual modelling"',30069,'p2: 4/100 pertinentes; parada umbral E-05'),
 'role_modelling_cr': ('Crossref','"role" "conceptual modelling"',2231170,'p1: 1/100 pertinente; parada umbral E-05'),
 'role_modeling_oa': ('OpenAlex','"role" "conceptual modeling"',30069,'p2: 4/100 pertinentes; parada umbral E-05'),
 'role_modeling_cr': ('Crossref','"role" "conceptual modeling"',2763591,'p1: 4/100 pertinentes; parada umbral E-05'),
}
FIELDS = ['proveedor','consulta_literal','pagina','ordinal','id_proveedor','doi','titulo','anio','autor_inicial','clasificacion','razon']
def norm_doi(x):
 x=(x or '').strip().lower(); x=re.sub(r'^https?://(dx\.)?doi\.org/','',x); return x.rstrip(' .')
def fallback(t,a,y):
 clean=lambda s:' '.join(unicodedata.normalize('NFKC',s or '').casefold().split())
 return 'fallback:'+ '|'.join((clean(t),clean(a),str(y or '').strip()))
def key(r): return 'doi:'+norm_doi(r['doi']) if norm_doi(r['doi']) else fallback(r['titulo'],r['autor_inicial'],r['anio'])
def rd_csv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def map_label(s):
 s=(s or '').strip().lower()
 return {'pertinente':'PERTINENTE_TITULO','pertinente_titulo':'PERTINENTE_TITULO','dudoso':'DUDOSO_TITULO','dudoso_titulo':'DUDOSO_TITULO','dudoso_en_espera':'DUDOSO_TITULO','ajeno':'AJENO_TITULO','ajeno_titulo':'AJENO_TITULO'}.get(s,'')
def row(provider,literal,page,ordinal,ident,doi,title,year,author,label,reason,source,origin):
 return dict(proveedor=provider,consulta_literal=literal,pagina=str(page),ordinal=str(ordinal),id_proveedor=ident or '',doi=norm_doi(doi),titulo=title or '',anio=str(year or ''),autor_inicial=author or '',clasificacion=label,razon=reason or '',source=source,origen=origin)

rows=[]; matrix=[]
# Six cells already integrated in main: source rows copied byte-for-byte from pinned main.
dec=json.loads((D/'main-socialroles-decisiones.json').read_text(encoding='utf-8-sig'))
for source,provider,literal,tot,pages in [
 ('main-socialroles-openalex-p1.csv','OpenAlex','"social roles" ontology',270,[(1,22,33,45)]),
 ('main-socialroles-openalex-p2.csv','OpenAlex','"social roles" ontology',270,[(2,0,10,90)]),
 ('main-socialroles-crossref-p1.csv','Crossref','"social roles" ontology',1690366,[(1,7,67,26)])]:
  src=rd_csv(D/source)
  for x in src:
   n=int(x.get('orden') or x.get('posicion') or 0); p=pages[0][0]
   if 'clasificacion_titulo' in x: lab=map_label(x['clasificacion_titulo']); reason=x.get('motivo_titulo','')
   else:
    cat=('openalex' if provider=='OpenAlex' else 'crossref'); group=dec[cat]
    lab=next((map_label(k) for k,entries in group.items() if any(str(n) in ords.split(',') for ords in entries)), 'AJENO_TITULO')
    reason='Clasificación de título recuperada de decisiones.json (main); sin reclasificación en esta conciliación.'
   rows.append(row(provider,literal,p,n,x.get('id_indice'),x.get('doi'),x.get('titulo'),x.get('anio'),x.get('autor_inicial'),lab,reason,source,'main@8c9785b2'))
for x in rd_csv(D/'main-role-conceptual-decisiones.csv'):
 provider={'openalex':'OpenAlex','crossref':'Crossref'}[x['proveedor'].lower()]; literal=x['cadena_literal']; page=int(x['pagina']); n=int(x['posicion'])
 rows.append(row(provider,literal,page,n,x['id_proveedor'],x['doi_normalizado'],x['titulo'],x['anio'],x['autor_inicial_literal'],map_label(x['decision_titulo_E05']),x['motivo_titulo'],'main-role-conceptual-decisiones.csv','main@8c9785b2'))

# Six main cells with page receipt facts; the two social pages for OpenAlex are one cell.
main_counts={
 ('OpenAlex','"social roles" ontology'):(270,[(100,22,33,45),(100,0,10,90)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas.json + cobertura-plan-20261218.md; PR #182'),
 ('Crossref','"social roles" ontology'):(1690366,[(100,7,67,26)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas.json + cobertura-plan-20261218.md; PR #182')}
for prov,lit,tot,pages,stop in [
 ('OpenAlex','"role" "conceptual modelling"',30069,[(100,12,60,28),(100,4,58,38)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json + decisiones_titulo.csv; PR #183 head b036e885e5c8d745ba9c9ffb07a5327d31451ca7'),
 ('Crossref','"role" "conceptual modelling"',2231170,[(100,1,14,85)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json + decisiones_titulo.csv; PR #183 head b036e885e5c8d745ba9c9ffb07a5327d31451ca7'),
 ('OpenAlex','"role" "conceptual modeling"',30069,[(100,12,60,28),(100,4,58,38)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json + decisiones_titulo.csv; PR #183 head b036e885e5c8d745ba9c9ffb07a5327d31451ca7'),
 ('Crossref','"role" "conceptual modeling"',2763591,[(100,4,7,89)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json + decisiones_titulo.csv; PR #183 head b036e885e5c8d745ba9c9ffb07a5327d31451ca7')]: main_counts[(prov,lit)]=(tot,pages,stop)
for (prov,lit),(tot,pages,source) in main_counts.items():
 cell=[r for r in rows if r['proveedor']==prov and r['consulta_literal']==lit]
 stop=('agotamiento real (página corta)' if any(x[0]<100 for x in pages) else ('p2: 0/100 <10%; se detuvo' if lit=='"social roles" ontology' and prov=='OpenAlex' else ('p2: 4/100 <10%; se detuvo' if len(pages)>1 else 'p1: <10%; se detuvo')))
 matrix.append(dict(estado='integrada en main',proveedor=prov,consulta_literal=lit,total_declarado=tot,paginas=len(pages),bruto=sum(x[0] for x in pages),P=sum(x[1] for x in pages),D=sum(x[2] for x in pages),A=sum(x[3] for x in pages),parada=stop,recibo_fuente=source, filas_csv=len(cell)))

# 16 newly captured cells; use only E-05-valid CSVs, excluding error and overread artifacts.
for i,lit in Q.items():
 for prov in ('openalex','crossref'):
  rec=json.loads((D/f'{prov}-{i:02d}.json').read_text(encoding='utf-8-sig'))
  for x in rd_csv(D/f'{prov}-{i:02d}.csv'):
   rows.append(row(x['proveedor'],x['consulta_literal'],x['pagina'],x['ordinal'],x['id_proveedor'],x['doi'],x['titulo'],x['anio'],x['autor_inicial'],x['clasificacion'],x['razon'],f'datos/{prov}-{i:02d}.csv','PR240@349044a7'))
  pages=rec['paginas']; total=rec.get('total_declarado') or (pages[0].get('total_declarado') if pages else '')
  matrix.append(dict(estado='borrador #240',proveedor={'openalex':'OpenAlex','crossref':'Crossref'}[prov],consulta_literal=lit,total_declarado=total,paginas=len(pages),bruto=sum(p['bruto'] for p in pages),P=sum(p['pertinente_titulo'] for p in pages),D=sum(p['dudoso_titulo'] for p in pages),A=sum(p['ajeno_titulo'] for p in pages),parada=rec.get('condicion_parada',''),recibo_fuente=f'datos/{prov}-{i:02d}.json',filas_csv=len(rd_csv(D/f'{prov}-{i:02d}.csv'))))

# Stable group IDs and retained duplicate occurrences; never collapse source rows.
groups={}
for r in rows: groups.setdefault(key(r),[]).append(r)
for k,grp in groups.items():
 for ordinal,r in enumerate(sorted(grp,key=lambda z:(z['origen'],z['consulta_literal'],z['proveedor'],int(z['pagina']),int(z['ordinal']))),1):
  r['clave_cruce']=k; r['ocurrencia_clave']=str(ordinal); r['tamano_grupo']=str(len(grp))

row_fields=['clave_cruce','ocurrencia_clave','tamano_grupo']+FIELDS+['source','origen']
with OUT_ROWS.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=row_fields); w.writeheader(); w.writerows(sorted(rows,key=lambda z:(z['origen'],z['consulta_literal'],z['proveedor'],int(z['pagina']),int(z['ordinal']))))
matrix_fields=['estado','proveedor','consulta_literal','total_declarado','paginas','bruto','P','D','A','parada','recibo_fuente','filas_csv']
with OUT_MATRIX.open('w',encoding='utf-8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=matrix_fields); w.writeheader(); w.writerows(sorted(matrix,key=lambda z:(z['estado'],z['consulta_literal'],z['proveedor'])))
print(f'filas={len(rows)} grupos_clave={len(groups)} duplicados_filas={len(rows)-len(groups)} matriz={len(matrix)}')
