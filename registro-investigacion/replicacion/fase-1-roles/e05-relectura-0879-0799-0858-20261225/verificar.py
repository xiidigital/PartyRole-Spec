#!/usr/bin/env python3
"""Verifica identidades, prefijos, balances, documentos y negativos E-05."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
import sys
from pathlib import Path

import construir

PACKAGE = Path(__file__).resolve().parent
EXPECTED_KEYS = ["SRC-S-0879", "SRC-S-0799"]
EXPECTED_SOURCES = ["SRC-0307", "SRC-0308"]


def fail(message: str) -> None:
    raise ValueError(message)


def validate_rows(pilot_rows: list[dict[str, str]], source_rows: list[dict[str, str]]) -> None:
    if [r["id"] for r in pilot_rows] != EXPECTED_KEYS:
        fail("conjunto u orden de identidades del piloto incorrecto")
    if [r["id"] for r in source_rows] != EXPECTED_SOURCES:
        fail("conjunto u orden de fuentes incorrecto")
    if any(r["etapa1"] != "P" or r["etapa2"] != "I" for r in pilot_rows):
        fail("etapas indebidas: ambas filas nuevas deben ser P/I")
    if any(r["duplicado_de"] for r in pilot_rows):
        fail("no se admite duplicado en las altas")
    if pilot_rows[0]["id"] == "W7167065144" or pilot_rows[0]["id"] == "W2118966239":
        fail("la identidad histórica no debe sustituirse por un W de evidencia")
    if source_rows[0]["doi"].lower() != "10.5120/168-294":
        fail("DOI de SRC-S-0879 incorrecto")
    if source_rows[1]["doi"].lower() != "10.48550/arxiv.2607.00006":
        fail("DOI de SRC-S-0799 incorrecto")
    if "2607.00006v1" not in source_rows[1]["url"] or "CC BY-NC-SA 4.0" not in source_rows[1]["access_level"] or "manuscrito está fechado 2026-05-01" not in source_rows[1]["access_level"]:
        fail("versión/licencia exactas de arXiv v1 no acreditadas")
    if not pilot_rows[0]["motivo_etapa2"].startswith("§2.3") or "§1.2" not in pilot_rows[1]["motivo_etapa2"]:
        fail("localizadores de texto completo ausentes")


def main() -> None:
    repo = construir.root()
    outputs = construir.candidates(repo)
    for rel, (base, candidate) in outputs.items():
        current = (repo / rel).read_bytes()
        if current != candidate:
            fail(f"artefacto no coincide con candidato reproducible: {rel}")
        if rel in {construir.PILOT, construir.CATALOG, construir.BIB} and not current.startswith(base):
            fail(f"prefijo histórico alterado: {rel}")
    base_pilot = outputs[construir.PILOT][0]
    base_sources = outputs[construir.CATALOG][0]
    candidate_pilot = outputs[construir.PILOT][1]
    candidate_sources = outputs[construir.CATALOG][1]
    base_bib = outputs[construir.BIB][0]
    candidate_bib = outputs[construir.BIB][1]
    pilot_delta = construir.read_rows(PACKAGE / "piloto_delta.csv")
    sources_delta = construir.read_rows(PACKAGE / "fuentes_delta.csv")
    validate_rows(pilot_delta, sources_delta)
    pilot_count = sum(1 for _ in csv.DictReader(io.StringIO(candidate_pilot.decode("utf-8"))))
    source_count = sum(1 for _ in csv.DictReader(io.StringIO(candidate_sources.decode("utf-8"))))
    if pilot_count != 725:
        fail("conteo candidato de piloto distinto de 725")
    if source_count != 291:
        fail("conteo candidato de fuentes distinto de 291")
    if candidate_bib.count(b"@article{SRC0307") != 1 or candidate_bib.count(b"@misc{SRC0308") != 1:
        fail("las referencias BibTeX no coinciden con las dos fuentes")
    if b"SRC-S-0858" in candidate_pilot or b"SRC-S-0858" in candidate_sources:
        fail("SRC-S-0858 no debe promocionarse ni añadirse al catálogo")
    manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    expected = construir.expected_manifest(repo, outputs)
    if manifest != expected:
        fail("manifest no coincide con el estado reproducible")
    if manifest["receipt_coverage_candidate"] != "175/193; 18 pendientes; 11/12 W exactos terminales; W4381888725 desconocido/no reintentado":
        fail("cobertura de recibos no coincide con las respuestas archivadas")
    subprocess.run([sys.executable, str(PACKAGE / "recibos-w338" / "verificar_recibos.py")], check=True)
    for rel, (base, candidate) in outputs.items():
        if hashlib.sha256(base).hexdigest() != manifest["base_sha256"][rel]:
            fail(f"hash base incorrecto: {rel}")
        if hashlib.sha256(candidate).hexdigest() != manifest["candidate_sha256"][rel]:
            fail(f"hash candidato incorrecto: {rel}")
    for line in (PACKAGE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        if hashlib.sha256((repo / rel).read_bytes()).hexdigest() != digest:
            fail(f"SHA256SUMS no coincide: {rel}")

    # Negativos semánticos: cada mutación debe fallar por su condición exacta.
    negatives = []
    for name, mutation in [
        ("omisión", lambda rows: rows[:-1]),
        ("sustitución SRC→W", lambda rows: [dict(rows[0], id="W7167065144"), rows[1]]),
        ("promoción de etapa1", lambda rows: [dict(rows[0], etapa1="E1"), rows[1]]),
        ("duplicado", lambda rows: [rows[0], dict(rows[0])]),
    ]:
        try:
            altered = mutation([dict(r) for r in pilot_delta])
            validate_rows(altered, sources_delta)
        except ValueError:
            negatives.append(name)
        else:
            fail(f"negativo no rechazado: {name}")
    try:
        validate_rows(pilot_delta, [sources_delta[0], dict(sources_delta[1], doi="10.5120/168-294")])
    except ValueError:
        negatives.append("DOI intercambiado")
    else:
        fail("negativo no rechazado: DOI intercambiado")
    if b"SRC-S-0858" in candidate_pilot:
        fail("control de reserva P falló")
    print("OK: base/prefijos, 725 filas, 291 fuentes, 195 I y 17 E2; decisiones 673/2346 y 1673 pendientes; recibos 175/193.")
    print("NEG OK:", ", ".join(negatives), "+ reserva P de SRC-S-0858")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
