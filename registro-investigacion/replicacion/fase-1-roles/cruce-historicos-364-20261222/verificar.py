#!/usr/bin/env python3
"""Verifica offline la repetición y los saldos congelados del cruce histórico."""
import csv, hashlib, json, subprocess, sys
from pathlib import Path

PKG=Path(__file__).resolve().parent
script=PKG/'reproducir.py'
source=sys.argv[1] if len(sys.argv)>1 else '/workspace/PartyRole-Spec'

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def run():
    return subprocess.run([sys.executable,str(script),source],check=True,capture_output=True,text=True).stdout

a=run()
one={n:(PKG/n).read_bytes() for n in ('cruce-364.csv','balance.json')}
b=run()
two={n:(PKG/n).read_bytes() for n in ('cruce-364.csv','balance.json')}
assert a==b, 'Salida textual no determinista'
assert one==two, 'Productos no deterministas por bytes'
balance=json.loads(two['balance.json'])
assert balance['prior_180']==180
assert balance['prior_components']=={'193':30,'194':30,'195':30,'196':30,'197':30,'B1':30}
assert balance['r2_211_394']==184
assert balance['r2_ordinal_range']==[211,394]
assert balance['r2_stage1_distribution']=={'E1':2,'P':182}
assert balance['union_rows']==364
assert balance['unique_openalex_ids']==364
assert balance['duplicate_key_rows']==0
assert balance['main_ref']=='8143925a40c3157b96a46313f1eb6dd7de0d78a2'
assert balance['main_pilot_rows']==318
assert balance['main_pilot_sha256']=='2c4508696a14168125f962871244e749deeb1c18fdaad549bb7dae4baf94acf3'
assert balance['main_pilot_matches_by_openalex_id']==30
assert balance['main_pilot_matches_by_doi']==0
assert balance['main_pilot_matching_rows']==30
assert balance['main_pilot_stage_counts']=={'D/':1,'P/A':3,'P/E1':4,'P/I':22}
assert balance['adjudication_ref']=='8b72cc960ed5654dfe138b91460650174ae1a40a'
assert balance['adjudication_sha256']=='1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70'
assert balance['adjudication_rows']==907
assert balance['adjudication_decision_counts']=={'D':41,'E1':188,'E2':6,'I':16,'P':656}
assert balance['pair_union_main']==652
assert balance['pair_union_adjudication']==1270
assert balance['adjudication_matching_rows']==1
assert balance['adjudication_i_matching_rows']==0
assert balance['adjudication_matches']==[{'openalex_id':'W2108234081','doi':'','group':'SRC-029','decision':'P'}]
with (PKG/'cruce-364.csv').open(encoding='utf-8',newline='') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==364
assert len({r['openalex_id'] for r in rows})==364
assert sum(bool(r['pilot_main_ids']) for r in rows)==30
assert sum(bool(r['pilot_main_ids']) for r in rows)==30
assert sum(bool(r['adjudication_groups']) for r in rows)==1
with (PKG/'candidatos-e05.csv').open(encoding='utf-8',newline='') as f:
    candidates=list(csv.DictReader(f))
assert len(candidates)==8
byid={r['openalex_id']:r for r in candidates}
assert byid['W123169093']['cruce_364']=='no exacto'
assert byid['W7138911676']['estado_piloto']=='I etapa2'
assert byid['W7241990778']['estado_piloto']=='I etapa2'
assert byid['W4404868183']['estado_piloto']=='I etapa2'
assert byid['W4213032647']['decision_consolidacion_propuesta'].startswith('No modificar')
assert byid['W7119512388']['decision_consolidacion_propuesta'].startswith('Mantener P')
assert byid['W1529717444']['ordinal_r2']=='216' and byid['W2399729479']['ordinal_r2']=='241'
print('OK: dos repeticiones byte-identicas; 180+184=364; 0 colisiones; piloto main 318: 30 por ID, 0 por DOI, unión 30; unión 652; adjudicación #247: 1 cruce exacto (SRC-029 P), 0 I; unión 1270; 8 casos focales.')
