#!/usr/bin/env python3
"""Cotejo exacto de nueve W históricos y once DOI de bibliografía."""
import argparse,csv,hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
FASE=Path('registro-investigacion/replicacion/fase-1-roles')
INDEX=FASE/'e05-salientes-indexadas-198-20261226'
ROD=FASE/'e05-salientes-rodantes-20261226'
ANCHORS={
INDEX/'p23-priority.csv':'0cd624586fa5be380c6910d50aa8eeb5033c18dc',
INDEX/'p23-local-abstract-audit.csv':'5bc4e572fc8aa583aadb2da5ab5beb4960ef8d2f',
INDEX/'full-intersection-v2-w1241.csv':'6dee9d0391c9b9c4e3cd305616b1942b7e8c54b3',
ROD/'enumeracion-rodante.csv':'3aea8a39457155528dd375eafae0154715132b1a',
ROD/'enlaces-catalogo-cotejados.csv':'097fd88d7d655db5a96de0e7a924e04a524964fb',
Path('02-bibliografia/fuentes.csv'):'5e1935689e6f4aacbee51956f0818a9514056ee4',
Path('registro-investigacion/piloto.csv'):'0a8f57e5dd9e8509c17281490faf5d7c713ad2d2',
}
RESERVAS={
'W1542600392':'IMPEDIMENTO_HISTORICO_NO_REINTENTAR',
'W1549434660':'IMPEDIMENTO_HISTORICO_NO_REINTENTAR',
'W1978812883':'LOCALIZADOR_ARCHIVADO_SIN_RESUMEN_ASIGNABLE',
'W1986158028':'IMPEDIMENTO_HISTORICO_NO_REINTENTAR',
'W2008710717':'IMPEDIMENTO_HISTORICO_NO_REINTENTAR',
'W2009390327':'LOCALIZADOR_ARCHIVADO_SIN_RESUMEN_ASIGNABLE',
'W229104840':'NO_SE_ABRE_PERTINENCIA_NO_ACREDITADA',
'W2406101076':'SIN_DOI_NI_RUTA_PRIMARIA_IDENTIFICADA',
'W2492414288':'IMPEDIMENTO_HISTORICO_NO_REINTENTAR',
}
RUTAS={5:'VERIFICACION_ANTI_BOT_NO_REINTENTAR',24:'VERIFICACION_ANTI_BOT_NO_REINTENTAR',
       10:'SIN_RESPUESTA_AUDITABLE_NO_REINTENTAR',13:'SIN_RESPUESTA_AUDITABLE_NO_REINTENTAR',
       33:'SIN_RESPUESTA_AUDITABLE_NO_REINTENTAR',37:'SIN_RESPUESTA_AUDITABLE_NO_REINTENTAR'}
def gitsha(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def main(s):
 for p,sha in ANCHORS.items(): assert gitsha((s/p).read_bytes())==sha
 raw=rows(s/INDEX/'p23-priority.csv');aa=rows(s/INDEX/'p23-local-abstract-audit.csv');cross=rows(s/INDEX/'full-intersection-v2-w1241.csv')
 assert len(raw)==23 and len({r['referenced_work_id'] for r in raw})==23 and len(aa)==14
 aaids={r['work_id'] for r in aa};assert len(aaids)==14 and aaids<={r['referenced_work_id'] for r in raw}
 rem=[r for r in raw if r['referenced_work_id'] not in aaids];assert {r['referenced_work_id'] for r in rem}==set(RESERVAS)
 cm={r['referenced_work_id']:r for r in cross};assert len(cm)==1241
 cat=(s/'02-bibliografia/fuentes.csv').read_text().casefold()
 pilot=(s/'registro-investigacion/piloto.csv').read_text().casefold()
 ids={r['id'].casefold() for r in rows(s/'registro-investigacion/piloto.csv')}
 out=[]
 for r in rem:
  k=r['referenced_work_id'];c=cm[k]
  assert c['current_official_status']==r['current_status']=='P' and c['cohort_membership']==r['cohort_membership']=='IN_FROZEN_2346'
  assert c['indexed_reference_appearances']==r['reference_appearances']=='1' and c['matched_canonical_key']==r['canonical_key']
  assert k.casefold() not in ids and c['matched_canonical_key'].casefold() not in ids
  out.append(dict(grupo='W_P_HISTORICO',identidad=k,doi=r['doi'],clave=r['canonical_key'],origen=r['citing_i_ids'],locator=c['historical_evidence_locators'],estado_corte='P',resultado=RESERVAS[k],efecto='SIN_DECISION_NUEVA'))
 rr=[x for x in rows(s/ROD/'enumeracion-rodante.csv') if x['fuente_catalogo']=='SRC-0179' and x['dois_literales']]
 assert len(rr)==11 and len({x['dois_literales'] for x in rr})==11
 assert set(RUTAS)<={int(x['ordinal']) for x in rr}
 for x in rr:
  d=x['dois_literales'].casefold()
  assert d not in cat and d not in pilot
  assert all(not x[k] for k in ('coincidencias_DOI_catalogo','coincidencias_DOI_inventario','coincidencias_DOI_cruce364','coincidencias_DOI_sem1708'))
  out.append(dict(grupo='SALIENTE_TELANG',identidad='',doi=d,clave='',origen=x['fuente_catalogo'],locator=x['localizador'],estado_corte='SIN_ENLACE_EXACTO',resultado=RUTAS.get(int(x['ordinal']),'NO_SE_PRIORIZA_RUTA_EN_ESTE_CORTE'),efecto='SIN_DECISION_NUEVA'))
 assert len(out)==20
 with (ROOT/'destinos-20.csv').open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
 print('20 destinos, 9 P y 11 DOI sin enlace exacto; seis gestiones sin texto, ningún dictamen nuevo.')
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--snapshot-dir',required=True);main(Path(a.parse_args().snapshot_dir))
