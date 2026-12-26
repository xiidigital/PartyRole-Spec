#!/usr/bin/env python3
"""Verifica identidades, custodia, prefijos, manifiesto y controles negativos."""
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
        if row["decision_etapa1"] != "P" or not all(row[k] for k in ("doi", "version_y_acceso", "localizadores", "evidencia_y_alcance", "limite", "referencia")):
            fail(f"metadatos/evidencia incompletos para {key}")
    if {k for k, r in by_key.items() if r["decision_etapa2"] == "I"} != construir.EXPECTED_I:
        fail("decisiones de etapa 2 no contienen exactamente la I ratificada")
    if {k for k, r in by_key.items() if r["decision_etapa2"] == "E2"} != construir.EXPECTED_E2:
        fail("decisiones de etapa 2 contienen una E2 no ratificada")
    for key in construir.PENDING_PRESERVATION:
        if by_key[key]["decision_etapa2"] != "P" or by_key[key]["source_id"]:
            fail(f"{key} debe conservar P hasta preservar la fuente exacta conforme a AGENTS.md")
    if by_key[construir.PENDING]["decision_etapa2"] != "A" or by_key[construir.PENDING]["source_id"]:
        fail("SRC-S-0881 debe conservar P/A sin fuente editorial formalizada")
    if any(r["decision_etapa2"] not in ("I", "E2", "A", "P") for r in decisions):
        fail("se detectó una categoría fuera del conjunto I/E2/P/A")

    if {r["id"] for r in pilot_delta} != construir.DECIDED_KEYS or len(pilot_delta) != 1:
        fail("el delta del piloto debe contener exactamente una identidad decidida")
    if len({r["id"] for r in pilot_delta}) != 1 or any(r["etapa1"] != "P" for r in pilot_delta):
        fail("duplicación o categoría incorrecta en el delta del piloto")
    decision_category = {r["identidad_historica"]: r["decision_etapa2"] for r in decisions if r["decision_etapa2"] in ("I", "E2")}
    if {r["id"]: r["etapa2"] for r in pilot_delta} != decision_category:
        fail("las categorías del delta no corresponden a las decisiones individuales")

    source_ids = {r["source_id"] for r in decisions if r["decision_etapa2"] in ("I", "E2")}
    if source_ids != {"SRC-0281"} or {r["id"] for r in source_delta} != source_ids or len(source_delta) != 1:
        fail("el delta bibliográfico no contiene exactamente la fuente formalizada")
    source_by_id = {r["id"]: r for r in source_delta}
    if len(source_by_id) != 1:
        fail("identificador duplicado en el delta bibliográfico")
    for row in decisions:
        if row["decision_etapa2"] not in ("I", "E2"):
            continue
        source = source_by_id.get(row["source_id"])
        if not source or norm_doi(source["doi"]) != norm_doi(row["doi"]):
            fail(f"DOI/fuente no corresponde a identidad exacta {row['identidad_historica']}")
        if row["identidad_historica"] not in source["notes"]:
            fail(f"falta enlace explícito de identidad histórica en {row['source_id']}")
        if source["status"] != "I etapa 2 propuesta" or not source["access_level"]:
            fail(f"estado o derechos no registrados para {row['source_id']}")

    saldo = {r["identidad"]: r for r in construir.read_rows(repo / construir.SALDO)}
    if set(saldo) & construir.ALL_KEYS != construir.ALL_KEYS:
        fail("el saldo histórico no contiene exactamente las ocho claves propuestas")
    for key in construir.ALL_KEYS:
        row = saldo[key]
        expected_state = "P_PENDIENTE" if key in {"W1120277747", "W2035527853"} else "P"
        if row["estado_cientifico_en_main"] != "SIN_FILA_DEFINITIVA" or row["decision_origen_inventario"] != expected_state:
            fail(f"saldo/origen distinto al corte para {key}")

    if pilot_bytes != expected_pilot:
        if not pilot_bytes.startswith(base_pilot):
            fail("prefijo histórico de piloto alterado o truncado")
        fail("piloto no coincide byte por byte con el alta exacta")
    if catalog_bytes != expected_catalog:
        if not catalog_bytes.startswith(base_catalog):
            fail("prefijo histórico de fuentes alterado o truncado")
        fail("catálogo no coincide byte por byte con una fuente exacta")
    pilot = construir.read_rows(construir.root() / construir.PILOT)
    catalog = construir.read_rows(construir.root() / construir.CATALOG)
    if len(pilot) != 701 or len(catalog) != 266:
        fail("conteo candidato de piloto/fuentes no es 701/266")
    if [r["id"] for r in pilot[-1:]] != [r["id"] for r in pilot_delta]:
        fail("la identidad añadida no coincide con el delta")
    if any(old["id"] == new["id"] for old in pilot[:-1] for new in pilot[-1:]):
        fail("una identidad nueva ya aparecía en el prefijo del piloto")
    if sum(1 for r in pilot if r["etapa2"] == "I") != 172:
        fail("el candidato no conserva 171 I y añade una")
    if sum(1 for r in pilot if r["etapa2"] == "E2") != 15:
        fail("el candidato debe conservar las 15 E2 de la base")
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


def verify_csv_row_width() -> int:
    cases = [
        ("sobrante", "id,titulo\nSRC-1,Título,celda extra\n", "3 celdas para 2 columnas"),
        ("faltante", "id,titulo,doi\nSRC-1,Título\n", "2 celdas para 3 columnas"),
    ]
    import tempfile
    with tempfile.TemporaryDirectory(prefix="e05-csv-shape-") as tmp:
        for label, content, expected_text in cases:
            path = Path(tmp) / f"{label}.csv"
            path.write_text(content, encoding="utf-8", newline="")
            try:
                construir.read_rows(path)
            except ValueError as exc:
                if expected_text not in str(exc):
                    fail(f"negativo CSV {label} rechazado por motivo inesperado: {exc}")
            else:
                fail(f"falló control negativo CSV {label}")
    return len(cases)


def main() -> None:
    repo = construir.root()
    package = construir.PACKAGE
    pilot = (repo / construir.PILOT).read_bytes()
    catalog = (repo / construir.CATALOG).read_bytes()
    decisions = construir.read_rows(package / "decisiones.csv")
    pilot_delta = construir.read_rows(package / "piloto_delta.csv")
    source_delta = construir.read_rows(package / "fuentes_delta.csv")
    verify_payload(repo, pilot, catalog)

    negatives = verify_csv_row_width()
    expect_rejected("omisión", "exactamente una identidad", pilot_delta=[]); negatives += 1
    expect_rejected("duplicación", "exactamente una identidad", pilot_delta=pilot_delta + [dict(pilot_delta[0])]); negatives += 1
    substituted = [dict(r) for r in pilot_delta]; substituted[0]["id"] = "W0000000000"
    expect_rejected("SRC/W sustituido", "exactamente una identidad", pilot_delta=substituted); negatives += 1
    changed = [dict(r) for r in decisions]; next(r for r in changed if r["identidad_historica"] == "W2035527853")["doi"] = "10.0000/doi-sustituido"
    expect_rejected("DOI de identidad sustituido", "DOI/fuente no corresponde", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]; next(r for r in changed if r["identidad_historica"] == "W1120277747")["decision_etapa2"] = "I"
    expect_rejected("P por preservación promovida a I", "exactamente la I ratificada", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]; next(r for r in changed if r["identidad_historica"] == "SRC-S-0107")["decision_etapa2"] = "E2"
    expect_rejected("P por preservación promovida a E2", "contienen una E2 no ratificada", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]; next(r for r in changed if r["identidad_historica"] == "SRC-S-0234")["localizadores"] = ""
    expect_rejected("localizador eliminado", "metadatos/evidencia incompletos", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]; next(r for r in changed if r["identidad_historica"] == construir.PENDING)["decision_etapa2"] = "I"
    expect_rejected("P/A promovida", "exactamente la I ratificada", decisions=changed); negatives += 1
    changed = [dict(r) for r in decisions]; next(r for r in changed if r["identidad_historica"] == "SRC-035")["decision_etapa2"] = "I"
    expect_rejected("P por custodia promovida", "exactamente la I ratificada", decisions=changed); negatives += 1
    wrong_category = [dict(r) for r in pilot_delta]; wrong_category[0]["etapa2"] = "E2"
    expect_rejected("categoría del piloto sustituida", "categorías del delta no corresponden", pilot_delta=wrong_category); negatives += 1
    prefix = bytearray(pilot); prefix[0] = (prefix[0] + 1) % 256
    try:
        verify_payload(repo, bytes(prefix), catalog)
    except ValueError as exc:
        if "prefijo histórico" not in str(exc):
            fail(f"negativo de prefijo rechazado por motivo inesperado: {exc}")
    else:
        fail("falló control negativo de prefijo histórico")
    negatives += 1
    changed_sources = [dict(r) for r in source_delta]; changed_sources[0]["doi"] = "10.0000/fuente-sustituida"
    expect_rejected("DOI de fuente sustituido", "DOI/fuente no corresponde", source_delta=changed_sources); negatives += 1
    if negatives != 14:
        fail(f"se esperaban catorce negativos; ejecutados {negatives}")

    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    base_pilot, base_catalog, expected_pilot, expected_catalog, _, _ = construir.expected(repo)
    checks = {
        "schema": "e05-comparadores-i-parciales-8-v2",
        "base_commit": construir.BASE,
        "superseded_candidate_commit": construir.SUPERSEDED_CANDIDATE,
        "base_pilot_rows": 700,
        "candidate_pilot_rows": 701,
        "base_source_rows": 265,
        "candidate_source_rows": 266,
        "base_stage2_i": 171,
        "candidate_stage2_i": 172,
        "base_stage2_e2": 15,
        "candidate_stage2_e2": 15,
        "candidate_historical_definitive": 648,
        "candidate_historical_pending": 1698,
        "pilot_additions": [r["id"] for r in pilot_delta],
        "source_additions": [r["id"] for r in source_delta],
        "base_pilot_sha256": construir.sha(base_pilot),
        "candidate_pilot_sha256": construir.sha(expected_pilot),
        "base_source_sha256": construir.sha(base_catalog),
        "candidate_source_sha256": construir.sha(expected_catalog),
        "decisiones_sha256": construir.sha((package / "decisiones.csv").read_bytes()),
        "source_decisions": {key: "I" for key in sorted(construir.EXPECTED_I)} | {key: "P (preservación pendiente)" for key in sorted(construir.PENDING_PRESERVATION)} | {construir.PENDING: "P/A"},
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
    print("OK: 8 claves históricas exactas (1 I parcial, 6 P por preservación, 1 P/A); prefijos 700/265 preservados; candidato 701/266, 648/2346 definitivas (1698 pendientes); manifiesto y 14 negativos.")


if __name__ == "__main__":
    main()
