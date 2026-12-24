#!/usr/bin/env python3
import csv, hashlib, json
from pathlib import Path
p=Path(__file__).resolve().parent
with (p/'screening-b2-001-030.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
assert len(rows)==30 and [int(x['ordinal_r2']) for x in rows]==list(range(1,31))
source_rows=[json.loads(line) for line in (p/'source-rows.jsonl').read_text(encoding='utf-8').splitlines() if line.strip()]
manifest=json.loads((p/'manifest.json').read_text(encoding='utf-8'))
repo=p.parents[3]
source_path=repo/'registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-02.csv'
source_bytes=source_path.read_bytes()
git_blob=hashlib.sha1(b'blob '+str(len(source_bytes)).encode()+b'\0'+source_bytes).hexdigest()
assert git_blob==manifest['source_git_blob']
with source_path.open(encoding='utf-8',newline='') as f: source_export=list(csv.DictReader(f))
source_export=[x for x in source_export if x['canonical_ordinal'].isdigit() and 1<=int(x['canonical_ordinal'])<=30]
source_fields={
 'ordinal_r2':'canonical_ordinal',
 'openalex_id':'openalex_id',
 'doi':'doi',
 'semilla_src':'seed_src',
 'semilla_openalex_id':'seed_openalex_id',
 'source_position':'source_position'
}
assert len(source_rows)==30
source_ordinals=[int(x['canonical_ordinal']) for x in source_rows]
assert source_ordinals==list(range(1,31))
source_by_ordinal={x['canonical_ordinal']:x for x in source_rows}
assert len(source_by_ordinal)==30
export_by_ordinal={x['canonical_ordinal']:x for x in source_export}
assert len(source_export)==30 and len(export_by_ordinal)==30
assert manifest['source_head']=='465404299015010c2c24b6c63ab327fb311614a5'
assert manifest['source_file']=='registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-02.csv'
assert manifest['source_git_blob']=='b5f34d77cda6bc168dfb9415ef74b47d7548929c'
def provenance_mismatches(record, source):
 return [field for field, source_field in source_fields.items() if record[field] != source[source_field]]
ids=[x['openalex_id'] for x in rows]; assert len(set(ids))==30 and all(i.startswith('W') for i in ids)
assert all(x['doi'] or x['landing_page_url'] for x in rows)
assert all(x['semilla_src'] and x['semilla_openalex_id'] and x['source_position'] for x in rows)
for row in rows:
 source=source_by_ordinal[row['ordinal_r2']]
 assert not provenance_mismatches(row,source)
 export=export_by_ordinal[row['ordinal_r2']]
 assert all(row[field]==export[source_field] for field,source_field in source_fields.items())
 assert all(source[source_field]==export[source_field] for source_field in source_fields.values())
 # Mutar por separado cada campo de procedencia debe invalidar esa fila.
 for field in source_fields:
  mutated=dict(row)
  mutated[field]='__mutation__' if row[field]!='__mutation__' else '__mutation__2'
  assert field in provenance_mismatches(mutated,source)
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
print(json.dumps({'source_r2_commit':'465404299015010c2c24b6c63ab327fb311614a5','source_r2_csv_git_blob':git_blob,'source_export_verified':True,'source_export_rows':30,'source_fields_compared':6,'range':[1,30],'rows':30,'unique_openalex_ids':30,'summary_status':{'lectura':20,'lectura-version-incierta':4,'pendiente':6},'stage1_provisional':{'P':21,'A':6,'E1':3},'formal_inclusion':0,'no_source_export_modified':True,'no_full_text_claimed':True},ensure_ascii=False,sort_keys=True,separators=(',',':')))
