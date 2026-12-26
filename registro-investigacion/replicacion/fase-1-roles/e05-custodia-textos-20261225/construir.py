#!/usr/bin/env python3
"""Construye el delta E-05 sin sobrescribir datos que no sean su base o candidato."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "2589e10ac378928a3b7af46f0e400f1067624518"
PILOT = "registro-investigacion/piloto.csv"
CATALOG = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
SALDO = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
PACKAGE = Path(__file__).resolve().parent
PREFLIGHT = PACKAGE / "preflight-candidatos.csv"
PILOT_FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
SOURCE_FIELDS = ["id", "authors", "year", "title", "source_type", "doi", "url", "accessed_on", "access_level", "status", "related_rq", "notes"]
BIB_ENTRIES = {"SRC0282", "SRC0283", "SRC0284", "SRC0286", "SRC0288", "SRC0289", "SRC0290"}
DECISIONS = {
    "W1120277747": ("I", "SRC-0282", "10.1007/978-3-319-21365-1_11"),
    "SRC-S-0262": ("I", "SRC-0283", "10.54886/scire.v18i1.3943"),
    "SRC-S-0107": ("E2", "SRC-0284", "10.20867/thm.16.1.1"),
    "SRC-059": ("I", "SRC-0286", "10.1590/s1679-39512010000400003"),
    "W3111298435": ("I", "SRC-0288", "10.17559/tv-20161221220842"),
    "SRC-S-0198": ("I", "SRC-0289", "10.4018/jismd.2010040101"),
    "SRC-S-0881": ("I", "SRC-0290", "10.1016/j.ijhcs.2007.03.004"),
}
EXPECTED_SALDO = {
    "W1120277747": "P_PENDIENTE",
    "SRC-S-0262": "P",
    "SRC-S-0107": "P",
    "SRC-S-0234": "P",
    "SRC-059": "P",
    "W3111298435": "P_PENDIENTE",
    "SRC-S-0198": "P",
    "SRC-S-0881": "P",
}
OPENALEX = {
    "W1120277747": "W1120277747",
    "SRC-S-0262": "W1615678625",
    "SRC-S-0107": "W1780129034",
    "SRC-059": "W1972567977",
    "W3111298435": "W3111298435",
    "SRC-S-0198": "",
    "SRC-S-0881": "W1996579183",
}
SUM_PATHS = [
    str(PACKAGE.relative_to(PACKAGE.parents[3]) / name)
    for name in ["README.md", "custodia-local.md", "decisiones.csv", "reservas.csv", "preflight-candidatos.csv", "piloto_delta.csv", "fuentes_delta.csv", "referencias_delta.bib", "construir.py", "verificar.py", "verificar_custodia_local.py", "manifest.json"]
] + [PILOT, CATALOG, BIB, SALDO, "README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md"]


def root() -> Path:
    return PACKAGE.parents[3]


def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        try:
            fields = next(reader)
        except StopIteration as exc:
            raise ValueError(f"CSV vacío: {path}") from exc
        if not fields or len(fields) != len(set(fields)):
            raise ValueError(f"encabezado vacío o columnas duplicadas: {path}")
        rows: list[dict[str, str]] = []
        for line, values in enumerate(reader, start=2):
            if len(values) != len(fields):
                raise ValueError(f"{path}:{line}: {len(values)} celdas para {len(fields)} columnas")
            rows.append(dict(zip(fields, values, strict=True)))
        return rows


def encode_rows(rows: list[dict[str, str]], fields: list[str]) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction="raise", lineterminator="\n")
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def expected(repo: Path) -> tuple[bytes, bytes, bytes, bytes, bytes, bytes, list[dict[str, str]], list[dict[str, str]]]:
    base_pilot = git_bytes(repo, f"{BASE}:{PILOT}")
    base_catalog = git_bytes(repo, f"{BASE}:{CATALOG}")
    base_bib = git_bytes(repo, f"{BASE}:{BIB}")
    pilot_delta = read_rows(PACKAGE / "piloto_delta.csv")
    source_delta = read_rows(PACKAGE / "fuentes_delta.csv")
    pilot_candidate = base_pilot + encode_rows(pilot_delta, PILOT_FIELDS)
    catalog_candidate = base_catalog + encode_rows(source_delta, SOURCE_FIELDS)
    bib_delta = (PACKAGE / "referencias_delta.bib").read_bytes()
    bib_candidate = base_bib + bib_delta
    return base_pilot, base_catalog, base_bib, pilot_candidate, catalog_candidate, bib_candidate, pilot_delta, source_delta


def safe_write(path: Path, base: bytes, candidate: bytes) -> None:
    current = path.read_bytes()
    if current not in (base, candidate):
        raise ValueError(f"se protege contenido divergente; no se sobrescribe {path}")
    if current != candidate:
        path.write_bytes(candidate)


def make_manifest(repo: Path, values: tuple[bytes, bytes, bytes, bytes, bytes, bytes, list[dict[str, str]], list[dict[str, str]]]) -> dict:
    base_pilot, base_catalog, base_bib, pilot_candidate, catalog_candidate, bib_candidate, pilot_delta, source_delta = values
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    outcomes = {key: value[0] for key, value in DECISIONS.items()}
    return {
        "schema": "e05-custodia-textos-7-v2",
        "base_commit": BASE,
        "base_tree": tree,
        "cohort_denominator": 2346,
        "base_historical_definitive": 648,
        "candidate_historical_definitive": 655,
        "candidate_historical_pending": 1691,
        "base_pilot_rows": 701,
        "candidate_pilot_rows": 708,
        "base_source_rows": 266,
        "candidate_source_rows": 273,
        "base_bib_entries_added": 0,
        "candidate_bib_entries_added": 7,
        "base_stage2_i": 172,
        "candidate_stage2_i": 178,
        "base_stage2_e2": 15,
        "candidate_stage2_e2": 16,
        "decisions": outcomes,
        "pending_reservations": [row["identidad_historica"] for row in read_rows(PACKAGE / "reservas.csv")],
        "preflight_sha256": sha(PREFLIGHT.read_bytes()),
        "pilot_additions": [row["id"] for row in pilot_delta],
        "source_additions": [row["id"] for row in source_delta],
        "source_mapping": {key: value[1] for key, value in DECISIONS.items()},
        "private_originals_in_public_diff": 0,
        "base_pilot_sha256": sha(base_pilot),
        "candidate_pilot_sha256": sha(pilot_candidate),
        "base_source_sha256": sha(base_catalog),
        "candidate_source_sha256": sha(catalog_candidate),
        "base_bib_sha256": sha(base_bib),
        "candidate_bib_sha256": sha(bib_candidate),
        "saldo_sha256": sha((repo / SALDO).read_bytes()),
        "decisiones_sha256": sha((PACKAGE / "decisiones.csv").read_bytes()),
        "public_artifact_sha256": {
            path: sha((repo / path).read_bytes())
            for path in ["README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md"]
        },
        "review_refs": sorted({row["referencia"] for row in read_rows(PACKAGE / "decisiones.csv")}),
        "scope": "six partial stage2 inclusions and one stage2 E2 decision; all seven retain stage1 P; one pagination-uncertain record remains P; exact alias/DOI/custody preflight included; all original PDFs excluded from Git; local ref/pub copies checked separately without publishing hashes",
    }


def build() -> None:
    repo = root()
    values = expected(repo)
    base_pilot, base_catalog, base_bib, candidate_pilot, candidate_catalog, candidate_bib = values[:6]
    safe_write(repo / PILOT, base_pilot, candidate_pilot)
    safe_write(repo / CATALOG, base_catalog, candidate_catalog)
    safe_write(repo / BIB, base_bib, candidate_bib)
    manifest = make_manifest(repo, values)
    (PACKAGE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = "".join(f"{sha((repo / path).read_bytes())}  {path}\n" for path in sorted(SUM_PATHS))
    (PACKAGE / "SHA256SUMS").write_text(sums, encoding="utf-8")
    print("OK: 7 decisiones (6 I parciales, 1 E2); 1 reserva permanece P; prefijos de piloto, fuentes y referencias preservados.")


if __name__ == "__main__":
    build()
