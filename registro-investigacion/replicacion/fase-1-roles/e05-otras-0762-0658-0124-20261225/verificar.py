#!/usr/bin/env python3
"""Verifica decisiones E-05 y dos recibos exactos sin leer fuentes privadas ni red."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

BASE = "fa054ca68d03c2df479cb238df96377775482e9a"
PKG = Path(__file__).resolve().parent
PILOT_PATH = "registro-investigacion/piloto.csv"
SOURCES_PATH = "02-bibliografia/fuentes.csv"
SALDO_PATH = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
EXPECTED_IDS = {"SRC-S-0762", "SRC-S-0658", "SRC-S-0124"}
EXPECTED_PILOT = {
    "W7225023156": {"etapa1": "P", "etapa2": "I", "source": "SRC-0273", "historical": "SRC-S-0762", "locator": "pp. 151–154 impresas"},
    "SRC-S-0658": {"etapa1": "P", "etapa2": "E2", "source": "SRC-0274", "historical": "SRC-S-0658", "locator": "tablas 1–3"},
    "W7222928755": {"etapa1": "P", "etapa2": "I", "source": "SRC-0275", "historical": "SRC-S-0124", "locator": "tabla 12"},
}
EXPECTED_SOURCE = {
    "SRC-0273": {"authors": "Pedro Teixeira Zanchin", "year": "2026", "title": "Individuação e identidade diacrônica em Aristóteles: matéria, forma e o estatuto ontológico das formas substanciais", "source_type": "Artículo de revista", "doi": "", "status": "Incluida etapa 2", "url": "https://hypnos.org.br/index.php/hypnos/article/view/774"},
    "SRC-0274": {"authors": "Jeannette Stark; Werner Esswein", "year": "2012", "title": "Rules from Cognition for Conceptual Modelling", "source_type": "Capítulo de libro", "doi": "10.1007/978-3-642-34002-4_6", "status": "Excluida etapa 2 (E2)", "url": "https://www.researchgate.net/publication/262364417_Rules_from_Cognition_for_Conceptual_Modelling"},
    "SRC-0275": {"authors": "Mallikarjuna Yadav Bachu", "year": "2024", "title": "A Security Due-Diligence Framework for Evaluating Third-Party Generative AI Vendors", "source_type": "Artículo de revista", "doi": "10.15662/ijrai.2024.0703017", "status": "Incluida etapa 2", "url": "https://ijrai.org/index.php/ijrai/article/view/770"},
}
EXPECTED_RECEIPTS = {"W7225023156", "W7222928755"}
RECEIPT_DIR = PKG.parent / "recibos-entrantes-0762-0124-20261225"


def read_csv(data: bytes) -> list[dict[str, str]]:
    rows = list(csv.reader(io.StringIO(data.decode("utf-8"), newline="")))
    if not rows:
        return []
    width = len(rows[0])
    if width == 0 or any(len(row) != width for row in rows[1:]):
        raise ValueError("CSV con fila que no coincide con el encabezado")
    return [dict(zip(rows[0], row, strict=True)) for row in rows[1:]]


def parse_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def semantic_errors(pilot_rows: list[dict[str, str]], source_rows: list[dict[str, str]]) -> list[str]:
    errors: list[str] = []
    pilot_by_id: dict[str, list[dict[str, str]]] = {}
    for row in pilot_rows:
        pilot_by_id.setdefault(row["id"], []).append(row)
    for record_id, expected in EXPECTED_PILOT.items():
        rows = pilot_by_id.get(record_id, [])
        if len(rows) != 1:
            errors.append(f"piloto: {record_id} omitida o duplicada")
            continue
        row = rows[0]
        if row["etapa1"] != expected["etapa1"] or row["etapa2"] != expected["etapa2"]:
            errors.append(f"piloto: categoría incorrecta para {record_id}")
        if expected["source"] not in row["motivo_etapa2"]:
            errors.append(f"piloto: fuente/localizador ausente para {record_id}")
        if expected["locator"] not in row["motivo_etapa2"]:
            errors.append(f"piloto: pasaje/localizador incorrecto para {record_id}")
        if not row["motivo_etapa2"].strip():
            errors.append(f"piloto: motivo de etapa 2 vacío para {record_id}")
    all_ids = [r["id"] for r in pilot_rows]
    if len(all_ids) != len(set(all_ids)):
        errors.append("piloto: identificador duplicado")
    source_by_id: dict[str, list[dict[str, str]]] = {}
    for row in source_rows:
        source_by_id.setdefault(row["id"], []).append(row)
    for source_id, expected in EXPECTED_SOURCE.items():
        rows = source_by_id.get(source_id, [])
        if len(rows) != 1:
            errors.append(f"fuentes: {source_id} omitida o duplicada")
            continue
        row = rows[0]
        for key, value in expected.items():
            if row.get(key) != value:
                errors.append(f"fuentes: {key} incorrecto para {source_id}")
    source_ids = [r["id"] for r in source_rows]
    if len(source_ids) != len(set(source_ids)):
        errors.append("fuentes: identificador duplicado")
    norm_dois = [r.get("doi", "").strip().lower().removeprefix("https://doi.org/") for r in source_rows if r.get("doi", "").strip()]
    if len(norm_dois) != len(set(norm_dois)):
        errors.append("fuentes: DOI duplicado")
    return errors


def receipt_errors(ledger: dict[str, Any], raw_dir: Path) -> list[str]:
    errors: list[str] = []
    if ledger.get("authentication") != "unauthenticated public API; no API key sent":
        errors.append("ledger: autenticación o alcance no corresponde")
    queries = ledger.get("queries", [])
    if {q.get("seed", {}).get("openalex_id") for q in queries} != EXPECTED_RECEIPTS or len(queries) != 2:
        errors.append("ledger: conjunto de semillas distinto")
        return errors
    for query in queries:
        seed = query["seed"]["openalex_id"]
        if query.get("filter") != f"cites:{seed},to_publication_date:2026-12-12" or query.get("per_page") != 100:
            errors.append(f"ledger: filtro/per_page incorrecto para {seed}")
        if query.get("select") != "id,doi,title,publication_date,publication_year,authorships,referenced_works,locations,type":
            errors.append(f"ledger: select incorrecto para {seed}")
        pages = query.get("pages", [])
        if len(pages) != 1 or query.get("terminal") is not True or query.get("error") is not None:
            errors.append(f"ledger: no terminal o no es una sola página para {seed}")
            continue
        page = pages[0]
        rel = page.get("raw_file")
        if rel != f"raw/{seed}-p001.json" or page.get("http_status") != 200 or page.get("cursor_in") != "*":
            errors.append(f"ledger: estado/archivo/cursor incorrecto para {seed}")
            continue
        if page.get("has_more") is not False or page.get("next_cursor") is not None or page.get("result_count") != 0:
            errors.append(f"ledger: terminalidad/recuento incorrecto para {seed}")
        if page.get("declared_total") != 0 or query.get("declared_total") != 0:
            errors.append(f"ledger: total declarado no es cero para {seed}")
        if not page.get("requested_at_cdmx", "").endswith("-06:00") or not page.get("requested_at_cdmx", "").startswith("2026-12-25T"):
            errors.append(f"ledger: fecha/zona horaria incorrecta para {seed}")
        raw_path = raw_dir / f"{seed}-p001.json"
        if rel != f"raw/{seed}-p001.json" or not raw_path.is_file():
            errors.append(f"ledger: falta el JSON exacto de {seed}")
            continue
        raw = raw_path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if page.get("response_bytes") != len(raw) or page.get("response_sha256") != digest:
            errors.append(f"ledger: bytes/SHA incorrectos para {seed}")
        payload = json.loads(raw)
        if payload.get("meta", {}).get("count") != 0 or payload.get("meta", {}).get("next_cursor") is not None or payload.get("results") != []:
            errors.append(f"respuesta: no es cero terminal para {seed}")
        query_url = payload.get("meta", {}).get("x_query", {}).get("url", "")
        if f"referenced_works:{seed}" not in query_url or "to_publication_date:2026-12-12" not in query_url:
            errors.append(f"respuesta: identidad/corte no coincide para {seed}")
        if payload.get("meta", {}).get("per_page") != 100:
            errors.append(f"respuesta: per_page incorrecto para {seed}")
    return errors


def verify_receipts() -> list[str]:
    ledger = parse_json(RECEIPT_DIR / "ledger.json")
    errors = receipt_errors(ledger, RECEIPT_DIR / "raw")
    manifest = parse_json(PKG / "manifest.json")
    if manifest.get("checksum_file") != "SHA256SUMS":
        errors.append("manifest: archivo de checksums incorrecto")
    if manifest.get("pull_request") != {"number": 329, "url": "https://github.com/xiidigital/PartyRole-Spec/pull/329"}:
        errors.append("manifest: PR de seguimiento incorrecto")
    manifest_queries = manifest.get("receipt_queries", [])
    ledger_queries = ledger.get("queries", [])
    if manifest.get("receipt_ledger") != "../recibos-entrantes-0762-0124-20261225/ledger.json":
        errors.append("manifest: ruta de ledger incorrecta")
    if manifest.get("receipt_coverage") != {"before": "158/164", "after": "160/166", "terminal_after": 160, "pending_after": 6}:
        errors.append("manifest: cobertura de recibos incorrecta")
    expected_manifest = sorted([
        {"openalex_id": q["seed"]["openalex_id"], "raw_file": q["pages"][0]["raw_file"],
         "http_status": q["pages"][0]["http_status"], "terminal": q["terminal"],
         "results": q["declared_total"], "cursor_in": q["pages"][0]["cursor_in"],
         "next_cursor": q["pages"][0]["next_cursor"],
         "requested_at_cdmx": q["pages"][0]["requested_at_cdmx"],
         "response_bytes": q["pages"][0]["response_bytes"],
         "response_sha256": q["pages"][0]["response_sha256"]} for q in ledger_queries
    ], key=lambda r: r["openalex_id"])
    actual_manifest = sorted(manifest_queries, key=lambda r: r.get("openalex_id", ""))
    if actual_manifest != expected_manifest:
        errors.append("manifest: consultas no concuerdan exactamente con el ledger")
    return errors


def verify(repo: Path) -> list[str]:
    errors: list[str] = []
    try:
        base_pilot = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT_PATH}"])
        base_sources = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{SOURCES_PATH}"])
    except subprocess.CalledProcessError:
        return ["no se pudo leer el commit base congelado"]
    pilot_bytes = (repo / PILOT_PATH).read_bytes()
    sources_bytes = (repo / SOURCES_PATH).read_bytes()
    if not pilot_bytes.startswith(base_pilot):
        errors.append("piloto: prefijo base alterado")
    if not sources_bytes.startswith(base_sources):
        errors.append("fuentes: prefijo base alterado")
    pilot_rows = read_csv(pilot_bytes)
    source_rows = read_csv(sources_bytes)
    if len(read_csv(base_pilot)) != 668 or len(pilot_rows) != 671:
        errors.append("piloto: conteo base/candidato incorrecto")
    if len(read_csv(base_sources)) != 257 or len(source_rows) != 260:
        errors.append("fuentes: conteo base/candidato incorrecto")
    errors.extend(semantic_errors(pilot_rows, source_rows))
    saldo = {r["identidad"]: r for r in read_csv((repo / SALDO_PATH).read_bytes())}
    for identity in EXPECTED_IDS:
        row = saldo.get(identity)
        if (row is None or row.get("categoria_documental") != "OTRAS"
                or row.get("estado_cientifico_en_main") != "SIN_FILA_DEFINITIVA"
                or row.get("decision_origen_inventario") != "P"):
            errors.append(f"saldo congelado: {identity} no es OTRAS/P")
    decisions = read_csv((PKG / "decisiones.csv").read_bytes())
    if {r["identidad_historica"] for r in decisions} != EXPECTED_IDS or len(decisions) != 3:
        errors.append("decisiones.csv: conjunto exacto distinto")
    if sum(r["decision_candidata"] == "I parcial" for r in decisions) != 2 or sum(r["decision_candidata"] == "E2" for r in decisions) != 1:
        errors.append("decisiones.csv: categorías distintas")
    if any("libfile_" in (PKG / name).read_text(encoding="utf-8") for name in ("README.md", "decisiones.csv", "manifest.json")):
        errors.append("paquete: expone identificador privado de Library")
    manifest = parse_json(PKG / "manifest.json")
    if manifest.get("base_commit") != BASE or manifest.get("cohort_size") != 2346:
        errors.append("manifest: base o denominador incorrecto")
    if manifest.get("decisions") != {"I_partial": 2, "E2": 1, "stage1_P_preserved": 3}:
        errors.append("manifest: categorías candidatas incorrectas")
    if manifest.get("pilot") != {"before_rows": 668, "after_rows": 671}:
        errors.append("manifest: conteos de piloto incorrectos")
    if manifest.get("sources") != {"before_rows": 257, "after_rows": 260}:
        errors.append("manifest: conteos bibliográficos incorrectos")
    if manifest.get("global_balance") != {"before_definitive": 615, "after_definitive": 618,
                                            "pending_before": 1731, "pending_after": 1728,
                                            "I_before": 164, "I_after": 166, "E2_before": 14,
                                            "E2_after": 15, "A_separate": 13}:
        errors.append("manifest: saldo global candidato incorrecto")
    errors.extend(verify_receipts())
    return errors


def self_test(repo: Path) -> list[str]:
    pilot_rows = read_csv((repo / PILOT_PATH).read_bytes())
    source_rows = read_csv((repo / SOURCES_PATH).read_bytes())
    cases: list[tuple[str, list[dict[str, str]], list[dict[str, str]]]] = []
    mutated = [dict(r) for r in pilot_rows if r["id"] != "W7225023156"]
    cases.append(("omisión", mutated, [dict(r) for r in source_rows]))
    mutated = [dict(r) for r in pilot_rows]
    next(r for r in mutated if r["id"] == "W7225023156")["id"] = "W0000000000"
    cases.append(("sustitución ID", mutated, [dict(r) for r in source_rows]))
    mutated = [dict(r) for r in pilot_rows]
    next(r for r in mutated if r["id"] == "W7225023156")["etapa2"] = "E1"
    cases.append(("cambio de categoría", mutated, [dict(r) for r in source_rows]))
    mutated = [dict(r) for r in pilot_rows]
    next(r for r in mutated if r["id"] == "W7222928755")["motivo_etapa2"] = "SRC-0275; página desplazada"
    cases.append(("localizador sustituido", mutated, [dict(r) for r in source_rows]))
    cases.append(("duplicación", pilot_rows + [dict(next(r for r in pilot_rows if r["id"] == "W7225023156"))], [dict(r) for r in source_rows]))
    mutated_sources = [dict(r) for r in source_rows]
    next(r for r in mutated_sources if r["id"] == "SRC-0275")["doi"] = "10.0000/wrong"
    cases.append(("DOI sustituido", [dict(r) for r in pilot_rows], mutated_sources))
    failures = []
    for label, p_rows, s_rows in cases:
        if not semantic_errors(p_rows, s_rows):
            failures.append(f"negativo no detectado: {label}")
    base = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT_PATH}"])
    candidate = (repo / PILOT_PATH).read_bytes()
    if (base[:-1] + candidate[len(base):]).startswith(base):
        failures.append("negativo no detectado: prefijo truncado")
    try:
        read_csv(b"id,etapa1,etapa2\nW1,P,I,extra\n")
    except ValueError:
        pass
    else:
        failures.append("negativo no detectado: fila CSV con columnas adicionales")
    ledger = parse_json(RECEIPT_DIR / "ledger.json")
    raw_dir = RECEIPT_DIR / "raw"
    mutated_ledger = json.loads(json.dumps(ledger))
    mutated_ledger["queries"][0]["seed"]["openalex_id"] = "W0000000000"
    if not receipt_errors(mutated_ledger, raw_dir):
        failures.append("negativo no detectado: sustitución de semilla")
    mutated_ledger = json.loads(json.dumps(ledger))
    mutated_ledger["queries"][0]["terminal"] = False
    if not receipt_errors(mutated_ledger, raw_dir):
        failures.append("negativo no detectado: respuesta no terminal")
    mutated_ledger = json.loads(json.dumps(ledger))
    mutated_ledger["queries"][0]["pages"][0]["raw_file"] = "raw/W0000000000-p001.json"
    if not receipt_errors(mutated_ledger, raw_dir):
        failures.append("negativo no detectado: archivo de recibo sustituido")
    with tempfile.TemporaryDirectory(prefix="e05-receipt-negative-") as temporary:
        fixture_dir = Path(temporary)
        for seed in EXPECTED_RECEIPTS:
            shutil.copyfile(raw_dir / f"{seed}-p001.json", fixture_dir / f"{seed}-p001.json")
        mutated_ledger = json.loads(json.dumps(ledger))
        seed = mutated_ledger["queries"][0]["seed"]["openalex_id"]
        fixture_path = fixture_dir / f"{seed}-p001.json"
        payload = json.loads(fixture_path.read_text(encoding="utf-8"))
        payload["meta"]["count"] = 1
        mutated = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        fixture_path.write_bytes(mutated)
        page = mutated_ledger["queries"][0]["pages"][0]
        page["response_bytes"] = len(mutated)
        page["response_sha256"] = hashlib.sha256(mutated).hexdigest()
        if not receipt_errors(mutated_ledger, fixture_dir):
            failures.append("negativo no detectado: respuesta con resultado pese a hash coincidente")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    errors = self_test(args.repo.resolve()) if args.self_test else verify(args.repo.resolve())
    if errors:
        print(json.dumps({"ok": False, "errors": errors}, ensure_ascii=False))
        return 1
    print(json.dumps({"ok": True, "tests": "negativos aprobados" if args.self_test else "identidades, decisiones, prefijos y recibos verificados"}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
