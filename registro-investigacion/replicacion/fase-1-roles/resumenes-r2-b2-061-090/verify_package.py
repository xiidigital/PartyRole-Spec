#!/usr/bin/env python3
"""Verificación offline del paquete R2 ordinales 61–90."""
from pathlib import Path
import collections, hashlib, json, re

ROOT=Path(__file__).resolve().parent
HEAD="465404299015010c2c24b6c63ab327fb311614a5"
BLOB="e68a5b090d35e386323f92e6262194a6fd887164"
SOURCE="registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-03.csv"

def fail(msg):
    raise SystemExit("ERROR: "+msg)

def load_jsonl(name):
    try:
        return [json.loads(x) for x in (ROOT/name).read_text(encoding="utf-8").splitlines() if x]
    except (OSError,json.JSONDecodeError) as exc:
        fail(f"{name}: {exc}")

def result(src, rec):
    levels=collections.Counter(r["review_level"] for r in rec)
    reviewed=sum(v for k,v in levels.items() if k not in {"solo_metadatos","related_prior_read_not_repeated"})
    return {
      "source_head":HEAD,"source_git_blob":BLOB,"source_path":SOURCE,
      "ordinal_range":[61,90],"records":len(rec),
      "unique_openalex_ids":len({r["openalex_id"] for r in rec}),
      "unique_identity_keys":len({r["identity_key"] for r in rec}),
      "stage1_preserved":dict(sorted(collections.Counter(r["decision_stage1"] for r in rec).items())),
      "content_reviewed":reviewed,
      "metadata_only_pending":levels["solo_metadatos"],
      "related_prior_read_not_repeated":levels["related_prior_read_not_repeated"],
      "formal_inclusion":dict(sorted(collections.Counter(r["formal_inclusion"] for r in rec).items())),
      "protocol_or_export_changed":False,"new_api_queries":0
    }


def validate_capture(rows):
    import csv, io
    path=ROOT.parents[3]/"registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/screening-batch-03.csv"
    raw=path.read_bytes()
    git_blob=hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()
    if git_blob != "e68a5b090d35e386323f92e6262194a6fd887164": fail("blob Git fuente distinto del fijado en #184")
    source={r["canonical_ordinal"]:r for r in csv.DictReader(io.StringIO(raw.decode("utf-8")))}
    for row in rows:
        original=source.get(row["canonical_ordinal"])
        if original is None or set(row)!=set(original): fail("ordinal o campos fuente incorrectos")
        for key,value in row.items():
            if key=="tranche":
                if (value,original[key])!=("B3-consecutivo-61-90","B3-consecutivo-61-120"): fail("etiqueta de recorte inesperada")
                continue
            if original[key]!=value: fail(f"campo fuente {key} alterado en ordinal {row['canonical_ordinal']}")

def main():
    listed={}
    for line in (ROOT/"SHA256SUMS").read_text(encoding="utf-8").splitlines():
        m=re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)",line)
        if not m: fail("formato SHA256SUMS")
        digest,name=m.groups()
        p=ROOT/name
        if not p.is_file(): fail("archivo ausente: "+name)
        if hashlib.sha256(p.read_bytes()).hexdigest()!=digest: fail("hash incorrecto: "+name)
        listed[name]=digest
    actual={p.name for p in ROOT.iterdir() if p.is_file() and p.name!="SHA256SUMS"}
    if actual!=set(listed): fail(f"inventario distinto: {sorted(actual^set(listed))}")
    if any(p.suffix.lower() in {".pdf",".doc",".docx"} for p in ROOT.iterdir() if p.is_file()):
        fail("hay un binario fuente")

    src=load_jsonl("source-rows.jsonl")
    validate_capture(src)
    rec=load_jsonl("records.jsonl")
    if len(src)!=30 or len(rec)!=30: fail("se esperaban 30 filas fuente y 30 anotadas")
    ords=list(range(61,91))
    if [int(r["canonical_ordinal"]) for r in src]!=ords or [int(r["canonical_ordinal"]) for r in rec]!=ords:
        fail("ordinales no consecutivos 61–90")
    for rows,name in ((src,"fuente"),(rec,"anotaciones")):
        if len({x["openalex_id"] for x in rows})!=30: fail("ID OpenAlex duplicado en "+name)
        if len({x["identity_key"] for x in rows})!=30: fail("identity_key duplicada en "+name)
    if {r["decision_stage1"] for r in src}!={"P"}: fail("el tramo fuente no son 30 P")
    if {r["decision_stage1"] for r in rec}!={"P"}: fail("se alteró etapa 1")
    if {r["formal_inclusion"] for r in src}!={"not decided"}: fail("inclusión fuente inesperada")
    if {r["formal_inclusion"] for r in rec}!={"not decided"}: fail("se alteró inclusión formal")
    if any(r["tranche"]!="B3-consecutivo-61-90" for r in src+rec): fail("tramo fuente distinto")
    if any(r["source_head"]!=HEAD or r["source_git_blob"]!=BLOB or r["source_path"]!=SOURCE for r in rec):
        fail("ancla de fuente inconsistente")
    dated = {61, 62, 63, 64, 65, 66, 68, 69, 70, 72, 73, 74, 75, 78, 82, 84, 85, 86, 87}
    for row in rec:
        ordinal = int(row["canonical_ordinal"])
        if ordinal in dated:
            if row.get("access_date") != "2026-12-18": fail(f"fecha de cotejo ausente o incorrecta: {ordinal}")
        elif "access_date" in row:
            fail(f"fecha sin cotejo documentado: {ordinal}")
    source_by_ord={r["canonical_ordinal"]:r for r in src}
    base_fields=set(src[0])
    for r in rec:
        original=source_by_ord[r["canonical_ordinal"]]
        if any(r.get(k)!=v for k,v in original.items()): fail(f"campo fuente alterado en ordinal {r['canonical_ordinal']}")
        for k in ("review_level","review_source_url","version_note","evidence_summary","transferable_mechanism","evidence_limit","review_disposition"):
            if k not in r: fail(f"falta {k} en ordinal {r['canonical_ordinal']}")
        if r["review_level"]=="solo_metadatos" and not any(term in r["review_disposition"].lower() for term in ("pendiente","falta","necesita")):
            fail(f"metadatos mal clasificados en ordinal {r['canonical_ordinal']}")
    rel=json.loads((ROOT/"contexto-lecturas-previas.json").read_text(encoding="utf-8"))
    if len(rel.get("related_readings",[]))!=2: fail("faltan los dos cotejos previos enlazados")
    if any("no" not in x["limit"].lower() for x in rel["related_readings"]): fail("límite de transferencia ausente")
    out=(json.dumps(result(src,rec),ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode()
    for name in ("run-1.json","run-2.json"):
        if (ROOT/name).read_bytes()!=out: fail(name+" difiere de salida reproducible")
    print(out.decode(),end="")

if __name__=="__main__":
    main()
