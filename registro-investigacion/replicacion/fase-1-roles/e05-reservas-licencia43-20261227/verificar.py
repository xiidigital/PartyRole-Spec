#!/usr/bin/env python3
import pathlib,csv,json,hashlib,collections,argparse,zipfile,io
H=pathlib.Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--source',type=pathlib.Path,help='archivo rutas-126.csv o ZIP exacto de auditoría');p.add_argument('--repo',type=pathlib.Path);a=p.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
m=json.loads((H/'manifest.json').read_text())
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,n=line.split('  ',1);assert sha((H/n).read_bytes())==h,n
r=rows((H/'ledger-43.csv').read_bytes());q=rows((H/'cola-estricta.csv').read_bytes())
assert len(r)==m['n_rutas']==43 and len({x['clave'] for x in r})==m['identidades']==42 and len({x['ordinal'] for x in r})==43
assert not q and m['cola']==m['originales']==0 and all(x['estado']=='P' for x in r)
assert collections.Counter(x['disposicion'] for x in r)==m['cuentas']=={'P_INSUFICIENCIA_MECANISMO':8,'P_ANTECEDENTE_EDICION':1,'P_ANTECEDENTE_NO_REPETIR':4,'P_ORIGINAL_PREVIO':1,'P_RESERVA_ALCANCE':27,'P_RESERVA_PREVIA_ALCANCE':1,'P_SIN_NUEVA_RUTA':1}
assert [x['W'] for x in r if x['disposicion']=='P_SIN_NUEVA_RUTA']==['W7163008641']
assert collections.Counter(x['clave'] for x in r)['W2155481155']==2
if a.source:
 b=a.source.read_bytes()
 if a.source.suffix=='.zip':
  assert sha(b)==m['fuente_zip_sha256']
  with zipfile.ZipFile(io.BytesIO(b)) as z:b=z.read('rutas-126.csv')
 assert sha(b)==m['fuente_126_sha256']
 src=[x for x in rows(b) if x['estado_final_documental']=='RESERVA_LICENCIA']
 assert len(src)==43
 for x,y in zip(r,src):
  assert all(x[k]==y[k] for k in ['ordinal','clave','W','doi','raw','raw_sha','puntero','sha_url'])
  assert x['estado_previo']==y['estado_auditoria_previa'] and y['estado_cientifico_maestro']=='P_NO_MODIFICADA'
print('PASS 43 rutas/42 claves, 0 cola, 0 originales, todas P; revisión documental sin nueva adjudicación.')

if a.repo:
 import subprocess
 meta=m['cotejo_archivado']
 assert meta['corte_git']=='2cd6d9028df7a36b2a54d8e70ca4bbabc625cb1c'
 def archivo(nombre):
  f=meta['insumos'][nombre]
  data=subprocess.check_output(['git','-C',str(a.repo),'show',meta['corte_git']+':'+f['ruta']])
  assert sha(data)==f['sha256']
  return data
 w='W7163008641'
 item=next(x for x in r if x['W']==w)
 assert item['ordinal']=='111' and item['doi']==meta['DOI'] and meta['W']==w
 call=next(x for x in rows(archivo('transport-calls.csv')) if x['call_id']==meta['call_id'])
 assert w in call['filter_value'].removeprefix('ids.openalex:').split('|')
 receipt=rows(archivo('response-ledger.csv'))[1544]
 assert receipt['call_id']==meta['call_id']=='OPENALEX-ID-13' and receipt['fin_cdmx']==meta['fin_cdmx']
 assert receipt['id_openalex_solicitado']==receipt['id_openalex_respuesta']==w and receipt['doi_respuesta']==item['doi']
 data=archivo(receipt['archivo_json'])
 assert sha(data)==receipt['sha256_respuesta']==item['raw_sha']
 record=json.loads(data)['results'][67]
 assert record['id']=='https://openalex.org/'+w and record['doi']==meta['url_indice']=='https://doi.org/'+item['doi']
 location,=record['locations']
 assert location['landing_page_url']==location['pdf_url']==record['doi'] and not location['license']
 assert sha(record['doi'].encode())==item['sha_url']
 print('PASS fila 111 contra captura archivada de #424, sin red.')

# Control de integridad de la transcripción, independiente de los datos del índice.
registro=m['registro_retrospectivo']
assert registro['ruta']=='registro-retrospectivo-W7163008641.json'
texto=(H/registro['ruta']).read_bytes()
assert len(texto)==registro['bytes'] and sha(texto)==registro['sha256']=='e1332660a1a822614b75a3392ebde2b1715b9462992a545a609440dd3e573e5e'
traza=json.loads(texto)
assert traza['tipo']=='REGISTRO_RETROSPECTIVO' and traza['W']=='W7163008641' and traza['ordinal_OTRA126']==111
assert traza['fecha_utc']==registro['fecha_utc']=='2026-12-27' and traza['hora_consulta'] is None
assert not any([traza['recibo_http_conservado'],traza['cuerpo_conservado'],registro['recibo_http'],registro['cuerpo']])
llamadas=traza['llamadas']
assert [x['orden'] for x in llamadas]==[1,2,3,4] and registro['llamadas']==4
assert [len(x['resultados']) for x in llamadas]==[1,4,1,0]
assert llamadas[2]['apertura']==llamadas[1]['resultados'][2]['url']=='https://ntk.kubstu.ru/tocs'
assert llamadas[3]['observacion']=='Empty search results'
print('PASS registro retrospectivo, cuatro llamadas, sin cuerpo ni recibo HTTP.')
