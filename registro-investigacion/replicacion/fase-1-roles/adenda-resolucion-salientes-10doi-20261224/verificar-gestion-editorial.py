import json,pathlib,copy,re
from verificar import validate as validate_metadata
P=pathlib.Path
def check(j,m,b):
 validate_metadata(m,b)
 assert j['base_main']==m['base_main'] and j['source_pr']==m['source_pr']
 assert j['counts']=={'gestiones_editoriales_exactas':1,'http403_editorial':1,'diferidas_sin_apertura':1,'pdf_obtenidos':0,'textos_evaluados':0,'licencias_corroboradas':0,'reintentos':0,'nuevas_I_E':0,'nuevas_W':0,'nuevas_SRC':0,'nuevas_semillas':0,'delta_corpus':0,'delta_universo':0}
 a=j['rank10'];c=j['rank8']
 assert a['doi']==m['rows'][9]['doi_normalizado'] and c['doi']==m['rows'][7]['doi_normalizado']
 assert a['ruta']=='https://linkinghub.elsevier.com/retrieve/pii/000437029400007N'
 assert c['ruta_primaria_declarada']=='https://linkinghub.elsevier.com/retrieve/pii/0004370295001034'
 assert a['http']==403 and a['type']=='text/html; charset=utf-8' and a['bytes']==195
 assert a['sha256']=='5b131ca14aa96311d3432b0062c7443d3b0e6346ec279bd376a75f0a76bcd5d7'
 assert a['reintentar'] is False and a['cierre']=='GESTION_ADMINISTRATIVA_RUTA_EXACTA_HTTP403'
 assert c['apertura_realizada'] is False and c['http'] is None and c['denegacion_propia'] is False and c['cierre']=='DIFERIDA_NO_DENEGADA'
 for r in (a,c):
  assert r['estado']=='P_REFERENCIA_SIN_ADJUDICAR'
  assert r['pdf_obtenido'] is r['texto_evaluado'] is r['licencia_corroborada'] is False
 # Los campos exactos de recibo son factuales; no cuerpo ni contenido original.
 assert set(a)=={'doi','ruta','http','type','bytes','sha256','utc','gestion','estado','cierre','reintentar','pdf_obtenido','texto_evaluado','licencia_corroborada'}
 assert set(c)=={'doi','ruta_primaria_declarada','gestion','estado','apertura_realizada','http','denegacion_propia','cierre','pdf_obtenido','texto_evaluado','licencia_corroborada'}
 assert m['counts']['get_exactos']==10 and m['counts']['http200']==9 and m['counts']['http429']==1
 return True
def main():
 j=json.loads(P('gestion-editorial-rank10.json').read_text());m=json.loads(P('resolucion-10doi.json').read_text());b=json.loads(P('libro-evidencia.json').read_text())
 check(j,m,b)
 neg=[]
 for name,section,key,value in [('rank8_denegado_sin_apertura','rank8','http',403),('rank8_apertura_inventada','rank8','apertura_realizada',True),('rank10_reintento','rank10','reintentar',True),('rank10_pdf_inventado','rank10','pdf_obtenido',True),('rank10_licencia_corroborada_sin_texto','rank10','licencia_corroborada',True),('rank10_inclusion','rank10','estado','I'),('mezclar_403_y_429','rank10','http',429),('publicar_cuerpo_original','rank10','body','original no permitido')]:
  a=copy.deepcopy(j);a[section][key]=value
  try:check(a,m,b)
  except (AssertionError,KeyError,TypeError):neg.append({'case':name,'rejected':True})
  else:raise RuntimeError('Mutación aceptada: '+name)
 print(json.dumps({'valid':True,'metadata_checks_unchanged':{'get':10,'http200':9,'http429':1},'editorial_checks':{'get':1,'http403':1,'deferred_not_denied':1,'pdf':0,'new_decisions':0},'negative':neg},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
