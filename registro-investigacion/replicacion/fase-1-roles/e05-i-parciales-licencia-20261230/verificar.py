#!/usr/bin/env python3
"""Verifica las tres filas E-05 y los originales CC BY preservados."""
from __future__ import annotations

import csv
import argparse
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

PARSER = argparse.ArgumentParser()
PARSER.add_argument("--skip-pdf-bytes", action="store_true", help="omite solo las lecturas de bytes PDF y lo marca en la salida")
ARGS = PARSER.parse_args()

ROOT = Path(__file__).resolve().parents[4]
PACKAGE = Path(__file__).resolve().parent
MANIFEST = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
BASE = MANIFEST["base_commit"]
CANDIDATE_HEAD = "8d161765983601b900de13ec6acfabe5e70ad1f2"
SOURCE_IDS = {x["source_id"] for x in MANIFEST["reserved_sources"]}
FIXED_IDS = {x["fixed_identity"] for x in MANIFEST["reserved_sources"]}

actual_head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", CANDIDATE_HEAD, actual_head], check=True)
subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", BASE, "HEAD"], check=True)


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

conditional = MANIFEST["conditional_if_integrated_alone_on_base"]
expected = MANIFEST["expected_after_integration"]
assert conditional["fixed_decisions"] == expected["fixed_decisions"]
assert conditional["fixed_total"] == expected["fixed_total"]
assert conditional["fixed_I"] == expected["fixed_counts"]["I"]
assert conditional["fixed_E1"] == expected["fixed_counts"]["E1"]
assert conditional["fixed_E2"] == expected["fixed_counts"]["E2"]
assert conditional["fixed_D"] == expected["fixed_counts"]["D"]
assert conditional["fixed_pending"] == expected["fixed_total"] - expected["fixed_decisions"]
assert conditional["fixed_pending_P"] == expected["fixed_pending_P"]
assert conditional["fixed_pending_A"] == expected["fixed_pending_A"]
assert conditional["global_I"] == expected["global_I"]
assert conditional["pilot_rows"] == expected["pilot_rows"]
assert conditional["catalog_sources"] == expected["catalog_sources"]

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
    if not ARGS.skip_pdf_bytes:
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
    "head_commit": actual_head,
    "published_pr471_head": CANDIDATE_HEAD,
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
        "pdf_size_and_sha256": "skipped (--skip-pdf-bytes)" if ARGS.skip_pdf_bytes else "3/3",
        "status_and_license_metadata": "ok",
    },
    "counts_after_this_proposal_only": {
        "fixed_decisions": 846,
        "fixed_total": 2346,
        "fixed_pending_P": 1489,
        "fixed_pending_A": 11,
        "global_I": 319,
        "pilot_rows": len(current_pilot),
        "catalog_sources": len(current_sources),
    },
    "integration_status": "propuesta; no integrada",
}
print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n", end="")
