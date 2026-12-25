#!/usr/bin/env python3
"""Verificación reproducible del lote de cotejos E-05, sin leer PDF privados."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parent
EXPECTED_DECISIONS = {
    "W7235365858": ("P", "I", "SRC-0263", "10.48550/arxiv.2611.18952"),
    "W4400932824": ("P", "I", "SRC-0264", ""),
    "SRC-097": ("P", "I", "SRC-0265", "10.11591/ijeecs.v12.i3.pp1394-1400"),
    "SRC-S-0285": ("P", "I", "SRC-0266", "10.22395/angr.v15n30a9"),
    "SRC-S-1022": ("P", "E1", "", "10.36948/ijfmr.2025.v07i04.54464"),
}
EXPECTED_SOURCE_IDS = {"SRC-0263", "SRC-0264", "SRC-0265", "SRC-0266"}
PRIVATE_IDS = {"SRC-097", "SRC-S-0246", "SRC-S-0283", "SRC-S-0285", "SRC-S-1022"}
FROZEN_BASE_FORMAL_IDS = {
    "W111219300", "W1594773397", "W2737869184", "W2891869745",
    "W4285794235", "W4360845889", "W4386998813",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def csv_dicts(data: bytes) -> list[dict[str, str]]:
    stream = io.StringIO(data.decode("utf-8-sig"), newline="")
    return list(csv.DictReader(stream))


def csv_bytes(fieldnames: list[str], rows: list[dict[str, str]]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def csv_delta_bytes(fieldnames: list[str], rows: list[dict[str, str]]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


def git_show(repo: Path, revision: str, path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=repo)


def norm_doi(value: str) -> str:
    value = (value or "").strip().lower()
    value = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value)
    return value.rstrip("/ ")


def is_formal(row: dict[str, str]) -> bool:
    return row["etapa1"] in {"E1", "D"} or row["etapa2"] in {"I", "E1", "E2", "D"}


def validate_frozen_intersection(
    saldo: list[dict[str, str]],
    base_pilot_rows: list[dict[str, str]],
    candidate_pilot_rows: list[dict[str, str]],
    manifest: dict,
) -> dict[str, int]:
    projection = manifest["historical_projection"]
    identities = [r["identidad"] for r in saldo]
    require(len(identities) == projection["frozen_saldo_rows"], "El saldo congelado no tiene el total de identidades declarado.")
    require(len(set(identities)) == len(identities), "Identidad repetida en el saldo congelado.")
    categories = {r["identidad"]: r["categoria_documental"] for r in saldo}
    category_counts: dict[str, int] = {}
    for row in saldo:
        category_counts[row["categoria_documental"]] = category_counts.get(row["categoria_documental"], 0) + 1
    require(category_counts == projection["frozen_category_counts"], f"Categorías del saldo congelado cambiaron: {category_counts}.")
    saldo_ids = set(identities)

    base_formal = {r["id"] for r in base_pilot_rows if is_formal(r)} & saldo_ids
    candidate_formal = {r["id"] for r in candidate_pilot_rows if is_formal(r)} & saldo_ids
    expected_base = set(projection["base_formal_ids"])
    expected_added = set(projection["candidate_added_formal_ids"])
    expected_candidate = expected_base | expected_added
    require(base_formal == expected_base, f"Intersección formal base/saldo distinta: {sorted(base_formal)}.")
    require(candidate_formal == expected_candidate, f"Intersección formal candidata/saldo distinta: {sorted(candidate_formal)}.")
    require(base_formal <= candidate_formal, "El candidato perdió una decisión formal del piloto base.")
    require(candidate_formal - base_formal == expected_added, "Las cinco decisiones nuevas no concilian con el saldo exacto.")

    base_pending_categories: dict[str, int] = {}
    candidate_pending_categories: dict[str, int] = {}
    for identity, category in categories.items():
        if identity not in base_formal:
            base_pending_categories[category] = base_pending_categories.get(category, 0) + 1
        if identity not in candidate_formal:
            candidate_pending_categories[category] = candidate_pending_categories.get(category, 0) + 1
    require(base_pending_categories == projection["base_pending_categories"], f"Saldo pendiente por categoría en la base incorrecto: {base_pending_categories}.")
    require(candidate_pending_categories == projection["candidate_pending_categories"], f"Saldo pendiente por categoría del candidato incorrecto: {candidate_pending_categories}.")
    require(len(saldo_ids - base_formal) == projection["pending_before"], "Denominador pendiente de la base no coincide con el saldo congelado.")
    require(len(saldo_ids - candidate_formal) == projection["pending_after"], "Denominador pendiente candidato no coincide con el saldo congelado.")
    return {"frozen_saldo_rows": len(saldo), "frozen_base_formal": len(base_formal), "frozen_candidate_formal": len(candidate_formal)}


def validate_tables(
    pilot_bytes: bytes,
    sources_bytes: bytes,
    base_pilot: bytes,
    base_sources: bytes,
    manifest: dict,
    ledger: list[dict[str, str]],
) -> dict[str, int]:
    require(pilot_bytes.startswith(base_pilot), "El prefijo del piloto base cambió.")
    require(sources_bytes.startswith(base_sources), "El prefijo de fuentes base cambió.")

    base_pilot_rows = csv_dicts(base_pilot)
    pilot_rows = csv_dicts(pilot_bytes)
    base_source_rows = csv_dicts(base_sources)
    source_rows = csv_dicts(sources_bytes)
    pilot_delta = pilot_rows[len(base_pilot_rows) :]
    source_delta = source_rows[len(base_source_rows) :]

    require(len(pilot_delta) == 5, f"Esperadas cinco filas nuevas de piloto; encontradas {len(pilot_delta)}.")
    require({r["id"] for r in pilot_delta} == set(EXPECTED_DECISIONS), "Conjunto de identidades nuevas de piloto incorrecto.")
    require(len({r["id"] for r in pilot_delta}) == len(pilot_delta), "Identidad duplicada en las altas de piloto.")
    require(not ({r["id"] for r in pilot_delta} & {r["id"] for r in base_pilot_rows}), "Una identidad nueva ya existe en el piloto base.")

    for row in pilot_delta:
        expected_stage1, expected_stage2, expected_source_id, expected_doi = EXPECTED_DECISIONS[row["id"]]
        require(row["etapa1"] == expected_stage1, f"Etapa 1 inesperada para {row['id']}.")
        require(row["etapa2"] == expected_stage2, f"Etapa 2 inesperada para {row['id']}.")
        require(expected_source_id in row["motivo_etapa2"], f"Falta el source_id en motivo_etapa2 de {row['id']}.") if expected_source_id else None
        require(row["duplicado_de"] == "", f"La fila {row['id']} tiene un destino D no permitido.")

    require(len(source_delta) == 4, f"Esperadas cuatro altas de fuentes; encontradas {len(source_delta)}.")
    require({r["id"] for r in source_delta} == EXPECTED_SOURCE_IDS, "Conjunto de source_id añadido incorrecto.")
    require(len({r["id"] for r in source_delta}) == len(source_delta), "source_id duplicado en las altas.")
    require(len({r["id"] for r in source_rows}) == len(source_rows), "source_id duplicado contra el prefijo del catálogo.")
    source_map = {r["id"]: r for r in source_delta}
    for source_id, expected_doi in manifest["appended_sources"]["dois"].items():
        require(source_id in source_map, f"Falta {source_id} en las altas de fuentes.")
        require(norm_doi(source_map[source_id]["doi"]) == norm_doi(expected_doi), f"DOI incorrecto para {source_id}.")

    base_dois = {norm_doi(r["doi"]) for r in base_source_rows if norm_doi(r["doi"])}
    new_dois = [norm_doi(r["doi"]) for r in source_delta if norm_doi(r["doi"])]
    require(len(new_dois) == len(set(new_dois)), "DOI nuevo repetido entre las altas de fuentes.")
    require(not (set(new_dois) & base_dois), "Una alta de fuente repite un DOI exacto del catálogo base.")

    expected_ledger = set(manifest["decisions_ledger"]["identities"])
    require({r["identidad"] for r in ledger} == expected_ledger and len(ledger) == len(expected_ledger), "Dictámenes no coinciden con las siete identidades declaradas.")
    counts: dict[str, int] = {}
    for row in ledger:
        counts[row["decision"]] = counts.get(row["decision"], 0) + 1
        require(row["decision"] in {"I", "E1", "P"}, f"Código inesperado en el expediente: {row['decision']}.")
        if row["identidad"] in PRIVATE_IDS:
            require(row["sha256_publico"] == "" and row["bytes_publicos"] == "", f"Se filtró una huella o tamaño privado para {row['identidad']}.")
            require(row["binario_publicado"] == "no", f"Se afirma publicación de un binario privado para {row['identidad']}.")
        require("/workspace/" not in " ".join(row.values()), "El expediente revela una ruta privada absoluta.")
        require("libfile_" not in " ".join(row.values()), "El expediente revela un ID privado de Library.")
    ledger_map = {r["identidad"]: r for r in ledger}
    for identity, (_, _, source_id, expected_doi) in EXPECTED_DECISIONS.items():
        if expected_doi:
            ledger_doi = norm_doi(ledger_map[identity]["doi"])
            require(ledger_doi == norm_doi(expected_doi), f"DOI de expediente incorrecto para {identity}.")
            if source_id:
                require(norm_doi(source_map[source_id]["doi"]) == norm_doi(expected_doi), f"DOI de fuente no concuerda para {identity}.")
    require(counts == manifest["decisions_ledger"]["counts"], f"Conteo de dictámenes incorrecto: {counts}.")

    totals = manifest["candidate_totals"]
    require(len(pilot_rows) == totals["pilot_rows"], "Total de filas de piloto candidato incorrecto.")
    require(len(source_rows) == totals["source_rows"], "Total de fuentes candidato incorrecto.")
    pilot_counts = {
        "I": sum(r["etapa2"] == "I" for r in pilot_rows),
        "E1": sum(r["etapa2"] == "E1" for r in pilot_rows),
        "E2": sum(r["etapa2"] == "E2" for r in pilot_rows),
        "D": sum(r["etapa1"] == "D" or r["etapa2"] == "D" for r in pilot_rows),
        "A": sum(r["etapa2"] == "A" for r in pilot_rows),
    }
    for key, expected in (("I", totals["stage2_I"]), ("E1", totals["stage2_E1"]), ("E2", totals["stage2_E2"]), ("D", totals["duplicates"]), ("A", totals["access_pending"])):
        require(pilot_counts[key] == expected, f"Conteo de {key} en piloto incorrecto: {pilot_counts[key]}.")
    return {"pilot_rows": len(pilot_rows), "source_rows": len(source_rows), **pilot_counts}


def validate_campaign(repo: Path, manifest: dict, base_pilot: bytes, base_sources: bytes, candidate_pilot: bytes) -> dict[str, int]:
    base = manifest["base_main"]
    for key in ("saldo_path", "semantic_path", "inventory_path"):
        path = manifest["campaign_crosswalk"][key]
        expected_key = key.replace("_path", "_sha256")
        data = git_show(repo, base, path)
        require(sha256(data) == manifest["campaign_crosswalk"][expected_key], f"Huella de insumo de cruce incorrecta: {path}.")

    saldo = csv_dicts(git_show(repo, base, manifest["campaign_crosswalk"]["saldo_path"]))
    semantic = csv_dicts(git_show(repo, base, manifest["campaign_crosswalk"]["semantic_path"]))
    inv = csv_dicts(git_show(repo, base, manifest["campaign_crosswalk"]["inventory_path"]))
    frozen_intersection = validate_frozen_intersection(saldo, csv_dicts(base_pilot), csv_dicts(candidate_pilot), manifest)
    category = {r["identidad"]: r["categoria_documental"] for r in saldo}
    semantic_p = [r for r in semantic if r["decision_semantica"] == "P" and category.get(r["identidad"]) == "MATRIZ"]
    require(len(semantic_p) == manifest["campaign_crosswalk"]["semantic_p_and_matriz"], "Saldo de P semánticas MATRIZ no coincide.")

    base_rows = csv_dicts(base_pilot)
    base_formal = {
        r["id"] for r in base_rows
        if r["etapa1"] in {"E1", "D"} or r["etapa2"] in {"I", "E1", "E2", "D"}
    }
    matched_formal = {r["identidad"] for r in semantic_p if r["identidad"] in base_formal}
    expected_formal = set(manifest["campaign_crosswalk"]["previously_formal_ids"])
    require(matched_formal == expected_formal, f"Decisiones previas del cruce distintas: {sorted(matched_formal)}.")
    pending = {r["identidad"] for r in semantic_p} - matched_formal
    require(len(pending) == manifest["campaign_crosswalk"]["pending_before_this_candidate"], "Denominador previo 826 no coincide.")
    cohorts = {}
    for row in semantic_p:
        if row["identidad"] in pending:
            cohorts[row["cohorte"]] = cohorts.get(row["cohorte"], 0) + 1
    require(cohorts == manifest["campaign_crosswalk"]["pending_by_cohort_before"], f"Partición de los 826 incorrecta: {cohorts}.")
    to_resolve = set(manifest["campaign_crosswalk"]["newly_resolved_from_subset"])
    require(to_resolve <= pending, "La nueva I no pertenece al conjunto P de 826.")
    require(len(pending - to_resolve) == manifest["campaign_crosswalk"]["pending_after_this_candidate"], "Saldo P posterior del subconjunto incorrecto.")
    require({r["identidad"] for r in inv if r["identidad"] in pending} == pending, "La conciliación de identidad con el inventario no es exacta.")

    source_base_rows = csv_dicts(base_sources)
    source_dois = {norm_doi(r["doi"]) for r in source_base_rows if norm_doi(r["doi"])}
    pending_dois = {
        norm_doi(r["doi_esperado"] or r["doi_respuesta_primario"])
        for r in semantic_p if r["identidad"] in pending and (r["doi_esperado"] or r["doi_respuesta_primario"])
    }
    require(not (source_dois & pending_dois), "Se halló un DOI exacto de los 826 ya catalogado en fuentes.csv.")

    listing = subprocess.check_output(["git", "ls-files"], cwd=repo, text=True).splitlines()
    exact_pdf_ids = set()
    id_pattern = re.compile(r"(?<![A-Za-z0-9])(?:W\d+|SRC(?:-S)?-\d+)(?![A-Za-z0-9])", re.I)
    for path in listing:
        if path.startswith("ref/pub/pdf/") and path.lower().endswith(".pdf"):
            for token in id_pattern.findall(Path(path).name):
                if token in pending:
                    exact_pdf_ids.add(token)
    require(exact_pdf_ids == set(manifest["campaign_crosswalk"]["archived_primary_exact_ids"]), f"Coincidencias exactas de PDF distinto al manifiesto: {sorted(exact_pdf_ids)}.")
    require("W7235365858" in exact_pdf_ids, "El único PDF exacto del conjunto no quedó conciliado.")

    notes = {
        "W4309569911": "registro-investigacion/replicacion/fase-1-roles/adenda-historicas-oa11-20261224/evidencia-W4309569911.md",
        "SRC-S-1066": "registro-investigacion/replicacion/fase-1-roles/adenda-historicas-oanc-epstein-20261224/evidencia-SRC-S-1066.md",
    }
    for identity, path in notes.items():
        require(identity in pending, f"La nota {identity} ya no pertenece al saldo 826.")
        content = git_show(repo, base, path).decode("utf-8")
        require(identity in content, f"La nota no acredita identidad exacta: {identity}.")
    require("copia íntegra de custodia no incluida" in git_show(repo, base, notes["W4309569911"]).decode("utf-8").casefold(), "La nota W4309569911 ya no distingue texto de copia.")
    require("HTTP 403" in git_show(repo, base, notes["SRC-S-1066"]).decode("utf-8"), "La nota SRC-S-1066 perdió el estado de acceso.")
    return {"semantic_p_matrix": len(semantic_p), "pending_before": len(pending), "pending_after": len(pending - to_resolve), "exact_public_pdf_matches": len(exact_pdf_ids), **frozen_intersection}


def validate_public_assets(repo: Path, manifest: dict) -> None:
    for identity, record in manifest["public_pdfs"].items():
        path = repo / record["path"]
        data = path.read_bytes()
        require(len(data) == record["bytes"], f"Tamaño público incorrecto para {identity}.")
        require(sha256(data) == record["sha256"], f"SHA-256 público incorrecto para {identity}.")

    tracked = subprocess.check_output(["git", "ls-files", "ref/pub/pdf"], cwd=repo, text=True).splitlines()
    for path in tracked:
        base_name = Path(path).name
        for identity in PRIVATE_IDS:
            require(not re.search(r"(?<![A-Za-z0-9])" + re.escape(identity) + r"(?![A-Za-z0-9])", base_name, re.I), f"Binario privado versionado: {path}.")


def expect_failure(label: str, callback) -> None:
    try:
        callback()
    except (ValueError, AssertionError):
        return
    raise AssertionError(f"El control negativo no detectó: {label}.")


def self_test(repo: Path, manifest: dict, base_pilot: bytes, base_sources: bytes, pilot_bytes: bytes, sources_bytes: bytes, ledger: list[dict[str, str]]) -> int:
    pilot_rows = csv_dicts(pilot_bytes)
    base_rows = csv_dicts(base_pilot)
    source_rows = csv_dicts(sources_bytes)
    base_source_rows = csv_dicts(base_sources)
    pilot_headers = list(pilot_rows[0])
    source_headers = list(source_rows[0])
    delta = pilot_rows[len(base_rows) :]
    source_delta = source_rows[len(base_source_rows) :]

    def check_p(rows):
        validate_tables(base_pilot + csv_delta_bytes(pilot_headers, rows), sources_bytes, base_pilot, base_sources, manifest, ledger)

    def check_s(rows):
        validate_tables(pilot_bytes, base_sources + csv_delta_bytes(source_headers, rows), base_pilot, base_sources, manifest, ledger)

    bad = [dict(r) for r in delta]
    bad[0]["id"] = "W0000000000"
    expect_failure("sustitución de identidad", lambda: check_p(bad))

    expect_failure("omisión de fila", lambda: check_p(delta[:-1]))
    expect_failure("duplicación de fila", lambda: check_p(delta + [dict(delta[0])]))

    bad = [dict(r) for r in delta]
    target = next(r for r in bad if r["id"] == "W4400932824")
    target["etapa2"] = "E1"
    expect_failure("cambio de categoría", lambda: check_p(bad))

    bad_sources = [dict(r) for r in source_delta]
    target_source = next(r for r in bad_sources if r["id"] == "SRC-0265")
    target_source["doi"] = "10.11591/ijeecs.v12.i3.pp1394-0000"
    expect_failure("sustitución de DOI", lambda: check_s(bad_sources))

    public_record = manifest["public_pdfs"]["W4400932824"]
    expect_failure("alteración de PDF público", lambda: require(sha256(b"tampered" * 50) == public_record["sha256"], "hash distinto"))
    expect_failure("publicación privada", lambda: validate_private_names(["ref/pub/pdf/SRC-097.pdf"]))
    saldo = csv_dicts(git_show(repo, manifest["base_main"], manifest["campaign_crosswalk"]["saldo_path"]))
    base_formal_rows = csv_dicts(base_pilot)
    for identity in sorted(FROZEN_BASE_FORMAL_IDS):
        altered = [dict(row) for row in pilot_rows]
        target = next(row for row in altered if row["id"] == identity)
        target["etapa1"] = "P"
        target["etapa2"] = "P"
        expect_failure(
            f"pérdida de decisión histórica {identity}",
            lambda altered=altered: validate_frozen_intersection(saldo, base_formal_rows, altered, manifest),
        )
    return 14


def validate_private_names(paths: list[str]) -> None:
    for path in paths:
        if path.lower().endswith(".pdf"):
            for identity in PRIVATE_IDS:
                require(not re.search(r"(?<![A-Za-z0-9])" + re.escape(identity) + r"(?![A-Za-z0-9])", Path(path).name, re.I), f"Binario privado versionado: {path}.")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=PACKAGE.parents[4])
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    repo = args.repo.resolve()
    manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    base = manifest["base_main"]
    pilot_path = "registro-investigacion/piloto.csv"
    sources_path = "02-bibliografia/fuentes.csv"
    base_pilot = git_show(repo, base, pilot_path)
    base_sources = git_show(repo, base, sources_path)
    require(sha256(base_pilot) == manifest["base_files"][pilot_path]["sha256"], "SHA de piloto base no coincide.")
    require(sha256(base_sources) == manifest["base_files"][sources_path]["sha256"], "SHA de fuentes base no coincide.")

    pilot_bytes = (repo / pilot_path).read_bytes()
    sources_bytes = (repo / sources_path).read_bytes()
    ledger = csv_dicts((PACKAGE / manifest["decisions_ledger"]["path"]).read_bytes())
    tables = validate_tables(pilot_bytes, sources_bytes, base_pilot, base_sources, manifest, ledger)
    campaign = validate_campaign(repo, manifest, base_pilot, base_sources, pilot_bytes)
    validate_public_assets(repo, manifest)
    if args.self_test:
        negatives = self_test(repo, manifest, base_pilot, base_sources, pilot_bytes, sources_bytes, ledger)
    else:
        negatives = 0
    print(json.dumps({"ok": True, **tables, **campaign, "negative_controls": negatives}, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, AssertionError, subprocess.CalledProcessError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
