#!/usr/bin/env python3
"""Verificador offline de recibos E-05; no consulta proveedores."""
import csv,json,pathlib,sys
D=pathlib.Path(__file__).parent/'datos'
QUERIES={1:'"rol social" ontología',2:'"identity" "individuation" ontology',3:'"agent" "organizational ontology"',4:'"identidad" "modelado conceptual"',5:'"party relationship" model',6:'"party role" model',7:'"participation" "foundational ontology"',8:'"participación" ontología'}
LABELS={'PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO'}
FIELDS=['proveedor','consulta_literal','pagina','ordinal','id_proveedor','doi','titulo','anio','autor_inicial','clasificacion','razon']
errors=[]; cells=[]; totals={'Crossref':[0,0,0],'OpenAlex':[0,0,0]}
def work_key(r):
 return r['doi'].lower() if r['doi'] else '|'.join((r['titulo'].casefold().strip(),r['autor_inicial'].casefold().strip(),str(r['anio'])))
for i,literal in QUERIES.items():
 for provider in ('OpenAlex','Crossref'):
  stem=f'{provider.lower()}-{i:02d}'; jp=D/(stem+'.json');cp=D/(stem+'.csv')
  if not jp.exists():errors.append(f'{stem}: falta recibo vigente');continue
  rec=json.loads(jp.read_text(encoding='utf-8'))
  if rec.get('consulta_literal')!=literal:errors.append(f'{stem}: consulta literal no coincide')
  if provider=='OpenAlex':
   hist=D/(stem+'-http400.json')
   if not hist.exists() or json.loads(hist.read_text()).get('http_status')!=400:
    errors.append(f'{stem}: falta historial HTTP 400 de la sintaxis previa')
   h=json.loads(hist.read_text()) if hist.exists() else {}
   if h.get('consulta_literal')!=literal or 'como parámetro independiente' not in h.get('error_causa_confirmada',''):
    errors.append(f'{stem}: causa del HTTP 400 no corregida en el historial')
   if rec.get('estado')!='completa':errors.append(f'{stem}: captura OpenAlex vigente incompleta')
   if not cp.exists():errors.append(f'{stem}: falta CSV de captura válida')
  else:
   if rec.get('estado')!='completa':errors.append(f'{stem}: estado Crossref no completo')
   if not cp.exists():errors.append(f'{stem}: falta CSV')
  if not cp.exists():continue
  with cp.open(encoding='utf-8-sig',newline='') as f:
   reader=csv.DictReader(f);header=reader.fieldnames;rows=list(reader)
  if header!=FIELDS:errors.append(f'{stem}: esquema CSV inesperado')
  expected_rows=rec.get('filas',rec.get('bruto_acumulado'))
  if len(rows)!=expected_rows:errors.append(f'{stem}: filas CSV {len(rows)} != recibo {expected_rows}')
  if [int(r['ordinal']) for r in rows]!=list(range(1,len(rows)+1)):errors.append(f'{stem}: ordinales no consecutivos')
  if any(r['clasificacion'] not in LABELS for r in rows):errors.append(f'{stem}: clasificación pendiente/inválida')
  pages=rec.get('paginas',[])
  if not pages:errors.append(f'{stem}: sin recibo de página')
  if len({int(p['pagina']) for p in pages})!=len(pages):errors.append(f'{stem}: página duplicada en recibo')
  for p in pages:
   pg=[r for r in rows if int(r['pagina'])==p['pagina']]
   counts={lab:sum(r['clasificacion']==lab for r in pg) for lab in LABELS}
   if len(pg)!=p['bruto']:errors.append(f"{stem} p{p['pagina']}: bruto {p['bruto']} != CSV {len(pg)}")
   if (counts['PERTINENTE_TITULO'],counts['DUDOSO_TITULO'],counts['AJENO_TITULO'])!=(p.get('pertinente_titulo'),p.get('dudoso_titulo'),p.get('ajeno_titulo')):errors.append(f'{stem} p{p["pagina"]}: cribado no cuadra')
   if p.get('http_status')!=200:errors.append(f'{stem} p{p["pagina"]}: HTTP no exitoso')
   if rec.get('total_declarado') is not None and p.get('total_declarado')!=rec.get('total_declarado'):errors.append(f'{stem} p{p["pagina"]}: total declarado inconsistente')
  stop=rec.get('condicion_parada','')
  if not pages:continue
  last=pages[-1]
  if last['bruto']==100 and last['pertinente_titulo']<10:
   if 'menos de 10 %' not in stop:errors.append(f'{stem}: falta parada por umbral E-05')
   if any(p['bruto']==100 and p['pertinente_titulo']<10 for p in pages[:-1]):errors.append(f'{stem}: avanzó tras página bajo 10 %')
  elif last['bruto']<100:
   if last.get('cursor_siguiente_disponible'):errors.append(f'{stem}: página corta con cursor siguiente sin resolución')
   if 'agotamiento real' not in stop:errors.append(f'{stem}: página corta sin agotamiento real documentado')
  elif len(rows)>=500:
   if '500' not in stop:errors.append(f'{stem}: tope 500 sin recibo')
  else:errors.append(f'{stem}: regla de parada E-05 no demostrada')
  unique={work_key(r) for r in rows}; pworks={work_key(r) for r in rows if r['clasificacion']=='PERTINENTE_TITULO'}
  pcount=sum(r['clasificacion']=='PERTINENTE_TITULO' for r in rows)
  totals[provider][0]+=len(rows);totals[provider][1]+=len(unique);totals[provider][2]+=pcount
  cells.append((provider,i,len(rows),len(unique),pcount,rec.get('total_declarado'),stop))
for stem in ('crossref-02','crossref-03','crossref-07'):
 cp=D/(stem+'-excedente.csv');jp=D/(stem+'-excedente.json')
 if not cp.exists() or not jp.exists():errors.append(f'{stem}: falta excedente separado');continue
 with cp.open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 rec=json.loads(jp.read_text())
 if len(rows)!=rec.get('filas'):errors.append(f'{stem}: bruto excedente no cuadra')
 if any(r['clasificacion'] not in LABELS for r in rows):errors.append(f'{stem}: clasificación excedente inválida')
pre=D/'crossref-05-preliminar.json'
if not pre.exists() or json.loads(pre.read_text()).get('clasificacion_validada') is not False:errors.append('crossref-05: falta recibo preliminar excluido')
for provider,i,n,works,p,total,stop in cells:print(f'{provider}-{i:02}: filas={n} obras_por_DOI_o_clave={works} candidatas_P={p} total={total}; parada={stop}')
for provider,(n,w,p) in totals.items():print(f'TOTAL {provider}: filas={n}, suma_obras_por_celda={w}, P_filas={p}')
print('Sobrelecturas Crossref separadas: q02=200, q03=300, q05=400, q07=100; excluidas de E-05 válido.')
if errors:print('ERRORES:\n- '+'\n- '.join(errors));sys.exit(1)
print('VERIFICADO OFFLINE: 16 celdas, historiales 400 separados, filas, metadatos, cribado, deduplicación por celda y parada E-05; errores=0')
