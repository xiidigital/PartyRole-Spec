#!/usr/bin/env python3
"""Verifica las tres filas E-05 y los originales CC BY preservados."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PACKAGE = Path(__file__).resolve().parent
MANIFEST = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
BASE = MANIFEST["base_commit"]
SOURCE_IDS = {x["source_id"] for x in MANIFEST["reserved_sources"]}
FIXED_IDS = {x["fixed_identity"] for x in MANIFEST["reserved_sources"]}


def git_show(path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT)


def rows(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


base_pilot_bytes = git_show("registro-investigacion/piloto.csv")
base_sources_bytes = git_show("02-bibliografia/fuentes.csv")
base_bib_bytes = git_show("02-bibliografia/referencias.bib")
assert sha(base_pilot_bytes) == MANIFEST["verification"]["base_pilot_sha256"]
assert sha(base_sources_bytes) == MANIFEST["verification"]["base_sources_sha256"]
assert sha(base_bib_bytes) == MANIFEST["verification"]["base_bibliography_sha256"]

pilot_path = ROOT / "registro-investigacion/piloto.csv"
sources_path = ROOT / "02-bibliografia/fuentes.csv"
current_pilot_bytes = pilot_path.read_bytes()
current_sources_bytes = sources_path.read_bytes()
current_bib_bytes = (ROOT / "02-bibliografia/referencias.bib").read_bytes()
base_pilot = rows(base_pilot_bytes)
current_pilot = rows(current_pilot_bytes)
base_sources = rows(base_sources_bytes)
current_sources = rows(current_sources_bytes)
assert len(base_pilot) == MANIFEST["base_counts"]["pilot_rows"]
assert len(base_sources) == MANIFEST["base_counts"]["catalog_sources"]

assert not (FIXED_IDS & {r["id"] for r in base_pilot}), "Una identidad ya tenía fila en la base"
assert not (SOURCE_IDS & {r["id"] for r in base_sources}), "Un SRC ya existía en la base"
assert [r for r in current_pilot if r["id"] not in FIXED_IDS] == base_pilot, "Cambió una fila de piloto preexistente"
assert [r for r in current_sources if r["id"] not in SOURCE_IDS] == base_sources, "Cambió una fila de catálogo preexistente"
assert current_bib_bytes.startswith(base_bib_bytes), "Cambió bibliografía previa en vez de agregar entradas"

pilot_additions = [r for r in current_pilot if r["id"] in FIXED_IDS]
assert len(pilot_additions) == 3
assert {r["id"] for r in pilot_additions} == FIXED_IDS
for r in pilot_additions:
    assert r["etapa1"] == "P" and r["etapa2"] == "I"
    assert not r["pendiente"] and not r["duplicado_de"]

saldo_path = ROOT / "registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv"
saldo_rows = rows(saldo_path.read_bytes())
for identity in FIXED_IDS:
    found = [r for r in saldo_rows if r["clave"] == identity]
    assert len(found) == 1 and found[0]["estado_414"] == "P", f"Base saldo no confirma P para {identity}"

source_additions = [r for r in current_sources if r["id"] in SOURCE_IDS]
assert len(source_additions) == 3 and {r["id"] for r in source_additions} == SOURCE_IDS
for source in MANIFEST["reserved_sources"]:
    matches = [r for r in source_additions if r["id"] == source["source_id"]]
    assert len(matches) == 1
    row = matches[0]
    assert row["doi"].lower() == source["doi"].lower()
    assert source["fixed_identity"] in row["notes"]
    assert row["status"] == "I parcial etapa 2 propuesta"
    assert row["access_level"]
    assert "CC BY" in row["access_level"] or "CC BY" in row["notes"]
    path = ROOT / source["artifact_path"]
    data = path.read_bytes()
    expected_bytes = source.get("bytes", source.get("artifact_bytes"))
    assert data.startswith(b"%PDF-")
    assert len(data) == expected_bytes
    assert sha(data) == source["sha256"]

bib_text = current_bib_bytes.decode("utf-8")
for source_id in SOURCE_IDS:
    assert len(re.findall(r"(?m)^@\w+\{" + re.escape(source_id.replace("-", "")) + r",", bib_text)) == 1

result = {
    "base_commit": BASE,
    "candidate_fixed_identities": sorted(FIXED_IDS),
    "candidate_source_ids": sorted(SOURCE_IDS),
    "checks": {
        "base_hashes": "ok",
        "fixed_keys_P_in_base": "3/3",
        "stage1_P_stage2_I": "3/3",
        "prior_pilot_rows_unchanged": "ok",
        "prior_catalog_rows_unchanged": "ok",
        "prior_bibliography_preserved": "ok",
        "pdf_size_and_sha256": "3/3",
        "status_and_license_metadata": "ok",
    },
    "counts_after_this_proposal_only": {
        "fixed_decisions": 818,
        "fixed_total": 2346,
        "fixed_pending_P": 1517,
        "fixed_pending_A": 11,
        "global_I": 317,
        "pilot_rows": len(current_pilot),
        "catalog_sources": len(current_sources),
    },
    "integration_status": "propuesta; no integrada",
}
print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n", end="")
