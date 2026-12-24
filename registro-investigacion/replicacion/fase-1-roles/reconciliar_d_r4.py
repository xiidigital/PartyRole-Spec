#!/usr/bin/env python3
"""Concilia los 47 D aditivos con dictámenes ya registrados, sin cambiar entradas."""
import csv, hashlib, json, re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'cola-r4-resuelta-main-20261221.csv'
DOC=ROOT/'conciliacion-dudosos-r4-20261220.md'
P35=ROOT/'evaluacion-textual-r4-p-pendientes-20261221.csv'
OUT=ROOT/'evaluacion-disposiciones-r4-d-20261222.csv'
REPORT=ROOT/'evaluacion-disposiciones-r4-d-20261222.json'
PENDING={
 'W4417469616':('PENDIENTE_VERSION_EDITORIAL','Cotejar el capítulo Springer pp. 348–365 con el preprint y fijar pasaje de la edición editorial; ficha/preprint no lo sustituyen.'),
 'W4401395332':('PENDIENTE_TEXTO_COMPLETO','Obtener/cotejar el texto completo de IADIS para verificar cómo preserva etiquetas heredadas de rol en instancias; ficha/resumen insuficientes.'),
 'W7111630975':('PENDIENTE_TEXTO_EXACTO','Localizar/cotejar el texto portugués del título de autor único; el artículo inglés de distinta autoría no es sustituto.'),
 'W7125630934':('PENDIENTE_TEXTO_COMPLETO','Obtener/cotejar el PDF de la pieza r3311 para distinguir divulgación de una restricción aplicable.'),
 'W7163814251':('PENDIENTE_CAPITULO','Obtener/cotejar capítulo pp. 296–311 para evaluar las distinciones preservadas; resumen/ficha insuficientes.'),
 'W15871500':('PENDIENTE_TEXTO_COMPLETO','Cotejar el cuerpo de la edición exacta; solo resumen/bibliografía disponibles no permiten dictamen textual.'),
}
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def validate(rows,p_ids):
 ids=[r['id_openalex'] for r in rows]
 if len(rows)!=47 or len(set(ids))!=47:raise ValueError('omisión/duplicación en los 47 D')
 if set(ids)&p_ids:raise ValueError('solapamiento con las 35 P')
 groups=Counter(r['grupo_reconciliacion'] for r in rows)
 expected={'DISPOSICION_PREEXISTENTE_SUSTENTADA':36,'I_FORMAL_MAIN_REUTILIZABLE':5,'PENDIENTE_REAL':6}
 if groups!=Counter(expected):raise ValueError(f'grupos incorrectos: {dict(groups)}')
 main_i={r['id_openalex'] for r in rows if r['decision_formal_main']=='I'}
 if main_i!={'W4400020954','W4385073874','W4387492937','W4405376743','W4311858218'}:raise ValueError('conjunto I de main distinto')
 return groups

def main():
 queue=[r for r in read(SOURCE) if r['cribado_aditivo_r4']=='D']
 p_ids={r['id_openalex'] for r in read(P35)}
 doc_lines=DOC.read_text(encoding='utf8').splitlines();last={}
 for n,line in enumerate(doc_lines,1):
  for ident in re.findall(r'W\d+',line):last[ident]=n
 rows=[]
 for r in queue:
  ident=r['id_openalex'];line=last.get(ident)
  if not line:raise ValueError('sin referencia individual en el expediente: '+ident)
  if ident in PENDING: disposition,status,missing='PENDIENTE_REAL',PENDING[ident][0],PENDING[ident][1]
  elif r['decision_main']=='I': disposition,status,missing='I_FORMAL_MAIN_REUTILIZABLE','I_MAIN_REUTILIZABLE',''
  else: disposition,status,missing='DISPOSICION_PREEXISTENTE_SUSTENTADA','PROPUESTA_O_CONTROL_EN_EXPEDIENTE',''
  rows.append({'id_openalex':ident,'doi_normalizado':r['doi_normalizado'],'titulo':r['titulo'],'apariciones_r4':r['apariciones_r4'],'etiqueta_aditiva_historica':r['cribado_aditivo_r4'],'decision_formal_main':r['decision_main'] or 'SIN_DECISION_FORMAL','estado_reconciliado':status,'grupo_reconciliacion':disposition,'referencia_evidencia':f'conciliacion-dudosos-r4-20261220.md:ID {ident}:L{line}','faltante_exacto':missing,'resolucion_nueva_en_este_corte':'no','cambio_a_etiqueta_historica':'ninguno','cambio_a_seleccion_oficial':'ninguno'})
 groups=validate(rows,p_ids)
 negatives=[]
 for kind in ('omision','duplicacion'):
  altered=[dict(r) for r in rows]
  altered.pop() if kind=='omision' else altered.append(dict(altered[0]))
  try:validate(altered,p_ids)
  except ValueError:negatives.append(kind+' detectada')
  else:raise ValueError('falló control negativo '+kind)
 fields=list(rows[0])
 with OUT.open('w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
 info={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'evidence_doc_sha256':hashlib.sha256(DOC.read_bytes()).hexdigest(),'p35_sha256':hashlib.sha256(P35.read_bytes()).hexdigest(),'rows':len(rows),'unique_ids':len({r['id_openalex'] for r in rows}),'groups':dict(groups),'main_I_ids':sorted(r['id_openalex'] for r in rows if r['decision_formal_main']=='I'),'pending_ids':{k:v[0] for k,v in PENDING.items()},'disjoint_from_p35':True,'negative_controls':negatives,'historical_labels_changed':0,'formal_inclusions_added':0,'new_dispositions_created':0}
 REPORT.write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(info,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
