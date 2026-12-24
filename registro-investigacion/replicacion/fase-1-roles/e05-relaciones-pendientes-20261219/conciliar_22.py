#!/usr/bin/env python3
"""Build a provenance-preserving row crosswalk and 22-cell matrix, offline."""
import csv, hashlib, json, pathlib, re, unicodedata

ROOT = pathlib.Path(__file__).parent
D = ROOT / 'datos'
OUT_ROWS = ROOT / 'cruce-filas-validas-22.csv'
OUT_MATRIX = ROOT / 'matriz-22-combinaciones.csv'
OUT_PAGES = ROOT / 'auditoria-etiquetas-por-pagina.csv'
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

def build():
 rows=[]; matrix=[]; page_sources=[]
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
   for page,pv,dv,av in pages:
    rows_ref=('https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/decisiones.json' if page==1 else 'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/openalex-pagina-2.csv')
    page_sources.append(dict(estado='integrada en main',proveedor=provider,consulta_literal=literal,pagina=page,bruto=pv+dv+av,P_fuente=pv,D_fuente=dv,A_fuente=av,fuente_conteos_ref='https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/cobertura-plan-20261218.md',fuente_lectura_ref=rows_ref,recibo_ref='https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas.json'))
 for x in rd_csv(D/'main-role-conceptual-decisiones.csv'):
  provider={'openalex':'OpenAlex','crossref':'Crossref'}[x['proveedor'].lower()]; literal=x['cadena_literal']; page=int(x['pagina']); n=int(x['posicion'])
  rows.append(row(provider,literal,page,n,x['id_proveedor'],x['doi_normalizado'],x['titulo'],x['anio'],x['autor_inicial_literal'],map_label(x['decision_titulo_E05']),x['motivo_titulo'],'main-role-conceptual-decisiones.csv','main@8c9785b2'))
 main_summary=json.loads((D/'main-role-conceptual-summary.json').read_text(encoding='utf-8-sig'))
 for p in main_summary['pages']:
  page_sources.append(dict(estado='integrada en main',proveedor={'openalex':'OpenAlex','crossref':'Crossref'}[p['proveedor']],consulta_literal=p['cadena_literal'],pagina=p['pagina'],bruto=p['filas'],P_fuente=p['pertinentes_titulo'],D_fuente=p['dudosos'],A_fuente=p['ajenos_por_titulo'],fuente_conteos_ref='https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json',fuente_lectura_ref='https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/decisiones_titulo.csv',recibo_ref='https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json'))

 # Six main cells with page receipt facts; the two social pages for OpenAlex are one cell.
 main_counts={
  ('OpenAlex','"social roles" ontology'):(270,[(100,22,33,45),(100,0,10,90)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas.json'),
  ('Crossref','"social roles" ontology'):(1690366,[(100,7,67,26)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas.json')}
 for prov,lit,tot,pages,stop in [
  ('OpenAlex','"role" "conceptual modelling"',30069,[(100,12,60,28),(100,4,58,38)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json'),
  ('Crossref','"role" "conceptual modelling"',2231170,[(100,1,14,85)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json'),
  ('OpenAlex','"role" "conceptual modeling"',30069,[(100,12,60,28),(100,4,58,38)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json'),
  ('Crossref','"role" "conceptual modeling"',2763591,[(100,4,7,89)],'https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/summary.json')]: main_counts[(prov,lit)]=(tot,pages,stop)
 for (prov,lit),(tot,pages,source) in main_counts.items():
  cell=[r for r in rows if r['proveedor']==prov and r['consulta_literal']==lit]
  stop=('agotamiento real (página corta)' if any(x[0]<100 for x in pages) else ('p2: 0/100 <10%; se detuvo' if lit=='"social roles" ontology' and prov=='OpenAlex' else ('p2: 4/100 <10%; se detuvo' if len(pages)>1 else 'p1: <10%; se detuvo')))
  label_ref=('https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/cobertura-plan-20261218.md' if lit=='"social roles" ontology' else source)
  matrix.append(dict(estado='integrada en main',proveedor=prov,consulta_literal=lit,total_declarado=tot,paginas=len(pages),bruto=sum(x[0] for x in pages),P=sum(x[1] for x in pages),D=sum(x[2] for x in pages),A=sum(x[3] for x in pages),parada=stop,recibo_ref=source,fuente_conteos_ref=label_ref,fuente_lectura_ref='auditoria-etiquetas-por-pagina.csv',corte_etiquetas='resumen histórico por página; cotejado con etiquetas por fila',filas_csv=len(cell)))

 # 16 newly captured cells; use only E-05-valid CSVs, excluding error and overread artifacts.
 for i,lit in Q.items():
  for prov in ('openalex','crossref'):
   rec=json.loads((D/f'{prov}-{i:02d}.json').read_text(encoding='utf-8-sig'))
   for x in rd_csv(D/f'{prov}-{i:02d}.csv'):
    rows.append(row(x['proveedor'],x['consulta_literal'],x['pagina'],x['ordinal'],x['id_proveedor'],x['doi'],x['titulo'],x['anio'],x['autor_inicial'],x['clasificacion'],x['razon'],f'datos/{prov}-{i:02d}.csv','PR240@349044a7'))
   pages=rec['paginas']; total=rec.get('total_declarado') or (pages[0].get('total_declarado') if pages else '')
   for p in pages:
    page_sources.append(dict(estado='borrador #240',proveedor={'openalex':'OpenAlex','crossref':'Crossref'}[prov],consulta_literal=lit,pagina=p['pagina'],bruto=p['bruto'],P_fuente=p['pertinente_titulo'],D_fuente=p['dudoso_titulo'],A_fuente=p['ajeno_titulo'],fuente_conteos_ref=f'datos/{prov}-{i:02d}.json',fuente_lectura_ref=f'datos/{prov}-{i:02d}.csv',recibo_ref=f'datos/{prov}-{i:02d}.json'))
   matrix.append(dict(estado='borrador #240',proveedor={'openalex':'OpenAlex','crossref':'Crossref'}[prov],consulta_literal=lit,total_declarado=total,paginas=len(pages),bruto=sum(p['bruto'] for p in pages),P=sum(p['pertinente_titulo'] for p in pages),D=sum(p['dudoso_titulo'] for p in pages),A=sum(p['ajeno_titulo'] for p in pages),parada=rec.get('condicion_parada',''),recibo_ref=f'datos/{prov}-{i:02d}.json',fuente_conteos_ref=f'datos/{prov}-{i:02d}.json',fuente_lectura_ref=f'datos/{prov}-{i:02d}.csv',corte_etiquetas='recibo de página; cotejado con etiquetas por fila',filas_csv=len(rd_csv(D/f'{prov}-{i:02d}.csv'))))

 # Explicit crosswalk cut: compare page-summary counts to classifications in saved rows.
 labels=('PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO')
 for m in matrix:
  scoped=[r for r in rows if r['proveedor']==m['proveedor'] and r['consulta_literal']==m['consulta_literal'] and ((r['origen'].startswith('main@') and m['estado']=='integrada en main') or (r['origen'].startswith('PR240@') and m['estado']=='borrador #240'))]
  counts={lab:sum(r['clasificacion']==lab for r in scoped) for lab in labels}
  m.update(P_cruce=counts['PERTINENTE_TITULO'],D_cruce=counts['DUDOSO_TITULO'],A_cruce=counts['AJENO_TITULO'])
 for p in page_sources:
  scoped=[r for r in rows if r['proveedor']==p['proveedor'] and r['consulta_literal']==p['consulta_literal'] and int(r['pagina'])==int(p['pagina']) and ((r['origen'].startswith('main@') and p['estado']=='integrada en main') or (r['origen'].startswith('PR240@') and p['estado']=='borrador #240'))]
  counts={lab:sum(r['clasificacion']==lab for r in scoped) for lab in labels}
  p.update(P_cruce=counts['PERTINENTE_TITULO'],D_cruce=counts['DUDOSO_TITULO'],A_cruce=counts['AJENO_TITULO'])
  p.update(delta_P=p['P_cruce']-p['P_fuente'],delta_D=p['D_cruce']-p['D_fuente'],delta_A=p['A_cruce']-p['A_fuente'])

 # Stable group IDs and retained duplicate occurrences; never collapse source rows.
 groups={}
 for r in rows: groups.setdefault(key(r),[]).append(r)
 for k,grp in groups.items():
  for ordinal,r in enumerate(sorted(grp,key=lambda z:(z['origen'],z['consulta_literal'],z['proveedor'],int(z['pagina']),int(z['ordinal']))),1):
   r['clave_cruce']=k; r['ocurrencia_clave']=str(ordinal); r['tamano_grupo']=str(len(grp))

 row_fields=['clave_cruce','ocurrencia_clave','tamano_grupo']+FIELDS+['source','origen']
 with OUT_ROWS.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=row_fields,lineterminator='\n'); w.writeheader(); w.writerows(sorted(rows,key=lambda z:(z['origen'],z['consulta_literal'],z['proveedor'],int(z['pagina']),int(z['ordinal']))))
 matrix_fields=['estado','proveedor','consulta_literal','total_declarado','paginas','bruto','P','D','A','P_cruce','D_cruce','A_cruce','corte_etiquetas','parada','recibo_ref','fuente_conteos_ref','fuente_lectura_ref','filas_csv']
 with OUT_MATRIX.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=matrix_fields,lineterminator='\n'); w.writeheader(); w.writerows(sorted(matrix,key=lambda z:(z['estado'],z['consulta_literal'],z['proveedor'])))
 page_fields=['estado','proveedor','consulta_literal','pagina','bruto','P_fuente','D_fuente','A_fuente','P_cruce','D_cruce','A_cruce','delta_P','delta_D','delta_A','fuente_conteos_ref','fuente_lectura_ref','recibo_ref']
 with OUT_PAGES.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=page_fields,lineterminator='\n'); w.writeheader(); w.writerows(sorted(page_sources,key=lambda z:(z['estado'],z['consulta_literal'],z['proveedor'],int(z['pagina']))))
 print(f'filas={len(rows)} grupos_clave={len(groups)} duplicados_filas={len(rows)-len(groups)} matriz={len(matrix)}')

if __name__ == "__main__":
 build()
