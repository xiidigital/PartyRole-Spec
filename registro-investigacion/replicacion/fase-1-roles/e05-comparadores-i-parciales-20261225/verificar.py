#!/usr/bin/env python3
"""Verifica identidad, evidencia, prefijos, manifest y controles negativos."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path

import construir


def fail(msg: str) -> None:
    raise ValueError(msg)


def norm_doi(value: str) -> str:
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value.strip(), flags=re.I).lower()


def verify_payload(repo: Path, pilot_bytes: bytes, catalog_bytes: bytes,
                   decisions: list[dict[str, str]] | None = None,
                   pilot_delta: list[dict[str, str]] | None = None,
                   source_delta: list[dict[str, str]] | None = None) -> None:
    base_pilot, base_catalog, expected_pilot, expected_catalog, real_pilot_delta, real_source_delta = construir.expected(repo)
    decisions = decisions if decisions is not None else construir.read_rows(construir.PACKAGE / "decisiones.csv")
    pilot_delta = pilot_delta if pilot_delta is not None else real_pilot_delta
    source_delta = source_delta if source_delta is not None else real_source_delta
    keys = [r["identidad_historica"] for r in decisions]
    if len(keys) != 8 or len(set(keys)) != 8 or set(keys) != construir.ALL_KEYS:
        fail("decisiones.csv no contiene exactamente las ocho identidades históricas")
    by_key = {r["identidad_historica"]: r for r in decisions}
    for key, row in by_key.items():
        if row["decision_etapa1"] != "P" or not row["doi"] or not row["version_y_acceso"] or not row["localizadores"] or not row["evidencia_y_alcance"] or not row["limite"] or not row["referencia"]:
            fail(f"metadatos/evidencia incompletos para {key}")
    if {k for k, r in by_key.items() if r["decision_etapa2"] == "I"} != construir.EXPECTED_I:
        fail("decisiones de etapa 2 no contienen exactamente las cinco I ratificadas")
    if {k for k, r in by_key.items() if r["decision_etapa2"] == "E2"} != construir.EXPECTED_E2:
        fail("decisiones de etapa 2 no contienen exactamente las dos E2 de texto completo")
    if by_key[construir.PENDING]["decision_etapa2"] != "A" or by_key[construir.PENDING]["source_id"]:
        fail("SRC-S-0881 debe conservar P/A sin fuente editorial formalizada")
    if any(r["decision_etapa2"] not in ("I", "E2", "A") for r in decisions):
        fail("se detectó E2 u otra categoría fuera del bloque ratificado")
    if {r["id"] for r in pilot_delta} != construir.DECIDED_KEYS or len(pilot_delta) != 7:
        fail("el delta del piloto debe contener exactamente siete identidades decididas")
    if len({r["id"] for r in pilot_delta}) != 7 or any(r["etapa1"] != "P" for r in pilot_delta):
        fail("duplicación o categoría incorrecta en el delta del piloto")
    decision_category = {r["identidad_historica"]: r["decision_etapa2"] for r in decisions if r["decision_etapa2"] in ("I", "E2")}
    if {r["id"]: r["etapa2"] for r in pilot_delta} != decision_category:
        fail("las categorías del delta no corresponden a las decisiones individuales")
    source_ids = {r["source_id"] for r in decisions if r["decision_etapa2"] in ("I", "E2")}
    if source_ids != {f"SRC-{n:04d}" for n in range(281, 288)} or {r["id"] for r in source_delta} != source_ids or len(source_delta) != 7:
        fail("el delta bibliográfico no contiene exactamente SRC-0281–SRC-0287")
    source_by_id = {r["id"]: r for r in source_delta}
    if len(source_by_id) != 7:
        fail("identificador duplicado en el delta bibliográfico")
    for r in decisions:
        if r["decision_etapa2"] not in ("I", "E2"):
            continue
        source = source_by_id.get(r["source_id"])
        if not source or norm_doi(source["doi"]) != norm_doi(r["doi"]):
            fail(f"DOI/fuente no corresponde a identidad exacta {r['identidad_historica']}")
        if r["identidad_historica"] not in source["notes"]:
            fail(f"falta enlace explícito de identidad histórica en {r['source_id']}")
        expected_status = "I etapa 2 propuesta" if r["decision_etapa2"] == "I" else "Excluida etapa 2 (E2)"
        if source["status"] != expected_status or not source["access_level"]:
            fail(f"estado o derechos no registrados para {r['source_id']}")
    saldo = {r["identidad"]: r for r in construir.read_rows(repo / construir.SALDO)}
    if set(saldo) & construir.ALL_KEYS != construir.ALL_KEYS:
        fail("el saldo histórico no contiene exactamente las ocho claves propuestas")
    for key, row in saldo.items():
        if key not in construir.ALL_KEYS:
            continue
        expected_state = "P_PENDIENTE" if key in {"W1120277747", "W2035527853"} else "P"
        if row["estado_cientifico_en_main"] != "SIN_FILA_DEFINITIVA" or row["decision_origen_inventario"] != expected_state:
            fail(f"saldo/origen distinto al corte para {key}")
    if pilot_bytes != expected_pilot:
        if not pilot_bytes.startswith(base_pilot):
            fail("prefijo histórico de piloto alterado o truncado")
        fail("piloto no coincide byte por byte con siete altas exactas")
    if catalog_bytes != expected_catalog:
        if not catalog_bytes.startswith(base_catalog):
            fail("prefijo histórico de fuentes alterado o truncado")
        fail("catálogo no coincide byte por byte con siete fuentes exactas")
    pilot = construir.read_rows(construir.root() / construir.PILOT)
    catalog = construir.read_rows(construir.root() / construir.CATALOG)
    if len(pilot) != 707 or len(catalog) != 272:
        fail("conteo candidato de piloto/fuentes no es 707/272")
    if [r["id"] for r in pilot[-7:]] != [r["id"] for r in pilot_delta]:
        fail("orden de las siete identidades añadidas no coincide")
    if any(sum(1 for old in pilot[:-7] if old["id"] == r["id"]) for r in pilot[-7:]):
        fail("una identidad nueva ya aparecía en el prefijo del piloto")
    if sum(1 for r in pilot if r["etapa2"] == "I") != 176:
        fail("el candidato no conserva 171 I y añade cinco")
    if sum(1 for r in pilot if r["etapa2"] == "E2") != 17:
        fail("el candidato no conserva 15 E2 y añade dos")
    base_catalog_bytes = construir.git_bytes(repo, f"{construir.BASE}:{construir.CATALOG}")
    base_dois = {norm_doi(r["doi"]) for r in csv.DictReader(base_catalog_bytes.decode("utf-8").splitlines()) if r["doi"]}
    if any(norm_doi(r["doi"]) in base_dois for r in source_delta):
        fail("un DOI nuevo ya existe en el catálogo base")


def expect_rejected(label: str, expected_text: str, **kwargs) -> None:
    repo = construir.root()
    pilot = (repo / construir.PILOT).read_bytes()
    catalog = (repo / construir.CATALOG).read_bytes()
    try:
        verify_payload(repo, pilot, catalog, **kwargs)
    except (ValueError, KeyError, IndexError) as exc:
        if expected_text not in str(exc):
            fail(f"negativo {label} rechazado por mensaje inesperado: {exc}")
    else:
        fail(f"falló control negativo: {label}")


def main() -> None:
    repo = construir.root()
    package = construir.PACKAGE
    pilot = (repo / construir.PILOT).read_bytes()
    catalog = (repo / construir.CATALOG).read_bytes()
    decisions = construir.read_rows(package / "decisiones.csv")
    pilot_delta = construir.read_rows(package / "piloto_delta.csv")
    source_delta = construir.read_rows(package / "fuentes_delta.csv")
    verify_payload(repo, pilot, catalog)

    negatives = 0
    omitted = [r for r in pilot_delta if r["id"] != "SRC-035"]
    expect_rejected("omisión", "exactamente siete identidades", pilot_delta=omitted); negatives += 1
    duplicate = pilot_delta + [dict(pilot_delta[0])]
    expect_rejected("duplicación", "exactamente siete identidades", pilot_delta=duplicate); negatives += 1
    substituted = [dict(r) for r in pilot_delta]
    next(r for r in substituted if r["id"] == "SRC-035")["id"] = "W2998579681"
    expect_rejected("SRC sustituido por W", "exactamente siete identidades", pilot_delta=substituted); negatives += 1
    changed = [dict(r) for r in decisions]
    next(r for r in changed if r["identidad_historica"] == "SRC-S-0107")["doi"] = "10.0000/doi-sustituido"
    expect_rejected("DOI sustituido", "DOI/fuente no corresponde", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]
    next(r for r in changed if r["identidad_historica"] == "SRC-S-0262")["decision_etapa2"] = "E2"
    expect_rejected("categoría sustituida", "exactamente las cinco I", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]
    next(r for r in changed if r["identidad_historica"] == "W1120277747")["localizadores"] = ""
    expect_rejected("localizador eliminado", "metadatos/evidencia incompletos", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]
    next(r for r in changed if r["identidad_historica"] == construir.PENDING)["decision_etapa2"] = "I"
    expect_rejected("P/A promocionada", "exactamente las cinco I", decisions=changed); negatives += 1
    prefix = bytearray(pilot); prefix[0] = (prefix[0] + 1) % 256
    try:
        verify_payload(repo, bytes(prefix), catalog)
    except ValueError as exc:
        if "prefijo histórico" not in str(exc):
            fail(f"negativo de prefijo rechazado por motivo inesperado: {exc}")
    else:
        fail("falló control negativo de prefijo histórico")
    negatives += 1
    changed_sources = [dict(r) for r in source_delta]
    changed_sources[0]["doi"] = "10.0000/fuente-sustituida"
    expect_rejected("DOI en fuentes_delta sustituido", "DOI/fuente no corresponde", source_delta=changed_sources); negatives += 1
    if negatives != 9:
        fail(f"se esperaban nueve negativos; ejecutados {negatives}")

    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    base_pilot, base_catalog, expected_pilot, expected_catalog, _, _ = construir.expected(repo)
    checks = {
        "schema": "e05-comparadores-i-parciales-8-v1",
        "base_commit": construir.BASE,
        "base_pilot_rows": 700,
        "candidate_pilot_rows": 707,
        "base_source_rows": 265,
        "candidate_source_rows": 272,
        "base_stage2_i": 171,
        "candidate_stage2_i": 176,
        "base_stage2_e2": 15,
        "candidate_stage2_e2": 17,
        "candidate_historical_definitive": 654,
        "candidate_historical_pending": 1692,
        "pilot_additions": [r["id"] for r in pilot_delta],
        "source_additions": [r["id"] for r in source_delta],
        "base_pilot_sha256": construir.sha(base_pilot),
        "candidate_pilot_sha256": construir.sha(expected_pilot),
        "base_source_sha256": construir.sha(base_catalog),
        "candidate_source_sha256": construir.sha(expected_catalog),
        "decisiones_sha256": construir.sha((package / "decisiones.csv").read_bytes()),
    }
    for key, value in checks.items():
        if manifest.get(key) != value:
            fail(f"manifest desactualizado: {key}")
    for path, digest in manifest["public_artifact_sha256"].items():
        if construir.sha((repo / path).read_bytes()) != digest:
            fail(f"manifest no coincide con documento público {path}")
    sums = {}
    for line in (package / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        sums[path] = digest
    if set(sums) != set(construir.SUM_PATHS):
        fail("SHA256SUMS no contiene exactamente el conjunto de artefactos documentados")
    for path, digest in sums.items():
        if construir.sha((repo / path).read_bytes()) != digest:
            fail(f"SHA256SUMS no coincide: {path}")
    print("OK: 8 identidades exactas (5 I parciales, 2 E2, 1 P/A), 700 filas y 265 fuentes preservadas por bytes, candidato 707/272, cohorte 654/2346 (1692 pendientes), manifiesto y 9 negativos.")


if __name__ == "__main__":
    main()
