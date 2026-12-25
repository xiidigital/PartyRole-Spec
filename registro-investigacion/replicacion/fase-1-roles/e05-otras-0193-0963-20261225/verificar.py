#!/usr/bin/env python3
"""Verifica el lote E-05 sin acceder a red ni a copias privadas."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path
from typing import Iterable

BASE = "fa3af6b6784b4400e88f478ec1bcb4588be0ccc1"
PKG = Path(__file__).resolve().parent
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
SALDO = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
EXPECTED = {
    "SRC-S-0193": {
        "pilot_id": "10.11591/telkomnika.v12i4.4887",
        "source_id": "SRC-0271",
        "doi": "10.11591/telkomnika.v12i4.4887",
        "title": "A Multi-party Decision Hot-standby Model",
        "authors": "Congdong Lv; Wei Ma; Xiaoyong Li",
        "year": "2014",
    },
    "SRC-S-0963": {
        "pilot_id": "10.3156/jsoft.16.160",
        "source_id": "SRC-0272",
        "doi": "10.3156/jsoft.16.160",
        "title": "Human Centered Autonomous Agent System by Using Artificial Ontology",
        "authors": "Toru Yamaguchi; Shunsuke Masuda; Hiroki Murakami",
        "year": "2004",
    },
}


def csv_rows(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def git_blob(repo: Path, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{path}"])


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def norm_doi(value: str) -> str:
    doi = value.strip().lower().rstrip("/")
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "http://dx.doi.org/"):
        if doi.startswith(prefix):
            doi = doi[len(prefix) :]
            break
    return doi


def exact_reference(identity: str, pilot_rows: list[dict[str, str]]) -> bool:
    token = re.compile(r"(?<![A-Za-z0-9-])" + re.escape(identity) + r"(?![A-Za-z0-9-])")
    for row in pilot_rows:
        if not (row.get("etapa1") in {"E1", "E2", "D"} or row.get("etapa2") in {"I", "E1", "E2"}):
            continue
        if row.get("id") == identity or token.search(row.get("motivo", "")) or token.search(row.get("motivo_etapa2", "")):
            return True
    return False


def validate(
    repo: Path,
    pilot_override: list[dict[str, str]] | None = None,
    source_override: list[dict[str, str]] | None = None,
) -> list[str]:
    errors: list[str] = []
    try:
        base_pilot = git_blob(repo, PILOT)
        base_sources = git_blob(repo, SOURCES)
        current_pilot_bytes = (repo / PILOT).read_bytes()
        current_sources_bytes = (repo / SOURCES).read_bytes()
        base_pilot_rows = csv_rows(base_pilot)
        base_source_rows = csv_rows(base_sources)
        candidate_pilot_rows = pilot_override if pilot_override is not None else csv_rows(current_pilot_bytes)
        candidate_source_rows = source_override if source_override is not None else csv_rows(current_sources_bytes)
    except (OSError, subprocess.CalledProcessError, UnicodeDecodeError) as exc:
        return [f"No se pudo leer base o candidato: {type(exc).__name__}"]

    if pilot_override is None and not current_pilot_bytes.startswith(base_pilot):
        errors.append("piloto.csv no conserva el prefijo binario de main")
    if source_override is None and not current_sources_bytes.startswith(base_sources):
        errors.append("fuentes.csv no conserva el prefijo binario de main")
    if len(base_pilot_rows) != 666 or len(base_source_rows) != 255:
        errors.append("conteos de base distintos a 666 filas de piloto y 255 fuentes")
    if len(candidate_pilot_rows) != 668 or len(candidate_source_rows) != 257:
        errors.append("conteos candidatos distintos a 668 filas de piloto y 257 fuentes")

    if pilot_override is None and current_pilot_bytes[len(base_pilot) :] == b"":
        errors.append("el piloto candidato no añade las dos filas esperadas")
    if source_override is None and current_sources_bytes[len(base_sources) :] == b"":
        errors.append("el catálogo candidato no añade las dos fuentes esperadas")

    try:
        decisions = csv_rows((PKG / "decisiones.csv").read_bytes())
        manifest = json.loads((PKG / "manifest.json").read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return errors + [f"Paquete incompleto o inválido: {type(exc).__name__}"]
    if len(decisions) != 2 or {r.get("identidad_historica") for r in decisions} != set(EXPECTED):
        errors.append("decisiones.csv no contiene exactamente las dos identidades esperadas")
    if manifest.get("base_commit") != BASE:
        errors.append("manifest: commit base distinto")
    if manifest.get("private_originals_published") is not False:
        errors.append("manifest: el paquete afirma publicar originales privados")

    saldo = csv_rows(git_blob(repo, SALDO))
    for historical in EXPECTED:
        rows = [r for r in saldo if r.get("identidad") == historical]
        if len(rows) != 1 or (rows[0].get("categoria_documental"), rows[0].get("estado_cientifico_en_main"), rows[0].get("decision_origen_inventario")) != ("OTRAS", "SIN_FILA_DEFINITIVA", "P"):
            errors.append(f"saldo congelado no confirma P/OTRAS para {historical}")

    otras_ids = [r["identidad"] for r in saldo if r.get("categoria_documental") == "OTRAS"]
    base_other_pending = sum(not exact_reference(identity, base_pilot_rows) for identity in otras_ids)
    candidate_other_pending = sum(not exact_reference(identity, candidate_pilot_rows) for identity in otras_ids)
    if (base_other_pending, candidate_other_pending) != (161, 159):
        errors.append("saldo OTRAS no concilia exactamente 161 pendientes en base y 159 en candidato")

    pilot_ids = [r.get("id", "") for r in candidate_pilot_rows]
    source_ids = [r.get("id", "") for r in candidate_source_rows]
    if len(pilot_ids) != len(set(pilot_ids)):
        errors.append("hay IDs de piloto duplicados")
    if len(source_ids) != len(set(source_ids)):
        errors.append("hay IDs de fuente duplicados")
    pilot_by_id = {r.get("id", ""): r for r in candidate_pilot_rows}
    source_by_id = {r.get("id", ""): r for r in candidate_source_rows}
    decisions_by_historical = {r.get("identidad_historica", ""): r for r in decisions}
    candidate_dois = [norm_doi(r.get("doi", "")) for r in candidate_source_rows if r.get("doi", "").strip()]
    if len(candidate_dois) != len(set(candidate_dois)):
        errors.append("hay DOI normalizados duplicados en el catálogo candidato")

    for historical, expected in EXPECTED.items():
        if any(r.get("id", "") == expected["pilot_id"] for r in base_pilot_rows):
            errors.append(f"la base ya contiene {expected['pilot_id']}")
        if any(r.get("id", "") == expected["source_id"] for r in base_source_rows):
            errors.append(f"la base ya contiene {expected['source_id']}")
        if any(r.get("doi", "").strip().lower().rstrip("/") == expected["doi"].lower() for r in base_source_rows):
            errors.append(f"la base ya contiene DOI {expected['doi']}")
        pilot = pilot_by_id.get(expected["pilot_id"])
        if not pilot:
            errors.append(f"falta fila de piloto para {historical}")
        elif (pilot.get("etapa1"), pilot.get("etapa2"), pilot.get("pendiente"), pilot.get("duplicado_de")) != ("P", "I", "", ""):
            errors.append(f"categoría o estado de piloto incorrecto para {historical}")
        elif expected["source_id"] not in pilot.get("motivo_etapa2", "") or historical not in pilot.get("motivo", ""):
            errors.append(f"procedencia o vínculo histórico ausente en piloto para {historical}")
        decision = decisions_by_historical.get(historical)
        if not decision:
            errors.append(f"falta dictamen trazable para {historical}")
        elif decision.get("id_piloto") != expected["pilot_id"] or decision.get("fuente") != expected["source_id"] or decision.get("etapa1") != "P" or decision.get("decision_candidata") != "I parcial":
            errors.append(f"identidad/categoría de decisiones.csv no corresponde a {historical}")
        elif pilot and (decision.get("localizadores", "") not in pilot.get("motivo_etapa2", "") or decision.get("razon", "") not in pilot.get("motivo_etapa2", "") or decision.get("limites", "") not in pilot.get("motivo_etapa2", "")):
            errors.append(f"el piloto no conserva evidencia/razón/límites de decisiones.csv para {historical}")
        source = source_by_id.get(expected["source_id"])
        if not source:
            errors.append(f"falta fuente {expected['source_id']}")
        else:
            for field in ("doi", "title", "authors", "year"):
                if source.get(field, "").strip() != expected[field]:
                    errors.append(f"{field} distinto para {expected['source_id']}")
            if source.get("status") != "Incluida etapa 2":
                errors.append(f"estado bibliográfico distinto para {expected['source_id']}")
            if "no se redistribuye" not in source.get("access_level", "").lower():
                errors.append(f"límite de redistribución ausente para {expected['source_id']}")
            if norm_doi(source.get("doi", "")) != expected["doi"]:
                errors.append(f"DOI normalizado distinto para {expected['source_id']}")

    new_pilot = candidate_pilot_rows[len(base_pilot_rows) :]
    new_sources = candidate_source_rows[len(base_source_rows) :]
    if {r.get("id") for r in new_pilot} != {v["pilot_id"] for v in EXPECTED.values()} or len(new_pilot) != 2:
        errors.append("las filas nuevas del piloto no son exactamente las dos identidades declaradas")
    if {r.get("id") for r in new_sources} != {v["source_id"] for v in EXPECTED.values()} or len(new_sources) != 2:
        errors.append("las fuentes nuevas no son exactamente las dos fuentes declaradas")

    if sum(1 for r in candidate_pilot_rows if r.get("etapa2") == "I") != 164:
        errors.append("no hay exactamente 164 I de etapa 2 en el candidato")
    if manifest.get("candidate_counts") != {
        "pilot_rows": 668,
        "source_rows": 257,
        "stage2_i": 164,
        "historical_definitive": 615,
        "historical_denominator": 2346,
        "historical_pending": 1731,
        "otras_pending": 159,
        "receipts_confirmed": 157,
        "receipt_denominator": 164,
        "receipt_pending": 7,
    }:
        errors.append("conteos candidatos del manifiesto distintos")

    if manifest.get("historical_ids") != sorted(EXPECTED):
        errors.append("manifest: conjunto de identidades históricas distinto")
    if manifest.get("source_ids") != sorted(v["source_id"] for v in EXPECTED.values()):
        errors.append("manifest: conjunto de IDs de fuente distinto")
    candidate_hashes = manifest.get("candidate_file_sha256", {})
    if set(candidate_hashes) != {PILOT, SOURCES}:
        errors.append("manifest: cobertura de hashes de CSV candidatos distinta")
    else:
        for relpath in (PILOT, SOURCES):
            if candidate_hashes[relpath] != sha((repo / relpath).read_bytes()):
                errors.append(f"manifest: hash candidato distinto para {relpath}")
    bibliography_paths = (
        "02-bibliografia/SRC-0271.md",
        "02-bibliografia/SRC-0272.md",
        "02-bibliografia/referencias.bib",
        "02-bibliografia/registro-fuentes.md",
    )
    bibliography_hashes = manifest.get("bibliography_file_sha256", {})
    if set(bibliography_hashes) != set(bibliography_paths):
        errors.append("manifest: cobertura de hashes bibliográficos distinta")
    else:
        for relpath in bibliography_paths:
            if bibliography_hashes[relpath] != sha((repo / relpath).read_bytes()):
                errors.append(f"manifest: hash bibliográfico distinto para {relpath}")

    changed = subprocess.check_output(["git", "-C", str(repo), "diff", "--name-only", BASE]).decode().splitlines()
    untracked = subprocess.check_output(["git", "-C", str(repo), "ls-files", "--others", "--exclude-standard"]).decode().splitlines()
    if any(path.lower().endswith(".pdf") for path in changed + untracked):
        errors.append("cambios: se intenta incorporar un PDF")
    for name in ("README.md", "decisiones.csv", "manifest.json", "verificar.py"):
        path = PKG / name
        if not path.is_file():
            errors.append(f"falta archivo del expediente: {name}")
    public_text_paths = [
        PKG / "README.md",
        PKG / "decisiones.csv",
        PKG / "manifest.json",
        repo / "02-bibliografia" / "SRC-0271.md",
        repo / "02-bibliografia" / "SRC-0272.md",
        repo / "02-bibliografia" / "fuentes.csv",
        repo / "02-bibliografia" / "referencias.bib",
        repo / "02-bibliografia" / "registro-fuentes.md",
    ]
    for path in public_text_paths:
        if not path.is_file():
            errors.append(f"falta el documento público esperado: {path.name}")
            continue
        content = path.read_bytes().decode("utf-8", "replace").lower()
        if "libfile_" in content or "ref/priv" in content:
            errors.append(f"el documento público expone un identificador o ruta de custodia: {path.name}")

    try:
        declared = {}
        for line in (PKG / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            digest, name = line.split("  ", 1)
            declared[name] = digest
        actual = {p.relative_to(PKG).as_posix() for p in PKG.rglob("*") if p.is_file() and p.name != "SHA256SUMS"}
        if actual != set(declared):
            errors.append("SHA256SUMS no cubre exactamente los archivos del expediente")
        for name, digest in declared.items():
            if not (PKG / name).is_file() or sha((PKG / name).read_bytes()) != digest:
                errors.append(f"SHA256SUMS no coincide para {name}")
    except (OSError, ValueError):
        errors.append("SHA256SUMS no se puede validar")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    repo = args.repo.resolve()
    errors = validate(repo)
    if errors:
        print("FALLÓ:\n" + "\n".join(f"- {e}" for e in errors))
        return 1
    print("OK: dos inclusiones parciales propuestas; prefijos, identidades y conteos conservados")
    if not args.self_test:
        return 0
    pilot_path = repo / PILOT
    source_path = repo / SOURCES
    pilot = csv_rows(pilot_path.read_bytes())
    sources = csv_rows(source_path.read_bytes())
    bad_pilot = [dict(r) for r in pilot]
    next(r for r in bad_pilot if r.get("id") == EXPECTED["SRC-S-0193"]["pilot_id"])["id"] = "10.0000/substituted"
    bad_source = [dict(r) for r in sources]
    next(r for r in bad_source if r.get("id") == "SRC-0271")["doi"] = "10.0000/substituted"
    bad_category = [dict(r) for r in pilot]
    next(r for r in bad_category if r.get("id") == EXPECTED["SRC-S-0963"]["pilot_id"])["etapa2"] = "E2"
    negatives: Iterable[tuple[str, list[dict[str, str]] | None, list[dict[str, str]] | None]] = [
        ("identidad sustituida", bad_pilot, None),
        ("DOI de fuente sustituido", None, bad_source),
        ("categoría sustituida", bad_category, None),
        ("fila de piloto omitida", [r for r in pilot if r.get("id") != EXPECTED["SRC-S-0193"]["pilot_id"]], None),
        ("fila de piloto duplicada", pilot + [dict(pilot[-1])], None),
        ("fuente omitida", None, [r for r in sources if r.get("id") != "SRC-0271"]),
    ]
    for label, bad_pilot_rows, bad_source_rows in negatives:
        if not validate(repo, pilot_override=bad_pilot_rows, source_override=bad_source_rows):
            print(f"FALLÓ: control negativo aceptado: {label}")
            return 1
    print(f"OK: {len(list(negatives))} controles negativos rechazaron identidad, DOI, categoría, omisión y duplicación")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
