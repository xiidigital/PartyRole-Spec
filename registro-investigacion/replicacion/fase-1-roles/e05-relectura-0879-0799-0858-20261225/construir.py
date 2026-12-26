#!/usr/bin/env python3
"""Construye dos I parciales E-05 sin alterar prefijos históricos ni copias privadas."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "675b15040ac3d20056cca1e4db619644895a3e0c"
PILOT = "registro-investigacion/piloto.csv"
CATALOG = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
PACKAGE = Path(__file__).resolve().parent
PILOT_FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
SOURCE_FIELDS = ["id", "authors", "year", "title", "source_type", "doi", "url", "accessed_on", "access_level", "status", "related_rq", "notes"]
DOC_INSERTIONS = {
    "README.md": ("## Estado\n", """\n<!-- e05-relectura-0879-0799-0858-20261225 -->
**Corte integrado de #338 · 25-12-2026:** `main` `675b15040ac3d20056cca1e4db619644895a3e0c` conserva 723 filas de piloto, 289 fuentes, 193 I y 17 E2. En la cohorte histórica fija hay 671 decisiones definitivas de 2.346 y 1.675 pendientes. El corte base de recibos propios era 164/193; el subpaquete de este cambio alcanza 175/193, con 18 pendientes. Un primer intento para W4381888725 quedó desconocido al fallar el guardado local y no se repitió; no se cuenta como cero.

**Propuesta E-05 de dos comparadores:** el paquete propone I parcial de etapa 2 para SRC-S-0879 y SRC-S-0799; ambas conservan P en etapa 1. SRC-S-0858 sigue P porque la copia no permite fijar AAM/VOR. El subpaquete de recibos verificó 11/12 W exactos de #338 con respuesta terminal y 26 pares citantes→destino; el primer intento de W4381888725 no se pudo archivar y no se repitió. Si pasan revisión e integración, el piloto queda en 725 filas, 291 fuentes, 195 I y 17 E2; la cohorte queda en 673/2.346 definitivas y 1.673 pendientes. No se adjudicaron las obras citantes ni se declara cierre de fase 1.

**Antecedente histórico de #337:** el corte previo y su discusión se conservan en [e05-custodia-textos-20261225](registro-investigacion/replicacion/fase-1-roles/e05-custodia-textos-20261225/README.md); sus cifras quedaron superadas por #338.
"""),
    "STATUS.md": ("## Estado general\n", """\n<!-- e05-relectura-0879-0799-0858-20261225 -->
### E-05 · #338 integrado y dos comparadores en propuesta · 25-12-2026

`main` `675b15040ac3d20056cca1e4db619644895a3e0c` integra #338 tras revisión exacta limpia: 723 filas de piloto, 289 fuentes, 193 I, 17 E2 y 671/2.346 decisiones definitivas (1.675 pendientes). El corte base de recibos propios era 164/193; tras 11 respuestas terminales exactas queda 175/193, con 18 pendientes. W4381888725 permanece desconocido por un fallo local de archivo, sin reintento.

El paquete propone dos I parciales de etapa 2, SRC-S-0879 y SRC-S-0799, conservando P en etapa 1; SRC-S-0858 conserva P por versión editorial no acreditada. Las copias exactas se cotejaron en custodia privada; no se publican PDF ni huellas privadas. Recibos: 175/193 terminales en el corte candidato, 18 pendientes; el intento no archivado de W4381888725 no se cuenta. Proyección condicionada: 725 filas, 291 fuentes, 195 I, 17 E2, 673/2.346 definitivas y 1.673 pendientes. La fase 1 sigue abierta.

"""),
    "incidencias/indice.md": ("## Registro maestro\n", """\n### E-05 · cotejo posterior a #338 · dos I parciales propuestas

Base integrada: `main` `675b15040ac3d20056cca1e4db619644895a3e0c`. El paquete [e05-relectura-0879-0799-0858-20261225](../registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225/README.md) propone dos I parciales (SRC-S-0879 y SRC-S-0799) con P de etapa 1 y mantiene SRC-S-0858 en P por versión no resuelta. Seguimiento del cotejo en [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131); coordinación en [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Revisión e integración pendientes; no se añaden recibos ni se declara cierre.

"""),
}
BITACORA_ADDENDUM = """

### E-05 · segunda lectura de tres copias preservadas · 25-12-2026

Sobre `main` `675b15040ac3d20056cca1e4db619644895a3e0c`, verifiqué en custodia local las manifestaciones exactas de SRC-S-0879, SRC-S-0799 y SRC-S-0858. Los dos primeros pasan a I parcial de etapa 2 en propuesta, con P en etapa 1: la encuesta de agentes distingue capacidades/roles y su descubrimiento (SRC-S-0879); arXiv v1 distingue individuación por vehículo y régimen (SRC-S-0799). SRC-S-0858 conserva P porque el texto de autor no resuelve si corresponde a AAM o versión editorial. No se publicaron los originales. El corte base de recibos al integrar #338 era 164/193, 29 pendientes. Se consultaron solo los W exactos documentados para las nuevas I: 11 respuestas quedaron terminales con 26 pares exactos. El primer intento para W4381888725 no pudo archivarse por una ruta local ausente y no se repitió; cobertura candidata 175/193, con 18 pendientes. No se adjudicaron citantes. Proyección condicionada: 673/2.346 decisiones definitivas, 1.673 pendientes. Expediente: `e05-relectura-0879-0799-0858-20261225`.
"""


def root() -> Path:
    return PACKAGE.parents[3]


def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        fields = next(reader)
        if not fields or len(fields) != len(set(fields)):
            raise ValueError(f"encabezado inválido: {path}")
        rows = []
        for number, values in enumerate(reader, 2):
            if len(values) != len(fields):
                raise ValueError(f"{path}:{number}: ancho CSV incorrecto")
            rows.append(dict(zip(fields, values, strict=True)))
        return rows


def encode_rows(rows: list[dict[str, str]], fields: list[str]) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, extrasaction="raise", lineterminator="\n")
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def text_delta(repo: Path, path: str) -> tuple[bytes, bytes]:
    base = git_bytes(repo, f"{BASE}:{path}")
    original = base.decode("utf-8")
    if path in DOC_INSERTIONS:
        marker, insertion = DOC_INSERTIONS[path]
        if original.count(marker) != 1:
            raise ValueError(f"marcador de inserción no único: {path}")
        candidate = original.replace(marker, marker + insertion, 1)
    elif path == "registro-investigacion/bitacora-sesiones.md":
        candidate = original.rstrip("\n") + "\n" + BITACORA_ADDENDUM
    else:
        raise ValueError(f"sin delta documental: {path}")
    return base, candidate.encode("utf-8")


def candidates(repo: Path) -> dict[str, tuple[bytes, bytes]]:
    pilot_base = git_bytes(repo, f"{BASE}:{PILOT}")
    source_base = git_bytes(repo, f"{BASE}:{CATALOG}")
    bib_base = git_bytes(repo, f"{BASE}:{BIB}")
    pilot = read_rows(PACKAGE / "piloto_delta.csv")
    sources = read_rows(PACKAGE / "fuentes_delta.csv")
    out = {
        PILOT: (pilot_base, pilot_base + encode_rows(pilot, PILOT_FIELDS)),
        CATALOG: (source_base, source_base + encode_rows(sources, SOURCE_FIELDS)),
        BIB: (bib_base, bib_base + (PACKAGE / "referencias_delta.bib").read_bytes()),
    }
    for path in DOC_INSERTIONS:
        out[path] = text_delta(repo, path)
    path = "registro-investigacion/bitacora-sesiones.md"
    out[path] = text_delta(repo, path)
    return out


def expected_manifest(repo: Path, outputs: dict[str, tuple[bytes, bytes]]) -> dict:
    pilot_delta = read_rows(PACKAGE / "piloto_delta.csv")
    source_delta = read_rows(PACKAGE / "fuentes_delta.csv")
    receipt_manifest_path = PACKAGE / "recibos-w338" / "manifest.json"
    receipt_manifest = json.loads(receipt_manifest_path.read_text(encoding="utf-8"))
    base_tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    return {
        "schema": "e05-relectura-0879-0799-0858-v1",
        "base_commit": BASE,
        "base_tree": base_tree,
        "cohort_denominator": 2346,
        "base_historical_definitive": 671,
        "candidate_historical_definitive": 673,
        "candidate_historical_pending": 1673,
        "base_pilot_rows": 723,
        "candidate_pilot_rows": 725,
        "base_sources": 289,
        "candidate_sources": 291,
        "base_stage2_i": 193,
        "candidate_stage2_i": 195,
        "base_stage2_e2": 17,
        "candidate_stage2_e2": 17,
        "base_stage1_a": 12,
        "candidate_stage1_a": 12,
        "historical_keys_added": [row["id"] for row in pilot_delta],
        "source_ids_added": [row["id"] for row in source_delta],
        "historical_keys_retained_p": ["SRC-S-0858"],
        "receipt_coverage_at_base": "164/193; 29 pendientes",
        "receipt_coverage_candidate": "175/193; 18 pendientes; 11/12 W exactos terminales; W4381888725 desconocido/no reintentado",
        "receipt_exact_edges_candidate": receipt_manifest["exact_edges"],
        "receipt_unique_citing_works_candidate": receipt_manifest["unique_citing_work_ids"],
        "receipt_manifest_sha256": sha(receipt_manifest_path.read_bytes()),
        "public_pdf_additions": [],
        "private_originals_not_redistributed": True,
        "base_sha256": {path: sha(base) for path, (base, _) in outputs.items()},
        "candidate_sha256": {path: sha(candidate) for path, (_, candidate) in outputs.items()},
    }


def safe_write(path: Path, base: bytes, candidate: bytes) -> None:
    current = path.read_bytes()
    if current not in (base, candidate):
        raise ValueError(f"contenido ajeno o divergente; no se sobrescribe {path}")
    if current != candidate:
        path.write_bytes(candidate)


def build() -> None:
    repo = root()
    outputs = candidates(repo)
    for path, (base, candidate) in outputs.items():
        safe_write(repo / path, base, candidate)
    manifest = expected_manifest(repo, outputs)
    (PACKAGE / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums_paths = sorted([
        str(PACKAGE.relative_to(repo) / name)
        for name in ["README.md", "decisiones.csv", "piloto_delta.csv", "fuentes_delta.csv", "referencias_delta.bib", "preflight-candidatos.csv", "construir.py", "verificar.py", "manifest.json"]
    ] + [str(path.relative_to(repo)) for path in (PACKAGE / "recibos-w338").rglob("*") if path.is_file()] + list(outputs))
    sums = "".join(f"{sha((repo / path).read_bytes())}  {path}\n" for path in sums_paths)
    (PACKAGE / "SHA256SUMS").write_text(sums, encoding="utf-8")
    print("OK: dos I propuestas, un P preservado; prefijos/adendas y 11/12 recibos terminales reproducibles; sin binarios.")


if __name__ == "__main__":
    build()
