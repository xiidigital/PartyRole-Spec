#!/usr/bin/env python3
"""Construye el delta E-05 de SRC-S-0234 sin sustituir filas previas."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "29803970b222455414fd8f361e0ce8c2a58eac4d"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
PDF = "ref/pub/SRC-0285_font-participacion-1990.pdf"
SALDO = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
RAW = "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw/DOI-LIST-03.json"
RAW_SHA256 = "cde122635f206fbb3878469b008fa79fcd8b192c52989c33fc9218f992aeb60b"
PDF_SHA256 = "dd788cf422254879ab822faa451805a3968519e49b4e6218eefe23cd22ecdd6d"
PDF_BYTES = 475424
KEY = "SRC-S-0234"
OPENALEX_ID = "W1881873629"
DOI = "10.5565/rev/papers/v34n0.1560"
SOURCE_ID = "SRC-0285"
PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
PACKAGE_REL = str(PACKAGE.relative_to(ROOT))
PILOT_FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
SOURCE_FIELDS = ["id", "authors", "year", "title", "source_type", "doi", "url", "accessed_on", "access_level", "status", "related_rq", "notes"]
TRACKED_CHECKS = [
    "README.md", "STATUS.md", "incidencias/indice.md", "registro-investigacion/bitacora-sesiones.md",
    PILOT, SOURCES, BIB, PDF,
    f"{PACKAGE_REL}/README.md", f"{PACKAGE_REL}/decisiones.csv", f"{PACKAGE_REL}/piloto_delta.csv",
    f"{PACKAGE_REL}/fuentes_delta.csv", f"{PACKAGE_REL}/referencias_delta.bib",
    f"{PACKAGE_REL}/construir.py", f"{PACKAGE_REL}/verificar.py", f"{PACKAGE_REL}/manifest.json",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_bytes(spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", spec])


def rows(data: bytes, label: str) -> tuple[list[str], list[dict[str, str]]]:
    stream = io.StringIO(data.decode("utf-8-sig"), newline="")
    reader = csv.reader(stream)
    fields = next(reader)
    if not fields or len(fields) != len(set(fields)):
        raise ValueError(f"encabezado inválido: {label}")
    output = []
    for line, values in enumerate(reader, 2):
        if len(values) != len(fields):
            raise ValueError(f"ancho inválido en {label}:{line}")
        output.append(dict(zip(fields, values, strict=True)))
    return fields, output


def read_delta(name: str) -> list[dict[str, str]]:
    return rows((PACKAGE / name).read_bytes(), name)[1]


def encode(values: list[dict[str, str]], fields: list[str]) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction="raise", lineterminator="\n")
    writer.writerows(values)
    return out.getvalue().encode("utf-8")


def base_and_candidate() -> tuple[bytes, bytes, bytes, bytes, bytes, bytes, list[dict[str, str]], list[dict[str, str]]]:
    bp = git_bytes(f"{BASE}:{PILOT}")
    bs = git_bytes(f"{BASE}:{SOURCES}")
    bb = git_bytes(f"{BASE}:{BIB}")
    pd = read_delta("piloto_delta.csv")
    sd = read_delta("fuentes_delta.csv")
    candidate_bib = bb + (b"" if bb.endswith(b"\n\n") else b"\n") + (PACKAGE / "referencias_delta.bib").read_bytes()
    return bp, bs, bb, bp + encode(pd, PILOT_FIELDS), bs + encode(sd, SOURCE_FIELDS), candidate_bib, pd, sd


def safe_write(path: Path, base: bytes, candidate: bytes) -> None:
    current = path.read_bytes()
    if current not in (base, candidate):
        raise ValueError(f"no se sobrescribe contenido divergente: {path}")
    if current != candidate:
        path.write_bytes(candidate)


def manifest() -> dict:
    bp, bs, bb, cp, cs, cb, pd, sd = base_and_candidate()
    ppdf = (ROOT / PDF).read_bytes()
    tree = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    return {
        "schema": "e05-font-participacion-e2-v1",
        "base_commit": BASE,
        "base_tree": tree,
        "historical_denominator": 2346,
        "historical_definitive_base": 675,
        "historical_definitive_candidate": 676,
        "historical_pending_base": 1671,
        "historical_pending_candidate": 1670,
        "pilot_rows_base": len(rows(bp, PILOT)[1]),
        "pilot_rows_candidate": len(rows(cp, PILOT)[1]),
        "source_rows_base": len(rows(bs, SOURCES)[1]),
        "source_rows_candidate": len(rows(cs, SOURCES)[1]),
        "stage2_i_candidate": sum(r["etapa2"] == "I" for r in rows(cp, PILOT)[1]),
        "stage2_e2_candidate": sum(r["etapa2"] == "E2" for r in rows(cp, PILOT)[1]),
        "historical_identity": KEY,
        "openalex_alias": OPENALEX_ID,
        "doi": DOI,
        "decision": {"stage1": "P", "stage2": "E2", "source_id": SOURCE_ID},
        "base_sha256": {PILOT: sha(bp), SOURCES: sha(bs), BIB: sha(bb)},
        "candidate_sha256": {PILOT: sha(cp), SOURCES: sha(cs), BIB: sha(cb)},
        "public_artifact": {"path": PDF, "bytes": len(ppdf), "sha256": sha(ppdf), "license": "CC BY-NC 4.0, declarada en ficha editorial; copia sin modificar"},
        "raw": {"path": RAW, "sha256": sha((ROOT / RAW).read_bytes()), "expected_sha256": RAW_SHA256},
        "pilot_delta_ids": [r["id"] for r in pd],
        "source_delta_ids": [r["id"] for r in sd],
        "tracked_file_sha256": {p: sha((ROOT / p).read_bytes()) for p in TRACKED_CHECKS if (ROOT / p).exists() and p != f"{PACKAGE_REL}/manifest.json"},
        "scope": "Una E2 de etapa 2 después de texto completo; se mantiene P en etapa 1; copia exacta bajo CC BY-NC 4.0 incluida con atribución y licencia separada; sin nuevas consultas ni cambio de protocolo.",
    }


def build() -> None:
    bp, bs, bb, cp, cs, cb, _, _ = base_and_candidate()
    safe_write(ROOT / PILOT, bp, cp)
    safe_write(ROOT / SOURCES, bs, cs)
    safe_write(ROOT / BIB, bb, cb)
    data = manifest()
    (PACKAGE / "manifest.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = []
    for path in sorted(TRACKED_CHECKS):
        target = ROOT / path
        if target.exists():
            sums.append(f"{sha(target.read_bytes())}  {path}\n")
    (PACKAGE / "SHA256SUMS").write_text("".join(sums), encoding="utf-8")
    print("OK: preservado el prefijo; 1 decisión P/E2, 1 fuente y PDF exacto.")


if __name__ == "__main__":
    build()
