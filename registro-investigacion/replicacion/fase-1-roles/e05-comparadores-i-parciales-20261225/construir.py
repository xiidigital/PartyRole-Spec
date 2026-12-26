#!/usr/bin/env python3
"""Construye tres propuestas I y una E2; preserva fuentes aún no archivadas como P."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "522bd9ef8f81c14e90af7e68a568ff76642e3ab2"
SUPERSEDED_CANDIDATE = "b64a8745535f0ead92506a4bbfe048d5f44e1ef3"
PILOT = "registro-investigacion/piloto.csv"
CATALOG = "02-bibliografia/fuentes.csv"
SALDO = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
PACKAGE = Path(__file__).resolve().parent
PILOT_FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
SOURCE_FIELDS = ["id", "authors", "year", "title", "source_type", "doi", "url", "accessed_on", "access_level", "status", "related_rq", "notes"]
EXPECTED_I = {
    "W2035527853", "W1120277747", "SRC-S-0234"
}
EXPECTED_E2 = {"SRC-S-0107"}
PENDING = "SRC-S-0881"
PENDING_PRESERVATION = {"SRC-S-0262", "SRC-059", "SRC-035"}
DECIDED_KEYS = EXPECTED_I | EXPECTED_E2
ALL_KEYS = DECIDED_KEYS | PENDING_PRESERVATION | {PENDING}
REVIEW_REFS = [
    "https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077742601",
    "https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077823471",
    "https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077890182",
    "https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077996224",
    "https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077999678",
]
SUM_PATHS = [
    str(PACKAGE.relative_to(PACKAGE.parents[3]) / name)
    for name in ["README.md", "decisiones.csv", "piloto_delta.csv", "fuentes_delta.csv", "construir.py", "verificar.py", "manifest.json"]
] + [PILOT, CATALOG, "README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md"]


def root() -> Path:
    return PACKAGE.parents[3]


def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        try:
            fields = next(reader)
        except StopIteration:
            raise ValueError(f"CSV vacío: {path}")
        if not fields or len(fields) != len(set(fields)):
            raise ValueError(f"encabezado vacío o columnas duplicadas: {path}")
        rows: list[dict[str, str]] = []
        for record, values in enumerate(reader, start=2):
            if len(values) != len(fields):
                raise ValueError(
                    f"{path}:{record}: {len(values)} celdas para {len(fields)} columnas"
                )
            rows.append(dict(zip(fields, values, strict=True)))
        return rows


def encode_rows(rows: list[dict[str, str]], fields: list[str], header: bool = False) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction="raise", lineterminator="\n")
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def expected(repo: Path) -> tuple[bytes, bytes, bytes, bytes, list[dict[str, str]], list[dict[str, str]]]:
    base_pilot = git_bytes(repo, f"{BASE}:{PILOT}")
    base_catalog = git_bytes(repo, f"{BASE}:{CATALOG}")
    pilot_delta = read_rows(PACKAGE / "piloto_delta.csv")
    source_delta = read_rows(PACKAGE / "fuentes_delta.csv")
    candidate_pilot = base_pilot + encode_rows(pilot_delta, PILOT_FIELDS)
    candidate_catalog = base_catalog + encode_rows(source_delta, SOURCE_FIELDS)
    return base_pilot, base_catalog, candidate_pilot, candidate_catalog, pilot_delta, source_delta


def safe_write(path: Path, base: bytes, candidate: bytes, superseded: bytes) -> None:
    current = path.read_bytes()
    if current not in (base, candidate, superseded):
        raise ValueError(f"se protege contenido ajeno o divergente; no se sobrescribe {path}")
    if current != candidate:
        path.write_bytes(candidate)


def sha_manifest(repo: Path, base_pilot: bytes, base_catalog: bytes, candidate_pilot: bytes,
                 candidate_catalog: bytes, pilot_delta: list[dict[str, str]], source_delta: list[dict[str, str]]) -> dict:
    base_tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    decision_bytes = (PACKAGE / "decisiones.csv").read_bytes()
    return {
        "schema": "e05-comparadores-i-parciales-8-v1",
        "base_commit": BASE,
        "superseded_candidate_commit": SUPERSEDED_CANDIDATE,
        "base_tree": base_tree,
        "cohort_denominator": 2346,
        "base_historical_definitive": 647,
        "candidate_historical_definitive": 651,
        "candidate_historical_pending": 1695,
        "base_pilot_rows": 700,
        "candidate_pilot_rows": 704,
        "base_source_rows": 265,
        "candidate_source_rows": 269,
        "base_stage2_i": 171,
        "candidate_stage2_i": 174,
        "base_stage2_e2": 15,
        "candidate_stage2_e2": 16,
        "source_decisions": {key: "I" for key in sorted(EXPECTED_I)} | {key: "E2" for key in sorted(EXPECTED_E2)} | {key: "P (preservación pendiente)" for key in sorted(PENDING_PRESERVATION)} | {PENDING: "P/A"},
        "pilot_additions": [row["id"] for row in pilot_delta],
        "source_additions": [row["id"] for row in source_delta],
        "review_refs": REVIEW_REFS,
        "base_pilot_sha256": sha(base_pilot),
        "candidate_pilot_sha256": sha(candidate_pilot),
        "base_source_sha256": sha(base_catalog),
        "candidate_source_sha256": sha(candidate_catalog),
        "decisiones_sha256": sha(decision_bytes),
        "candidate_scope": "three partial stage2 inclusions and one full-text E2 decision; three additional candidates remain P until exact public copies are preserved under AGENTS rule 5; SRC-S-0881 stays P/A; no private material redistributed",
        "public_artifact_sha256": {
            path: sha((repo / path).read_bytes())
            for path in ["README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md"]
        },
    }


def build() -> None:
    repo = root()
    base_pilot, base_catalog, candidate_pilot, candidate_catalog, pilot_delta, source_delta = expected(repo)
    old_pilot = git_bytes(repo, f"{SUPERSEDED_CANDIDATE}:{PILOT}")
    old_catalog = git_bytes(repo, f"{SUPERSEDED_CANDIDATE}:{CATALOG}")
    safe_write(repo / PILOT, base_pilot, candidate_pilot, old_pilot)
    safe_write(repo / CATALOG, base_catalog, candidate_catalog, old_catalog)
    manifest = sha_manifest(repo, base_pilot, base_catalog, candidate_pilot, candidate_catalog, pilot_delta, source_delta)
    (PACKAGE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = "".join(f"{sha((repo / path).read_bytes())}  {path}\n" for path in sorted(SUM_PATHS))
    (PACKAGE / "SHA256SUMS").write_text(sums, encoding="utf-8")
    print("OK: constructor idempotente; tres I y una E2 en piloto/fuentes; tres candidatas en P por preservación pendiente y SRC-S-0881 en P/A; prefijos base conservados.")


if __name__ == "__main__":
    build()
