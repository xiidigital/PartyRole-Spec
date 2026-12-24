#!/usr/bin/env python3
"""Consolida cotejo local #241/#249 y formaliza solo ocho E1 con texto, offline."""
import csv,io,json,re,hashlib,subprocess
from pathlib import Path
from collections import Counter
OUT=Path(__file__).resolve().parent
ROOT=Path(__file__).resolve().parents[4]
MAIN='8143925a40c3157b96a46313f1eb6dd7de0d78a2'
P249='98d86b54fd9ea936cbdb37fbde5b14e67faad0df'
P='registro-investigacion/replicacion/fase-1-roles/'
BASE=P+'salientes-30i-20261221/'
P249DIR=P+'consolidado-cierre-e05-20261222/'

def blob(rev,path):return subprocess.check_output(['git','show',f'{rev}:{path}'],cwd=ROOT)
def rows(data):return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline='')))
def norm(x):return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def writecsv(name,records,fields):
 with (OUT/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore',lineterminator='\n');w.writeheader();w.writerows(records)
def main():
 aliases={'W2038429440':'SRC-0001','W7250647378':'SRC-0002','W3135634956':'SRC-0003'}
 normalize=lambda x:aliases.get(x,x)
 # Reconstruir el conjunto histórico de 38 desde las cuatro fuentes versionadas.
 old=[]
 raw=blob(MAIN,BASE+'referencias-dirigidas.csv')
 for line,row in enumerate(rows(raw),2):old.append({'origen_id':row['origen_id'],'destino_id':row['destino_id'],'fuente':'referencias-dirigidas.csv','localizador':row.get('evidencia_localizador',''),'linea':str(line)})
 for fn in ['adenda-12-pares-documentales.md','adenda-seis-origenes.md','adenda-dos-origenes-finales.md']:
  text=blob(MAIN,BASE+fn).decode('utf-8')
  for line,rawline in enumerate(text.splitlines(),1):
   m=re.match(r'^\|\s*`?(W\d+|SRC-\d+)`?\s*\|\s*`?(W\d+|SRC-\d+)`?\s*\|\s*(.*?)\s*\|',rawline)
   if m:old.append({'origen_id':m.group(1),'destino_id':m.group(2),'fuente':fn,'localizador':m.group(3),'linea':str(line)})
 oldkeys=[(normalize(r['origen_id']),normalize(r['destino_id'])) for r in old]
 assert len(old)==38 and len(set(oldkeys))==38,(len(old),len(set(oldkeys)))
 writecsv('aristas-38-pr241.csv',old,['origen_id','destino_id','fuente','localizador','linea'])
 new=rows((OUT/'pares-salientes-unicos.csv').read_bytes())
 newkeys={(normalize(r['origin_id']),normalize(r['destination_id'])) for r in new}
 overlap=set(oldkeys)&newkeys
 cross=[]
 oldset=set(oldkeys)
 for r in new:
  k=(normalize(r['origin_id']),normalize(r['destination_id']))
  cross.append({'origen_id':r['origin_id'],'destino_id':r['destination_id'],'origen_cohorte':r['cohort'],'coincide_con_38_pr241':'sí' if k in oldset else 'no','par_normalizado':k[0]+'>'+k[1]})
 assert len(newkeys)==58 and len(overlap)==0
 writecsv('cruce-58-vs-38-pr241.csv',cross,['origen_id','destino_id','origen_cohorte','coincide_con_38_pr241','par_normalizado'])
 # Las 19 filas de adjudicación local se conservan; solo el grupo E1 con pasaje y P de etapa 1 entra al piloto.
 adjud_path=P249DIR+'adjudicacion-19.csv'
 adjud_raw=blob(P249,adjud_path); (OUT/'adjudicacion-19-fuente.csv').write_bytes(adjud_raw)
 adjud=rows(adjud_raw)
 assert len(adjud)==19
 e1=[r for r in adjud if r['decision_formal_o_estado']=='E1' and r['etapa']=='etapa 2']
 retained=[r for r in adjud if r not in e1]
 assert len(e1)==8 and Counter(r['decision_formal_o_estado'] for r in retained)==Counter({'P':7,'I_PROPUESTA_RETENIDA':4})
 final=rows(blob(P249,P+'consolidado-907-propuestas-20261222/adjudicacion-final.csv'))
 final_by_group={r['grupo']:r for r in final}
 pilot_path='registro-investigacion/piloto.csv'; pilotraw=blob(MAIN,pilot_path); pilot=rows(pilotraw)
 assert len(pilot)==318 and sum(r['etapa2']=='I' for r in pilot)==73
 exact_ids={r['id'] for r in pilot}
 exact_dois={norm(r['id']) for r in pilot if '/' in (r['id'] or '')}
 appended=[]; out=[]
 for r in e1:
  fid=r['id_fuente_versionada']
  m=re.search(r'W\d+',fid or '')
  pid=m.group(0) if m else norm(r['doi'])
  assert pid and pid not in exact_ids and norm(r['doi']) not in exact_dois,(r['grupo'],pid,r['doi'])
  source_file,loc=r['fuente_localizada'].rsplit(':L',1)
  source_raw=blob(P249,source_file)
  source_text=io.StringIO(source_raw.decode('utf-8-sig'),newline='')
  reader=csv.DictReader(source_text)
  located=[(row,reader.line_num) for row in reader if row.get('grupo')==r['grupo']]
  assert len(located)==1, (r['grupo'],source_file)
  sr,physical_end=located[0]
  assert str(physical_end)==loc, (r['grupo'],loc,physical_end)
  base=final_by_group[r['grupo']]
  assert base.get('coincidencia_piloto_id')=='no' and base.get('coincidencia_piloto_doi')=='no',(r['grupo'],base.get('coincidencia_piloto_id'),base.get('coincidencia_piloto_doi'))
  reason1=base.get('motivo_revision') or ('P de etapa 1 preservada; revaluación textual consignada en adjudicación-19.csv.')
  row={'fecha':'2026-12-22','responsable':'César Benjamín','id':pid,'etapa1':'P','motivo':reason1,'etapa2':'E1','pendiente':'','duplicado_de':'','motivo_etapa2':f"#249 adjudicacion-19.csv: {r['motivo']} Fuente exacta: {r['fuente_exacta']}"}
  appended.append(row)
  out.append({'grupo':r['grupo'],'id_piloto':pid,'doi':r['doi'],'decision':'E1','etapa':'etapa 2','decision_fuente':r['decision_formal_o_estado'],'localizador':r['fuente_exacta'],'motivo_etapa1_preservado':reason1,'motivo_etapa2':r['motivo'],'fuente_decision_base':r['fuente_localizada'],'estado_base':base['estado_adjudicacion'],'no_duplicado_piloto':'ID y DOI exactos ausentes del piloto; cruce fuente no/no'})
 writecsv('formalizacion-8-e1.csv',out,list(out[0]))
 # Conservar las otras once propuestas, sin escribirlas al piloto ni adjudicarlas.
 keep=[]
 for r in retained:
  keep.append({'grupo':r['grupo'],'doi':r['doi'],'decision_propuesta':r['decision_formal_o_estado'],'etapa':r['etapa'],'evidencia':r['evidencia'],'fuente_exacta':r['fuente_exacta'],'motivo':r['motivo'],'fuente_localizada':r['fuente_localizada'],'procedencia':r['procedencia'],'id_fuente_versionada':r['id_fuente_versionada'],'estado':'conservada sin cambio; no se añade a piloto'})
 writecsv('retenciones-7p-4i.csv',keep,list(keep[0]))
 # Construir piloto propuesto preservando byte por byte el prefijo histórico de 318 registros.
 buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=list(pilot[0]),extrasaction='ignore',lineterminator='\n')
 w.writerows(appended)
 old=pilotraw if pilotraw.endswith(b'\n') else pilotraw+b'\n'
 proposed=old+buf.getvalue().encode('utf-8')
 (OUT/'piloto-historico-318.csv').write_bytes(pilotraw)
 (OUT/'piloto-propuesto-326.csv').write_bytes(proposed)
 prows=rows(proposed)
 assert len(prows)==326 and sum(x['etapa2']=='I' for x in prows)==73 and sum(x['etapa2']=='E1' for x in prows)==41
 assert proposed.startswith(pilotraw)
 summary={'corte_main':MAIN,'head_fuente_249':P249,'corte_seleccion':{'pilot_historico':318,'nuevas_etapa2_E1':8,'piloto_propuesto':326,'I_sin_cambio':73,'E1_etapa2_historicas_y_nuevas':41,'P_retenidas_fuera_del_piloto':7,'I_propuestas_retenidas_fuera_del_piloto':4},'citas_salientes':{'pr241_pares_unicos':38,'salientes_43_pares_unicos':58,'interseccion_exacta_normalizada':0,'union':96,'origenes_43_con_traza':27,'origenes_43_sin_traza_local':16,'alias_explicitos_usados':aliases,'normalizacion_por_titulo':False},'integridad':{'historico_318_prefijo_byte_a_byte':True,'ocho_ids_e1_unicos_en_piloto':True,'no_se_edito_piloto_base':True,'no_consultas_externas':True,'no_pr_remotos':True},'limites':['Las decisiones E1 se registran en etapa 2, permitida por el protocolo y con precedente de treinta y tres filas P→E1 ya presentes en el piloto.','No se altera la base 318 filas en el checkout; el piloto 326 es una propuesta local de este lote.','El corte de 30 identidades históricas conserva SRC-* y no tiene DOI en la tabla histórica; no se resuelve equivalencia por título.','Los 11 casos P/I retenidos no se incorporan ni se convierten en decisiones formales.','El balance de citas cuenta evidencia dirigida, no lecturas exhaustivas de las 73 obras.']}
 (OUT/'saldo-post249.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':main()
