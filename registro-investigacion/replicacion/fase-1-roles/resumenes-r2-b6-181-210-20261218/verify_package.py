#!/usr/bin/env python3
import csv, json, hashlib, pathlib, sys
root=pathlib.Path(__file__).resolve().parent
rows=[json.loads(s) for s in (root/'source-rows.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
records=[json.loads(s) for s in (root/'records.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
prior=[json.loads(s) for s in (root/'prior-keys.jsonl').read_text(encoding='utf-8').splitlines() if s.strip()]
controls=json.loads((root/'source-controls.json').read_text(encoding='utf-8'))
assert len(rows)==len(records)==30
ords=[int(r['canonical_ordinal']) for r in rows]
assert ords==list(range(181,211))
assert all(r['decision_stage1']=='P' and r['formal_inclusion']=='not decided' for r in rows)
assert len(prior)==180
prior_ids={r.get('openalex_id') for r in prior if r.get('openalex_id')}
prior_dois={r.get('doi','').lower().replace('https://doi.org/','').replace('http://doi.org/','') for r in prior if r.get('doi')}
ids={r['openalex_id'] for r in rows}
dois={r['doi'].lower().replace('https://doi.org/','').replace('http://doi.org/','') for r in rows if r.get('doi')}
assert not ids & prior_ids
assert not dois & prior_dois
assert len({r['openalex_id'] for r in rows})==30
assert len({r['doi'].lower().replace('https://doi.org/','').replace('http://doi.org/','') for r in rows if r.get('doi')})==sum(bool(r.get('doi')) for r in rows)
assert [c['id'] for c in controls['controls']]==['SC-150-178-MODELSOC','SC-146-WERNER-SEAA','SC-126-JENSEN-STEIMANN-EDGE']
assert sum(r['content_review_level']=='publisher abstract only; full text not reviewed' for r in records)==1
assert sum(r['content_review_level']=='institutional repository abstract only; full text not reviewed' for r in records)==1
assert sum(r['content_review_level']=='publisher book/chapter metadata; abstract not reviewed' for r in records)==1
assert sum(r['content_review_level']=='title+preserved citation metadata only' for r in records)==27
for source,rec in zip(rows,records):
 assert source['canonical_ordinal']==str(rec['canonical_ordinal'])
 assert source['openalex_id']==rec['openalex_id']
 assert (source['doi'] or None)==rec['doi']
 assert source['decision_stage1']==rec['stage1_decision_preserved']
 assert source['formal_inclusion']==rec['formal_inclusion_preserved']
result={
 'range':[181,210],'rows':30,'stage1_preserved':{'P':30},'formal_inclusion_decided':0,
 'prior_exact_keys':180,'duplicate_openalex_ids':0,'duplicate_normalized_dois':0,
 'content_review_levels':{'publisher_abstract':1,'institutional_abstract':1,'publisher_metadata_only':1,'title_metadata_only':27},
 'source_controls':3,'saturation_or_exhaustiveness_claimed':False
}
raw=(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf-8')
sys.stdout.buffer.write(raw)
