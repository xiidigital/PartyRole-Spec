#!/usr/bin/env python3
"""Verifica identidad, evidencia local y preservación de prefijos para W7235365858."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_REPO = HERE.parents[3]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_csv(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def git_show(repo: Path, commit: str, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{commit}:{path}"])


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate(
    repo: Path,
    pilot_bytes: bytes | None = None,
    source_bytes: bytes | None = None,
    pdf_bytes: bytes | None = None,
) -> None:
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    repo = repo.resolve()
    prefix_commit = manifest["prefijo_worktree"]
    pilot_path = "registro-investigacion/piloto.csv"
    sources_path = "02-bibliografia/fuentes.csv"

    base_pilot = git_show(repo, prefix_commit, pilot_path)
    base_sources = git_show(repo, prefix_commit, sources_path)
    require(sha(base_pilot) == manifest["prefijos"][pilot_path]["sha256"], "hash del prefijo piloto no coincide")
    require(sha(base_sources) == manifest["prefijos"][sources_path]["sha256"], "hash del prefijo fuentes no coincide")

    current_pilot = pilot_bytes if pilot_bytes is not None else (repo / pilot_path).read_bytes()
    current_sources = source_bytes if source_bytes is not None else (repo / sources_path).read_bytes()
    require(current_pilot.startswith(base_pilot), "prefijo histórico del piloto alterado")
    require(current_sources.startswith(base_sources), "prefijo histórico de fuentes alterado")

    old_pilot = parse_csv(base_pilot)
    old_sources = parse_csv(base_sources)
    pilot_rows = parse_csv(current_pilot)
    source_rows = parse_csv(current_sources)
    require(len(old_pilot) == manifest["prefijos"][pilot_path]["filas"], "conteo del prefijo piloto inesperado")
    require(len(old_sources) == manifest["prefijos"][sources_path]["filas"], "conteo del prefijo fuentes inesperado")
    require(pilot_rows[len(old_pilot):] == [manifest["expected_pilot_row"]], "delta de piloto no es exactamente una fila esperada")
    require(source_rows[len(old_sources):] == [manifest["expected_source_row"]], "delta de fuentes no es exactamente una fila esperada")

    pilot_ids = [r["id"] for r in pilot_rows]
    source_ids = [r["id"] for r in source_rows]
    source_dois = [r["doi"].strip().lower() for r in source_rows if r["doi"].strip()]
    require(pilot_ids.count(manifest["expected_pilot_row"]["id"]) == 1, "ID nuevo duplicado en piloto")
    require(source_ids.count(manifest["expected_source_row"]["id"]) == 1, "ID nuevo duplicado en fuentes")
    require(source_dois.count(manifest["expected_source_row"]["doi"]) == 1, "DOI nuevo duplicado en fuentes")

    source = manifest["source"]
    path = repo / source["pdf_path"]
    raw_pdf = pdf_bytes if pdf_bytes is not None else path.read_bytes()
    require(len(raw_pdf) == source["pdf_bytes"], "tamaño de PDF no coincide")
    require(sha(raw_pdf) == source["pdf_sha256"], "SHA-256 de PDF no coincide")

    custody = json.loads(git_show(repo, prefix_commit, source["custody_manifest"]).decode("utf-8"))
    custody_rows = [r for r in custody["records"] if r["id"] == source["openalex_id"]]
    require(len(custody_rows) == 1, "copia de custodia no identifica una sola fila W7235365858")
    custody_row = custody_rows[0]
    require(custody_row["sha256"] == source["pdf_sha256"] and custody_row["bytes"] == source["pdf_bytes"], "custodia y PDF no concuerdan")
    require(custody_row["licencia"] == "CC BY 4.0", "licencia de custodia no coincide")
    require(custody_row["version"] == source["version"].split(";", 1)[0], "versión de custodia no coincide")

    r6_rows = parse_csv(git_show(repo, prefix_commit, source["r6_record_path"]))
    matches = [r for r in r6_rows if r["id_openalex_solicitado"] == source["r6_record_key"]]
    require(len(matches) == 1, "R6 no resuelve exactamente una fila por OpenAlex ID")
    r6 = matches[0]
    require(r6["id_openalex_respuesta"] == source["openalex_id"], "respuesta R6 no coincide con ID solicitado")
    require(r6["doi_esperado"] == source["doi"] == r6["doi_respuesta_primario"], "DOI R6 no coincide")
    require(r6["titulo_capturado"] == source["titulo"] == r6["titulo_respuesta"], "título R6 no coincide")
    require(r6["autores_respuesta"] == source["autores"] and r6["fecha_publicacion_respuesta"] == "2026-11-13", "autoría o fecha R6 no coincide")
    require(r6["decision_actual"] == "P" and r6["decision_propuesta"] == "P", "se alteró el estado fuente histórico de R6")


def self_test(repo: Path) -> None:
    pilot = (repo / "registro-investigacion/piloto.csv").read_bytes()
    sources = (repo / "02-bibliografia/fuentes.csv").read_bytes()
    pdf_path = "ref/pub/pdf/W7235365858_ben-chaaben-et-al-2026_arxiv2611.18952v1.pdf"
    pdf = (repo / pdf_path).read_bytes()
    failures: list[tuple[str, bytes | None, bytes | None, bytes | None]] = []

    rows = parse_csv(pilot)
    rows[-1]["id"] = "W0000000000"
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    failures.append(("sustitución ID", buf.getvalue().encode("utf-8"), None, None))

    source_rows = parse_csv(sources)
    source_rows[-1]["doi"] = "10.9999/wrong"
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(source_rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(source_rows)
    failures.append(("sustitución DOI", None, buf.getvalue().encode("utf-8"), None))

    rows = parse_csv(pilot)
    rows[-1]["etapa2"] = "E1"
    buf = io.StringIO(newline="")
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    failures.append(("cambio de categoría", buf.getvalue().encode("utf-8"), None, None))

    failures.append(("omisión", pilot.rsplit(b"\n", 2)[0] + b"\n", None, None))
    failures.append(("duplicación", pilot + pilot[pilot.rfind(b"\n", 0, len(pilot.rstrip())) + 1:], None, None))
    failures.append(("alteración de PDF", None, None, pdf[:-1] + bytes([pdf[-1] ^ 1])))

    for label, altered_pilot, altered_sources, altered_pdf in failures:
        try:
            validate(repo, altered_pilot if altered_pilot is not None else pilot,
                     altered_sources if altered_sources is not None else sources,
                     altered_pdf if altered_pdf is not None else pdf)
        except (ValueError, KeyError, OSError, subprocess.CalledProcessError):
            continue
        raise AssertionError(f"control negativo no rechazó {label}")
    print("OK: seis controles negativos rechazaron alteraciones")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=DEFAULT_REPO)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    validate(args.repo)
    print("OK: identidad, edición, licencia, lectura independiente, fila I y prefijos exactos")
    if args.self_test:
        self_test(args.repo)


if __name__ == "__main__":
    main()
