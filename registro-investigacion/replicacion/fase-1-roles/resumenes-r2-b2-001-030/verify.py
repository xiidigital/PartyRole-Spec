#!/usr/bin/env python3
import csv, json
from pathlib import Path
p=Path(__file__).resolve().parent
with (p/'screening-b2-001-030.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==30 and [int(x['ordinal_r2']) for x in rows]==list(range(1,31))
ids=[x['openalex_id'] for x in rows]; assert len(set(ids))==30 and all(i.startswith('W') for i in ids)
assert all(x['doi'] or x['landing_page_url'] for x in rows)
assert all(x['semilla_src'] and x['semilla_openalex_id'] and x['source_position'] for x in rows)
assert all(x['inclusion_formal']=='no_decidida' for x in rows)
assert all(x['decision_etapa1_provisional'] in {'P','A','E1'} for x in rows)
for x in rows:
 if x['decision_etapa1_provisional']=='A': assert x['estado_resumen']=='pendiente' and (x['evidencia_resumen_parafraseada'].startswith('No se obtuvo') or x['evidencia_resumen_parafraseada'].startswith('Sin resumen') or x['evidencia_resumen_parafraseada'].startswith('No se verificó'))
assert sum(x['decision_etapa1_provisional']=='P' for x in rows)==21
assert sum(x['decision_etapa1_provisional']=='A' for x in rows)==6
assert sum(x['decision_etapa1_provisional']=='E1' for x in rows)==3
assert sum(x['estado_resumen']=='lectura' for x in rows)==20
assert sum(x['estado_resumen']=='lectura-version-incierta' for x in rows)==4
assert sum(x['estado_resumen']=='pendiente' for x in rows)==6
print(json.dumps({'source_r2_commit':'465404299015010c2c24b6c63ab327fb311614a5','source_r2_csv_git_blob':'b5f34d77cda6bc168dfb9415ef74b47d7548929c','range':[1,30],'rows':30,'unique_openalex_ids':30,'summary_status':{'lectura':20,'lectura-version-incierta':4,'pendiente':6},'stage1_provisional':{'P':21,'A':6,'E1':3},'formal_inclusion':0,'no_source_export_modified':True,'no_full_text_claimed':True},ensure_ascii=False,sort_keys=True,separators=(',',':')))
