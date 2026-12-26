#!/usr/bin/env python3
"""Verifica offline recibos, cruces exactos, saldos y checksums."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

from construir_paquete import BIBLIOGRAPHY

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[3]
CUTOFF = "2026-12-12"
EXPECTED = {
    "W4283322020": {
        "filter": "cites:W4283322020,to_publication_date:2026-12-12",
        "sha256": "82cfbb993a4bd103e4df0771000a30d3d1d650f17dcdde70368222954cad9e17",
        "bytes": 53776,
        "citing_ids": ["W4414946134", "W7135030750", "W4388366333", "W4390573108", "W4406020477", "W7223901358", "W7226023287"],
    },
    "W4414847913": {
        "filter": "cites:W4414847913,to_publication_date:2026-12-12",
        "sha256": "518d82dc6905b49b5c113761aedd8f738035c39041d45e674f38c95a90fbd5ef",
        "bytes": 55689,
        "citing_ids": ["W7169701400", "W4394842144", "W7165400961", "W7222455119"],
    },
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def fail(message: str) -> None:
    raise ValueError(message)


def main() -> None:
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("base_main") != "c41b0962f29e874e1c3c226b6d442ee4cdcca491":
        fail("base main incorrecta")
    if manifest.get("cutoff_publication_date") != CUTOFF or manifest.get("secret_value_saved") is not False:
        fail("corte o declaración de secreto incorrectos")
    if {r.get("openalex_id") for r in manifest.get("targets", [])} != set(EXPECTED) or len(manifest["targets"]) != 2:
        fail("los objetivos no son exactamente los dos W autorizados")
    for record in manifest["targets"]:
        target = record["openalex_id"]
        expect = EXPECTED[target]
        if record.get("filter") != expect["filter"] or record.get("http_status") != 200 or not record.get("terminal"):
            fail(f"ledger del recibo inválido para {target}")
        rel = Path(record["raw_file"])
        if rel.is_absolute() or ".." in rel.parts:
            fail(f"ruta raw insegura para {target}")
        raw = (ROOT / rel).read_bytes()
        if len(raw) != expect["bytes"] or digest(raw) != expect["sha256"]:
            fail(f"tamaño o huella raw divergente para {target}")
        obj = json.loads(raw)
        filters = obj.get("meta", {}).get("x_query", {}).get("oqo", {}).get("filter_rows")
        wanted_filters = [
            {"column_id": "referenced_works", "value": target},
            {"column_id": "to_publication_date", "value": CUTOFF},
        ]
        if filters != wanted_filters:
            fail(f"filtro interno distinto para {target}")
        results = obj.get("results", [])
        ids = [r.get("id", "").rstrip("/").split("/")[-1] for r in results]
        if ids != expect["citing_ids"] or len(set(ids)) != len(ids):
            fail(f"IDs de citantes ausentes, distintos o duplicados para {target}")
        if obj.get("meta", {}).get("count") != len(ids) or obj.get("meta", {}).get("next_cursor"):
            fail(f"respuesta no terminal o conteo diferente para {target}")
        for row in results:
            if f"https://openalex.org/{target}" not in row.get("referenced_works", []):
                fail(f"arista no dirigida al W exacto {target}")

    ledger = read_csv(ROOT / "ledger.csv")
    if len(ledger) != 2 or {r["target_w"] for r in ledger} != set(EXPECTED):
        fail("ledger.csv no coincide con los dos objetivos")
    for row in ledger:
        exp = EXPECTED[row["target_w"]]
        if row["filter"] != exp["filter"] or row["http_status"] != "200" or row["terminal"] != "true" or row["response_sha256"] != exp["sha256"] or row["response_bytes"] != str(exp["bytes"]):
            fail(f"ledger.csv contradice la respuesta {row['target_w']}")

    edges = read_csv(ROOT / "pares-entrantes.csv")
    expected_edges = set()
    total = 0
    for target, exp in EXPECTED.items():
        obj = json.loads((ROOT / "responses" / f"{target}-p001.json").read_text(encoding="utf-8"))
        for row in obj["results"]:
            expected_edges.add((target, row["id"].rstrip("/").split("/")[-1], row.get("title", ""), row.get("doi") or "", row.get("publication_date", ""), "true"))
            total += 1
    actual_edges = {(r["target_w"], r["citing_work_id"], r["title"], r["doi"], r["publication_date"], r["referenced_target_exact"]) for r in edges}
    if len(edges) != total or actual_edges != expected_edges or total != 11:
        fail("pares-entrantes.csv no reproduce exactamente las 11 aristas")

    bib = read_csv(ROOT / "bibliografia_saliente.csv")
    if len(bib) != 7 or any(r["etapa1"] != "P" or r["etapa2"] != "P" for r in bib):
        fail("cruce bibliográfico debe contener exactamente siete P/P sin cambio")
    bib_headers = ["identidad_historica", "doi_primario", "titulo", "autores", "año", "pagina_impresa", "pagina_pdf", "etapa1", "etapa2", "estado_de_resumen"]
    expected_bib = [dict(zip(bib_headers, row)) for row in BIBLIOGRAPHY]
    if bib != expected_bib:
        fail("campos bibliográficos, localizadores o estado difieren de la tabla cotejada")
    inv_path = REPO / "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv"
    inv = read_csv(inv_path)
    transport_path = REPO / "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/transport-membership.csv"
    transport = read_csv(transport_path)
    for r in bib:
        matches = [x for x in inv if x.get("id_openalex") == r["identidad_historica"] and (x.get("doi") or "").casefold() == r["doi_primario"].casefold()]
        if len(matches) != 1 or matches[0].get("decision_actual") != "P" or matches[0].get("decision_origen") != "P_PENDIENTE":
            fail(f"el estado P/P o DOI no concuerda con inventario: {r['identidad_historica']}")
        if matches[0].get("titulo", "").casefold() != r["titulo"].casefold():
            fail(f"título no concuerda con la identidad R6: {r['identidad_historica']}")
        transports = [x for x in transport if x.get("cohorte") == "R6" and x.get("id_openalex") == r["identidad_historica"] and (x.get("doi") or "").casefold() == r["doi_primario"].casefold()]
        if len(transports) != 1 or transports[0].get("titulo", "").casefold() != r["titulo"].casefold():
            fail(f"cruce de transporte título/DOI no es único: {r['identidad_historica']}")
    sources = read_csv(REPO / "02-bibliografia/fuentes.csv")
    src = [x for x in sources if x.get("id") == "SRC-0311"]
    if len(src) != 1 or src[0].get("doi") != "10.46298/lmcs-21(4:3)2025":
        fail("SRC-0311 no coincide con la bibliografía versionada")
    pdf = REPO / "ref/pub/SRC-0311_audrito-collective-processes-2025.pdf"
    if digest(pdf.read_bytes()) != "965a06381359953f9a5c959012086883a978d7951635830eec1dfc5a789801ff":
        fail("la huella de SRC-0311 difiere")
    pilot = read_csv(REPO / "registro-investigacion/piloto.csv")
    if len(pilot) != 727 or sum(x.get("etapa2") == "I" for x in pilot) != 197 or sum(x.get("etapa2") == "E2" for x in pilot) != 17:
        fail("conteo del piloto no coincide con c41b0962")
    pilot_ids = {row.get("id", "") for row in pilot}
    if any(r["identidad_historica"] in pilot_ids for r in bib):
        fail("una referencia P/P aparece como identidad ya formalizada en el piloto")
    if manifest["coverage"] != {"prior_terminal_receipts": 176, "prior_denominator": 195, "new_terminal_receipts": 2, "terminal_receipts_after": 178, "denominator_after": 197, "without_terminal_receipt": 19}:
        fail("cobertura 178/197 no coincide")
    if manifest["selection_snapshot"] != {"pilot_rows": 727, "source_rows": 295, "stage2_I": 197, "stage2_E2": 17, "historical_definitive": 675, "historical_cohort": 2346, "historical_pending": 1671, "selection_changes": 0}:
        fail("estado de selección no coincide")
    if manifest["w7166687330"].get("current_scientific_status") != "P contextual; sin cambio" or manifest["w7166687330"].get("second_independent_read") != "pendiente" or manifest["w7166687330"].get("current_checkout_copy") is not False:
        fail("el estado de W7166687330 no conserva su límite de custodia")
    for rel, expected_sha in manifest["base_file_sha256"].items():
        path = REPO / rel
        if not path.is_file() or digest(path.read_bytes()) != expected_sha:
            fail(f"artefacto base cambiado o ausente: {rel}")

    sums = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="ascii").splitlines():
        expected_sha, rel = line.split("  ", 1)
        path = ROOT / rel
        if not path.is_file() or digest(path.read_bytes()) != expected_sha:
            fail(f"SHA256SUMS divergente: {rel}")
        sums[rel] = expected_sha
    expected_files = {
        "README.md", "bibliografia_saliente.csv", "construir_paquete.py", "ledger.csv",
        "manifest.json", "pares-entrantes.csv", "verificar_recibos.py",
        "responses/W4283322020-p001.json", "responses/W4414847913-p001.json",
    }
    if set(sums) != expected_files:
        fail("SHA256SUMS no cubre exactamente los artefactos esperados")
    print("OK: 2/2 respuestas HTTP 200 terminales, 11 aristas exactas, siete filas bibliográficas P/P; cobertura 178/197; selección sin cambios; W7166687330 permanece P.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"ERROR: {exc}") from exc
