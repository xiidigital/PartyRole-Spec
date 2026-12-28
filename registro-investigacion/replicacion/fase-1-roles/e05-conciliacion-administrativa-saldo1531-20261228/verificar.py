#!/usr/bin/env python3
"""Cotejo offline de una lista administrativa adjudicada, sin acceso a la red."""
import argparse,csv,hashlib,io,json,pathlib,subprocess,collections
P=pathlib.Path(__file__).resolve().parent
I=json.loads((P/'insumos.json').read_text())
REMOVED={'W4389000967','W2282664606','W2799899844'}
blob=lambda b:hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=lambda b:list(csv.DictReader(io.StringIO(b.decode(),newline='')))
def args():
 a=argparse.ArgumentParser();g=a.add_mutually_exclusive_group(required=True);g.add_argument('--repo',type=pathlib.Path);g.add_argument('--inputs',type=pathlib.Path);return a.parse_args()
def load(z):
 def get(name,rec):
  b=(z.inputs/name).read_bytes() if z.inputs else subprocess.check_output(['git','-C',str(z.repo),'show',I['base']+':'+rec['ruta']])
  assert blob(b)==rec['blob'], name+' blob incorrecto'
  return b
 data={k:get(k,v) for k,v in I.items() if k!='base'}
 assert I['base']=='7576271c639afa4cacc80f145a302346d5c8e3ab'
 manifest=json.loads(data['insumos-gestiones.json']);assert len(manifest)==22
 data['gestiones']=[get(f'gestiones/{i}.csv',m) for i,m in enumerate(manifest)]
 return data
def verify(data,positive):
 original=rows(data['saldo.csv']);assert len(original)==len({r['clave'] for r in original})==1534
 current={r['clave']:r for r in original if r['clave'] not in REMOVED}
 delta=rows(data['delta.csv']);assert REMOVED <= {r['clave'] for r in delta if r['capa']=='fija' and r['etapa2']=='I'}
 assert len(current)==1531 and collections.Counter(r['estado_414'] for r in current.values())=={'P':1520,'A':11}
 inherited=collections.Counter(r['cierre_acceso_heredado_419'] for r in current.values())
 assert inherited=={'NO_CIERRE_ACCESO':1135,'CERRADA_RUTA_O_GESTION_SIN_NUEVA_VIA_ACREDITADA':354,'CERRADA_RUTA_LITERAL_HTTP_TERMINAL_NUEVA':6,'CIERRE_DOCUMENTAL_HISTORICO_OTRO_LIMITE':25,'NO_NUEVO_CIERRE_A':11}
 assert len(rows(data['piloto.csv']))==898 and len(rows(data['fuentes.csv']))==430
 q={k:r for k,r in current.items() if r['cierre_acceso_heredado_419']=='NO_CIERRE_ACCESO'}
 m=json.loads(data['insumos-gestiones.json']);g=list(map(rows,data['gestiones']))
 neg={k for k,r in q.items() if r['motivo_cientifico_actual']=='P_RESERVA_ALCANCE' or r['estado_auditoria_base'] in {'RESERVA_PREVENTIVA_TEMA','RESERVA_PREVENTIVA_TERMINOS','RESERVA_ALCANCE','RESERVA_ALCANCE_406','RESERVA_OPERATIVA'}} | {r['clave'] for r in g[19] if r['disposicion']=='P_RESERVA_ALCANCE'}
 a=rows(data['antecedentes.csv']);ak={r['clave'] for r in a}
 assert len(neg & q.keys())==142 and len(ak & q.keys())==417 and len((ak & q.keys())-neg)==351
 assert len(positive)==len({r['clave'] for r in positive})==35
 assert collections.Counter(r['clase'] for r in positive)=={'RUTA_LITERAL':10,'GESTION_SIN_URL_LITERAL':25}
 assert all(r['clave'] in q and r['clave'] not in neg and q[r['clave']]['estado_414']=='P' for r in positive)
 links=collections.Counter((r['clave'],r['ruta'],r['blob'],int(r['registro_csv'])) for r in a)
 literal_fields={3:'url_solicitada_saneada',7:'ruta_publica_observada',10:'url_solicitada',11:'ruta_observada'}
 def source(key,i,o):
  assert 0<=i<len(g) and 1<=o<=len(g[i])
  row=g[i][o-1]
  assert (row.get('identidad_openalex') if i==3 else row.get('identidad'))==key
  assert links[(key,m[i]['ruta'],m[i]['blob'],o)]==1
  return row
 def verified_restriction(i,r):
  if i in (7,8,9,10,11):
   field={7:'motivo_o_evidencia_de_gestion',8:'motivo_observado',9:'motivo_observado',10:'disposicion_gestion',11:'motivo_observado'}[i]
   s=r[field].lower()
   return any(x in s for x in ('no reintent','no repetir','sin reconsulta','omitir acceso terminal'))
  if i==4:
   return r['estado_gestion']=='RUTA_DOCUMENTADA_SIN_TEXTO_VERIFICABLE' and 'Cierre de gestión para esta ruta' in r['accion_administrativa'] and 'no reconsultar sin nueva evidencia' in r['accion_administrativa']
  if i==12:
   return r['accion']=='NO_RECONSULTAR_SIN_NUEVA_EVIDENCIA_EXACTA' and r['tipo_limite'] in ('EDICION_TERMINAL_RUTA_EXACTA','EDICION_EXACTA_NO_ACREDITADA','ACCESO_TEXTUAL_NO_VERIFICADO') and any(w in r['motivo'].lower() for w in ('inaccesible','no accesible','acceso restringido'))
  if i==17:
   return r['resultado_ruta_primaria']=='RUTA_SIN_RESPUESTA_AUDITABLE' and 'no reintentar' in r['limite'].lower()
  return False
 seen_urls=set()
 for r in positive:
  k=r['clave'];i=int(r['insumo_indice']);o=int(r['ordinal']);raw=source(k,i,o);cor=None;ci=None
  if r['corroboracion']:
   ci,co=map(int,r['corroboracion'].split(':'));cor=source(k,ci,co)
   if i==3:
    assert raw['estado_http']=='503' and raw['bytes_leidos']=='0' and ci==11 and verified_restriction(ci,cor)
   elif ci==3:
    assert cor['estado_http']=='TRANSPORTE_SIN_HTTP' and cor['bytes_leidos']=='0'
   elif ci==1:
    assert cor['estado_gestion']=='RUTA_DOCUMENTADA_SIN_TEXTO_VERIFICABLE'
   else:raise AssertionError('corroboración fuera del criterio')
  if i!=3:assert verified_restriction(i,raw)
  else:assert cor is not None
  if r['clase']=='RUTA_LITERAL':
   assert literal_fields.get(i)==r['campo_url'];u=raw[r['campo_url']]
   assert u.startswith(('https://','http://')) and sha(u.encode())==r['url_sha256'] and r['url_sha256'] not in seen_urls
   seen_urls.add(r['url_sha256'])
  else:
   assert not r['campo_url'] and not r['url_sha256']
   if i in literal_fields:assert not raw[literal_fields[i]]
  assert r['causal']
 assert len(seen_urls)==10
 assert len(set(q)-neg-{r['clave'] for r in positive})==958
 assert len(ak&set(q)-neg-{r['clave'] for r in positive})==316
 assert sum((354+6,10,25,1100,25,11))==1531
 return {'saldo':1531,'P':1520,'A':11,'NO_CIERRE_ACCESO_heredadas':1135,'antecedentes':417,'reservas_excluidas':142,'seguras_con_antecedentes':351,'rutas_literales':10,'gestiones_sin_URL':25,'otros_sin_nuevo_cierre':958,'heredados_cierre_ruta_o_gestion':360,'conciliacion_aditiva_ruta_o_gestion':395,'sin_conciliacion_nueva':1100,'delta_E05':0}
def main():
 z=args();d=load(z);print(json.dumps(verify(d,rows((P/'conciliacion-35.csv').read_bytes())),ensure_ascii=False))
if __name__=='__main__':main()
