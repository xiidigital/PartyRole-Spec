#!/usr/bin/env python3
"""Verifica offline el paquete R2 B3 091–120."""
from pathlib import Path
from collections import Counter
import hashlib, json, re, sys
ROOT=Path(__file__).resolve().parent
def fail(msg):
    raise SystemExit("ERROR: "+msg)
def read_jsonl(name):
    try:
        return [json.loads(x) for x in (ROOT/name).read_text(encoding="utf-8").splitlines() if x]
    except Exception as e: fail(f"{name}: {e}")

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

            if original[key]!=value: fail(f"campo fuente {key} alterado en ordinal {row['canonical_ordinal']}")

def main():
    sums={}
    for line in (ROOT/"SHA256SUMS").read_text(encoding="utf-8").splitlines():
        m=re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)",line)
        if not m: fail("formato de SHA256SUMS")
        digest,name=m.groups()
        p=ROOT/name
        if not p.is_file(): fail("faltante: "+name)
        actual=hashlib.sha256(p.read_bytes()).hexdigest()
        if actual!=digest: fail("hash distinto: "+name)
        sums[name]=digest
    actual_files={p.name for p in ROOT.iterdir() if p.is_file() and p.name!="SHA256SUMS"}
    if actual_files!=set(sums): fail(f"inventario distinto: {sorted(actual_files ^ set(sums))}")
    if any(p.suffix.lower() in {".pdf",".doc",".docx"} for p in ROOT.iterdir() if p.is_file()):
        fail("archivo de documento fuente incluido")
    manifest=json.loads((ROOT/"manifest.json").read_text(encoding="utf-8"))
    src=read_jsonl("source-rows.jsonl")
    validate_capture(src)
    rows=read_jsonl("records.jsonl")
    want=list(range(91,121))
    if len(src)!=30 or len(rows)!=30: fail("se requieren 30 filas fuente y 30 anotaciones")
    if [int(x["canonical_ordinal"]) for x in src]!=want: fail("rango fuente distinto de 91–120")
    if [int(x["canonical_ordinal"]) for x in rows]!=want: fail("rango anotado distinto de 91–120")
    if any(x["tranche"]!="B3-consecutivo-61-120" for x in src+rows): fail("se alteró la etiqueta fuente")
    if len({x["openalex_id"] for x in src})!=30 or len({x["identity_key"] for x in src})!=30:
        fail("identificadores/clave de identidad repetidos en el corte")
    dated = {91, 92, 93, 94, 95, 96, 98, 99, 100, 101, 103, 104, 105, 106, 107, 109, 110, 112, 114, 115, 116, 117, 118, 119, 120}
    for row in rows:
        ordinal = int(row["canonical_ordinal"])
        if ordinal in dated:
            if row.get("access_date") != "2026-12-18": fail(f"fecha de cotejo ausente o incorrecta: {ordinal}")
        elif "access_date" in row:
            fail(f"fecha sin cotejo documentado: {ordinal}")
    source_fields=set(src[0])
    src_by={x["canonical_ordinal"]:x for x in src}
    for r in rows:
        original=src_by[r["canonical_ordinal"]]
        if any(r.get(k)!=v for k,v in original.items()): fail(f"campo fuente alterado, ordinal {r['canonical_ordinal']}")
        for k in ("source_head","source_git_blob","source_path","review_level","review_source_url","version_note","evidence_summary","transferable_mechanism","evidence_limit","review_disposition"):
            if k not in r or not str(r[k]).strip(): fail(f"falta {k}, ordinal {r['canonical_ordinal']}")
        if r["source_head"]!=manifest["source"]["head"] or r["source_git_blob"]!=manifest["source"]["git_blob"] or r["source_path"]!=manifest["source"]["path"]:
            fail(f"ancla fuente incoherente, ordinal {r['canonical_ordinal']}")
        if r["formal_inclusion"]!="not decided": fail("se alteró el estado de inclusión formal")
    source_decisions=dict(sorted(Counter(x["decision_stage1"] for x in src).items()))
    if source_decisions!={"E1":1,"P":29}: fail(f"estados de origen inesperados: {source_decisions}")
    if dict(Counter(x["decision_stage1"] for x in rows))!=source_decisions: fail("se alteró etapa 1")
    levels=dict(sorted(Counter(x["review_level"] for x in rows).items()))
    if levels!=manifest["expected"]["review_levels"]: fail(f"niveles inesperados: {levels}")
    if levels.get("solo_metadatos")!=5: fail("los cinco pendientes no están delimitados")
    for r in rows:
        if r["review_level"]=="solo_metadatos" and not any(w in r["review_disposition"].lower() for w in ("pendiente","sin exclusión","no se afirma")):
            fail(f"pendiente mal descrito en ordinal {r['canonical_ordinal']}")
    out={
      "source_head":manifest["source"]["head"],
      "source_git_blob":manifest["source"]["git_blob"],
      "source_path":manifest["source"]["path"],
      "source_file_ordinal_range":[61,120],
      "package_ordinal_range":[91,120],
      "records":30,
      "unique_openalex_ids":30,
      "unique_identity_keys":30,
      "stage1_preserved":source_decisions,
      "review_levels":levels,
      "formal_inclusion":{"not decided":30},
      "source_stage_changed":False,
      "new_queries":0,
      "protocol_changed":False,
      "saturation_claim":False
    }
    serialized=(json.dumps(out,ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode("utf-8")
    for name in ("run-1.json","run-2.json"):
        if (ROOT/name).read_bytes()!=serialized: fail(name+" no coincide byte a byte con la salida")
    sys.stdout.buffer.write(serialized)
if __name__=="__main__": main()

