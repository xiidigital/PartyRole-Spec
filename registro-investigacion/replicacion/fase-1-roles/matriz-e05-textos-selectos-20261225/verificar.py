#!/usr/bin/env python3
"""Offline integrity and negative-control checks for this E-05 delta."""

from __future__ import annotations

import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path
import sys


PACKAGE = Path(__file__).resolve().parent
REPO = PACKAGE.parents[3]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_csv_bytes(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def check_data(
    pilot_bytes: bytes,
    sources_bytes: bytes,
    saldo_bytes: bytes,
    manifest: dict,
    decisions: list[dict[str, str]],
) -> None:
    for path, raw in (
        ("registro-investigacion/piloto.csv", pilot_bytes),
        ("02-bibliografia/fuentes.csv", sources_bytes),
    ):
        frozen = manifest["frozen_prefixes"][path]
        prefix = raw[: frozen["bytes"]]
        require(len(prefix) == frozen["bytes"], f"prefijo truncado: {path}")
        require(sha256(prefix) == frozen["sha256"], f"prefijo histórico alterado: {path}")

    pilot = read_csv_bytes(pilot_bytes)
    pilot_delta = manifest["pilot_delta"]
    require(len(pilot) == manifest["expected_counts"]["pilot_rows"], "conteo de filas de piloto incorrecto")
    require(len(pilot) >= len(pilot_delta), "delta del piloto truncado")
    pilot_appended = pilot[-len(pilot_delta) :]
    require(
        [(r["id"], r["etapa1"], r["etapa2"]) for r in pilot_appended]
        == [(r["id"], r["etapa1"], r["etapa2"]) for r in pilot_delta],
        "IDs, orden o códigos del delta del piloto no coinciden exactamente",
    )
    prefix_ids = {r["id"] for r in pilot[:-len(pilot_delta)]}
    new_ids = [r["id"] for r in pilot_appended]
    require(len(set(new_ids)) == len(new_ids), "identidad repetida en el delta del piloto")
    require(not (prefix_ids & set(new_ids)), "el delta duplica una identidad histórica")

    counts = manifest["expected_counts"]
    stage1 = Counter(r["etapa1"] for r in pilot)
    stage2 = Counter(r["etapa2"] or "blank" for r in pilot)
    require(dict(stage1) == counts["stage1"], f"conteos etapa 1 inesperados: {dict(stage1)}")
    require(dict(stage2) == counts["stage2"], f"conteos etapa 2 inesperados: {dict(stage2)}")
    definitive = stage1["E1"] + stage1["D"] + stage2["I"] + stage2["E1"] + stage2["E2"]
    require(definitive == counts["definitive_global_including_D"], "saldo global definitivo no cuadra")
    require(
        counts["historical_total"] - counts["historical_definitive"] == counts["historical_pending"],
        "saldo histórico no cuadra",
    )

    scope = manifest["scope"]
    saldo = read_csv_bytes(saldo_bytes)
    require(len(saldo) == scope["saldo_rows"], "conteo de filas del saldo histórico cambió")
    matrix_rows = [r for r in saldo if r["categoria_documental"] == "MATRIZ"]
    matrix_ids = {r["identidad"] for r in matrix_rows}
    require(len(matrix_rows) == scope["matrix_pending_before"], "saldo MATRIZ de entrada no coincide")
    reviewed_ids = set(manifest["expected_reviewed_ids"])
    require(reviewed_ids <= matrix_ids, "alguna identidad revisada no pertenece a MATRIZ en el saldo congelado")
    pilot_new_ids = {r["id"] for r in pilot_delta}
    require(pilot_new_ids <= matrix_ids, "alguna alta del delta no pertenece a MATRIZ")
    require(
        scope["matrix_pending_before"] - len(pilot_new_ids) == scope["matrix_pending_after"],
        "saldo MATRIZ posterior no cuadra con las altas definitivas",
    )

    sources = read_csv_bytes(sources_bytes)
    source_delta = manifest["source_delta"]
    require(len(sources) == counts["source_rows"], "conteo de fuentes incorrecto")
    require(len(sources) >= len(source_delta), "delta de fuentes truncado")
    source_appended = sources[-len(source_delta) :]
    require(
        [(r["id"], r["doi"]) for r in source_appended]
        == [(r["id"], r["doi"]) for r in source_delta],
        "IDs o DOI del delta de fuentes no coinciden exactamente",
    )
    source_prefix = sources[:-len(source_delta)]
    source_ids_before = {r["id"] for r in source_prefix}
    source_ids_new = [r["id"] for r in source_appended]
    require(len(set(source_ids_new)) == len(source_ids_new), "SRC repetido en el delta")
    require(not (source_ids_before & set(source_ids_new)), "SRC ya existente reutilizado")
    existing_dois = {r["doi"].strip().lower() for r in source_prefix if r["doi"].strip()}
    for added, expected in zip(source_appended, source_delta):
        require(expected["openalex_id"] in added["notes"], f"ID OpenAlex ausente en nota de {expected['id']}")
        doi = added["doi"].strip().lower()
        require(not doi or doi not in existing_dois, f"DOI ya registrado: {added['doi']}")

    decision_map = {r["identidad"]: r["decision_propuesta"] for r in decisions}
    require(len(decision_map) == len(decisions), "identidad duplicada en decisiones.csv")
    require(set(decision_map) == set(manifest["expected_reviewed_ids"]), "conjunto de identidades revisadas cambió")
    final_map = {r["id"]: r["etapa2"] for r in pilot_delta}
    for identity, code in final_map.items():
        require(decision_map[identity] == code, f"dictamen y piloto discrepan para {identity}")
    require(sum(v == "I" for v in decision_map.values()) == 4, "deben ser exactamente cuatro I propuestas")
    require(sum(v == "E2" for v in decision_map.values()) == 1, "debe ser exactamente una E2 propuesta")


def verify_files() -> None:
    manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    pilot_path = REPO / "registro-investigacion/piloto.csv"
    sources_path = REPO / "02-bibliografia/fuentes.csv"
    saldo_path = REPO / manifest["scope"]["saldo_path"]
    saldo_bytes = saldo_path.read_bytes()
    require(sha256(saldo_bytes) == manifest["scope"]["saldo_sha256"], "saldo congelado cambió")

    decisions = read_csv_bytes((PACKAGE / "decisiones.csv").read_bytes())
    require(
        [r["identidad"] for r in decisions] == manifest["expected_reviewed_ids"],
        "decisiones.csv no conserva el orden y conjunto exactos del manifiesto",
    )
    check_data(pilot_path.read_bytes(), sources_path.read_bytes(), saldo_bytes, manifest, decisions)

    for item in manifest["public_cc_files"]:
        path = REPO / item["path"]
        raw = path.read_bytes()
        require(len(raw) == item["bytes"], f"tamaño alterado: {item['path']}")
        require(sha256(raw) == item["sha256"], f"huella alterada: {item['path']}")
    require(
        not (REPO / "ref/pub/pdf/W2737869184_Flexible_autonomy_context_Nottingham.pdf").exists(),
        "la tesis sin licencia explícita no debe publicarse en ref/pub",
    )


def expect_rejection(
    label: str,
    pilot: bytes,
    sources: bytes,
    saldo: bytes,
    manifest: dict,
    decisions: list[dict[str, str]],
) -> None:
    try:
        check_data(pilot, sources, saldo, manifest, decisions)
    except (ValueError, KeyError, UnicodeDecodeError):
        print(f"PASS negative: {label}")
        return
    raise AssertionError(f"negative control failed to reject: {label}")


def self_test() -> None:
    manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    pilot = (REPO / "registro-investigacion/piloto.csv").read_bytes()
    sources = (REPO / "02-bibliografia/fuentes.csv").read_bytes()
    saldo = (REPO / json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))["scope"]["saldo_path"]).read_bytes()
    decisions = read_csv_bytes((PACKAGE / "decisiones.csv").read_bytes())
    check_data(pilot, sources, saldo, manifest, decisions)

    prefix_size = manifest["frozen_prefixes"]["registro-investigacion/piloto.csv"]["bytes"]
    changed_prefix = bytearray(pilot)
    changed_prefix[0] ^= 1
    expect_rejection("sustitución del prefijo histórico", bytes(changed_prefix), sources, saldo, manifest, decisions)

    appended = pilot[prefix_size:].splitlines(keepends=True)
    expect_rejection("omisión de una decisión", pilot[:prefix_size] + b"".join(appended[:-1]), sources, saldo, manifest, decisions)
    expect_rejection("duplicación de una decisión", pilot + appended[-1], sources, saldo, manifest, decisions)
    bad_code = pilot[:prefix_size] + b"".join(appended).replace(b",E2,", b",I,", 1)
    expect_rejection("cambio de categoría", bad_code, sources, saldo, manifest, decisions)

    needle = b"10.4204/EPTCS.362.5"
    require(needle in sources, "no se encuentra DOI de control en fuentes")
    wrong_doi = sources.replace(needle, b"10.4204/EPTCS.362.6", 1)
    expect_rejection("sustitución de DOI", pilot, wrong_doi, saldo, manifest, decisions)
    bad_saldo = saldo.replace(b"W2891869745,MATRIZ,", b"W2891869745,OTRAS,", 1)
    require(bad_saldo != saldo, "no se encuentra la fila W2891869745 en el saldo")
    expect_rejection("sustitución de categoría MATRIZ", pilot, sources, bad_saldo, manifest, decisions)
    print("PASS positive: datos, prefijos, filas, códigos, SRC/DOI, conteos y decisiones")


def main() -> int:
    try:
        verify_files()
        self_test()
    except (AssertionError, OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("PASS: verificación E-05 MATRIZ selecta completa; solo lectura, sin red")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
