import json,pathlib,urllib.parse,re,sys,copy
P=pathlib.Path
BASE='70e2433fe151035ccb880a4fec028c3eb882cd8d'
EXPECTED=['10.1007/s10270-003-0017-y','10.1007/3-540-36127-8_12','10.1109/icmas.1998.699041','10.3233/978-1-61499-910-2-127','10.1016/j.cogsys.2005.11.002','10.1007/3-540-44682-6_8','10.1007/s10270-024-01151-7','10.1016/0004-3702(95)00103-4','10.1145/2872427.2883018','10.1016/0004-3702(94)00007-n']
def validate(j,b):
 assert j['base_main']==b['base_main']==BASE and j['source_pr']==290
 rows=j['rows'];ev=b['evidence']
 assert len(rows)==len(ev)==10
 assert [r['ranking'] for r in rows]==list(range(1,11))
 assert [r['doi_normalizado'] for r in rows]==EXPECTED
 assert len(set(r['doi_normalizado'] for r in rows))==10
 assert j['counts']=={'referencias':10,'get_exactos':10,'http200':9,'http429':1,'doi_confirmados':9,'coincidencia_bibliografica':9,'textos_abiertos':0,'textos_evaluados':0,'nuevas_I_E':0,'nuevas_W':0,'nuevas_SRC':0,'nuevas_semillas':0,'delta_corpus':0,'delta_universo':0}
 anchors={a['path']:a['blob'] for a in j['anchors']}
 for i,r in enumerate(rows,1):
  e=ev[i-1];assert e=={k:r[k] for k in ['ranking','doi_normalizado','antecedentes_registrados','recibo']}
  d=r['doi_normalizado']; receipt=r['recibo']
  assert receipt['http']==(429 if i==7 else 200)
  assert receipt['method']=='GET' and receipt['attempts']==1 and receipt['redirects_followed']==0
  assert urllib.parse.unquote(receipt['url']).lower()=='https://api.crossref.org/works/'+d
  assert re.fullmatch('[a-f0-9]{64}',receipt['sha256'])
  assert r['antecedentes_registrados'] and r['pregunta_conceptual']
  assert r['antecedentes_registrados'][0]['citante']==r['cita_impresa_priorizada']['source']
  assert r['antecedentes_registrados'][0]['ordinal']==r['cita_impresa_priorizada']['ordinal']
  for l in r['antecedentes_registrados']:
   assert l['commit']==BASE and l['blob']==anchors[l['path']] and l['doi_impreso'].lower()==d
   assert re.fullmatch(r'\$\.sources\[\d+\]\.references\[\d+\]',l['locator'])
  assert r['texto_abierto'] is r['texto_evaluado'] is r['semilla_nueva'] is r['decision_I_E_nueva'] is False
  assert r['W_nueva'] is r['SRC_nueva'] is None and r['estado']=='P_REFERENCIA_SIN_ADJUDICAR'
  if i==7:
   assert receipt['bytes']==0 and receipt['sha256']=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
   assert r['metadatos'] is r['licencias_declaradas'] is r['enlaces_declarados_tipo_y_finalidad'] is None
   assert r['reintentar'] is False and r['indicio_acceso_posterior']=='NO_REINTENTAR_429'
  else:
   assert receipt['bytes']>0 and r['metadatos']['DOI'].lower()==d and receipt['response_locator']=='$.message'
   assert set(r['metadatos'])=={'DOI','title','type','publisher','container-title','volume','issue','page','published','published-print','published-online','issued','author','event_name'}
   assert all(set(a)<= {'given','family'} for a in r['metadatos']['author'])
  assert r['indicio_acceso_posterior']==({7:'NO_REINTENTAR_429',8:'LICENCIA_USUARIO_EDITOR_DECLARADA_VOR_NO_VERIFICADA',10:'LICENCIA_CC_BY_NC_ND_DECLARADA_VOR_NO_VERIFICADA'}.get(i,'SIN_ACCESO_ACREDITADO'))
 assert rows[2]['metadatos']['issued']['date-parts']==[[None]] and rows[2]['metadatos']['published'] is None
 assert 'subtítulo' in rows[8]['limite_edicion']
 assert any(l['URL']=='http://creativecommons.org/licenses/by-nc-nd/4.0/' and l['content-version']=='vor' for l in rows[9]['licencias_declaradas'])
 assert len(rows[9]['antecedentes_registrados'])==2
 return True
def main():
 j=json.loads(P('resolucion-10doi.json').read_text());b=json.loads(P('libro-evidencia.json').read_text())
 validate(j,b)
 def mutate(name,f):
  a=copy.deepcopy(j);c=copy.deepcopy(b);f(a,c)
  try:validate(a,c)
  except (AssertionError,KeyError,TypeError):return {'case':name,'rejected':True}
  raise RuntimeError('Mutación aceptada: '+name)
 def setv(path,val):
  def f(a,c):
   o=a
   for k in path[:-1]:o=o[k]
   o[path[-1]]=val
  return f
 negative=[
 mutate('duplicado',setv(['rows',1,'doi_normalizado'],EXPECTED[0])),
 mutate('doi_cambiado',setv(['rows',2,'doi_normalizado'],'10.1109/icmas.1998.699042')),
 mutate('429_como_200',setv(['rows',6,'recibo','http'],200)),
 mutate('texto_evaluado_desde_metadatos',setv(['rows',0,'texto_evaluado'],True)),
 mutate('adjudicacion_I_desde_metadatos',setv(['rows',0,'decision_I_E_nueva'],True)),
 mutate('W_inferida',setv(['rows',0,'W_nueva'],'W123')),
 mutate('ferber_fecha_inventada',setv(['rows',2,'metadatos','published'],{'date-parts':[[1998]]})),
 mutate('reintento_429',setv(['rows',6,'reintentar'],True)),
 mutate('licencia_abierta_inferida',setv(['rows',0,'indicio_acceso_posterior'],'LICENCIA_CC_BY_NC_ND_DECLARADA_VOR_NO_VERIFICADA')),
 mutate('delta_corpus_inventado',setv(['counts','delta_corpus'],10))
 ]
 print(json.dumps({'valid':True,'checks':{'rows':10,'doi_unique':10,'http200':9,'http429':1,'new_decisions':0,'delta_corpus':0},'negative':negative},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
