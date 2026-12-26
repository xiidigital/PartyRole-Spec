#!/usr/bin/env python3
"""Construye tablas, manifiesto y sumas solo desde respuestas locales guardadas."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[3]
CUTOFF = "2026-12-12"
BASE_COMMIT = "c41b0962f29e874e1c3c226b6d442ee4cdcca491"
TARGETS = [
    {
        "w": "W4283322020",
        "filter": "cites:W4283322020,to_publication_date:2026-12-12",
        "started_cdmx": "2026-12-26T02:51:16-06:00",
        "completed_cdmx": "2026-12-26T02:51:17-06:00",
        "raw_file": "responses/W4283322020-p001.json",
        "sha256": "82cfbb993a4bd103e4df0771000a30d3d1d650f17dcdde70368222954cad9e17",
        "citing_ids": ["W4414946134", "W7135030750", "W4388366333", "W4390573108", "W4406020477", "W7223901358", "W7226023287"],
    },
    {
        "w": "W4414847913",
        "filter": "cites:W4414847913,to_publication_date:2026-12-12",
        "started_cdmx": "2026-12-26T02:51:17-06:00",
        "completed_cdmx": "2026-12-26T02:51:17-06:00",
        "raw_file": "responses/W4414847913-p001.json",
        "sha256": "518d82dc6905b49b5c113761aedd8f738035c39041d45e674f38c95a90fbd5ef",
        "citing_ids": ["W7169701400", "W4394842144", "W7165400961", "W7222455119"],
    },
]

BIBLIOGRAPHY = [
    ["W2948036055", "10.1007/978-3-030-22397-7_12", "Aggregate Processes in Field Calculus", "Casadei; Viroli; Audrito; Pianini; Damiani", "2019", "3:38", "38", "P", "P", "Sin resumen asignable a la edición exacta."],
    ["W2948460618", "10.1007/978-3-030-22397-7_11", "Self-organising Coordination Regions: A Pattern for Edge Computing", "Casadei; Pianini; Viroli; Natali", "2019", "3:38", "38", "P", "P", "Sin resumen asignable a la edición exacta."],
    ["W2972522875", "10.1016/j.jlamp.2019.100486", "From distributed coordination to field calculus and aggregate computing", "Viroli; Beal; Damiani; Audrito; Casadei; Pianini", "2019", "3:41", "41", "P", "P", "Sin resumen asignable a la edición exacta."],
    ["W3043898699", "10.1016/j.future.2020.07.032", "Partitioned integration and coordination via the self-organising coordination regions pattern", "Pianini; Casadei; Viroli; Natali", "2021", "3:40", "40", "P", "P", "Sin resumen asignable a la edición exacta."],
    ["W3103135538", "10.1016/j.engappai.2020.104081", "Engineering collective intelligence at the edge with aggregate processes", "Casadei; Viroli; Audrito; Pianini; Damiani", "2021", "3:38", "38", "P", "P", "Sin resumen asignable a la edición exacta."],
    ["W4380634695", "10.1007/978-3-031-35361-1_4", "Programming Distributed Collective Processes for Dynamic Ensembles and Collective Tasks", "Audrito; Casadei; Damiani; Torta; Viroli", "2023", "3:36", "36", "P", "P", "Sin resumen asignable a la edición exacta."],
    ["W4383872698", "10.1162/ARTL_A_00408", "Artificial Collective Intelligence Engineering: A Survey of Concepts and Perspectives", "Casadei", "2023", "3:38", "38", "P", "P", "El resumen exacto ya fue evaluado; no decide la unidad ni el mecanismo."],
]

BASE_FILES = [
    "registro-investigacion/piloto.csv",
    "02-bibliografia/fuentes.csv",
    "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv",
    "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/transport-membership.csv",
    "registro-investigacion/replicacion/fase-1-roles/e05-textos-r6-participacion-20261226/manifest.json",
    "registro-investigacion/replicacion/fase-1-roles/cruce-recibos-26-y-w7167065144-20261226/manifest.json",
    "ref/pub/SRC-0311_audrito-collective-processes-2025.pdf",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_raw(target: dict) -> dict:
    path = ROOT / target["raw_file"]
    data = path.read_bytes()
    if sha(data) != target["sha256"]:
        raise ValueError(f"respuesta distinta de la huella ya registrada: {target['raw_file']}")
    obj = json.loads(data)
    filters = obj.get("meta", {}).get("x_query", {}).get("oqo", {}).get("filter_rows")
    expected_filters = [
        {"column_id": "referenced_works", "value": target["w"]},
        {"column_id": "to_publication_date", "value": CUTOFF},
    ]
    if filters != expected_filters:
        raise ValueError(f"filtro distinto: {target['raw_file']}")
    results = obj.get("results")
    ids = [r.get("id", "").rstrip("/").split("/")[-1] for r in results or []]
    if ids != target["citing_ids"] or len(set(ids)) != len(ids):
        raise ValueError(f"citantes distintos, ausentes o duplicados: {target['raw_file']}")
    if obj.get("meta", {}).get("count") != len(ids) or obj.get("meta", {}).get("next_cursor"):
        raise ValueError(f"conteo o terminación incorrectos: {target['raw_file']}")
    for row in results:
        if f"https://openalex.org/{target['w']}" not in row.get("referenced_works", []):
            raise ValueError(f"arista sin destino exacto en {target['raw_file']}")
    return obj


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def validate_base() -> dict[str, str]:
    hashes = {rel: sha((REPO / rel).read_bytes()) for rel in BASE_FILES}
    pilot = read_csv(REPO / "registro-investigacion/piloto.csv")
    sources = read_csv(REPO / "02-bibliografia/fuentes.csv")
    if len(pilot) != 727 or len(sources) != 295:
        raise ValueError("la base no corresponde a los conteos de c41b0962")
    if sum(row.get("etapa2") == "I" for row in pilot) != 197 or sum(row.get("etapa2") == "E2" for row in pilot) != 17:
        raise ValueError("el piloto cambió frente al corte c41b0962")
    inventory = read_csv(REPO / BASE_FILES[2])
    transport = read_csv(REPO / BASE_FILES[3])
    for item in BIBLIOGRAPHY:
        work, doi = item[0], item[1].casefold()
        matches = [r for r in inventory if r.get("id_openalex") == work and (r.get("doi") or "").casefold() == doi]
        if len(matches) != 1 or matches[0].get("decision_actual") != "P" or matches[0].get("decision_origen") != "P_PENDIENTE":
            raise ValueError(f"estado o identidad R6 incorrectos: {work}")
        mapped = [r for r in transport if r.get("cohorte") == "R6" and r.get("id_openalex") == work and (r.get("doi") or "").casefold() == doi]
        if len(mapped) != 1:
            raise ValueError(f"cruce de transporte R6 no es único: {work}")
    source_rows = [r for r in sources if r.get("id") == "SRC-0311"]
    if len(source_rows) != 1 or source_rows[0].get("doi") != "10.46298/lmcs-21(4:3)2025":
        raise ValueError("registro bibliográfico de SRC-0311 no coincide")
    r6 = json.loads((REPO / BASE_FILES[4]).read_text(encoding="utf-8"))
    if r6.get("historical_definitive_candidate") != 675 or r6.get("historical_pending_candidate") != 1671:
        raise ValueError("corte de selección 675/2346 no coincide")
    prior_receipts = json.loads((REPO / BASE_FILES[5]).read_text(encoding="utf-8"))
    if not str(prior_receipts.get("receipt_coverage_after_new_exact_query", "")).startswith("176/195;"):
        raise ValueError("corte previo de recibos no coincide")
    return hashes


def write_csv(path: Path, headers: list[str], rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(headers)
        writer.writerows(rows)


def main() -> None:
    base_hashes = validate_base()
    raw_objects = [(t, load_raw(t)) for t in TARGETS]
    ledger_rows: list[list[str]] = []
    edges: list[list[str]] = []
    records = []
    for t, obj in raw_objects:
        results = obj["results"]
        raw = (ROOT / t["raw_file"]).read_bytes()
        ledger_rows.append([
            t["w"], t["filter"], "1", "200", t["started_cdmx"], t["completed_cdmx"],
            str(obj["meta"]["count"]), str(len(results)), "true", t["raw_file"], str(len(raw)), sha(raw),
        ])
        for row in results:
            citing = row["id"].rstrip("/").split("/")[-1]
            edges.append([t["w"], citing, row.get("title", ""), row.get("doi") or "", row.get("publication_date", ""), "true"])
        records.append({
            "openalex_id": t["w"], "filter": t["filter"], "started_cdmx": t["started_cdmx"],
            "completed_cdmx": t["completed_cdmx"], "http_status": 200, "page": 1,
            "declared_total": obj["meta"]["count"], "returned_rows": len(results), "terminal": True,
            "raw_file": t["raw_file"], "response_bytes": len(raw), "response_sha256": sha(raw),
            "citing_work_ids": t["citing_ids"],
        })
    write_csv(ROOT / "ledger.csv", ["target_w", "filter", "page", "http_status", "started_cdmx", "completed_cdmx", "declared_total", "returned_rows", "terminal", "raw_file", "response_bytes", "response_sha256"], ledger_rows)
    write_csv(ROOT / "pares-entrantes.csv", ["target_w", "citing_work_id", "title", "doi", "publication_date", "referenced_target_exact"], edges)
    write_csv(ROOT / "bibliografia_saliente.csv", ["identidad_historica", "doi_primario", "titulo", "autores", "año", "pagina_impresa", "pagina_pdf", "etapa1", "etapa2", "estado_de_resumen"], BIBLIOGRAPHY)
    manifest = {
        "repository": "xiidigital/PartyRole-Spec",
        "base_main": BASE_COMMIT,
        "created_cdmx": "2026-12-26T02:51:17-06:00",
        "cutoff_publication_date": CUTOFF,
        "api_endpoint": "https://api.openalex.org/works",
        "secret_value_saved": False,
        "request_scope": "dos filtros dirigidos exactos; una página terminal por W; sin expansión ni repetición",
        "response_projection": ["id", "doi", "title", "publication_date", "authorships", "referenced_works", "locations", "type"],
        "targets": records,
        "coverage": {
            "prior_terminal_receipts": 176,
            "prior_denominator": 195,
            "new_terminal_receipts": 2,
            "terminal_receipts_after": 178,
            "denominator_after": 197,
            "without_terminal_receipt": 19,
        },
        "selection_snapshot": {
            "pilot_rows": 727,
            "source_rows": 295,
            "stage2_I": 197,
            "stage2_E2": 17,
            "historical_definitive": 675,
            "historical_cohort": 2346,
            "historical_pending": 1671,
            "selection_changes": 0,
        },
        "bibliography_source": {
            "source_id": "SRC-0311",
            "doi": "10.46298/lmcs-21(4:3)2025",
            "file": "ref/pub/SRC-0311_audrito-collective-processes-2025.pdf",
            "sha256": "965a06381359953f9a5c959012086883a978d7951635830eec1dfc5a789801ff",
            "printed_pages": "3:36–3:41",
            "pdf_pages": "36–41",
            "crosswalk_file": "bibliografia_saliente.csv",
        },
        "w7166687330": {
            "current_scientific_status": "P contextual; sin cambio",
            "prior_review": "#131 comentarios 8019663622 y 8020637738",
            "second_independent_read": "pendiente",
            "current_checkout_copy": False,
            "redownloaded": False,
        },
        "base_file_sha256": base_hashes,
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    files = ["README.md", "bibliografia_saliente.csv", "construir_paquete.py", "ledger.csv", "manifest.json", "pares-entrantes.csv", "verificar_recibos.py"]
    files.extend(t["raw_file"] for t in TARGETS)
    lines = [f"{sha((ROOT / rel).read_bytes())}  {rel}" for rel in sorted(files)]
    (ROOT / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="ascii")
    print("Paquete construido desde las dos respuestas locales; no hubo llamadas de red.")


if __name__ == "__main__":
    main()
