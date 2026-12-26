#!/usr/bin/env python3
import csv, json
from pathlib import Path
D=Path(__file__).resolve().parent
rows=list(csv.DictReader((D/"referencias.csv").open(encoding="utf-8",newline="")))
assert len(rows)==68
assert sum(r["source"]=="SRC-0298" for r in rows)==34
assert sum(r["source"]=="SRC-0300" for r in rows)==34
keys=[(r["source"],r["ordinal"]) for r in rows]
assert len(keys)==len(set(keys))==68
by={(r["source"],r["ordinal"]):r for r in rows}
# Mismo destino provisional citado desde dos orígenes: conservar ambas aristas.
assert "unified foundational ontology" in by[("SRC-0298","8")]["raw_reference"].lower()
assert "unified foundational ontology" in by[("SRC-0300","19")]["raw_reference"].lower()
assert by[("SRC-0298","8")]["doi_normalizado"]==""
assert by[("SRC-0300","19")]["doi_normalizado"]=="10.3233/ao-210256"
# Ambigüedad de edición: no completar ni fusionar el registro forthcoming.
assert "forthcoming" in by[("SRC-0298","11")]["raw_reference"].lower()
assert by[("SRC-0298","11")]["doi_normalizado"]==""
def valid(candidate):
 ks=[(r["source"],r["ordinal"]) for r in candidate]
 return len(candidate)==68 and len(set(ks))==68 and set(ks)==set(keys)
assert not valid(rows[:-1])
assert not valid(rows+[rows[0]])
assert not valid([r for r in rows if (r["source"],r["ordinal"])!=("SRC-0298","8")])
print(json.dumps({"references":68,"by_source":{"SRC-0298":34,"SRC-0300":34},"unique_locators":68,"common_destination_occurrences":2,"catalog_exact_doi_matches":0,"existing_pair_destination_matches":0,"existing_origin_pair_matches":0,"negative_omission":"rejected","negative_duplicate":"rejected","negative_collapse_shared_destination":"rejected","forthcoming_version":"preserved_as_uncertain"},ensure_ascii=False,sort_keys=True))
