#!/usr/bin/env python3
"""Verifica custodia y los maestros públicos; admite omitir bytes PDF en checkout disperso."""
import argparse
import csv
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CASE = ROOT / "registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230"
BASE_COMMIT = "59a8e8905fd266cd1413f0744716142801be85d2"
CANDIDATE_HEAD = "b6dd1093c2bc177a445d39d715afc335a03eca1e"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
SALDO = "registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv"
SEMANTIC = "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv"


def read_csv(data: bytes):
    import io
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def mutate_csv(data: bytes, predicate, field: str, value: str) -> bytes:
    import io
    rows = read_csv(data)
    matches = [r for r in rows if predicate(r)]
    if len(matches) != 1:
        raise AssertionError("no se pudo formar la mutación negativa")
    matches[0][field] = value
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader(); writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def gitshow(spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", spec])


def verify_masters(pilot_bytes: bytes, source_bytes: bytes, base_pilot: bytes, base_sources: bytes, saldo_bytes: bytes, semantic_bytes: bytes):
    if pilot_bytes != base_pilot:
        raise AssertionError("piloto cambió respecto de #474")
    if source_bytes != base_sources:
        raise AssertionError("catálogo cambió respecto de #474")
    pilot, sources = read_csv(pilot_bytes), read_csv(source_bytes)
    if len(pilot) != 947 or len(sources) != 453:
        raise AssertionError("conteos maestros distintos de la base real")
    if any(r.get("id") == "W3186680930" for r in pilot):
        raise AssertionError("custodia creó una fila de piloto para W3186680930")
    if any(r.get("id") == "SRC-0475" for r in sources):
        raise AssertionError("reserva de custodia fue incorporada al catálogo")
    saldo_rows = [r for r in read_csv(saldo_bytes) if r.get("clave") == "SRC-S-0257"]
    if len(saldo_rows) != 1 or saldo_rows[0].get("estado_414") != "P":
        raise AssertionError("la fila real SRC-S-0257 no permanece P en el saldo")
    semantic_rows = [r for r in read_csv(semantic_bytes) if r.get("identidad") == "SRC-S-0257"]
    if len(semantic_rows) != 1:
        raise AssertionError("no existe una adjudicación única de SRC-S-0257")
    row = semantic_rows[0]
    if row.get("id_openalex_solicitado") != "W3186680930" or row.get("id_openalex_respuesta") != "W3186680930":
        raise AssertionError("la adjudicación P no está vinculada a W3186680930")
    if any(row.get(k) != "P" for k in ("decision_actual", "decision_propuesta", "decision_semantica")):
        raise AssertionError("W3186680930 no conserva P en sus campos reales de adjudicación")
    return {"pilot_rows": len(pilot), "catalog_sources": len(sources), "SRC-S-0257_actual_P": True,
            "W3186680930_actual_adjudication": "P", "SRC-0475_in_catalog": False}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--masters-only", action="store_true", help="verifica maestros y P sin cargar el PDF")
    ap.add_argument("--pruebas", action="store_true", help="ejecuta controles negativos sobre maestros/P")
    args = ap.parse_args()
    manifest = json.loads((CASE / "manifest.json").read_text(encoding="utf-8"))
    head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", CANDIDATE_HEAD, head], check=True)
    subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", BASE_COMMIT, CANDIDATE_HEAD], check=True)
    if manifest["scientific_status"] != "P; no se propone decisión de etapa 2 ni cambio de selección":
        raise AssertionError("estado científico del expediente inesperado")
    if manifest["catalog_row_added"] is not False or manifest["pilot_changed"] is not False or manifest["counts_changed"] is not False:
        raise AssertionError("las banderas del manifiesto prometen cambio de maestros")
    pilot = (ROOT / PILOT).read_bytes()
    sources = (ROOT / SOURCES).read_bytes()
    if pilot != gitshow(CANDIDATE_HEAD + ":" + PILOT) or sources != gitshow(CANDIDATE_HEAD + ":" + SOURCES):
        raise AssertionError("archivos maestros actuales difieren de blobs del head #475")
    base_pilot = gitshow(BASE_COMMIT + ":" + PILOT)
    base_sources = gitshow(BASE_COMMIT + ":" + SOURCES)
    saldo = (ROOT / SALDO).read_bytes()
    semantic = (ROOT / SEMANTIC).read_bytes()
    master_result = verify_masters(pilot, sources, base_pilot, base_sources, saldo, semantic)
    negatives = 0
    if args.pruebas:
        mutations = [
            (pilot + b"\n", sources, saldo, semantic),
            (pilot, sources + b"\n", saldo, semantic),
            (pilot, sources, mutate_csv(saldo, lambda r: r.get("clave") == "SRC-S-0257", "estado_414", "I"), semantic),
            (pilot, sources, saldo, mutate_csv(semantic, lambda r: r.get("identidad") == "SRC-S-0257", "decision_actual", "I")),
        ]
        for mp, ms, md, mm in mutations:
            try:
                verify_masters(mp, ms, base_pilot, base_sources, md, mm)
            except AssertionError:
                negatives += 1
            else:
                raise AssertionError("mutación negativa aceptada")
        if negatives != 4:
            raise AssertionError("no se rechazaron cuatro mutaciones negativas")
    if args.masters_only:
        print(json.dumps({"result": "OK", "candidate_head": CANDIDATE_HEAD, "local_head": head, "base_commit": BASE_COMMIT,
            **master_result, "negative_mutations_rejected": negatives, "pdf_verification": "SKIPPED_BY_REQUEST"}, ensure_ascii=False, sort_keys=True))
        return
    pdf = ROOT / manifest["local_path"]
    data = pdf.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert len(data) == manifest["bytes"], (len(data), manifest["bytes"])
    assert digest == manifest["sha256"], (digest, manifest["sha256"])
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
    assert match, "pdfinfo no informó el número de páginas"
    pages = int(match.group(1))
    assert pages == manifest["pages"], (pages, manifest["pages"])
    print(json.dumps({"result": "OK", "candidate_head": CANDIDATE_HEAD, "local_head": head, **master_result,
        "pdf_bytes": len(data), "pdf_sha256": digest, "pdf_pages": pages,
        "negative_mutations_rejected": negatives}, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
