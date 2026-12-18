#!/usr/bin/env python3
"""Validador offline para R2 B2 ordinales 31–60; no hace llamadas de red."""
from pathlib import Path
import collections, hashlib, json, re, sys

ROOT = Path(__file__).resolve().parent

def fail(message):
    raise SystemExit(f"ERROR: {message}")

def read_jsonl(path):
    try:
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"no se pudo leer {path.name}: {exc}")

def summary(records):
    reviewed = [r for r in records if r["review_level"] not in {"not_verified_in_this_block", "not_rechecked_prior_correction"}]
    unverified = [r for r in records if r["review_level"] == "not_verified_in_this_block"]
    carried = [r for r in records if r["review_level"] == "not_rechecked_prior_correction"]
    dispositions = collections.Counter(r["review_disposition"] for r in records)
    return {
        "source_head": records[0]["source_head"],
        "source_blob": records[0]["source_git_blob"],
        "ordinal_range": [31, 60],
        "records": len(records),
        "unique_openalex_ids": len({r["openalex_id"] for r in records}),
        "source_stage1": dict(sorted(collections.Counter(r["decision_stage1"] for r in records).items())),
        "content_reviewed": len(reviewed),
        "content_not_verified_here": len(unverified),
        "carried_from_prior_review_without_re_read": len(carried),
        "review_dispositions": dict(sorted(dispositions.items())),
        "e1_review_level": sum(r["review_disposition"].startswith("E1 sustentado") for r in records),
        "formal_inclusion": dict(sorted(collections.Counter(r["formal_inclusion"] for r in records).items())),
        "new_source_queries": 0,
        "protocol_or_export_changed": False,
    }

def main():
    manifest_path = ROOT / "SHA256SUMS"
    if not manifest_path.is_file(): fail("falta SHA256SUMS")
    listed = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)", line)
        if not match: fail("formato de SHA256SUMS inválido")
        digest, name = match.groups()
        path = ROOT / name
        if not path.is_file(): fail(f"falta archivo: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest: fail(f"hash distinto: {name}")
        listed[name] = digest
    files = {p.name for p in ROOT.iterdir() if p.is_file() and p.name != "SHA256SUMS"}
    if files != set(listed): fail(f"inventario distinto: faltan={sorted(files-set(listed))}, sobran={sorted(set(listed)-files)}")
    if any(p.suffix.lower() in {".pdf", ".doc", ".docx"} for p in ROOT.iterdir() if p.is_file()): fail("se encontró un archivo fuente adjunto")

    records = read_jsonl(ROOT / "records.jsonl")
    if len(records) != 30: fail("se esperaban 30 registros")
    if [int(r["canonical_ordinal"]) for r in records] != list(range(31, 61)): fail("el rango no es consecutivo 31–60")
    if len({r["openalex_id"] for r in records}) != 30: fail("ID OpenAlex duplicado en el tramo")
    if {r["source_head"] for r in records} != {"465404299015010c2c24b6c63ab327fb311614a5"}: fail("head fuente inconsistente")
    if {r["source_git_blob"] for r in records} != {"b5f34d77cda6bc168dfb9415ef74b47d7548929c"}: fail("blob fuente inconsistente")
    if any(r["tranche"] != "B2-consecutivo-60" for r in records): fail("tramo fuente distinto")
    if any(r["decision_stage1"] != "P" for r in records): fail("no se preservó la etapa 1 del head fuente")
    if any(r["formal_inclusion"] != "not_decided" for r in records): fail("se introdujo una inclusión formal")
    for r in records:
        for key in ("openalex_id", "title", "authors", "source_page", "source_position", "seed_src", "seed_openalex_id", "provenance_pairs", "review_level", "evidence_limit", "formal_inclusion"):
            if not r.get(key): fail(f"falta {key} en ordinal {r['canonical_ordinal']}")
        if r["review_level"] == "not_verified_in_this_block" and r["review_disposition"] != "pendiente_de_contenido_primario": fail(f"acceso no verificado mal etiquetado en ordinal {r['canonical_ordinal']}")
    out = (json.dumps(summary(records), ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    for name in ("run-1.json", "run-2.json"):
        if (ROOT / name).read_bytes() != out: fail(f"{name} no coincide byte a byte con la salida reproducible")
    print(out.decode("utf-8"), end="")

if __name__ == "__main__":
    main()
