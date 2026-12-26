#!/usr/bin/env python3
"""Verifica el candidato E-05 y sus controles negativos offline."""
from __future__ import annotations

import csv
import copy
import hashlib
import json
import re
from pathlib import Path

import construir


def fail(message: str) -> None:
    raise ValueError(message)


def norm_doi(value: str) -> str:
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value.strip(), flags=re.I).lower()


def verify_payload(repo: Path, pilot_bytes: bytes, source_bytes: bytes, bib_bytes: bytes, pdf_bytes: bytes,
                   decisions: list[dict[str, str]] | None = None,
                   pilot_delta: list[dict[str, str]] | None = None,
                   source_delta: list[dict[str, str]] | None = None) -> None:
    base_pilot, base_sources, base_bib, expected_pilot, expected_sources, expected_bib, real_pilot, real_sources = construir.expected(repo)
    decisions = decisions if decisions is not None else construir.read_rows(construir.PACKAGE / "decisiones.csv")
    pilot_delta = pilot_delta if pilot_delta is not None else real_pilot
    source_delta = source_delta if source_delta is not None else real_sources
    if {r.get("identidad_historica") for r in decisions} != construir.DECISION_KEYS or len(decisions) != 3:
        fail("decisiones.csv debe contener las tres identidades R6 y su estado real")
    if len({r["identidad_historica"] for r in decisions}) != 3:
        fail("identidad histórica duplicada")
    by_key = {r["identidad_historica"]: r for r in decisions}
    for key, row in by_key.items():
        if row["openalex_id"] != key or row["doi"] != construir.DOI_BY_KEY[key]:
            fail(f"ID/DOI no corresponde a {key}")
        expected_stage2 = "I" if key in construir.CANDIDATE_KEYS else "P"
        if row["decision_etapa1"] != "P" or row["decision_etapa2"] != expected_stage2:
            fail(f"categoría E-05 no corresponde a {key}")
        expected_source_id = construir.SOURCE_BY_KEY.get(key, "")
        if row["source_id"] != expected_source_id or not all(row[k] for k in ("titulo", "version_y_acceso", "localizadores", "evidencia_y_alcance", "limite", "referencia")):
            fail(f"evidencia o procedencia incompleta para {key}")
    if "no fijada" not in by_key["W4398796342"]["version_y_acceso"].lower():
        fail("W4398796342 debe permanecer P/P mientras su versión no esté fijada")

    if pilot_delta != real_pilot or len(pilot_delta) != 2 or {r["id"] for r in pilot_delta} != construir.CANDIDATE_KEYS:
        fail("piloto_delta.csv debe conservar solo las dos identidades respaldadas")
    if any(r["etapa1"] != "P" or r["etapa2"] != "I" or r["pendiente"] or r["duplicado_de"] for r in pilot_delta):
        fail("el delta promueve etapa 1, agrega pendiente o marca duplicado")
    if source_delta != real_sources or len(source_delta) != 2 or {r["id"] for r in source_delta} != set(construir.SOURCE_BY_KEY.values()):
        fail("fuentes_delta.csv debe contener solo las dos fichas respaldadas")

    pilot_fields, base_pilot_rows = construir.rows_from_bytes(base_pilot, construir.PILOT)
    source_fields, base_source_rows = construir.rows_from_bytes(base_sources, construir.SOURCES)
    current_pilot_fields, current_pilot_rows = construir.rows_from_bytes(pilot_bytes, construir.PILOT)
    current_source_fields, current_source_rows = construir.rows_from_bytes(source_bytes, construir.SOURCES)
    if current_pilot_fields != pilot_fields or current_source_fields != source_fields:
        fail("encabezado CSV alterado")
    base_ids = [r["id"] for r in base_pilot_rows]
    if len(base_ids) != len(set(base_ids)) or set(base_ids) & construir.DECISION_KEYS:
        fail("una identidad nueva ya existe o hay duplicados en el piloto base")
    base_source_ids = {r["id"] for r in base_source_rows}
    base_dois = {norm_doi(r["doi"]) for r in base_source_rows if r["doi"]}
    if base_source_ids & set(construir.SOURCE_BY_KEY.values()):
        fail("un SRC nuevo ya existe en fuentes.csv base")
    for row in source_delta:
        if norm_doi(row["doi"]) in base_dois:
            fail(f"DOI ya presente en el catálogo base: {row['doi']}")
        key = next(k for k, value in construir.SOURCE_BY_KEY.items() if value == row["id"])
        if norm_doi(row["doi"]) != norm_doi(construir.DOI_BY_KEY[key]):
            fail(f"DOI de fuente no corresponde a {key}")
        if row["status"] != "Incluida etapa 2" or not row["access_level"]:
            fail(f"estado o acceso no documentado para {row['id']}")

    saldo = construir.read_rows(repo / construir.SALDO)
    saldo_by_id = {r["identidad"]: r for r in saldo}
    if len(saldo_by_id) != len(saldo):
        fail("identidad duplicada en el saldo histórico")
    for key in construir.DECISION_KEYS:
        row = saldo_by_id.get(key)
        if not row or row["categoria_documental"] != "MATRIZ" or row["estado_cientifico_en_main"] != "SIN_FILA_DEFINITIVA" or row["decision_origen_inventario"] != "P_PENDIENTE":
            fail(f"estado de origen distinto al corte para {key}")

    raw_records = {}
    for key, (path, expected_hash) in construir.RAW_BY_KEY.items():
        raw_bytes = (repo / path).read_bytes()
        if hashlib.sha256(raw_bytes).hexdigest() != expected_hash:
            fail(f"hash de metadata raw cambió: {path}")
        payload = json.loads(raw_bytes)
        raw_records[key] = next((r for r in payload.get("results", []) if r.get("id", "").endswith("/" + key)), None)
        if not raw_records[key] or norm_doi(raw_records[key].get("doi", "")) != norm_doi(construir.DOI_BY_KEY[key]):
            fail(f"el raw R6 no confirma ID/DOI de {key}")
        if not raw_records[key].get("title"):
            fail(f"el raw R6 no contiene título para {key}")
    source_by_id = {r["id"]: r for r in source_delta}
    for key, source_id in construir.SOURCE_BY_KEY.items():
        if source_by_id[source_id]["title"] != raw_records[key]["title"]:
            fail(f"título bibliográfico no coincide con el raw R6 de {key}")
    if any(by_key[key]["titulo"] != raw_records[key]["title"] for key in construir.DECISION_KEYS):
        fail("título en decisiones no coincide con la metadata R6 exacta")

    if current_pilot_rows != base_pilot_rows + pilot_delta:
        if not pilot_bytes.startswith(base_pilot):
            fail("prefijo histórico de piloto alterado o truncado")
        fail("piloto.csv no coincide con el delta exacto")
    if current_source_rows != base_source_rows + source_delta:
        if not source_bytes.startswith(base_sources):
            fail("prefijo histórico de fuentes alterado o truncado")
        fail("fuentes.csv no coincide con el delta exacto")
    if not bib_bytes.startswith(base_bib) or bib_bytes != construir.append_bib(base_bib, (construir.PACKAGE / "referencias_delta.bib").read_bytes()):
        fail("referencias.bib no conserva el prefijo o el delta bibliográfico exacto")
    bib_keys = re.findall(rb"@\w+\s*\{\s*([^,\s]+)", bib_bytes)
    base_bib_keys = set(re.findall(rb"@\w+\s*\{\s*([^,\s]+)", base_bib))
    candidate_bib_keys = set(bib_keys)
    if len(bib_keys) != len(candidate_bib_keys) or candidate_bib_keys - base_bib_keys != {b"SRC0311", b"SRC0312"}:
        fail("claves BibTeX duplicadas, omitidas o W439 indebidamente formalizada")
    if len(current_pilot_rows) != 727 or len(current_source_rows) != 295 or sum(r["etapa2"] == "I" for r in current_pilot_rows) != 197:
        fail("conteo de piloto/fuentes/I candidato no es 727/295/197")
    if sum(r["etapa2"] == "E2" for r in current_pilot_rows) != 17:
        fail("el candidato cambia E2")
    if len(pdf_bytes) != construir.PUBLIC_PDF_BYTES or hashlib.sha256(pdf_bytes).hexdigest() != construir.PUBLIC_PDF_SHA256:
        fail("el original público CC BY fue alterado o sustituido")


def expect_failure(label: str, call) -> None:
    try:
        call()
    except (ValueError, KeyError):
        return
    raise AssertionError(f"el control negativo no rechazó: {label}")


def negative_controls(repo: Path, base_pilot: bytes, base_sources: bytes, base_bib: bytes,
                      candidate_pilot: bytes, candidate_sources: bytes, candidate_bib: bytes,
                      pdf_bytes: bytes, decisions: list[dict[str, str]], pilot_delta: list[dict[str, str]], source_delta: list[dict[str, str]]) -> int:
    checks = []
    checks.append(("decisión omitida", lambda: verify_payload(repo, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes, decisions[:-1])))
    duplicate_decisions = decisions + [copy.deepcopy(decisions[0])]
    checks.append(("decisión duplicada", lambda: verify_payload(repo, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes, duplicate_decisions)))
    substituted = copy.deepcopy(decisions)
    substituted[0]["identidad_historica"] = "W4283322021"
    checks.append(("identidad sustituida", lambda: verify_payload(repo, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes, substituted)))
    promoted_w439 = copy.deepcopy(decisions)
    w439 = next(r for r in promoted_w439 if r["identidad_historica"] == "W4398796342")
    w439["decision_etapa2"] = "I"
    w439["source_id"] = "SRC-0313"
    checks.append(("W439 promovido sin versión fijada", lambda: verify_payload(repo, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes, promoted_w439)))
    promoted = copy.deepcopy(pilot_delta)
    promoted[0]["etapa1"] = "E1"
    checks.append(("promoción improcedente de etapa 1", lambda: verify_payload(repo, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes, decisions, promoted, source_delta)))
    checks.append(("fila omitida", lambda: verify_payload(repo, base_pilot + construir.encode_rows(pilot_delta[:-1], construir.PILOT_FIELDS), candidate_sources, candidate_bib, pdf_bytes)))
    checks.append(("fila duplicada", lambda: verify_payload(repo, base_pilot + construir.encode_rows(pilot_delta + [pilot_delta[0]], construir.PILOT_FIELDS), candidate_sources, candidate_bib, pdf_bytes)))
    substituted_delta = copy.deepcopy(pilot_delta)
    substituted_delta[0]["id"] = "W4398796342"
    checks.append(("ID W sustituido", lambda: verify_payload(repo, base_pilot + construir.encode_rows(substituted_delta, construir.PILOT_FIELDS), candidate_sources, candidate_bib, pdf_bytes, decisions, substituted_delta, source_delta)))
    unversioned_w439_pilot = copy.deepcopy(pilot_delta)
    extra_w439 = copy.deepcopy(pilot_delta[0])
    extra_w439["id"] = "W4398796342"
    unversioned_w439_pilot.append(extra_w439)
    checks.append(("fila piloto W439 añadida sin versión", lambda: verify_payload(repo, base_pilot + construir.encode_rows(unversioned_w439_pilot, construir.PILOT_FIELDS), candidate_sources, candidate_bib, pdf_bytes, decisions, unversioned_w439_pilot, source_delta)))
    unversioned_w439_source = copy.deepcopy(source_delta)
    extra_source = copy.deepcopy(source_delta[0])
    extra_source["id"] = "SRC-0313"
    extra_source["doi"] = construir.DOI_BY_KEY["W4398796342"]
    unversioned_w439_source.append(extra_source)
    checks.append(("ficha bibliográfica W439 añadida sin versión", lambda: verify_payload(repo, candidate_pilot, base_sources + construir.encode_rows(unversioned_w439_source, construir.SOURCE_FIELDS), candidate_bib, pdf_bytes, decisions, pilot_delta, unversioned_w439_source)))
    bad_sources = copy.deepcopy(source_delta)
    bad_sources[0]["doi"] = "10.0000/incorrecto"
    checks.append(("DOI discordante", lambda: verify_payload(repo, candidate_pilot, base_sources + construir.encode_rows(bad_sources, construir.SOURCE_FIELDS), candidate_bib, pdf_bytes, decisions, pilot_delta, bad_sources)))
    checks.append(("BibTeX omitido", lambda: verify_payload(repo, candidate_pilot, candidate_sources, base_bib, pdf_bytes)))
    altered_prefix = bytes([base_pilot[0] ^ 1]) + base_pilot[1:]
    checks.append(("prefijo histórico alterado", lambda: verify_payload(repo, altered_prefix + construir.encode_rows(pilot_delta, construir.PILOT_FIELDS), candidate_sources, candidate_bib, pdf_bytes)))
    checks.append(("PDF público corrupto", lambda: verify_payload(repo, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes[:-1] + bytes([pdf_bytes[-1] ^ 1]))))
    for label, call in checks:
        expect_failure(label, call)
    return len(checks)


def main() -> None:
    repo = construir.root()
    base_pilot, base_sources, base_bib, candidate_pilot, candidate_sources, candidate_bib, pilot_delta, source_delta = construir.expected(repo)
    pilot_bytes = (repo / construir.PILOT).read_bytes()
    source_bytes = (repo / construir.SOURCES).read_bytes()
    bib_bytes = (repo / construir.BIB).read_bytes()
    pdf_bytes = (repo / construir.PDF).read_bytes()
    verify_payload(repo, pilot_bytes, source_bytes, bib_bytes, pdf_bytes)
    manifest = construir.manifest(repo)
    recorded = json.loads((construir.PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    if recorded != manifest:
        fail("manifest.json no corresponde a los artefactos presentes")
    expected_sums = "".join(f"{construir.sha((repo / path).read_bytes())}  {path}\n" for path in sorted(construir.TRACKED_CHECKS) if (repo / path).exists())
    if (construir.PACKAGE / "SHA256SUMS").read_text(encoding="utf-8") != expected_sums:
        fail("SHA256SUMS no coincide con los archivos enumerados")
    negatives = negative_controls(repo, base_pilot, base_sources, base_bib, candidate_pilot, candidate_sources, candidate_bib, pdf_bytes,
                                  construir.read_rows(construir.PACKAGE / "decisiones.csv"), pilot_delta, source_delta)
    print(f"OK: 3 identidades conciliadas (2 I, W439 en P/P), prefijos, raw R6, saldos, licencia/bytes, manifest y hashes; {negatives} controles negativos.")


if __name__ == "__main__":
    main()
