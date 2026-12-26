#!/usr/bin/env python3
"""Comprobación local de las anclas y registros de las tres rutas."""
import argparse,csv,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE=Path('registro-investigacion/replicacion/fase-1-roles')
CAMP=BASE/'campana-metadata-e05-pd-1969-local-20261223'
def rows(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def main(s):
 for a in json.loads((ROOT/'anclas.json').read_text()):
  b=(s/a['ruta']).read_bytes()
  assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==a['blob']
 adj=rows(s/CAMP/'adjudicacion-lotes-L01-L05-detallada.csv')
 led=rows(s/CAMP/'response-ledger.csv')
 tab=rows(ROOT/'rutas.csv')
 assert len(tab)==len({x['identidad'] for x in tab})==3
 for r in tab:
  i=int(r['fila_adjudicacion_y_ledger'])-2;a=adj[i];l=led[i]
  assert r['identidad']==a['identidad']==l['identidad']
  assert r['w_archivado']==a['id_openalex_respuesta']==l['id_openalex_respuesta']
  assert r['doi_metadatos'].lower()==a['doi_respuesta_primario'].lower()==l['doi_respuesta'].lower()
  assert r['consulta_metadatos']==a['call_id']==l['call_id']
  assert a['decision_actual']==r['estado_cientifico']=='P' and l['http']=='200'
  assert r['resultado_ruta_primaria'] in {'PAGINA_PRIMARIA_CON_RESUMEN_TEXTO_RESTRINGIDO','RUTA_SIN_RESPUESTA_AUDITABLE'}
 b=rows(s/BASE/'e05-ajeno-840-20261226/puentes-tuple-exacta.csv')[2]
 assert b['identidad_archivada']=='SRC-007' and b['doi_e05']=='10.2307/3857210' and b['doi_archivado']=='10.5840/10.2307/3857210'
 assert b['decision_piloto_archivada']==b['decision_semantica_archivada']=='P'
 print('Tres identidades y anclas verificadas; tres P, sin nueva consulta.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--snapshot-dir',required=True);main(Path(p.parse_args().snapshot_dir))
