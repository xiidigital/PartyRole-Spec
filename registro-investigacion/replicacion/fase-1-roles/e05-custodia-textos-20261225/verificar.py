#!/usr/bin/env python3
"""Verificación reproducible de decisiones, identidades, maestros y negativos offline."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import subprocess
import tempfile
from pathlib import Path

import construir


def fail(message: str) -> None:
    raise ValueError(message)


def norm_doi(value: str) -> str:
    value = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value.strip(), flags=re.I)
    return value.lower()


def check_rows(decisions, pilot_delta, source_delta) -> None:
    keys = [row["identidad_historica"] for row in decisions]
    if len(keys) != 7 or len(set(keys)) != 7 or set(keys) != set(construir.DECISIONS):
        fail("decisiones.csv no contiene exactamente las siete identidades históricas")
    by_key = {row["identidad_historica"]: row for row in decisions}
    for key, row in by_key.items():
        outcome, source_id, doi = construir.DECISIONS[key]
        required = ("doi", "titulo", "version_y_acceso", "localizadores", "evidencia_y_alcance", "limite", "referencia")
        if row["decision_etapa1"] != "P" or row["decision_etapa2"] != outcome:
            fail(f"etapa o decisión no autorizada para {key}")
        if not all(row[field].strip() for field in required):
            fail(f"metadatos o evidencia incompletos para {key}")
        if norm_doi(row["doi"]) != norm_doi(doi) or row["source_id"] != source_id:
            fail(f"DOI o fuente no corresponde a la identidad exacta {key}")
        if row["openalex_id"] != construir.OPENALEX[key]:
            fail(f"ID OpenAlex sustituido o inferido para {key}")
    if {row["id"] for row in pilot_delta} != set(construir.DECISIONS) or len(pilot_delta) != 7:
        fail("delta piloto no contiene exactamente las siete claves decididas")
    pilot_by_id = {row["id"]: row for row in pilot_delta}
    if len(pilot_by_id) != 7:
        fail("identidad duplicada en el delta del piloto")
    decision_by_key = {row["identidad_historica"]: row["decision_etapa2"] for row in decisions}
    for key, row in pilot_by_id.items():
        if row["etapa1"] != "P" or row["etapa2"] != decision_by_key[key] or row["duplicado_de"]:
            fail(f"categoría de piloto, etapa 1 o relación D incorrecta para {key}")
        if not row["motivo"] or not row["motivo_etapa2"]:
            fail(f"motivo vacío para {key}")
    expected_source_ids = {value[1] for value in construir.DECISIONS.values()}
    source_ids = [row["id"] for row in source_delta]
    if len(source_ids) != 7 or set(source_ids) != expected_source_ids or len(set(source_ids)) != 7:
        fail("delta de fuentes no contiene exactamente las siete fuentes nuevas")
    by_source = {row["id"]: row for row in source_delta}
    for key, row in by_key.items():
        outcome, source_id, doi = construir.DECISIONS[key]
        source = by_source[source_id]
        expected_status = "Incluida etapa 2" if outcome == "I" else "Excluida etapa 2 (E2)"
        if norm_doi(source["doi"]) != norm_doi(doi) or source["status"] != expected_status:
            fail(f"DOI o estado de fuente incorrecto para {key}")
        if key not in source["notes"] or not source["access_level"].strip() or not source["url"].strip():
            fail(f"trazabilidad o límite de derechos incompleto para {key}")
    for source_id, license_id in {
        "SRC-0283": "CC BY-NC-ND 4.0",
        "SRC-0286": "CC BY-NC 4.0",
    }.items():
        source = by_source[source_id]
        if license_id not in source["access_level"] or "no redistrib" not in source["access_level"].lower():
            fail(f"límite conservador de redistribución ausente para {source_id}")


def check_preflight(repo: Path, preflight: list[dict[str, str]]) -> None:
    expected = {
        "W2040003745": ("NO_ASIGNABLE", "", ""),
        "W3111298435": ("ASIGNABLE_SIN_MATRIZ", "W3111298435", "10.17559/TV-20161221220842"),
        "SRC-S-0198": ("MATRIZ", "", "10.4018/jismd.2010040101"),
        "SRC-S-0196": ("OTRAS", "", "10.1007/978-3-319-13704-9_18"),
        "SRC-S-0246": ("OTRAS", "W4406978847", ""),
        "SRC-S-0879": ("MATRIZ", "", "10.5120/168-294"),
        "SRC-S-0799": ("MATRIZ", "W7167065144", "10.48550/arxiv.2607.00006"),
        "W4381888725": ("A", "W4381888725", "10.1093/oso/9780197574799.001.0001"),
    }
    keys = [row["identidad"] for row in preflight]
    if len(keys) != len(expected) or len(set(keys)) != len(keys) or set(keys) != set(expected):
        fail("preflight no contiene exactamente las siete claves nuevas y el control Witt")
    base_pilot = construir.git_bytes(repo, f"{construir.BASE}:{construir.PILOT}")
    base_catalog = construir.git_bytes(repo, f"{construir.BASE}:{construir.CATALOG}")
    pilot_rows = list(csv.DictReader(io.StringIO(base_pilot.decode("utf-8-sig"))))
    pilot_ids = {row["id"] for row in pilot_rows}
    catalog_rows = list(csv.DictReader(io.StringIO(base_catalog.decode("utf-8-sig"))))
    catalog_dois = {norm_doi(row.get("doi", "")) for row in catalog_rows if row.get("doi")}
    saldo_rows = construir.read_rows(repo / construir.SALDO)
    saldo = {row["identidad"]: row for row in saldo_rows}
    by_key = {row["identidad"]: row for row in preflight}
    for key, (category, alias, doi) in expected.items():
        row = by_key[key]
        if (row["categoria_saldo"], row["alias_w"], norm_doi(row["doi"])) != (category, alias, norm_doi(doi)):
            fail(f"categoría, alias o DOI de preflight incorrecto para {key}")
        if row["estado_saldo"] != saldo[key]["decision_origen_inventario"]:
            fail(f"estado de saldo incorrecto en preflight para {key}")
        if row["clave_piloto_base"] != ("EXISTE" if key in pilot_ids else "SIN_FILA"):
            fail(f"presencia de clave piloto incorrecta para {key}")
        if alias and row["alias_en_piloto_base"] != ("EXISTE" if alias in pilot_ids else "SIN_FILA"):
            fail(f"presencia de alias W incorrecta para {key}")
        if doi and row["doi_en_catalogo_base"] != ("EXISTE" if norm_doi(doi) in catalog_dois else "SIN_FILA"):
            fail(f"presencia de DOI incorrecta en catálogo para {key}")
        if not all(row[field].strip() for field in ("custodia_en_checkout", "disposicion")):
            fail(f"custodia o disposición de preflight incompleta para {key}")
    for key in set(expected) - {"W4381888725"}:
        if key in pilot_ids or (expected[key][1] and expected[key][1] in pilot_ids):
            fail(f"clave o alias de candidato ya existe en piloto base: {key}")
    witt = next(row for row in pilot_rows if row["id"] == "W4381888725")
    disposition = by_key["W4381888725"]["disposicion"].lower()
    if witt["etapa1"] != "P" or witt["etapa2"] != "A" or "fila histórica" not in disposition or "duplicado" not in disposition:
        fail("control Witt debe conservar la fila P/A existente sin alta duplicada")
    if set(expected) & set(construir.DECISIONS) != {"W3111298435", "SRC-S-0198"}:
        fail("solo W311 y SRC-S-0198, con preflight correcto, pueden formar parte de este delta")


def check_summary_texts(repo: Path, root_readme: str | None = None, issue_index: str | None = None) -> None:
    root_readme = root_readme if root_readme is not None else (repo / "README.md").read_text(encoding="utf-8")
    issue_index = issue_index if issue_index is not None else (repo / "incidencias/indice.md").read_text(encoding="utf-8")
    root_expected = (
        "**Propuesta E-05 de siete decisiones:**",
        "seis I parciales y una E2 de etapa 2; las siete conservan P en etapa 1",
        "el piloto tendrá 708 filas, 273 fuentes, 178 I y 16 E2",
        "655/2.346 decisiones definitivas y 1.691 pendientes",
    )
    index_expected = (
        "### E-05 · siete decisiones y una reserva de paginación · 25-12-2026",
        "propone siete decisiones de etapa 2: seis I parciales y una E2; las siete conservan P en etapa 1",
        "655/2.346 definitivas y 1.691 pendientes",
        "SRC-S-0234 permanece P fuera del delta",
    )
    if any(piece not in root_readme for piece in root_expected):
        fail("README.md no concilia el resumen E-05 con las siete decisiones vigentes")
    if any(piece not in issue_index for piece in index_expected):
        fail("incidencias/indice.md no concilia el resumen E-05 con las siete decisiones y la reserva P")


def verify_payload(repo: Path, pilot_bytes: bytes, catalog_bytes: bytes, bib_bytes: bytes,
                   decisions=None, pilot_delta=None, source_delta=None, preflight=None, reservations=None,
                   root_readme=None, issue_index=None) -> None:
    values = construir.expected(repo)
    base_pilot, base_catalog, base_bib, candidate_pilot, candidate_catalog, candidate_bib = values[:6]
    decisions = decisions if decisions is not None else construir.read_rows(construir.PACKAGE / "decisiones.csv")
    pilot_delta = pilot_delta if pilot_delta is not None else values[6]
    source_delta = source_delta if source_delta is not None else values[7]
    check_summary_texts(repo, root_readme, issue_index)
    check_rows(decisions, pilot_delta, source_delta)
    reservations = reservations if reservations is not None else construir.read_rows(construir.PACKAGE / "reservas.csv")
    if len(reservations) != 1:
        fail("reservas.csv debe conservar una única fila P por paginación no conciliada")
    reserve = reservations[0]
    if (reserve["identidad_historica"], reserve["doi"], reserve["estado"], reserve["decision_propuesta_retirada"]) != (
        "SRC-S-0234", "10.5565/rev/papers/v34n0.1560", "P", "I/E2 no se formalizan"
    ):
        fail("la reserva SRC-S-0234 debe conservar P y retirar propuestas no verificables")
    if "45–62" not in reserve["evidencia_de_version"] or "página impresa final visible es 61" not in reserve["evidencia_de_version"]:
        fail("la reserva SRC-S-0234 debe documentar exactamente la discrepancia de paginación")
    if any(row["identidad_historica"] == "SRC-S-0234" for row in decisions) or any(row["id"] == "SRC-S-0234" for row in pilot_delta):
        fail("la identidad con paginación no conciliada no debe entrar en el delta formal")
    if any(row["id"] == "SRC-0285" for row in source_delta):
        fail("la fuente reservada SRC-S-0234 no debe añadirse al catálogo")
    preflight = preflight if preflight is not None else construir.read_rows(construir.PREFLIGHT)
    check_preflight(repo, preflight)
    for label, actual, base, expected in [
        ("piloto", pilot_bytes, base_pilot, candidate_pilot),
        ("fuentes", catalog_bytes, base_catalog, candidate_catalog),
        ("referencias", bib_bytes, base_bib, candidate_bib),
    ]:
        if actual != expected:
            if not actual.startswith(base):
                fail(f"prefijo histórico de {label} alterado o truncado")
            fail(f"{label}: delta ausente, sustituido o sufijo truncado")
    pilot = construir.read_rows(repo / construir.PILOT)
    catalog = construir.read_rows(repo / construir.CATALOG)
    if len(pilot) != 708 or len(catalog) != 273:
        fail("conteos de candidato no son 708 filas de piloto y 273 fuentes")
    if sum(row["etapa2"] == "I" for row in pilot) != 178 or sum(row["etapa2"] == "E2" for row in pilot) != 16:
        fail("conteos de I/E2 no corresponden a seis I y una E2 nueva")
    old_ids = {row["id"] for row in csv.DictReader(io.StringIO(base_pilot.decode("utf-8-sig")))}
    if old_ids & set(construir.DECISIONS):
        fail("una identidad propuesta ya existe en el prefijo histórico")
    base_catalog_rows = list(csv.DictReader(base_catalog.decode("utf-8-sig").splitlines()))
    base_dois = {norm_doi(row["doi"]) for row in base_catalog_rows if row.get("doi")}
    delta_dois = [norm_doi(row["doi"]) for row in source_delta]
    if len(delta_dois) != len(set(delta_dois)) or base_dois & set(delta_dois):
        fail("DOI repetido en el delta o ya presente en el catálogo histórico")
    saldo_rows = construir.read_rows(repo / construir.SALDO)
    saldo = {row["identidad"]: row for row in saldo_rows}
    if set(saldo) & set(construir.DECISIONS) != set(construir.DECISIONS):
        fail("el saldo histórico no contiene las siete identidades exactas del lote")
    for key, expected_state in construir.EXPECTED_SALDO.items():
        row = saldo[key]
        if row["estado_cientifico_en_main"] != "SIN_FILA_DEFINITIVA" or row["decision_origen_inventario"] != expected_state:
            fail(f"el estado histórico del saldo cambió para {key}")
    bibliography = (construir.PACKAGE / "referencias_delta.bib").read_text(encoding="utf-8")
    bib_keys = set(re.findall(r"@\w+\s*\{([^,]+),", bibliography))
    if bib_keys != construir.BIB_ENTRIES:
        fail("referencias_delta.bib no tiene exactamente las siete claves SRC esperadas")
    package_files = [p for p in construir.PACKAGE.rglob("*") if p.is_file()]
    if any(p.suffix.lower() in {".pdf", ".zip"} for p in package_files):
        fail("el paquete público contiene un PDF o ZIP")
    diff_names = subprocess.check_output(["git", "-C", str(repo), "diff", "--name-only", construir.BASE], text=True).splitlines()
    if any(name.startswith("ref/priv/") or Path(name).suffix.lower() in {".pdf", ".zip"} for name in diff_names):
        fail("el diff público contiene material privado o binario")


def reject(label: str, expected_text: str, **kwargs) -> int:
    repo = construir.root()
    pilot = (repo / construir.PILOT).read_bytes()
    catalog = (repo / construir.CATALOG).read_bytes()
    bib = (repo / construir.BIB).read_bytes()
    try:
        verify_payload(repo, pilot, catalog, bib, **kwargs)
    except (ValueError, KeyError, IndexError) as exc:
        if expected_text not in str(exc):
            fail(f"negativo {label} falló por motivo inesperado: {exc}")
        return 1
    fail(f"negativo no rechazado: {label}")


def width_negatives() -> int:
    cases = [
        ("extra", "id,titulo\nSRC-1,Título,celda extra\n", "3 celdas para 2 columnas"),
        ("missing", "id,titulo,doi\nSRC-1,Título\n", "2 celdas para 3 columnas"),
    ]
    with tempfile.TemporaryDirectory(prefix="e05-custodia-csv-") as temp:
        for name, text, expected in cases:
            path = Path(temp) / f"{name}.csv"
            path.write_text(text, encoding="utf-8", newline="")
            try:
                construir.read_rows(path)
            except ValueError as exc:
                if expected not in str(exc):
                    fail(f"ancho CSV {name}: mensaje inesperado {exc}")
            else:
                fail(f"ancho CSV {name}: no se rechazó")
    return len(cases)


def verify_manifest() -> None:
    repo = construir.root()
    package = construir.PACKAGE
    manifest = json.loads((package / "manifest.json").read_text(encoding="utf-8"))
    values = construir.expected(repo)
    base_pilot, base_catalog, base_bib, candidate_pilot, candidate_catalog, candidate_bib = values[:6]
    expected = {
        "schema": "e05-custodia-textos-7-v2",
        "base_commit": construir.BASE,
        "base_pilot_rows": 701,
        "candidate_pilot_rows": 708,
        "base_source_rows": 266,
        "candidate_source_rows": 273,
        "candidate_bib_entries_added": 7,
        "base_stage2_i": 172,
        "candidate_stage2_i": 178,
        "base_stage2_e2": 15,
        "candidate_stage2_e2": 16,
        "candidate_historical_definitive": 655,
        "candidate_historical_pending": 1691,
        "pending_reservations": ["SRC-S-0234"],
        "pilot_additions": [row["id"] for row in values[6]],
        "source_additions": [row["id"] for row in values[7]],
        "base_pilot_sha256": construir.sha(base_pilot),
        "candidate_pilot_sha256": construir.sha(candidate_pilot),
        "base_source_sha256": construir.sha(base_catalog),
        "candidate_source_sha256": construir.sha(candidate_catalog),
        "base_bib_sha256": construir.sha(base_bib),
        "candidate_bib_sha256": construir.sha(candidate_bib),
        "saldo_sha256": construir.sha((repo / construir.SALDO).read_bytes()),
        "decisiones_sha256": construir.sha((package / "decisiones.csv").read_bytes()),
        "preflight_sha256": construir.sha(construir.PREFLIGHT.read_bytes()),
    }
    for key, value in expected.items():
        if manifest.get(key) != value:
            fail(f"manifest desactualizado: {key}")
    for path, digest in manifest["public_artifact_sha256"].items():
        if construir.sha((repo / path).read_bytes()) != digest:
            fail(f"manifest no coincide con documento público {path}")
    sums = {}
    for line in (package / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, path = line.split("  ", 1)
        sums[path] = digest
    if set(sums) != set(construir.SUM_PATHS):
        fail("SHA256SUMS no contiene el conjunto exacto de archivos")
    for path, digest in sums.items():
        if construir.sha((repo / path).read_bytes()) != digest:
            fail(f"SHA256SUMS no coincide: {path}")


def main() -> None:
    repo = construir.root()
    pilot = (repo / construir.PILOT).read_bytes()
    catalog = (repo / construir.CATALOG).read_bytes()
    bib = (repo / construir.BIB).read_bytes()
    decisions = construir.read_rows(construir.PACKAGE / "decisiones.csv")
    pilot_delta = construir.read_rows(construir.PACKAGE / "piloto_delta.csv")
    source_delta = construir.read_rows(construir.PACKAGE / "fuentes_delta.csv")
    verify_payload(repo, pilot, catalog, bib)

    negatives = width_negatives()
    stale_root = (construir.root() / "README.md").read_text(encoding="utf-8").replace(
        "655/2.346 decisiones definitivas y 1.691 pendientes",
        "656/2.346 decisiones definitivas y 1.690 pendientes",
    )
    negatives += reject("saldo raíz desactualizado", "README.md no concilia", root_readme=stale_root)
    stale_index = (construir.root() / "incidencias/indice.md").read_text(encoding="utf-8").replace(
        "siete decisiones de etapa 2: seis I parciales y una E2; las siete conservan P en etapa 1",
        "ocho identidades mantienen P en etapa 1",
    )
    negatives += reject("resumen maestro desactualizado", "incidencias/indice.md no concilia", issue_index=stale_index)
    negatives += reject("omisión de decisión", "exactamente las siete identidades", decisions=decisions[:-1])
    negatives += reject("duplicación de decisión", "exactamente las siete identidades", decisions=decisions + [dict(decisions[0])])
    changed = [dict(row) for row in pilot_delta]; changed[0]["id"] = "W0000000000"
    negatives += reject("sustitución de identidad piloto", "exactamente las siete claves", pilot_delta=changed)
    changed = [dict(row) for row in decisions]; changed[0]["doi"] = "10.0000/doi-sustituido"
    negatives += reject("sustitución de DOI", "DOI o fuente no corresponde", decisions=changed)
    changed = [dict(row) for row in pilot_delta]; changed[0]["etapa2"] = "E2" if changed[0]["etapa2"] == "I" else "I"
    negatives += reject("sustitución de categoría", "categoría de piloto", pilot_delta=changed)
    changed = [dict(row) for row in decisions]; changed[0]["decision_etapa1"] = "E1"
    negatives += reject("promoción de etapa 1", "etapa o decisión no autorizada", decisions=changed)
    changed = [dict(row) for row in decisions]; changed[0]["localizadores"] = ""
    negatives += reject("localizador eliminado", "metadatos o evidencia incompletos", decisions=changed)
    changed = [dict(row) for row in decisions]; changed[0]["source_id"] = "SRC-0287"
    negatives += reject("fuente sustituida", "DOI o fuente no corresponde", decisions=changed)
    changed = [dict(row) for row in decisions]; changed[0]["limite"] = ""
    negatives += reject("límite de alcance eliminado", "metadatos o evidencia incompletos", decisions=changed)
    changed_sources = [dict(row) for row in source_delta]; changed_sources[0]["access_level"] = ""
    negatives += reject("límite de derechos eliminado", "trazabilidad o límite de derechos", source_delta=changed_sources)
    changed_sources = [dict(row) for row in source_delta]; changed_sources[0]["doi"] = "10.0000/source-sustituida"
    negatives += reject("DOI de fuente sustituido", "DOI o estado de fuente", source_delta=changed_sources)
    changed_sources = [dict(row) for row in source_delta]; changed_sources.pop()
    negatives += reject("omisión de fuente", "siete fuentes nuevas", source_delta=changed_sources)
    changed_preflight = [dict(row) for row in construir.read_rows(construir.PREFLIGHT)]
    next(row for row in changed_preflight if row["identidad"] == "W3111298435")["alias_w"] = "W0000000000"
    negatives += reject("sustitución de alias W en preflight", "categoría, alias o DOI de preflight incorrecto", preflight=changed_preflight)
    changed_preflight = [dict(row) for row in construir.read_rows(construir.PREFLIGHT)]
    next(row for row in changed_preflight if row["identidad"] == "SRC-S-0198")["doi"] = "10.0000/edicion-sustituida"
    negatives += reject("DOI/edición sustituido en preflight", "categoría, alias o DOI de preflight incorrecto", preflight=changed_preflight)
    changed_preflight = [dict(row) for row in construir.read_rows(construir.PREFLIGHT)]
    changed_preflight = [row for row in changed_preflight if row["identidad"] != "W4381888725"]
    negatives += reject("omisión de control Witt P/A", "exactamente las siete claves nuevas y el control Witt", preflight=changed_preflight)
    changed_reservations = [dict(row) for row in construir.read_rows(construir.PACKAGE / "reservas.csv")]
    changed_reservations[0]["evidencia_de_version"] = "17 páginas físicas, encabezado 45–61, página impresa final 61"
    negatives += reject("sustitución de paginación reservada", "discrepancia de paginación", reservations=changed_reservations)
    prefix = bytearray(pilot); prefix[0] = (prefix[0] + 1) % 256
    try:
        verify_payload(repo, bytes(prefix), catalog, bib)
    except ValueError as exc:
        if "prefijo histórico" not in str(exc): fail(f"prefijo: motivo inesperado {exc}")
    else: fail("prefijo histórico alterado no fue rechazado")
    negatives += 1
    try:
        verify_payload(repo, pilot[:-1], catalog, bib)
    except ValueError as exc:
        if "sufijo truncado" not in str(exc): fail(f"sufijo: motivo inesperado {exc}")
    else: fail("sufijo truncado no fue rechazado")
    negatives += 1
    verify_manifest()
    print(f"OK: 7 identidades exactas (6 I parciales, 1 E2), una reserva P, 7 fuentes y 7 referencias; piloto 708, fuentes 273; históricos 655/2346, 1691 pendientes; {negatives} negativos offline; sin originales en diff.")


if __name__ == "__main__":
    main()
