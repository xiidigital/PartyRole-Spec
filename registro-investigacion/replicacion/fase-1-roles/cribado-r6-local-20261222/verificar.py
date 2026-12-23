#!/usr/bin/env python3
"""Verificación offline del cribado conservador de R6; sin red."""
from pathlib import Path
import csv,copy,hashlib,json,re
ROOT=Path(__file__).resolve().parent
CANDIDATES=set('''W138903136 W1442901385 W1450349120 W1483390608 W1483696355 W1491346139 W1492932702 W1527441383 W1528877720 W1575951608 W1591008825 W1602036692 W179473293 W179644694 W1802224448 W1890627285 W1966018767 W196995118 W1977397809 W1981364207 W198268239 W1990270039 W199211904 W1992203727 W2018506819 W2019613827 W2019818855 W2020994149 W2025926965 W2036063573 W2040232584 W2041237366 W2041325404 W2042063428 W2046385309 W205117150 W2057715071 W2062421057 W2072556822 W2078788730 W2082310090 W2090252184 W2092533205 W2094537110 W2095081574 W2104589278 W2130771497 W2134606428 W2144686384 W2147241500 W2151636505 W2155481155 W2155869075 W2161275414 W2171601405 W2182197693 W2252909801 W2333310372 W2338242991 W2402249027 W2406676673 W2464251954 W2508474423 W2523970947 W2548666829 W2552935045 W2555714974 W2577367772 W2618893265 W2735165934 W2746567383 W2771275317 W2771870966 W2792053886 W2883468423 W2883853682 W2887311268 W2887843368 W2899105937 W2900166232 W2998715222 W3004736792 W3081814696 W3115246591 W3150570724 W3196590837 W4214933269 W4230066986 W4241356014 W4285255834 W4288038967 W4288040118 W4292805535 W4306290508 W4309648030 W4312091783 W4315851356 W4327798551 W4381432562 W4384405723 W4386809973 W4387319252 W4387776124 W4389238056 W4391898363 W4391951280 W4391957742 W4394769426 W4399295847 W4401702876 W4411095839 W4414843636 W4415012903 W631651997 W7092188225 W7117150036 W7117307878 W7128537679 W7134229113 W7143420464 W7146945997 W7147140136 W7147657184 W7148732515 W7148801524 W7151959846 W7152546781 W7157077791 W7160382256 W7163068672 W7165056706 W7165057550 W7166551830 W7202421567 W7203686538 W7204453864 W7211929928 W7217895781 W7220161574 W7239508244 W7239533135 W7239600163 W7239611147 W794580144 W93579860'''.split())
assert len(CANDIDATES)==145
SIGNAL=re.compile(r'\b(agent\w*|multi-agent|multiagent\w*|role\w*|party|parties|actor\w*|identit\w*|ontolog\w*|organiz\w*|organisation\w*|social|stakeholder\w*|participant\w*|participat\w*|relational|relation\w*|relationship\w*|collaborat\w*|cooperat\w*|negotiat\w*|contract\w*|governance|context\w*|swarm\w*|service composition|human-centred|human-centered|access control|modeling|modelling|conceptual|semantic\w*|knowledge graph|knowledge-based|\bBDI\b)\b',re.I)
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def physical_rows(path):
 out=[]
 with path.open(encoding='utf-8-sig',newline='') as f:
  rd=csv.DictReader(f)
  for row in rd:out.append((rd.line_num,row))
 return out
def valid(result,source,expanded):
 assert len(result)==len(source)==1467
 assert len({r['id_openalex'] for r in result})==1467
 bysrc={r['citing_openalex_id']:r for _,r in source}; byexp={r['citing_openalex_id']:r for _,r in expanded}
 assert set(bysrc)==set(byexp)=={r['id_openalex'] for r in result}
 for out in result:
  ident=out['id_openalex']; raw=bysrc[ident]; full=byexp[ident]
  assert out['linea_fisica_cruce']==str(next(line for line,row in source if row['citing_openalex_id']==ident))
  assert out['doi']==raw['citing_doi'] and out['titulo']==raw['citing_title'] and out['anio']==raw['citing_publication_year']
  assert out['categoria_cruce']==full['categoria_corte']
  assert out['decision_previa']==full['decisiones_previas']
  assert out['incluido_en_145_propuestas']==('sí' if ident in CANDIDATES else 'no')
  if full['categoria_corte']!='NUEVA_SIN_COINCIDENCIA_EXACTA':assert out['decision_propuesta']=='HISTORICA_PRESERVADA'
  elif ident not in CANDIDATES:assert out['decision_propuesta']=='P_PENDIENTE'
  elif SIGNAL.search(raw['citing_title']):assert out['decision_propuesta']=='P_PENDIENTE'
  else:assert out['decision_propuesta']=='E1_ETAPA1_PROPUESTA'
 hist=[r for r in result if r['categoria_cruce']!='NUEVA_SIN_COINCIDENCIA_EXACTA'];new=[r for r in result if r['categoria_cruce']=='NUEVA_SIN_COINCIDENCIA_EXACTA']
 assert len(hist)==136 and len(new)==1331
 assert sum(r['coincide_R1_R5']=='no' for r in hist)==14
 assert sum(r['decision_propuesta']=='E1_ETAPA1_PROPUESTA' for r in result)==76
 assert sum(r['incluido_en_145_propuestas']=='sí' and r['decision_propuesta']=='E1_ETAPA1_PROPUESTA' for r in result)==76
 assert sum(r['incluido_en_145_propuestas']=='sí' and r['decision_propuesta']=='P_PENDIENTE' for r in result)==69
 assert not ({r['id_openalex'] for r in hist if r['coincide_R1_R5']=='no'} & CANDIDATES)
 extras=read(ROOT/'coincidencias-adicionales-14.csv')
 expected={r['id_openalex'] for r in hist if r['coincide_R1_R5']=='no'}
 assert {r['id_openalex'] for r in extras}==expected and len(extras)==14
 assert all(r['disposicion'].startswith('Se conserva') for r in extras)
 return {'filas':1467,'coincidencias_historicas':136,'nuevas_sin_match':1331,'coincidencias_adicionales':14,'solapamiento_adicional_con_145':0,'candidatas_145':145,'E1_titulo_propuestas':76,'P_candidatas':69,'P_nuevas_total':1255,'negativos':[]}
def main():
 raw=(ROOT/'fuente-cruce-a4.csv').read_bytes();assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()=='a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc'
 source=physical_rows(ROOT/'fuente-cruce-a4.csv');expanded=physical_rows(ROOT/'cruce-ampliado-1467.csv'); rows=read(ROOT/'cribado-1467.csv')
 res=valid(rows,source,expanded)
 negatives=[]
 x=copy.deepcopy(rows);x[0]['id_openalex']='W0000000000'
 try:valid(x,source,expanded)
 except AssertionError:negatives.append('sustitución de ID')
 else:raise AssertionError('aceptó sustitución de ID')
 x=copy.deepcopy(rows);x.pop()
 try:valid(x,source,expanded)
 except AssertionError:negatives.append('omisión de fila')
 else:raise AssertionError('aceptó omisión')
 x=copy.deepcopy(rows);x.append(copy.deepcopy(x[0]))
 try:valid(x,source,expanded)
 except AssertionError:negatives.append('duplicación de fila')
 else:raise AssertionError('aceptó duplicación')
 x=copy.deepcopy(rows);i=next(i for i,r in enumerate(x) if r['id_openalex']=='W2001082261');x[i]['decision_propuesta']='E1_ETAPA1_PROPUESTA'
 try:valid(x,source,expanded)
 except AssertionError:negatives.append('nueva decisión sobre coincidencia histórica adicional')
 else:raise AssertionError('aceptó adjudicar match histórico como nuevo')
 x=copy.deepcopy(rows);i=next(i for i,r in enumerate(x) if r['incluido_en_145_propuestas']=='sí' and r['decision_propuesta']=='P_PENDIENTE' and SIGNAL.search(r['titulo']));x[i]['decision_propuesta']='E1_ETAPA1_PROPUESTA'
 try:valid(x,source,expanded)
 except AssertionError:negatives.append('P estructural convertido a E1')
 else:raise AssertionError('aceptó reclasificar P estructural')
 res['negativos']=negatives;print(json.dumps(res,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
