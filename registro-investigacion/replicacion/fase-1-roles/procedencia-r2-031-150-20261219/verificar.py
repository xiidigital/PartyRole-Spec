#!/usr/bin/env python3
"""Cotejo de procedencia por ordinal, sin mutar archivos o consultar índices."""
import csv
import io
import json
import subprocess

BASE = "registro-investigacion/replicacion/fase-1-roles/"
R2 = "465404299015010c2c24b6c63ab327fb311614a5"
BL = {
    1:"7cdc0af744b94c894f28cbe732fc5a3beae68950",
    2:"b5f34d77cda6bc168dfb9415ef74b47d7548929c",
    3:"e68a5b090d35e386323f92e6262194a6fd887164",
    4:"b31df62a4bf27acb0f64be1fcd2a60465ff2d73b",
}
PACK = {
    194:("d7fe4f142636c03ef6cbf2aa440ad4f1a7d86269","resumenes-r2-b2-031-060",2,31,60,False),
    195:("a8465f745abdb1449cc9e220ba838659b25015d3","resumenes-r2-b2-061-090",3,61,90,True),
    196:("bdec45217935f78c0ec947253061289f0fa8c80f","resumenes-r2-b3-091-120",3,91,120,True),
    197:("8fc71e3deab1e6f22079e7194eeb06dd3d66af6c","resumenes-r2-b4-121-150",4,121,150,True),
}
FIELDS = ("canonical_ordinal","openalex_id","doi","seed_src","seed_openalex_id","source_page","source_position","provenance_pairs")

def git(*args):
    return subprocess.check_output(["git", *args]).decode("utf-8")

def read_batch(i):
    address = f"{R2}:{BASE}citas-entrantes-r2-20261218/screening-batch-{i:02d}.csv"
    assert git("rev-parse", address).strip() == BL[i], address
    return list(csv.DictReader(io.StringIO(git("show", address))))

def read_jsonl(head, path):
    return [json.loads(line) for line in git("show", f"{head}:{BASE}{path}").splitlines() if line.strip()]

def matches(a, b):
    return all(str(a[f] if a[f] is not None else "") == b[f] for f in FIELDS)

def identities(rr):
    def doi(x):
        x = x.strip().lower()
        for prefix in ("https://doi.org/","http://doi.org/","doi:"):
            if x.startswith(prefix):
                return x[len(prefix):].strip()
        return x
    return {r["openalex_id"].strip() for r in rr}, {doi(r["doi"]) for r in rr if r["doi"].strip()}

def overlap(previous, current):
    a,b = identities(previous)
    c,d = identities(current)
    return [len(a & c),len(b & d)]

def main():
    batches = {i: read_batch(i) for i in BL}
    records = {}
    checks = {}
    for n,(head,path,b,start,end,has_extract) in PACK.items():
        expected = list(range(start,end+1))
        raw = {int(r["canonical_ordinal"]):r for r in batches[b] if start <= int(r["canonical_ordinal"]) <= end}
        assert sorted(raw) == expected
        files = ["records.jsonl"] + (["source-rows.jsonl"] if has_extract else [])
        for f in files:
            rows = [r.get("source_row",r) for r in read_jsonl(head,f"{path}/{f}")]
            assert sorted(int(r["canonical_ordinal"]) for r in rows) == expected
            assert all(matches(r,raw[int(r["canonical_ordinal"])]) for r in rows),(n,f)
            checks[f"{n}/{f}"] = len(rows)*len(FIELDS)
            if f == "records.jsonl":
                records[n] = rows
    prev = batches[1] + [r for r in batches[2] if 1 <= int(r["canonical_ordinal"]) <= 30] + sum([records[n] for n in (194,195,196)],[])
    new = records[197]
    assert len(prev) == len(identities(prev)[0]) == 150
    assert len(new) == len(identities(new)[0]) == 30
    assert overlap(prev,new) == [0,0]
    ref = next(r for r in prev if r["doi"])
    altered = [{**new[0],"openalex_id":ref["openalex_id"],"doi":ref["doi"]},*new[1:]]
    assert overlap(prev,altered) == [1,1]
    source = batches[4][0]
    invalid = {**source,"source_position":source["source_position"]+"!"}
    assert not matches(invalid,source)
    print(json.dumps({
        "fuente_r2":R2,"comparaciones_por_archivo":checks,"comparaciones":sum(checks.values()),
        "campos":FIELDS,"registros_unicos_por_ordinal":sum(len(x) for x in records.values()),
        "cruce_197":{"previas":len(prev),"nuevas":len(new),"id_doi":overlap(prev,new),"mutacion_id_doi":overlap(prev,altered)},
        "procedencia_alterada_detectada":True
    },ensure_ascii=False,sort_keys=True,indent=2))

if __name__ == "__main__":
    main()
