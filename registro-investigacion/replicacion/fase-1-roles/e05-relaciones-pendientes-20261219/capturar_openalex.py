#!/usr/bin/env python3
"""Captura OpenAlex por una página y espera cribado humano antes de avanzar."""
import argparse,csv,datetime as dt,json,os,pathlib,re,sys,urllib.error,urllib.parse,urllib.request
from zoneinfo import ZoneInfo
BASE=pathlib.Path(__file__).parent; DATA=BASE/'datos'
QUERIES={1:'"rol social" ontología',2:'"identity" "individuation" ontology',3:'"agent" "organizational ontology"',4:'"identidad" "modelado conceptual"',5:'"party relationship" model',6:'"party role" model',7:'"participation" "foundational ontology"',8:'"participación" ontología'}
FIELDS=['proveedor','consulta_literal','pagina','ordinal','id_proveedor','doi','titulo','anio','autor_inicial','clasificacion','razon']
def now():return dt.datetime.now(ZoneInfo('America/Mexico_City')).isoformat(timespec='seconds')
def csv_read(path):
 if not path.exists():return []
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write_rows(path,rows):
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=FIELDS,lineterminator='\n');w.writeheader();w.writerows(rows)
def parse_list(s):
 out=set()
 if not s.strip():return out
 for part in s.split(','):
  part=part.strip()
  if '-' in part:
   a,b=part.split('-',1);out.update(range(int(a),int(b)+1))
  else:out.add(int(part))
 return out
def main():
 ap=argparse.ArgumentParser();ap.add_argument('query',type=int,choices=range(1,9));a=ap.parse_args();q=QUERIES[a.query];stem=f'openalex-{a.query:02d}';cp=DATA/(stem+'.csv');jp=DATA/(stem+'.json')
 if a.query==5:raise SystemExit('OpenAlex-05 ya tiene su captura válida; no refetch.')
 old=json.loads(jp.read_text()) if jp.exists() else None
 if old and old.get('http_status')==400:
  history=DATA/(stem+'-http400.json')
  if not history.exists():jp.replace(history)
  else:jp.unlink()
 elif old and old.get('estado') not in ('error',None):
  raise SystemExit(f'{stem} ya tiene captura; no se refetch.')
 if cp.exists():raise SystemExit(f'{stem} CSV existe; no se refetch.')
 key=os.environ.get('OPENALEX_API_KEY')
 if not key:raise SystemExit('OPENALEX_API_KEY no está disponible; no se llamó al proveedor.')
 rows=[];cursor='*';page=1;total=None
 receipt={'id':stem,'proveedor':'OpenAlex','consulta_literal':q,'consulta_parametro':'title_and_abstract.search dentro de filter','parametros_saneados':{'filtro':'to_publication_date:2026-12-12,title_and_abstract.search:'+q,'per_page':100,'cursor_inicial':'*'},'metodo_de_envio':'GET; autenticación en Authorization: Bearer; clave nunca en URL ni archivo','fecha_hora_cdmx_inicio':now(),'campos_conservados':['ordinal','id_proveedor','doi','titulo','anio','autor_inicial','clasificacion','razon'],'paginas':[],'estado':'en curso'}
 while len(rows)<500:
  fval='to_publication_date:2026-12-12,title_and_abstract.search:'+q
  params={'filter':fval,'per_page':100,'cursor':cursor}
  url='https://api.openalex.org/works?'+urllib.parse.urlencode(params)
  if page==1: receipt['url_inicial_sin_credencial']=url;receipt['filtro_enviado_literal']=fval
  req=urllib.request.Request(url,headers={'Authorization':'Bearer '+key,'User-Agent':'PartyRole-Spec E-05/PR-12 research'})
  started=now()
  try:
   with urllib.request.urlopen(req,timeout=90) as resp:status=resp.status;payload=json.load(resp)
  except Exception as e:
   status=getattr(e,'code',None);receipt.update({'estado':'error','error_http_status':status,'error_tipo':type(e).__name__,'detalle_sanitizado':'fallo de proveedor; mensaje del cliente omitido para no incluir URL/credenciales','fecha_hora_cdmx_error':now()});jp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(f'ERROR HTTP={status}; no se registra como cero',flush=True);return 1
  meta=payload.get('meta',{});batch=payload.get('results',[]);total=meta.get('count');next_cursor=meta.get('next_cursor')
  page_rows=[]
  for item in batch:
   auth=item.get('authorships') or [];author=(auth[0].get('author') or {}).get('display_name','') if auth else ''
   doi=(item.get('doi') or '').lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
   page_rows.append({'proveedor':'OpenAlex','consulta_literal':q,'pagina':page,'ordinal':len(rows)+len(page_rows)+1,'id_proveedor':item.get('id',''),'doi':doi,'titulo':item.get('title') or '','anio':item.get('publication_year') or '','autor_inicial':author,'clasificacion':'PENDIENTE_REVISION','razon':'pendiente de cribado humano por título'})
  rows.extend(page_rows);write_rows(cp,rows)
  prec={'pagina':page,'fecha_hora_cdmx':started,'http_status':status,'total_declarado':total,'bruto':len(batch),'cursor_enviado':'*' if page==1 else 'cursor opaco no conservado','cursor_siguiente_disponible':bool(next_cursor),'cribado':'pendiente'}
  receipt['paginas'].append(prec);receipt['total_declarado']=total;receipt['bruto_acumulado']=len(rows);receipt['filas']=len(rows);receipt['cursor_siguiente_disponible']=bool(next_cursor);receipt['estado']='captura guardada; revisión humana en curso';jp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
  print(f'CAPTURA {stem} página={page} HTTP={status} total={total} bruto={len(batch)}; datos guardados. Revise títulos:',flush=True)
  for r in page_rows:print(f"{r['ordinal']}: {r['titulo']}",flush=True)
  print('Ingrese P=ordinales;D=ordinales;NEXT o STOP. Todo ordinal omitido queda AJENO tras revisión.',flush=True)
  answer=sys.stdin.readline().strip()
  m=re.fullmatch(r'P=([^;]*);D=([^;]*);(NEXT|STOP)',answer,re.I)
  if not m:print('entrada inválida; no avanza cursor',flush=True);return 2
  pset=parse_list(m.group(1));dset=parse_list(m.group(2));valid=set(range(len(rows)-len(page_rows)+1,len(rows)+1))
  if pset&dset or not (pset|dset)<=valid:print('ordinales inválidos/solapados; no avanza cursor',flush=True);return 2
  for r in page_rows:
   n=int(r['ordinal'])
   if n in pset:r['clasificacion']='PERTINENTE_TITULO';r['razon']='revisión humana del título: aporta mecanismo/modelo técnico transferible al concepto consultado'
   elif n in dset:r['clasificacion']='DUDOSO_TITULO';r['razon']='revisión humana del título: se relaciona con el alcance, pero no acredita mecanismo formal transferible'
   else:r['clasificacion']='AJENO_TITULO';r['razon']='revisión humana del título: no se identifica aporte técnico transferible a parties, roles, relaciones, identidad o participación'
  write_rows(cp,rows)
  pc=len(pset);dc=len(dset);ac=len(page_rows)-pc-dc
  prec.update({'pertinente_titulo':pc,'dudoso_titulo':dc,'ajeno_titulo':ac,'cribado':'revisión humana por título','precision':pc/len(page_rows) if page_rows else None})
  stop=None
  if len(page_rows)<100 and not next_cursor:stop='agotamiento real del cursor antes de página completa de 100'
  elif len(page_rows)==100 and pc<10:stop='primera página completa con menos de 10 % pertinente'
  elif len(rows)>=500:stop='límite E-05 de 500 filas'
  elif not next_cursor:stop='agotamiento real del cursor'
  if stop:
   receipt.update({'estado':'completa','condicion_parada':stop,'precision_ultima_pagina':prec['precision']})
   jp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(f'PARADA E-05: {stop}; P={pc}/{len(page_rows)}',flush=True);return 0
  if m.group(3).upper()!='NEXT':
   receipt.update({'estado':'pausada tras revisión humana','condicion_parada':'cursor siguiente no solicitado; token opaco no persistido'})
   jp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print('PAUSA: no se avanzó el cursor.',flush=True);return 0
  jp.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
  cursor=next_cursor;page+=1
 return 0
if __name__=='__main__':raise SystemExit(main())
