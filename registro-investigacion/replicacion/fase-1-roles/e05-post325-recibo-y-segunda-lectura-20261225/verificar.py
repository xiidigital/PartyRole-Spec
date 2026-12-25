#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "ca7e683c80b1c7d4352dbe78e5a241c2b175b676"
PKG = "registro-investigacion/replicacion/fase-1-roles/e05-post325-recibo-y-segunda-lectura-20261225"
TARGET = "W137437123"
TARGET_SOURCE = "SRC-0267"
TARGET_DOI = ""
NEW_SELECTION = "W2903799494"
NEW_SOURCE = "SRC-0270"
PAIR_FIELDS = [
    "citant_openalex_id", "citant_doi", "citant_titulo", "citant_anio",
    "cited_openalex_id", "citant_autores",
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def rows(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))


def base_file(repo: Path, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{path}"])


def expected_pairs(payload: dict) -> list[dict[str, str]]:
    result = []
    for work in payload.get("results", []):
        result.append({
            "citant_openalex_id": (work.get("id") or "").rsplit("/", 1)[-1],
            "citant_doi": work.get("doi") or "",
            "citant_titulo": work.get("title") or "",
            "citant_anio": str(work.get("publication_year") or ""),
            "cited_openalex_id": TARGET,
            "citant_autores": "; ".join(
                a.get("author", {}).get("display_name", "")
                for a in work.get("authorships", [])
            ),
        })
    return result


def validate(repo: Path, edge_override=None, manifest_override=None, decision_override=None, pilot_override=None, source_override=None) -> list[str]:
    errors: list[str] = []
    pkg = repo / PKG
    try:
        base_pilot = base_file(repo, "registro-investigacion/piloto.csv")
        base_sources = base_file(repo, "02-bibliografia/fuentes.csv")
        pilot_bytes = (repo / "registro-investigacion/piloto.csv").read_bytes()
        source_bytes = (repo / "02-bibliografia/fuentes.csv").read_bytes()
        base_pilot_rows = rows(base_pilot)
        base_source_rows = rows(base_sources)
        pilot_rows = rows(pilot_bytes) if pilot_override is None else pilot_override
        source_rows = rows(source_bytes) if source_override is None else source_override
    except (OSError, subprocess.CalledProcessError, UnicodeDecodeError) as exc:
        return [f"no se pudieron leer los instrumentos/base: {type(exc).__name__}"]

    if len(base_pilot_rows) != 665 or len(base_source_rows) != 254:
        errors.append("base congelada: conteos distintos de 665 piloto/254 fuentes")
    if not pilot_bytes.startswith(base_pilot):
        errors.append("piloto: prefijo de main no preservado byte por byte")
    if not source_bytes.startswith(base_sources):
        errors.append("fuentes: prefijo de main no preservado byte por byte")
    if len(pilot_rows) != 666 or len(source_rows) != 255:
        errors.append("candidato: conteos distintos de 666 piloto/255 fuentes")

    base_pilot_by = {r.get("id", ""): r for r in base_pilot_rows}
    base_source_by = {r.get("id", ""): r for r in base_source_rows}
    candidate_pilot_by = {r.get("id", ""): r for r in pilot_rows}
    candidate_source_by = {r.get("id", ""): r for r in source_rows}
    if len(candidate_pilot_by) != len(pilot_rows):
        errors.append("piloto: hay identidades duplicadas")
    if len(candidate_source_by) != len(source_rows):
        errors.append("fuentes: hay identificadores duplicados")
    candidate_dois = [r.get("doi", "").strip().lower().rstrip("/") for r in source_rows if r.get("doi", "").strip()]
    if len(candidate_dois) != len(set(candidate_dois)):
        errors.append("fuentes: hay DOI duplicados")
    if TARGET not in base_pilot_by or base_pilot_by[TARGET].get("etapa2") != "I":
        errors.append("base: W137437123 no es una I integrada")
    if TARGET_SOURCE not in base_source_by or base_source_by[TARGET_SOURCE].get("doi", "") != TARGET_DOI:
        errors.append("base: SRC-0267/DOI de W137437123 no coincide")
    if NEW_SELECTION in base_pilot_by or NEW_SOURCE in base_source_by:
        errors.append("base: el nuevo registro W290/SRC-0270 ya existe")

    historical_path = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
    try:
        historical = [r for r in rows(base_file(repo, historical_path)) if r.get("identidad") == "SRC-S-0095"]
    except (OSError, subprocess.CalledProcessError, UnicodeDecodeError):
        historical = []
    if (len(historical) != 1 or historical[0].get("categoria_documental") != "OTRAS"
            or historical[0].get("estado_cientifico_en_main") != "SIN_FILA_DEFINITIVA"
            or historical[0].get("decision_origen_inventario") != "P"):
        errors.append("saldo congelado: SRC-S-0095 no está como OTRAS sin dictamen formal único")

    added = candidate_pilot_by.get(NEW_SELECTION, {})
    if (added.get("etapa1"), added.get("etapa2"), added.get("pendiente"), added.get("duplicado_de")) != ("P", "I", "", ""):
        errors.append("piloto: la nueva fila W290 no conserva P de etapa 1 e I de etapa 2")
    if added.get("fecha") != "2026-12-25" or "SRC-S-0095" not in added.get("motivo", ""):
        errors.append("piloto: fecha o vínculo con la identidad histórica distintos")
    source = candidate_source_by.get(NEW_SOURCE, {})
    expected_source = {
        "authors": "Rosalind A. Napleton-King",
        "year": "2018",
        "doi": "10.22024/UniKent/01.02.69133",
        "status": "Incluida etapa 2",
    }
    for key, value in expected_source.items():
        if source.get(key, "") != value:
            errors.append(f"catálogo: {key} distinto para SRC-0270")
    if any(r.get("doi", "").lower().rstrip("/") == "10.22024/unikent/01.02.69133" for r in base_source_rows):
        errors.append("base: el DOI de SRC-0270 ya está asignado a otra fuente")
    if "CC BY-NC-ND" not in source.get("access_level", "") or "no redistrib" not in source.get("access_level", "").lower():
        errors.append("catálogo: licencia/límite de redistribución no consta")
    if "UNSPECIFIED" not in source.get("access_level", ""):
        errors.append("catálogo: límite de versión de la copia no consta")
    if "W2903799494" not in source.get("notes", "") or "SRC-S-0095" not in source.get("notes", ""):
        errors.append("catálogo: enlace de identidad histórica no consta")
    if "UNSPECIFIED" not in source.get("access_level", "") or "expurgada" not in source.get("access_level", "").lower():
        errors.append("catálogo: versión declarada y condición expurgada no constan")
    bib = (repo / "02-bibliografia/referencias.bib").read_text(encoding="utf-8")
    if "@phdthesis{SRC0270" not in bib or "10.22024/UniKent/01.02.69133" not in bib:
        errors.append("referencias.bib: ficha SRC0270 no encontrada")
    try:
        public_note = (repo / "02-bibliografia/SRC-0270.md").read_text(encoding="utf-8")
        if "UNSPECIFIED" not in public_note or "CC BY-NC-ND" not in public_note or "§2.4.2.3" not in public_note:
            errors.append("SRC-0270.md: faltan versión, derechos o localizador")
    except OSError:
        errors.append("falta 02-bibliografia/SRC-0270.md")
    decision = rows((pkg / "decisiones.csv").read_bytes()) if decision_override is None else decision_override
    if len(decision) != 1:
        errors.append("decisiones: debe existir exactamente una fila para W290")
    elif (decision[0].get("identidad"), decision[0].get("fuente"), decision[0].get("doi"), decision[0].get("titulo"), decision[0].get("autora"), decision[0].get("anio"), decision[0].get("decision_candidata")) != (NEW_SELECTION, NEW_SOURCE, "10.22024/UniKent/01.02.69133", "Empowering Conservation Partnerships: Understanding the Human-Related Dimensions of Collaboration in Conservation, Using Threatened Felids as a Model", "Rosalind A. Napleton-King", "2018", "I parcial"):
        errors.append("decisiones: identidad/fuente/categoría distinta para W290")
    elif "§1.2.1.1" in decision[0].get("localizadores", ""):
        errors.append("decisiones: incluye una sección no verificada para la p. 15")

    try:
        ledger = json.loads((pkg / "ledger.json").read_text(encoding="utf-8"))
        manifest = json.loads((pkg / "manifest.json").read_text(encoding="utf-8")) if manifest_override is None else manifest_override
        edges = rows((pkg / "pares-entrantes.csv").read_bytes()) if edge_override is None else edge_override
        raw = (pkg / "raw/W137437123-p001.json").read_bytes()
        payload = json.loads(raw)
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        return errors + [f"expediente de recibo incompleto o inválido: {type(exc).__name__}"]
    pages = ledger.get("pages", [])
    if len(pages) != 1 or pages[0].get("seed_id") != TARGET:
        errors.append("ledger: el conjunto de consultas no es exactamente W137437123")
        page = {}
    else:
        page = pages[0]
    expected_filter = f"cites:{TARGET},to_publication_date:2026-12-12"
    if (page.get("filter"), page.get("per_page"), page.get("cursor"), page.get("http_status"), page.get("has_more"), page.get("next_cursor"), page.get("auth")) != (expected_filter, 100, "*", 200, False, None, "none (public unauthenticated)"):
        errors.append("ledger: filtro, límite, cursor, HTTP o autenticación distintos")
    if page.get("raw_file") != "W137437123-p001.json":
        errors.append("ledger: nombre del JSON bruto distinto")
    if page.get("response_bytes") != len(raw) or page.get("response_sha256") != sha(raw):
        errors.append("ledger: bytes/SHA no coinciden con la respuesta bruta")
    results = payload.get("results", [])
    if payload.get("meta", {}).get("count") != 24 or page.get("declared_total") != 24 or page.get("returned_rows") != 24 or len(results) != 24:
        errors.append("recibo: el terminal declarado y recibido no es 24/24")
    if manifest.get("base_main") != BASE or manifest.get("query") != page:
        errors.append("manifiesto: base o consulta no coincide con el ledger")
    if manifest.get("receipt_target") != {"openalex_id": TARGET, "doi": TARGET_DOI, "source_id": TARGET_SOURCE, "pilot_status_in_base": "I"}:
        errors.append("manifiesto: identidad/DOI/fuente destino distintos")
    if manifest.get("selection_candidate", {}).get("identity") != NEW_SELECTION or manifest.get("selection_candidate", {}).get("candidate_decision") != "I parcial":
        errors.append("manifiesto: identidad/categoría de la segunda lectura distinta")
    if manifest.get("coverage_before_candidate") != {"confirmed": 156, "denominator": 161, "pending": ["ECGI", "SRC-S-0285", "SRC-S-0316", "SRC-S-0332", TARGET]}:
        errors.append("manifiesto: cobertura previa distinta")
    if manifest.get("coverage_after_candidate") != {"confirmed": 157, "denominator": 162, "pending": ["ECGI", "SRC-S-0285", "SRC-S-0316", "SRC-S-0332", NEW_SELECTION]}:
        errors.append("manifiesto: cobertura candidata distinta")
    expected_counts = {"pilot_rows": 666, "sources_rows": 255, "included_stage2": 162, "historical_decisions": 613, "historical_denominator": 2346, "historical_pending": 1733, "otras_pending": 161}
    if manifest.get("selection_counts_after_candidate") != expected_counts:
        errors.append("manifiesto: conteos candidatos de selección distintos")

    expected = expected_pairs(payload)
    pair_key = lambda r: (r.get("citant_openalex_id", ""), r.get("cited_openalex_id", ""))
    actual_map = {pair_key(r): r for r in edges}
    expected_map = {pair_key(r): r for r in expected}
    if len(edges) != 24 or len(actual_map) != len(edges):
        errors.append("pares: se esperaban 24 claves dirigidas únicas")
    if set(actual_map) != set(expected_map):
        errors.append("pares: conjunto exacto origen/destino no coincide con JSON")
    else:
        for key, expected_row in expected_map.items():
            if any(actual_map[key].get(field, "") != expected_row.get(field, "") for field in PAIR_FIELDS):
                errors.append(f"pares: metadatos distintos para {key[0]}->{key[1]}")
    if len({r.get("citant_openalex_id") for r in expected}) != 24:
        errors.append("pares: no son 24 IDs citantes distintos")
    summary = manifest.get("results", {})
    if summary.get("terminal_receipts_added") != 1 or summary.get("citation_pairs") != 24 or summary.get("unique_citing_ids") != 24 or summary.get("counts_by_target") != {TARGET: 24}:
        errors.append("manifiesto: conteos del recibo distintos")

    for name in ("README.md", "decisiones.csv", "construir.py", "verificar.py", "ledger.json", "manifest.json", "pares-entrantes.csv", "raw/W137437123-p001.json"):
        if not (pkg / name).is_file():
            errors.append(f"falta archivo del paquete: {name}")
    sums = pkg / "SHA256SUMS"
    try:
        declared = {}
        for line in sums.read_text(encoding="utf-8").splitlines():
            digest, name = line.split("  ", 1)
            declared[name] = digest
        actual = {p.relative_to(pkg).as_posix() for p in pkg.rglob("*") if p.is_file() and p != sums}
        if set(declared) != actual:
            errors.append("SHA256SUMS: conjunto de archivos distinto")
        for name, digest in declared.items():
            if not (pkg / name).is_file() or sha((pkg / name).read_bytes()) != digest:
                errors.append(f"SHA256SUMS: huella distinta para {name}")
    except (OSError, ValueError):
        errors.append("SHA256SUMS: formato o lectura inválidos")
    changed = subprocess.check_output(["git", "-C", str(repo), "diff", "--name-only", BASE]).decode().splitlines()
    untracked = subprocess.check_output(["git", "-C", str(repo), "ls-files", "--others", "--exclude-standard"]).decode().splitlines()
    if any(path.lower().endswith(".pdf") for path in changed + untracked):
        errors.append("cambios: se intenta publicar un PDF")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    repo = args.repo.resolve()
    errors = validate(repo)
    if errors:
        print("FALLÓ:\n" + "\n".join("- " + error for error in errors))
        return 1
    print("OK: 1 recibo terminal; 24 pares dirigidos; decisión candidata W2903799494 trazable")
    if not args.self_test:
        return 0
    pkg = Path(__file__).resolve().parent
    edges = rows((pkg / "pares-entrantes.csv").read_bytes())
    manifest = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
    decisions = rows((pkg / "decisiones.csv").read_bytes())
    negatives = []
    bad = [dict(r) for r in edges]; bad[0]["cited_openalex_id"] = "W0000000000"; negatives.append(("destino sustituido", {"edge_override": bad}))
    bad = [dict(r) for r in edges]; bad[0]["citant_openalex_id"] = "W0000000000"; negatives.append(("origen sustituido", {"edge_override": bad}))
    negatives.append(("par omitido", {"edge_override": edges[1:]}))
    negatives.append(("par duplicado", {"edge_override": edges + [dict(edges[0])]}))
    bad = [dict(r) for r in edges]; bad[0]["citant_doi"] = "10.0000/alterado"; negatives.append(("DOI cambiado", {"edge_override": bad}))
    bad_manifest = dict(manifest); bad_manifest["coverage_after_candidate"] = {"confirmed": 157, "denominator": 161, "pending": []}; negatives.append(("denominador alterado", {"manifest_override": bad_manifest}))
    bad_decision = [dict(r) for r in decisions]; bad_decision[0]["decision_candidata"] = "E2"; negatives.append(("categoría cambiada", {"decision_override": bad_decision}))
    pilot_path = Path(__file__).resolve().parents[4] / "registro-investigacion/piloto.csv"
    bad_pilot = rows(pilot_path.read_bytes()); bad_pilot[-1]["id"] = "W0000000000"
    negatives.append(("identidad de piloto sustituida", {"pilot_override": bad_pilot}))
    negatives.append(("fila nueva de piloto omitida", {"pilot_override": rows(pilot_path.read_bytes())[:-1]}))
    source_path = Path(__file__).resolve().parents[4] / "02-bibliografia/fuentes.csv"
    bad_source = rows(source_path.read_bytes()); bad_source[-1]["doi"] = "10.0000/alterado"
    negatives.append(("DOI de catálogo sustituido", {"source_override": bad_source}))
    negatives.append(("fuente nueva omitida", {"source_override": rows(source_path.read_bytes())[:-1]}))
    for label, overrides in negatives:
        if not validate(repo, **overrides):
            print(f"FALLÓ: control negativo aceptado: {label}")
            return 1
    print(f"OK: {len(negatives)} controles negativos rechazaron destino, origen, omisión, duplicación, DOI, denominador, categoría e identidades piloto/catálogo")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
