#!/usr/bin/env python3
import csv, json, hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = ROOT / 'registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222'
COHORTS = HERE / 'cohortes.csv'
I_ROWS = HERE / 'i-propuestas-localizadas.csv'
QUEUE = BASE / 'cola-identidades-exactas.csv'
EXPECTED_QUEUE_SHA = '97bfe03525a02d176d1c25fba0e57d3937bb58e4c2d5b43d7e188dfd3750b80f'

with COHORTS.open(encoding='utf-8-sig', newline='') as f:
    cohorts = list(csv.DictReader(f))
num_fields = ['identidades','apariciones','E1_propuesta','E1_etapa2_propuesta','E2_propuesta','I_propuesta','P','D_conservada']
for row in cohorts:
    for field in num_fields:
        row[field] = int(row[field])

all_totals = {field: sum(r[field] for r in cohorts) for field in num_fields}
by_name = {r['cohorte']: r for r in cohorts}
review_ids = sum(by_name[str(n)+'-'+str(n+99)]['identidades'] for n in [143,243,343,443,543,643,743]) + by_name['D-revisor']['identidades']
review_apps = sum(by_name[str(n)+'-'+str(n+99)]['apariciones'] for n in [143,243,343,443,543,643,743]) + by_name['D-revisor']['apariciones']
main_ids = by_name['1-71']['identidades'] + by_name['72-142']['identidades']
main_apps = by_name['1-71']['apariciones'] + by_name['72-142']['apariciones']
assert review_ids == 765 and review_apps == 772
assert main_ids == 142 and main_apps == 203
assert all_totals == {'identidades':907,'apariciones':975,'E1_propuesta':236,'E1_etapa2_propuesta':2,'E2_propuesta':8,'I_propuesta':20,'P':604,'D_conservada':37}
assert all_totals['E1_propuesta'] + all_totals['E1_etapa2_propuesta'] == 238

queue_sha = hashlib.sha256(QUEUE.read_bytes()).hexdigest()
assert queue_sha == EXPECTED_QUEUE_SHA, queue_sha
with QUEUE.open(encoding='utf-8-sig', newline='') as f:
    queue = list(csv.DictReader(f))
idx = {}
for row in queue:
    idx.setdefault(row['grupo_identidad_exacta'], []).append(row)
with I_ROWS.open(encoding='utf-8-sig', newline='') as f:
    i_rows = list(csv.DictReader(f))
assert len(i_rows) == 18
seen = set()
for row in i_rows:
    group = row['grupo']
    assert group not in seen, group
    seen.add(group)
    matches = idx.get(group, [])
    assert len(matches) == 1, (group, len(matches))
    assert matches[0]['doi'].casefold() == row['doi'].casefold(), (group, matches[0]['doi'], row['doi'])

print(json.dumps({'cohort_rows':len(cohorts),'reviewer_identities':review_ids,'reviewer_appearances':review_apps,'positions_1_142_identities':main_ids,'positions_1_142_appearances':main_apps,'total':all_totals,'known_I_rows':len(i_rows),'identity_join':'exact group + DOI; unique 1:1','queue_sha256':queue_sha},ensure_ascii=False,indent=2))
