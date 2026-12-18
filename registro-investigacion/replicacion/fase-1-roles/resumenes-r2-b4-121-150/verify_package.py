#!/usr/bin/env python3
"""Validador offline del paquete B4 121–150; no consulta servicios ni escribe archivos."""
import json, hashlib, pathlib, sys
root=pathlib.Path(__file__).resolve().parent

def read_jsonl(name):
    return [json.loads(x) for x in (root/name).read_text(encoding="utf-8").splitlines() if x.strip()]

manifest=json.loads((root/"manifest.json").read_text(encoding="utf-8"))
source=read_jsonl("source-rows.jsonl")
records=read_jsonl("records.jsonl")
assert manifest["source"]["head"]=="465404299015010c2c24b6c63ab327fb311614a5"
assert manifest["source"]["git_blob"]=="b31df62a4bf27acb0f64be1fcd2a60465ff2d73b"
ordinals=[int(x["canonical_ordinal"]) for x in source]
assert ordinals==list(range(121,151)), ordinals
assert len(records)==30 and [int(x["source_row"]["canonical_ordinal"]) for x in records]==ordinals
assert all(x["tranche"]=="B4-consecutivo-121-180" for x in source)
assert all(x["decision_stage1"]=="P" for x in source)
assert all(x["formal_inclusion"]=="not decided" for x in source)
assert all(x["source_row"]==s for x,s in zip(records,source))
assert len({x["openalex_id"] for x in source})==30
dois=[x["doi"].lower() for x in source if x["doi"]]
assert len(dois)==25 and len(set(dois))==25
assert all(x["review"]["decision_preserved"]["decision_stage1"]=="P" for x in records)
assert all(x["review"]["decision_preserved"]["formal_inclusion"]=="not decided" for x in records)
assert all(x["review"]["evidence_url"].startswith("https://") for x in records)
assert all(x["review"]["review_disposition"] in {"mantener_P","pendiente_de_contenido_primario"} for x in records)
assert sum(x["review"]["review_disposition"]=="mantener_P" for x in records)==23
assert sum(x["review"]["review_disposition"]=="pendiente_de_contenido_primario" for x in records)==7
assert all(x["review"]["evidence_limit"] for x in records)
assert all(x["review"]["accessed_on"]=="2026-12-18" for x in records)
r150=next(x for x in records if x["source_row"]["canonical_ordinal"]=="150")
assert "ni se fusionan identidades" in r150["review"]["evidence_limit"]
assert manifest["overlap_check"]["checked_rows"]==150
assert manifest["overlap_check"]["exact_openalex_or_doi_overlap"]==0
assert manifest["reproduction"]["provider_queries"]==0
assert manifest["reproduction"]["pdfs_included"]==0
assert manifest["reproduction"]["saturation"] is False
out={"package":"R2-B4-121-150","source_head":manifest["source"]["head"],"source_blob":manifest["source"]["git_blob"],"ordinal_range":[121,150],"rows":len(records),"openalex_ids":30,"doi_rows":25,"distinct_dois":25,"source_stage1":{"P":30},"formal_inclusion":{"not decided":30},"review":{"summary_or_text":23,"metadata_pending":7},"overlap":{"prior_rows_checked":150,"id_or_doi_matches":0},"non_destructive":True,"provider_queries":0,"pdfs":0,"protocol_changed":False,"saturation":False}
sys.stdout.write(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n")

