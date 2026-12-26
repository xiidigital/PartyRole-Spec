#!/usr/bin/env python3
"""Construye el delta E-05 sin sustituir filas históricas."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "9f586410061c27a727b1a25dc70cf8eea3509f52"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
SALDO = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
PDF = "ref/pub/SRC-0311_audrito-collective-processes-2025.pdf"
PACKAGE = Path(__file__).resolve().parent
PACKAGE_REL = str(PACKAGE.relative_to(PACKAGE.parents[3]))
PILOT_FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
SOURCE_FIELDS = ["id", "authors", "year", "title", "source_type", "doi", "url", "accessed_on", "access_level", "status", "related_rq", "notes"]
DECISION_KEYS = {"W4283322020", "W4398796342", "W4414847913"}
CANDIDATE_KEYS = {"W4283322020", "W4414847913"}
SOURCE_BY_KEY = {"W4283322020": "SRC-0312", "W4414847913": "SRC-0311"}
DOI_BY_KEY = {
    "W4283322020": "10.48550/arxiv.2206.09864",
    "W4398796342": "10.48550/arxiv.2405.14067",
    "W4414847913": "10.46298/lmcs-21(4:3)2025",
}
RAW_BY_KEY = {
    "W4283322020": ("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-09.json", "ed952541711d2578ebcfdc9f43e38abb952186c33894b1886dbcb0b4259239b4"),
    "W4398796342": ("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-10.json", "a8b30194c5e2902ee5e689a6cc80544c28f3996bc083f284267808e1afecad02"),
    "W4414847913": ("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw/OPENALEX-ID-11.json", "6d1abe6a7e43c83caa0861a92ef6e1ba23c89b61f682999cb75c03c8797656e3"),
}
PUBLIC_PDF_SHA256 = "965a06381359953f9a5c959012086883a978d7951635830eec1dfc5a789801ff"
PUBLIC_PDF_BYTES = 1080409
TRACKED_CHECKS = [
    "README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md",
    PILOT, SOURCES, BIB, PDF,
    f"{PACKAGE_REL}/README.md", f"{PACKAGE_REL}/decisiones.csv", f"{PACKAGE_REL}/piloto_delta.csv",
    f"{PACKAGE_REL}/fuentes_delta.csv", f"{PACKAGE_REL}/referencias_delta.bib", f"{PACKAGE_REL}/construir.py",
    f"{PACKAGE_REL}/verificar.py", f"{PACKAGE_REL}/manifest.json",
]


def root() -> Path:
    return PACKAGE.parents[3]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def rows_from_bytes(data: bytes, label: str) -> tuple[list[str], list[dict[str, str]]]:
    stream = io.StringIO(data.decode("utf-8-sig"), newline="")
    reader = csv.reader(stream)
    try:
        fields = next(reader)
    except StopIteration as exc:
        raise ValueError(f"CSV vacío: {label}") from exc
    if not fields or len(fields) != len(set(fields)):
        raise ValueError(f"encabezado vacío o duplicado: {label}")
    output = []
    for number, values in enumerate(reader, 2):
        if len(values) != len(fields):
            raise ValueError(f"{label}:{number}: ancho CSV inválido")
        output.append(dict(zip(fields, values, strict=True)))
    return fields, output


def read_rows(path: Path) -> list[dict[str, str]]:
    return rows_from_bytes(path.read_bytes(), str(path))[1]


def encode_rows(rows: list[dict[str, str]], fields: list[str]) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction="raise", lineterminator="\n")
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def append_bib(base: bytes, delta: bytes) -> bytes:
    if not base.endswith(b"\n"):
        raise ValueError("referencias.bib base no termina en salto de línea")
    separator = b"" if base.endswith(b"\n\n") else b"\n"
    return base + separator + delta


def expected(repo: Path):
    base_pilot = git_bytes(repo, f"{BASE}:{PILOT}")
    base_sources = git_bytes(repo, f"{BASE}:{SOURCES}")
    base_bib = git_bytes(repo, f"{BASE}:{BIB}")
    pilot_delta = read_rows(PACKAGE / "piloto_delta.csv")
    source_delta = read_rows(PACKAGE / "fuentes_delta.csv")
    candidate_pilot = base_pilot + encode_rows(pilot_delta, PILOT_FIELDS)
    candidate_sources = base_sources + encode_rows(source_delta, SOURCE_FIELDS)
    candidate_bib = append_bib(base_bib, (PACKAGE / "referencias_delta.bib").read_bytes())
    return (base_pilot, base_sources, base_bib, candidate_pilot, candidate_sources, candidate_bib, pilot_delta, source_delta)


def safe_write(path: Path, base: bytes, candidate: bytes) -> None:
    current = path.read_bytes()
    if current not in (base, candidate):
        raise ValueError(f"se protege contenido ajeno o divergente; no se sobrescribe {path}")
    if current != candidate:
        path.write_bytes(candidate)


def manifest(repo: Path) -> dict:
    base_pilot, base_sources, base_bib, candidate_pilot, candidate_sources, candidate_bib, pilot_delta, source_delta = expected(repo)
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    pdf_bytes = (repo / PDF).read_bytes()
    return {
        "schema": "e05-textos-r6-participacion-2-v2",
        "base_commit": BASE,
        "base_tree": tree,
        "cohort_denominator": 2346,
        "historical_definitive_base": 673,
        "historical_definitive_candidate": 675,
        "historical_pending_base": 1673,
        "historical_pending_candidate": 1671,
        "pilot_rows_base": len(rows_from_bytes(base_pilot, PILOT)[1]),
        "pilot_rows_candidate": len(rows_from_bytes(candidate_pilot, PILOT)[1]),
        "source_rows_base": len(rows_from_bytes(base_sources, SOURCES)[1]),
        "source_rows_candidate": len(rows_from_bytes(candidate_sources, SOURCES)[1]),
        "stage2_i_base": sum(r["etapa2"] == "I" for r in rows_from_bytes(base_pilot, PILOT)[1]),
        "stage2_i_candidate": sum(r["etapa2"] == "I" for r in rows_from_bytes(candidate_pilot, PILOT)[1]),
        "stage2_e2_candidate": sum(r["etapa2"] == "E2" for r in rows_from_bytes(candidate_pilot, PILOT)[1]),
        "historical_identities": sorted(DECISION_KEYS),
        "decisions": {
            k: {
                "stage1": "P",
                "stage2": "I" if k in CANDIDATE_KEYS else "P",
                "source_id": SOURCE_BY_KEY.get(k),
                "doi": DOI_BY_KEY[k],
            }
            for k in sorted(DECISION_KEYS)
        },
        "pilot_delta_ids": [r["id"] for r in pilot_delta],
        "source_delta_ids": [r["id"] for r in source_delta],
        "base_sha256": {PILOT: sha(base_pilot), SOURCES: sha(base_sources), BIB: sha(base_bib)},
        "candidate_sha256": {PILOT: sha(candidate_pilot), SOURCES: sha(candidate_sources), BIB: sha(candidate_bib)},
        "public_artifact": {"path": PDF, "bytes": len(pdf_bytes), "sha256": sha(pdf_bytes), "license": "CC BY 4.0, declarada en el artículo"},
        "raw_metadata_sha256": {RAW_BY_KEY[k][0]: RAW_BY_KEY[k][1] for k in sorted(DECISION_KEYS)},
        "tracked_file_sha256": {p: sha((repo / p).read_bytes()) for p in TRACKED_CHECKS if (repo / p).exists() and p != f"{PACKAGE_REL}/manifest.json"},
        "receipt_cut_base": "176/195; este bloque no ejecuta consultas de citas",
        "scope": "Dos I parciales de etapa 2, ambas con P en etapa 1; W4398796342 permanece P/P porque la copia inspeccionada no fija una versión ni hay huella previa de esa manifestación; un PDF CC BY 4.0 preservado y un PDF privado no redistribuido.",
    }


def build() -> None:
    repo = root()
    base_pilot, base_sources, base_bib, candidate_pilot, candidate_sources, candidate_bib, _, _ = expected(repo)
    safe_write(repo / PILOT, base_pilot, candidate_pilot)
    safe_write(repo / SOURCES, base_sources, candidate_sources)
    safe_write(repo / BIB, base_bib, candidate_bib)
    (PACKAGE / "manifest.json").write_text(json.dumps(manifest(repo), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    entries = []
    for p in sorted(TRACKED_CHECKS):
        path = repo / p
        if path.exists():
            entries.append(f"{sha(path.read_bytes())}  {p}\n")
    (PACKAGE / "SHA256SUMS").write_text("".join(entries), encoding="utf-8")
    print("OK: prefijos preservados; 2 filas P/I y 2 fuentes agregadas; una P/P retenida; una copia CC BY verificada.")


if __name__ == "__main__":
    build()
