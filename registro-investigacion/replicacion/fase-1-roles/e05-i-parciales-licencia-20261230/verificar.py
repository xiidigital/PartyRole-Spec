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
PARSER.add_argument("--pruebas", action="store_true", help="ejecuta un control negativo para la cola duplicada de la bitácora")
ARGS = PARSER.parse_args()

ROOT = Path(__file__).resolve().parents[4]
PACKAGE = Path(__file__).resolve().parent
MANIFEST = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
BASE = MANIFEST["base_commit"]
CANDIDATE_HEAD = "d74937254d54f1b7a97bd60eef6599cb9d9fff20"
SOURCE_IDS = {x["source_id"] for x in MANIFEST["reserved_sources"]}
FIXED_IDS = {x["fixed_identity"] for x in MANIFEST["reserved_sources"]}

actual_head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", CANDIDATE_HEAD, actual_head], check=True)
subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", BASE, "HEAD"], check=True)


def git_show(path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{BASE}:{path}"], cwd=ROOT)
def git_show_head(path: str) -> bytes:
    return subprocess.check_output(["git", "show", f"HEAD:{path}"], cwd=ROOT)


def rows(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

SESSION_LOG = "registro-investigacion/bitacora-sesiones.md"
SESSION_470_RECORD = "Sobre la base exacta 58914a5579c52c296058e235e3d99fda1e71f4d9 se verificaron por clave literal las 39 identidades de #131, comentarios 8206666652 y 8207152245: todas P, sin fila previa de piloto ni intersección con las 35 gestiones administrativas de #459. La unión con W2288284502 de #468 y las cuatro claves de #469 es de 44 identidades distintas. Se preparan 23 disposiciones y se dejan 16 propuestas de I en P. No se consultaron fuentes externas ni se agregaron originales. El destino de W7124141022 es W2214661414 P; se agrega solo una fila retenida P para satisfacer el enlace directo de D. SRC-S-0358 se mantiene P porque la nueva lectura delimita estructura propia de identidad comunitaria y no satisface claramente E2. No se cambia catálogo, semántica ni saldo. [Expediente y verificador](replicacion/fase-1-roles/e05-lote-23-sin-catalogo-20261230/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131)."
SESSION_471_HEADING = "## 2026-12-30 (CDMX) · E-05 · tres I parciales con fuentes abiertas exactas"
SESSION_471_RECORD = "[Expediente](replicacion/fase-1-roles/e05-i-parciales-licencia-20261230/README.md): sobre el predecesor acumulado #470, añadí tres propuestas I parciales de etapa 2 para W7150830168, W4380086090 y W4406802503; etapa 1 permanece P. La identidad y pertinencia se apoyan en dos cotejos concordantes informados en #131/8206666652. Verifiqué manifestación, DOI, licencia, bytes y SHA-256; el artículo de IEEE Access conserva solo pp. físicas 2–28 del VTT y excluye su cubierta. La discrepancia 2024/2025 en la cita OJS de Informatica queda explícita. Se reservaron SRC-0455–0457 en #76/8208680029. Trece propuestas del grupo original de 16 permanecen P por puertas no resueltas; SRC-S-0358, SRC-S-1103 y SRC-S-1108 tampoco cambian. Sin nuevas consultas de citas, sin modificación de recibos y sin decisión integrada. La propuesta requiere revisión exacta y conciliación después de #460–#470. Proyección acumulada: 846/2.346 decisiones, 1.500 P/A, 319 I globales, 930 filas piloto y 438 fuentes; no integrada. La fase 1 permanece abierta."
SESSION_CLEANUP_HEADING = "### 01-01-2027 · conciliación local del historial de #471"
SESSION_CLEANUP_RECORD = "El head publicado #471 `d74937254d54f1b7a97bd60eef6599cb9d9fff20` añade al final 1.995 líneas; 1.992 repiten líneas ya existentes en el historial de #470. Se conservan una vez el apunte de 39 identidades del corte histórico de #470 y la entrada propia de #471; la base local corregida de #470 y la nota de IDs de #469 permanecen como prefijo intacto. El head publicado sigue como ancestro del merge local."
def expected_session_log() -> bytes:
    base = git_show(SESSION_LOG).rstrip(b"\n")
    suffix = (SESSION_470_RECORD + "\n\n" + SESSION_471_HEADING + "\n" + SESSION_471_RECORD + "\n\n" + SESSION_CLEANUP_HEADING + "\n\n" + SESSION_CLEANUP_RECORD + "\n").encode("utf-8")
    return base + b"\n\n" + suffix
def validate_session_log(data: bytes) -> None:
    assert data == expected_session_log(), "La bitácora conserva historia duplicada o altera el prefijo"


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
current_session_bytes = (ROOT / SESSION_LOG).read_bytes()
validate_session_log(current_session_bytes)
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
        data = git_show_head(source["artifact_path"])
        expected_bytes = source.get("bytes", source.get("artifact_bytes"))
        assert data.startswith(b"%PDF-")
        assert len(data) == expected_bytes
        assert sha(data) == source["sha256"]

bib_text = current_bib_bytes.decode("utf-8")
for source_id in SOURCE_IDS:
    assert len(re.findall(r"(?m)^@\w+\{" + re.escape(source_id.replace("-", "")) + r",", bib_text)) == 1

result = {
    "local_reconciliation_merge_commit": "27cb2a13d9c2afd3e62f4d97177b2c4d9b01425e",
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
    "journal_reconciliation": {"base_prefix_preserved": "ok", "duplicate_history_lines_not_repeated": 1992, "unique_tail_records_retained": 3},
    "negative_controls_rejected": 0,
    "integration_status": "propuesta; no integrada",
}
if ARGS.pruebas:
    try:
        validate_session_log(current_session_bytes + b"\n" + SESSION_470_RECORD.encode("utf-8"))
    except AssertionError:
        result["negative_controls_rejected"] = 1
    else:
        raise AssertionError("Se aceptó una cola histórica duplicada")
print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n", end="")
