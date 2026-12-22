#!/usr/bin/env python3
"""Read-only checks for the conditional Crossref-03 overread title review."""
import csv, json, pathlib, sys
sys.dont_write_bytecode=True
from regenerar_condicional_crossref03_excedente import render

R=pathlib.Path(__file__).parent
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
errors=[]
try:
 expected,counts=render()
 actual=(R/'dictamen-condicional-crossref03-excedente.csv').read_text(encoding='utf-8')
 if actual!=expected:errors.append('matriz condicional no coincide exactamente con fuente y reglas fijadas')
 rows=read(R/'dictamen-condicional-crossref03-excedente.csv')
 if len(rows)!=300:errors.append('matriz condicional no tiene 300 filas')
 keys=[(r['pagina'],r['ordinal'],r['id_proveedor']) for r in rows]
 if len(set(keys))!=300:errors.append('matriz condicional contiene identidad/locator duplicado')
 if any(r['texto_completo_usado']!='no' for r in rows):errors.append('se usó texto completo en dictamen titular')
 if any(not r['motivo_titular_por_fila'] or not r['id_proveedor'] or not r['titulo'] for r in rows):errors.append('falta rastro titular/identidad en alguna fila')
 if counts!={3:{'P':26,'D':13,'A':61,'pct':26},4:{'P':22,'D':8,'A':70,'pct':22},5:{'P':31,'D':9,'A':60,'pct':31}}:errors.append(f'recuentos condicionales no coinciden: {counts}')
 for p in ('3','4','5'):
  rr=[r for r in rows if r['pagina']==p]
  if len(rr)!=100 or {int(r['ordinal']) for r in rr}!=set(range((int(p)-1)*100+1,int(p)*100+1)):errors.append(f'p{p}: identidades/ordinales incompletos')
  if sum(r['dictamen_titular_condicional']=='PERTINENTE_TITULO' for r in rr)<10:errors.append(f'p{p}: detectada página bajo 10%, secuencia posterior no válida')
 receipt=json.loads((R/'datos/crossref-03-excedente.json').read_text(encoding='utf-8'))
 if receipt.get('filas')!=300 or [x.get('pagina') for x in receipt.get('paginas',[])]!=[3,4,5]:errors.append('recibo histórico no mantiene 3 páginas/300 excedentes')
 if any(x.get('http_status')!=200 or x.get('bruto')!=100 or x.get('pertinente_titulo')!=0 for x in receipt['paginas']):errors.append('el recibo histórico cambió o no corresponde a 200/0-P por página')
 if any(x.get('fecha_hora_cdmx')!='no conservada en la corrección; no reconstruida' or x.get('cursor_opaco')!='omitido' for x in receipt['paginas']):errors.append('limitación temporal/cursor no quedó preservada')
 p2=read(R/'dictamen-titular-crossref03-p2.csv')
 if len(p2)!=100 or sum(x['dictamen_titular']=='PERTINENTE_TITULO' for x in p2)!=11:errors.append('no se encuentra la condición de entrada p2=11/100')
 valid=read(R/'matriz-22-combinaciones.csv')
 if len(valid)!=22 or sum(int(r['filas_csv']) for r in valid)!=2241:errors.append('conteo operativo de 22 celdas fue alterado')
 if any(x['pagina'] in {'3','4','5'} for x in read(R/'datos/crossref-03.csv')):errors.append('sobrelecturas mezcladas en CSV válido de Crossref-03')
except (OSError,ValueError,KeyError,json.JSONDecodeError) as exc:errors.append(f'lectura/verificación falló: {exc}')
if errors:print('ERRORES:\n- '+'\n- '.join(errors));sys.exit(1)
print('CONDICIONAL VERIFICADO (no adjudicado): p2=11/100; p3=26/100, p4=22/100, p5=31/100; 300 excedentes separados; no hay página bajo 10%; tope 500 alcanzado; falta p6 y su cursor/hora original; 2241 filas operativas intactas.')
