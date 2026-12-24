#!/usr/bin/env python3
"""Reproduce el cruce exacto de claves históricas #193–200 contra main/#247.
No consulta red, no usa títulos para decidir identidad y no modifica los archivos fuente.
"""
import csv, io, json, re, subprocess, sys, hashlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
SRC_REPO = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT.parent / 'PartyRole-Spec')
PKG = Path(__file__).resolve().parent
PIN = '465404299015010c2c24b6c63ab327fb311614a5'
MAIN_REF = '8143925a40c3157b96a46313f1eb6dd7de0d78a2'
ADJ_REF = '8b72cc960ed5654dfe138b91460650174ae1a40a'
PILOT_PATH = 'registro-investigacion/piloto.csv'
ADJ_PATH = 'registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicacion-final.csv'
SOURCE_BASE = 'registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/'
PRIOR = 'registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b6-181-210-20261218/prior-keys.jsonl'

def show(ref, path):
    return subprocess.check_output(['git','-C',str(SRC_REPO),'show',f'{ref}:{path}'], text=True, encoding='utf-8')
def norm_id(s):
    s=(s or '').strip()
    return re.sub(r'^https?://openalex\.org/','',s,flags=re.I).upper()
def norm_doi(s):
    s=(s or '').strip().lower()
    s=re.sub(r'^https?://(dx\.)?doi\.org/','',s)
    return s.rstrip(' .;')
def csv_read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def dump_csv(p, rows, fields):
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator=chr(10));w.writeheader();w.writerows(rows)

# 180 historical keys included in #199: B1 30 + R2 ordinals 1–150 (PRs #193–197).
prior=[json.loads(x) for x in show('7f0731a7a4ef6ce4a17f5241f9d42b235b9c8338',PRIOR).splitlines() if x.strip()]
assert len(prior)==180
prior_parts=Counter(x.get('batch','') for x in prior)
assert prior_parts == Counter({'B1':30,'193':30,'194':30,'195':30,'196':30,'197':30}), prior_parts
prior_rows=[]
for n,x in enumerate(prior,1):
    prior_rows.append({'source_set':'prior-180','#source_prs':'#193–197; agregado y fijado en #199',
      'source_ref':'7f0731a7a4ef6ce4a17f5241f9d42b235b9c8338','source_file':PRIOR,'source_row':str(n),
      'openalex_id':x.get('openalex_id',''),'doi':x.get('doi',''),'title':'',
      'source_batch':x.get('batch',''),'canonical_ordinal':x.get('ordinal',''),
      'stage1':'','text_level':'','review_note':'Clave histórica, sin transferencia de decisión textual.'})
# 184 exact records, source commit #184 pinned and recorded by #200, canonical ordinal 211–394.
rows184=[]
for batch in range(5,9):
    path=SOURCE_BASE+f'screening-batch-{batch:02d}.csv'
    rows=list(csv.DictReader(io.StringIO(show(PIN,path))))
    for x in rows:
        ordinal=int(x['canonical_ordinal'])
        if 211<=ordinal<=394:
            rows184.append({'source_set':'r2-211-394','#source_prs':'#200; base #184',
              'source_ref':PIN,'source_file':path,'source_row':str(ordinal),
              'openalex_id':x.get('openalex_id',''),'doi':x.get('doi',''),'title':x.get('title',''),
              'source_batch':x.get('tranche',''),'canonical_ordinal':str(ordinal),
              'stage1':x.get('decision_stage1',''),'text_level':x.get('text_level',''),
              'review_note':'Nota de texto completo solo cuando está expresamente documentada en cotejo-prioritario.md.'})
assert len(rows184)==184
assert {int(x['canonical_ordinal']) for x in rows184} == set(range(211,395))
allrows=prior_rows+rows184

def keys(r):
    a=norm_id(r.get('openalex_id') or r.get('id_proveedor') or r.get('id',''))
    d=norm_doi(r.get('doi',''))
    return (a,d)
assert len({keys(x) for x in allrows})==364
assert len({k[0] for k in map(keys,allrows)})==364

main_pilot_path=PKG/'fuentes/piloto-main-814392.csv'
assert hashlib.sha256(main_pilot_path.read_bytes()).hexdigest()=='2c4508696a14168125f962871244e749deeb1c18fdaad549bb7dae4baf94acf3'
main_pilot=csv_read(main_pilot_path)
assert len(main_pilot)==318
final_bytes=subprocess.check_output(['git','-C',str(SRC_REPO),'show',f'{ADJ_REF}:{ADJ_PATH}'])
final=list(csv.DictReader(io.StringIO(final_bytes.decode('utf-8-sig'))))
# The 907-row adjudication belongs to the #247 head, not the #248 318-row pilot.
assert len(final)==907
assert hashlib.sha256(final_bytes).hexdigest()=='1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70'
def indexes(rows, pilot=False):
    ii={};dd={}
    for r in rows:
        raw=(r.get('id') or r.get('id_proveedor','')).strip()
        a=norm_id(raw)
        d=norm_doi(r.get('doi',''))
        # In piloto.csv, `id` is a mixed exact key: OpenAlex W-ID, DOI, or project ID.
        if pilot and not d and raw.lower().startswith('10.'):
            d=norm_doi(raw)
            a=''
        if a.startswith('W'):ii.setdefault(a,[]).append(r)
        if d:dd.setdefault(d,[]).append(r)
    return ii,dd
pi,pd=indexes(main_pilot,pilot=True); fi,fd=indexes(final)
out=[]
for r in allrows:
    a,d=keys(r)
    m_pi=pi.get(a,[]) if a else []; m_pd=pd.get(d,[]) if d else []
    m_fi=fi.get(a,[]) if a else []; m_fd=fd.get(d,[]) if d else []

    # Any exact ID or DOI match counts; list exact signals separately for audit.
    p_matches={x['id'] for x in m_pi}|{x['id'] for x in m_pd}
    f_matches={x['grupo'] for x in m_fi}|{x['grupo'] for x in m_fd}
    out.append({**r,'pilot_main_ids':'|'.join(sorted(p_matches)),'pilot_main_stages':'|'.join(sorted('{}:{}/{}'.format(x['id'],x.get('etapa1',''),x.get('etapa2','')) for x in m_pi+m_pd)),'pilot_main_match_by':'|'.join(k for k,v in [('openalex_id',m_pi),('doi',m_pd)] if v),
       'adjudication_groups':'|'.join(sorted(f_matches)),'adjudication_decisions':'|'.join(sorted({x.get('decision_final','') for x in m_fi+m_fd}))})
fields=list(out[0])
dump_csv(PKG/'cruce-364.csv',out,fields)
# concise deterministic exact overlap report
report={'prior_180':len(prior),'prior_components':dict(sorted(prior_parts.items())),'r2_211_394':len(rows184),'r2_ordinal_range':[211,394],'r2_stage1_distribution':dict(sorted(Counter(x['stage1'] for x in rows184).items())),'union_rows':len(out),
 'unique_openalex_ids':len({keys(x)[0] for x in allrows}),
 'unique_nonempty_dois':len({keys(x)[1] for x in allrows if keys(x)[1]}),
 'rows_without_doi':sum(not keys(x)[1] for x in allrows),
 'main_ref':MAIN_REF,'main_pilot_rows':len(main_pilot),'main_pilot_sha256':hashlib.sha256(main_pilot_path.read_bytes()).hexdigest(),
 'main_pilot_matches_by_openalex_id':sum(bool(x['pilot_main_match_by'] and 'openalex_id' in x['pilot_main_match_by']) for x in out),
 'main_pilot_matches_by_doi':sum(bool(x['pilot_main_match_by'] and 'doi' in x['pilot_main_match_by']) for x in out),
 'main_pilot_matching_rows':sum(bool(x['pilot_main_ids']) for x in out),
 'main_pilot_matching_unique_ids':sorted({i for x in out for i in x['pilot_main_ids'].split('|') if i}),
 'main_pilot_stage_counts':dict(sorted((f"{k[0]}/{k[1]}",v) for k,v in Counter((r.get('etapa1',''),r.get('etapa2','')) for r in main_pilot if r['id'] in {i for x in out for i in x['pilot_main_ids'].split('|') if i}).items())),
 'adjudication_ref':ADJ_REF,'adjudication_sha256':hashlib.sha256(final_bytes).hexdigest(),
 'adjudication_rows':len(final),
 'adjudication_decision_counts':dict(sorted(Counter(x.get('decision_final','') for x in final).items())),
 'pair_union_main':len(allrows)+len(main_pilot)-sum(bool(x['pilot_main_ids']) for x in out),
 'pair_union_adjudication':len(allrows)+len(final)-sum(bool(x['adjudication_groups']) for x in out),
 'adjudication_matching_rows':sum(bool(x['adjudication_groups']) for x in out),
 'adjudication_i_matching_rows':sum(bool(x['adjudication_groups']) and 'I' in x['adjudication_decisions'].split('|') for x in out),
 'adjudication_matches':[{'openalex_id':x['openalex_id'],'doi':x['doi'],'group':x['adjudication_groups'],'decision':x['adjudication_decisions']} for x in out if x['adjudication_groups']],
 'duplicate_key_rows':len(out)-len({keys(x) for x in out}),
 'method':'unión exacta por OpenAlex ID normalizado o DOI normalizado; no se usó título para unir.'}
(PKG/'balance.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+chr(10),encoding='utf-8')
