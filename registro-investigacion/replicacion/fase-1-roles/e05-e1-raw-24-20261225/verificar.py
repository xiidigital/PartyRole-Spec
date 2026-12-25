#!/usr/bin/env python3
"""Verifica identidad, evidencia raw, prefijo del piloto y negativos del lote E1."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import construir

BASE = construir.BASE
PILOT = construir.PILOT
CATALOG = construir.CATALOG


def fail(message: str) -> None:
    raise ValueError(message)


def read_csv(data: bytes) -> list[dict[str, str]]:
    import io
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))


def verify(repo: Path, candidate: bytes, manifest: dict | None = None,
           decisions_override: list[dict[str, str]] | None = None) -> None:
    base = construir.git_bytes(repo, f"{BASE}:{PILOT}")
    rows, raw_hashes = construir.expected_rows(repo, decisions_override)
    expected = base + construir.encode_rows(rows)
    if not candidate.startswith(base):
        fail("prefijo de piloto histórico modificado o truncado")
    if candidate != expected:
        fail("piloto no coincide byte por byte con las 24 altas E1 ratificadas")
    parsed = read_csv(candidate)
    if len(parsed) != 700 or len(parsed[:676]) != 676:
        fail("conteo de piloto no es 676 históricas + 24 altas")
    if [r["id"] for r in parsed[676:]] != [r["id"] for r in rows]:
        fail("orden o claves exactas del sufijo no coinciden")
    if any(r["etapa1"] != "E1" or r["etapa2"] or r["pendiente"] or r["duplicado_de"] or r["motivo_etapa2"] for r in parsed[676:]):
        fail("una fila dejó de ser exclusivamente E1 de etapa 1")
    if manifest is not None:
        base_tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"]).decode().strip()
        checks = {
            "schema": "e05-e1-raw-24-v1", "base_commit": BASE, "base_tree": base_tree,
            "base_pilot_rows": 676, "candidate_pilot_rows": 700, "new_stage1_e1": 24,
            "candidate_stage1_e1": 452, "stage2_i_preserved": 171,
            "candidate_definitive": 647, "cohort_denominator": 2346,
            "candidate_pending": 1699, "source_catalog_rows_preserved": 265,
            "identities": [r["id"] for r in rows], "rejected_to_p": construir.REJECTED,
            "pilot_base_sha256": construir.sha(base), "pilot_candidate_sha256": construir.sha(candidate),
            "source_catalog_sha256": construir.sha(construir.git_bytes(repo, f"{BASE}:{CATALOG}")),
            "raw_sha256": raw_hashes,
        }
        for key, expected_value in checks.items():
            if manifest.get(key) != expected_value:
                fail(f"manifest no concuerda: {key}")
        if manifest.get("candidate_scope", "").find("stage1 E1 only") < 0:
            fail("alcance del manifest no limita el cambio a E1 etapa 1")
        source_bytes = construir.git_bytes(repo, f"{BASE}:{CATALOG}")
        if (repo / CATALOG).read_bytes() != source_bytes or len(read_csv(source_bytes)) != 265:
            fail("catálogo de fuentes cambió o tiene conteo inesperado")


def main() -> None:
    repo = Path(__file__).resolve().parents[4]
    package = Path(__file__).resolve().parent
    candidate = (repo / PILOT).read_bytes()
    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    verify(repo, candidate, manifest)
    tested = 0

    def rejects(blob: bytes, label: str, decisions: list[dict[str, str]] | None = None) -> None:
        nonlocal tested
        try:
            verify(repo, blob, manifest, decisions)
        except (ValueError, KeyError, IndexError, TypeError):
            tested += 1
        else:
            fail(f"falló control negativo: {label}")

    rows = read_csv(candidate)
    # Omisión, duplicación y alta ajena al conjunto exacto.
    rejects(construir.git_bytes(repo, f"{BASE}:{PILOT}") + construir.encode_rows([r for r in rows[676:] if r["id"] != "W151657593"]), "omisión")
    rejects(candidate + construir.encode_rows([rows[676]]), "duplicación")
    extra = dict(rows[676]); extra["id"] = "W0000000000"
    rejects(candidate + construir.encode_rows([extra]), "identidad extra")
    # Sustitución de identidad histórica por W, estado y etapa incorrectos.
    for src, wid in [("SRC-S-0897", "W1974322510"), ("SRC-S-0898", "W2537218439"), ("SRC-S-1055", "W4406077121")]:
        changed = [dict(r) for r in rows]
        next(r for r in changed if r["id"] == src)["id"] = wid
        rejects(construir.encode_rows(changed), f"sustitución {src} por W")
    changed = [dict(r) for r in rows]
    changed[676]["etapa1"] = "P"
    rejects(construir.encode_rows(changed), "categoría E1 cambiada")
    changed = [dict(r) for r in rows]
    changed[676]["etapa2"] = "I"
    rejects(construir.encode_rows(changed), "promoción a I sin texto")
    # Metadatos de evidencia alterados: DOI e índice no pueden separarse del raw exacto.
    decisions = read_csv((package / "decisiones.csv").read_bytes())
    changed_decisions = [dict(r) for r in decisions]
    changed_decisions[0]["doi"] = "10.0000/doi-sustituido"
    rejects(candidate, "DOI sustituido", changed_decisions)
    changed_decisions = [dict(r) for r in decisions]
    changed_decisions[0]["raw_index"] = str(int(changed_decisions[0]["raw_index"]) + 1)
    rejects(candidate, "índice raw off-by-one", changed_decisions)
    changed_decisions = [dict(r) for r in decisions]
    changed_decisions[21]["id"] = "W1974322510"
    rejects(candidate, "identidad SRC cambiada a W", changed_decisions)
    if tested != 11:
        fail(f"se esperaban 11 controles negativos, se ejecutaron {tested}")
    print("OK: 24 identidades exactas, 24 resúmenes/indexes/DOI, P/MATRIZ, 676 filas byte-idénticas + 24 E1, 171 I preservadas, 5 propuestas no ratificadas en P; 11 negativos.")


if __name__ == "__main__":
    main()
