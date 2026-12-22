#!/usr/bin/env python3
"""Verificación read-only de la adjudicación E1 y la lista dirigida de 37."""
import csv,hashlib,json
from collections import Counter
from pathlib import Path
R=Path(__file__).resolve().parent
ROOT=R.parents[3]
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def check(a,p,eval_rows,disp,screen):
 assert len(a)==66 and len({x['id'] for x in a})==66,'omisión/duplicación entre 66 propuestas'
 assert Counter(x['dictamen_aditivo_e05'] for x in a)==Counter({'E1_ETAPA1_ADJUDICADA_E05':60,'P_ABIERTA_E05_ANTE_DUDA':6})
 s={x['citante_id']:x for x in screen}; e={x['citante_id']:x for x in eval_rows};d={x['citante_id']:x for x in disp}
 for x in a:
  cid=x['id']; assert cid in s and cid in e and cid in d
  assert x['titulo_exacto']==d[cid]['titulo'] and x['doi_confirmado_en_registro']==d[cid]['doi']
  assert x['decision_historica_r5']==s[cid]['decision_titular']=='P'
  expected_loc={f"{z['semilla_id']}:p{z['pagina']}:o{z['ordinal']}" for z in screen if z['citante_id']==cid}
  assert set(x['localizador_r5'].split(' ; '))==expected_loc
  assert x['propuesta_aditiva_previa']=='E1_PROPUESTA_TITULAR'
  assert x['evidencia_admitida'] and x['causa_y_razonamiento'] and x['pieza_minima_siguiente']
  if x['dictamen_aditivo_e05']=='E1_ETAPA1_ADJUDICADA_E05':
   assert 'E1' in x['consecuencia'] and 'Título/metadatos' in x['evidencia_admitida']
  else:
   assert 'E-05 ordena pasar a texto' in x['consecuencia'] and cid in {'W3183471112','W4411614679','W4413680168','W4415369499','W7167806904','W7197011458'}
 assert len(p)==37 and len({x['id'] for x in p})==37,'omisión/duplicación en prioridades'
 expected={x['citante_id'] for x in disp if x['disposicion_editorial']=='MECANISMO_TECNICO_POTENCIAL'} | {x['citante_id'] for x in eval_rows if x['decision_titular_aditiva']=='P_TITULAR_A_RESUMEN'}
 assert {x['id'] for x in p}==expected,'la lista no coincide con 29 P + 8 mecanismos'
 assert Counter(x['clase_de_entrada'] for x in p)==Counter({'RESUMEN_TEXTO_NECESARIO':29,'MECANISMO_TECNICO_POTENCIAL':8})
 assert sum(bool(x['doi_si_consta']) for x in p)==31
 assert sum(x['valor_para_modelo'].startswith('directo') for x in p)==18
 assert all(x['pieza_minima_y_locator_requerido'] and x['resultado_que_cambiaria'] and x['prioridad_y_limite'] for x in p)
 for bad in (a[:-1],a+[a[0]]):
  try: assert len(bad)==66 and len({x['id'] for x in bad})==66
  except AssertionError: pass
  else: raise AssertionError('negativo omisión/duplicidad E1 no detectado')
 bad=[dict(x) for x in a];bad[0]['dictamen_aditivo_e05']='E2_POR_TITULO'
 try: assert Counter(x['dictamen_aditivo_e05'] for x in bad)==Counter({'E1_ETAPA1_ADJUDICADA_E05':60,'P_ABIERTA_E05_ANTE_DUDA':6})
 except AssertionError: pass
 else: raise AssertionError('negativo de regla/etiqueta E05 no detectado')
 badp=p[:-1]+[dict(p[0])]
 try: assert len({x['id'] for x in badp})==37
 except AssertionError: pass
 else: raise AssertionError('negativo de identidad/duplicidad en prioridades no detectado')
 return True

def main():
 a=read(R/'adjudicacion-e1-titular-e05-r5.csv');p=read(R/'prioridad-37-mecanismos-r5.csv')
 e=read(R/'evaluacion-titular-integral-r5.csv');d=read(R/'disposicion-editorial-r5.csv');s=read(R/'cribado-r5.csv')
 check(a,p,e,d,s)
 summary=json.loads((R/'resumen-adjudicacion-prioridad-r5.json').read_text(encoding='utf-8'))
 assert summary['adjudicacion']['propuestas_e1_revisadas']==66
 assert summary['adjudicacion']['e1_etapa1_adjudicadas']==60
 assert summary['adjudicacion']['retenidas_p_por_duda']==6
 assert summary['mecanismos']['registros']==37 and summary['mecanismos']['nucleo_directo_priorizado']==18
 assert summary['adjudicacion']['seleccion_oficial_modificada'] is False and summary['adjudicacion']['historico_r5_modificado'] is False
 c=summary['citas_entrantes']
 assert c['official_I_ids']==30 and c['seed_receipts_before_this_r5_correction']==15
 assert set(c['r5_receipt_seed_ids'])==set(c['previously_missing_ids']) and c['r5_seed_match_is_exact'] is True
 assert c['r5_pages_http_200']==17 and c['r5_seed_receipts_added']==15 and c['seed_receipts_after_r5']==30
 assert c['full_citation_round_complete'] is False
 for x in summary['fuentes']:
  assert hashlib.sha256((ROOT/x['path']).read_bytes()).hexdigest()==x['sha256'],f"fuente cambió: {x['path']}"
 print('OK: recibos entrantes de semilla 30/30 (R5 añadió las 15 IDs sin recibo); la ronda de citas completa sigue abierta. 66 dictámenes E05 (60 E1 etapa 1, 6 P ante duda); cero E2 por título; 37 IDs exactos (29 P + 8 mecanismos; 18 núcleo priorizado y 19 contexto/posible redundancia); DOI, identidades, causas y piezas mínimas; negativos de omisión, duplicidad y etiqueta; solo lectura.')
if __name__=='__main__':main()
