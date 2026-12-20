#!/usr/bin/env python3
"""Verificador offline de recibos E-05; no consulta proveedores."""
import csv, json, pathlib, sys, collections
D=pathlib.Path(__file__).parent/'datos'
QUERIES={1:'"rol social" ontología',2:'"identity" "individuation" ontology',3:'"agent" "organizational ontology"',4:'"identidad" "modelado conceptual"',5:'"party relationship" model',6:'"party role" model',7:'"participation" "foundational ontology"',8:'"participación" ontología'}
LABELS={'PERTINENTE_TITULO','DUDOSO_TITULO','AJENO_TITULO'}
FIELDS=['proveedor','consulta_literal','pagina','ordinal','id_proveedor','doi','titulo','anio','autor_inicial','clasificacion','razon']
err=[]; cells=[]; total_rows=0; total_works=0; total_p=0
for i,literal in QUERIES.items():
    for provider in ('OpenAlex','Crossref'):
        stem=f'{provider.lower()}-{i:02d}'; jp=D/(stem+'.json'); cp=D/(stem+'.csv')
        if not jp.exists(): err.append(f'{stem}: falta recibo'); continue
        rec=json.loads(jp.read_text(encoding='utf-8'))
        if rec.get('consulta_literal')!=literal: err.append(f'{stem}: consulta literal no coincide')
        if provider=='OpenAlex':
            if rec.get('estado')!='error' or rec.get('intento_pagina_1',{}).get('http_status')!=400:
                err.append(f'{stem}: falta error OpenAlex HTTP 400 documentado')
            if cp.exists(): err.append(f'{stem}: error no puede tener CSV de cero-resultados')
            cells.append((stem,'error HTTP 400',0,0,0)); continue
        if rec.get('estado')!='completa': err.append(f'{stem}: estado no completo')
        if not cp.exists(): err.append(f'{stem}: falta CSV'); continue
        with cp.open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
        if rows and list(rows[0].keys())!=FIELDS: err.append(f'{stem}: esquema CSV inesperado')
        if len(rows)!=rec.get('filas'): err.append(f'{stem}: filas CSV no igualan recibo')
        if [int(r['ordinal']) for r in rows]!=list(range(1,len(rows)+1)): err.append(f'{stem}: ordinales no consecutivos')
        if any(r['clasificacion'] not in LABELS for r in rows): err.append(f'{stem}: clasificación inválida')
        if len({int(p['pagina']) for p in rec.get('paginas',[])})!=len(rec.get('paginas',[])): err.append(f'{stem}: página duplicada en recibo')
        for p in rec.get('paginas',[]):
            pg=[r for r in rows if int(r['pagina'])==p['pagina']]
            counts={x:sum(r['clasificacion']==x for r in pg) for x in LABELS}
            if len(pg)!=p['bruto']: err.append(f"{stem} p{p['pagina']}: bruto recibo {p['bruto']} != {len(pg)}")
            if (counts['PERTINENTE_TITULO'],counts['DUDOSO_TITULO'],counts['AJENO_TITULO'])!=(p['pertinente_titulo'],p['dudoso_titulo'],p['ajeno_titulo']): err.append(f"{stem} p{p['pagina']}: conteos de cribado distintos")
            if p['http_status']!=200: err.append(f"{stem} p{p['pagina']}: página inválida HTTP {p['http_status']}")
        # E-05: all valid page receipts through the first complete page with <10% pertinent;
        # doubtful rows never count as pertinent. A 500-row cap is the only alternate stop.
        stop=rec.get('condicion_parada','')
        if not ('límite E-05 de 500 filas' in stop or 'máximo de 500 filas' in stop):
            if not rec.get('paginas') or rec['paginas'][-1]['pertinente_titulo']>=10:
                err.append(f'{stem}: no se acredita primera página completa bajo 10 %')
            elif any(p['bruto']==100 and p['pertinente_titulo']<10 for p in rec['paginas'][:-1]):
                err.append(f'{stem}: se continuó después de la primera página bajo 10 %')
        if any(p['bruto']!=100 for p in rec.get('paginas',[])[:-1]): err.append(f'{stem}: página incompleta anterior a parada')
        def key(r): return r['doi'].lower() if r['doi'] else '|'.join((r['titulo'].casefold().strip(),r['autor_inicial'].casefold().strip(),str(r['anio'])))
        works={key(r) for r in rows}; pworks={key(r) for r in rows if r['clasificacion']=='PERTINENTE_TITULO'}
        pcount=sum(r['clasificacion']=='PERTINENTE_TITULO' for r in rows)
        total_rows+=len(rows);total_works+=len(works);total_p+=pcount
        cells.append((stem,'completa',len(rows),len(works),pcount))
# Confirm separate surplus artifacts exist but never count them as valid cells.
for stem in ('crossref-02','crossref-03','crossref-07'):
    extra=list(D.glob(stem+'-excedente.csv'))
    if not extra: err.append(stem+': falta archivo separado de sobrelectura')
# Preserve full first Crossref-05 historical run and clearly mark it non-valid.
pre=D/'crossref-05-preliminar.json'
if not pre.exists() or json.loads(pre.read_text()).get('clasificacion_validada') is not False: err.append('crossref-05: falta recibo preliminar no válido')
for row in cells: print(f'{row[0]}: {row[1]} filas={row[2]} obras_doi_o_clave={row[3]} candidatas_P={row[4]}')
print(f'TOTAL Crossref válido: filas={total_rows}, suma_obras_por_celda={total_works}, P_filas={total_p}; OpenAlex: 8 errores de proveedor')
print(f'Sobrelectura separada: q02={sum(1 for _ in csv.DictReader((D/"crossref-02-excedente.csv").open(encoding="utf-8-sig")))} q03={sum(1 for _ in csv.DictReader((D/"crossref-03-excedente.csv").open(encoding="utf-8-sig")))} q05=400 en preliminar q07={sum(1 for _ in csv.DictReader((D/"crossref-07-excedente.csv").open(encoding="utf-8-sig")))}')
if err: print('ERRORES:\n- '+'\n- '.join(err));sys.exit(1)
print('VERIFICADO OFFLINE: recibos, filas, conteos, parada E-05 y errores diferenciados; errores=0')
