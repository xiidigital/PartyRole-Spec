#!/usr/bin/env python3
import json, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def read(name): return [json.loads(line) for line in (ROOT/name).read_text(encoding='utf-8').splitlines() if line.strip()]
def norm(v): return (v or '').strip().lower().removeprefix('doi:').removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def verify():
    src=read('source-rows.jsonl'); rec=read('records.jsonl'); prev=read('prior-keys.jsonl'); m=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    assert [int(x['canonical_ordinal']) for x in src]==list(range(151,181))
    assert len(src)==len(rec)==30 and len(prev)==180
    assert all(a['openalex_id']==b['openalex_id'] and a['doi']==b['doi'] for a,b in zip(src,rec))
    assert all(r['decision_stage1']=='P' and r['formal_inclusion']=='not decided' for r in rec)
    assert all(r['duplicate_of']=='' for r in src)
    ids=[r['openalex_id'] for r in src if r['openalex_id']]; dois=[norm(r['doi']) for r in src if norm(r['doi'])]
    assert len(ids)==len(set(ids)) and len(dois)==len(set(dois))
    pids={r['openalex_id'] for r in prev if r.get('openalex_id')}; pdois={norm(r.get('doi')) for r in prev if norm(r.get('doi'))}
    overlaps=[r['canonical_ordinal'] for r in src if r['openalex_id'] in pids or norm(r['doi']) in pdois]
    assert overlaps==[]
    checked=sum(r['review']['status']=='content_checked' for r in rec); meta=sum(r['review']['status']=='metadata_only' for r in rec)
    assert (checked,meta)==(7,23)
    assert m['source_git_blob_sha']=='b31df62a4bf27acb0f64be1fcd2a60465ff2d73b' and m['exact_overlap_by_openalex_id_or_doi']==0
    return {'package':'R2 B5 151-180','rows':len(src),'P_preserved':30,'content_checked':checked,'metadata_only':meta,'prior_rows':len(prev),'exact_overlap':len(overlaps),'formal_inclusion_decided':0,'result':'PASS'}
if __name__=='__main__': print(json.dumps(verify(),ensure_ascii=False,sort_keys=True,separators=(',',':')))

