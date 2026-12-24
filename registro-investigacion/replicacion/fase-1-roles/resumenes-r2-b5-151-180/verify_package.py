#!/usr/bin/env python3
import json, hashlib, re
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
    r155=next(r for r in rec if r['canonical_ordinal']=='155')
    assert r155['review']['status']=='content_checked'
    assert r155['review']['level']=='partial_full_text'
    assert '§1' in r155['review']['localizer'] and '§2' in r155['review']['localizer']
    assert r155['decision_stage1']=='P' and r155['formal_inclusion']=='not decided'
    # Control de claves: las coincidencias automáticas solo leen ID OpenAlex y DOI explícito.
    side=json.loads((ROOT/'row-150-178-check.json').read_text(encoding='utf-8'))
    a=side['row150']; b=side['row178']
    r178=next(r for r in src if r['canonical_ordinal']=='178')
    assert a['openalex_id'] != b['openalex_id'] and a['doi']=='' and norm(b['doi'])==norm(r178['doi'])
    assert a['stage1']==b['stage1']=='P'
    extracted=re.search(r'/(10\.\d{4,9}/[^/?#]+)\.pdf(?:[?#].*)?$',a['source_url'])
    assert extracted and norm(extracted.group(1))==norm(b['doi'])
    # Negativo: añadir DOI a una copia temporal de la clave 150 debe revelar el vínculo con 178.
    prior_copy=[dict(x) for x in prev]
    copied=next(x for x in prior_copy if x.get('openalex_id')==a['openalex_id'])
    copied['doi']=extracted.group(1)
    mutated_dois={norm(x.get('doi')) for x in prior_copy if norm(x.get('doi'))}
    newly_detected=[r['canonical_ordinal'] for r in src if norm(r.get('doi')) in mutated_dois]
    assert newly_detected==['178']
    # Las claves originales permanecen separadas y sin DOI atribuido a la fila 150.
    original=next(x for x in prev if x.get('openalex_id')==a['openalex_id'])
    assert norm(original.get('doi'))=='' and r178['openalex_id']!=a['openalex_id']
    assert m['source_git_blob_sha']=='b31df62a4bf27acb0f64be1fcd2a60465ff2d73b' and m['exact_overlap_by_openalex_id_or_doi']==0
    return {'package':'R2 B5 151-180','rows':len(src),'P_preserved':30,'content_checked':checked,'metadata_only':meta,'prior_rows':len(prev),'exact_overlap':len(overlaps),'formal_inclusion_decided':0,'result':'PASS'}
if __name__=='__main__': print(json.dumps(verify(),ensure_ascii=False,sort_keys=True,separators=(',',':')))

