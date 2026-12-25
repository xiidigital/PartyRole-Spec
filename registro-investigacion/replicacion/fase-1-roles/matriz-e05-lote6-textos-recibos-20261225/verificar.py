#!/usr/bin/env python3
"""Verifica el delta E-05 de seis identidades y cuatro recibos, sin red."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
from collections import Counter
from pathlib import Path

BASE = "34d274100923a55c950d495798acbdd084a29103"
IDS = {
    "W111219300": "10.1007/978-3-642-40972-1_30",
    "W1496126757": "10.1007/978-3-642-10203-5_9",
    "W1502679004": "10.1007/978-3-642-03973-7_22",
    "W1564001577": "10.1007/978-3-540-85029-8_12",
    "W1594773397": "10.1007/978-3-319-11245-9_14",
    "W1597487941": "10.1007/978-3-540-75254-7_20",
}
I_IDS = {"W111219300", "W1594773397"}
RECEIPTS = {
    "W4386998813": 3,
    "W4360845889": 15,
    "W4285794235": 16,
    "W2737869184": 1,
}
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
R6 = "registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/cribado-1467.csv"
R6_SHA256 = "bfe1e83be931f5c71b34f326eec6563b1476a131f28b79539f96297b50257362"
SALDO = "registro-investigacion/replicacion/fase-1-roles/saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv"
SALDO_SHA256 = "f8e07d42baf03ea5dd411b2dfba7fcb3ca44cf99dd1eed22183403386e423522"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read_csv_bytes(data: bytes) -> list[dict[str, str]]:
    import io

    return list(csv.DictReader(io.TextIOWrapper(io.BytesIO(data), encoding="utf-8-sig", newline="")))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def base_file(repo: Path, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{path}"])


def validate(repo: Path, decisions=None, pilot=None, sources=None, edges=None, ledger=None, manifest=None) -> list[str]:
    errors: list[str] = []
    pkg = Path(__file__).resolve().parent
    decisions = decisions if decisions is not None else read_csv(pkg / "decisiones.csv")
    pilot_bytes = (repo / PILOT).read_bytes()
    sources_bytes = (repo / SOURCES).read_bytes()
    pilot = pilot if pilot is not None else read_csv(repo / PILOT)
    sources = sources if sources is not None else read_csv(repo / SOURCES)
    edges = edges if edges is not None else read_csv(pkg / "recibos-entrantes-propios" / "pares-entrantes-4.csv")
    if ledger is None:
        ledger = json.loads((pkg / "recibos-entrantes-propios" / "ledger.json").read_text(encoding="utf-8"))["ledger"]

    ids = [r.get("id_openalex", "") for r in decisions]
    if len(ids) != len(set(ids)):
        errors.append("decisiones: hay IDs duplicados")
    if set(ids) != set(IDS):
        errors.append("decisiones: el conjunto de IDs no coincide con las seis claves congeladas")
    by_id = {r.get("id_openalex", ""): r for r in decisions}
    for wid, doi in IDS.items():
        row = by_id.get(wid)
        if not row:
            continue
        if row.get("doi", "").removeprefix("https://doi.org/").casefold() != doi.casefold():
            errors.append(f"decisiones: DOI incorrecto para {wid}")
        if row.get("estado_en_corte") != "P_PENDIENTE" or row.get("decision_etapa1") != "P":
            errors.append(f"decisiones: se alteró el estado de base de {wid}")
        expected = "I_PROPUESTA" if wid in I_IDS else "P"
        if row.get("decision_etapa2_propuesta") != expected:
            errors.append(f"decisiones: dictamen local incorrecto para {wid}")
        if wid in I_IDS and (not row.get("src_id_propuesto") or "segunda lectura independiente" not in row.get("mecanismo_y_razon", "").casefold()):
            errors.append(f"decisiones: falta SRC o segunda lectura para {wid}")
        if wid not in I_IDS and row.get("src_id_propuesto"):
            errors.append(f"decisiones: P no debe tener SRC propuesto ({wid})")

    # La fila de selección histórica debe ser exacta y no duplicada.
    # Use the immutable base commit so this verifier also works in the sparse
    # worktree used for the review; it does not depend on whether R6 is checked out.
    try:
        r6_bytes = base_file(repo, R6)
        saldo_bytes = base_file(repo, SALDO)
    except subprocess.CalledProcessError:
        return errors + ["no se pudo leer R6 o el saldo congelado desde la base"]
    if sha(r6_bytes) != R6_SHA256:
        errors.append("hash R6 congelado distinto al esperado")
    if sha(saldo_bytes) != SALDO_SHA256:
        errors.append("hash del saldo congelado distinto al esperado")
    r6_rows = read_csv_bytes(r6_bytes)
    r6_by_id: dict[str, list[dict[str, str]]] = {}
    for row in r6_rows:
        if row.get("id_openalex") in IDS:
            r6_by_id.setdefault(row["id_openalex"], []).append(row)
    for wid, doi in IDS.items():
        matches = r6_by_id.get(wid, [])
        if len(matches) != 1:
            errors.append(f"R6: se esperó una fila exacta para {wid}, se hallaron {len(matches)}")
            continue
        row = matches[0]
        if row.get("categoria_cruce") != "NUEVA_SIN_COINCIDENCIA_EXACTA" or row.get("decision_propuesta") != "P_PENDIENTE":
            errors.append(f"R6: cambió la categoría o propuesta base de {wid}")
        if row.get("doi", "").removeprefix("https://doi.org/").casefold() != doi.casefold():
            errors.append(f"R6: DOI no coincide para {wid}")
        for col in ("incluido_en_145_propuestas", "coincide_R1_R5", "coincide_piloto326", "coincide_907", "coincide_364", "coincide_E05_2241"):
            if row.get(col, "").casefold() != "no":
                errors.append(f"R6: {col} no es 'no' para {wid}")

    saldo = read_csv_bytes(saldo_bytes)
    matrix_ids = {r["identidad"] for r in saldo if r.get("categoria_documental") == "MATRIZ"}
    if len(matrix_ids) != 883:
        errors.append(f"saldo histórico: se esperaban 883 identidades MATRIZ previas a #320, hay {len(matrix_ids)}")
    if not set(IDS).issubset(matrix_ids):
        errors.append("saldo histórico: una o más claves no están en MATRIZ")
    if any(r.get("estado_cientifico_en_main") != "SIN_FILA_DEFINITIVA" for r in saldo if r.get("identidad") in IDS):
        errors.append("saldo histórico: cambió el estado pendiente de una identidad del bloque")

    # Preservación del prefijo exacto de main y suma del delta.
    try:
        base_pilot = base_file(repo, PILOT)
        base_sources = base_file(repo, SOURCES)
    except subprocess.CalledProcessError:
        return errors + ["no se pudo leer el commit base congelado"]
    if sha(base_pilot) != "a3470b3f8565826747e9276d94458e74e7e70a3e34ac208e43399baf5a15b890":
        errors.append("hash base piloto distinto al main congelado")
    if sha(base_sources) != "4f169d19ec5620c7d00bf84bece56caf9b348ab24100d1487fe103b0dc451e72":
        errors.append("hash base fuentes distinto al main congelado")
    if not pilot_bytes.startswith(base_pilot) or not sources_bytes.startswith(base_sources):
        errors.append("prefijo de piloto o fuentes no preservado byte por byte")
    if len(pilot) != 657 or len(sources) != 247:
        errors.append(f"conteos: piloto={len(pilot)}, fuentes={len(sources)}; se esperaban 657 y 247")
    pilot_ids = [r.get("id", "") for r in pilot]
    source_ids = [r.get("id", "") for r in sources]
    if len(pilot_ids) != len(set(pilot_ids)) or len(source_ids) != len(set(source_ids)):
        errors.append("piloto/fuentes: hay IDs duplicados")
    pilot_by_id = {r.get("id", ""): r for r in pilot}
    for wid in I_IDS:
        row = pilot_by_id.get(wid)
        if not row or row.get("etapa1") != "P" or row.get("etapa2") != "I":
            errors.append(f"piloto: falta la propuesta P→I de {wid}")
    counts = Counter((r.get("etapa2") or r.get("etapa1")) for r in pilot)
    expected_counts = {"I": 154, "E1": 473, "E2": 14, "D": 3, "A": 13}
    if {k: counts.get(k, 0) for k in expected_counts} != expected_counts:
        errors.append(f"piloto: conteos distintos; observados {dict(counts)}")

    source_by_id = {r.get("id", ""): r for r in sources}
    expected_sources = [
        ("W111219300", "SRC-0261", "10.1007/978-3-642-40972-1_30", "Interaction Patterns in a Multi-Agent Organisation to Support Shared Tasks", "Moser Silva Fagundes; Felipe Rech Meneguzzi; Renata La Rocca Vieira; Rafael Heitor Bordini", "2013", "https://www.meneguzzi.eu/felipe/pubs/context-interaction-2013.pdf"),
        ("W1594773397", "SRC-0262", "10.1007/978-3-319-11245-9_14", "Unifying and Generalizing Relations in Role-Based Data Modeling and Navigation", "Daco C. Harkes; Eelco Visser", "2014", "https://repository.tudelft.nl/file/File_f8b5c75c-5328-4177-9934-0d687ead51b2"),
    ]
    for wid, src, doi, title, authors, year, url in expected_sources:
        row = source_by_id.get(src)
        if not row or any((row.get("doi", "").casefold() != doi.casefold(), row.get("title") != title, row.get("authors") != authors, row.get("year") != year, row.get("url") != url, row.get("status") != "Propuesta de inclusión, etapa 2")):
            errors.append(f"fuentes: falta identidad/DOI/título exactos para {src}")
        if not any(r.get("id") == wid for r in pilot):
            errors.append(f"fuentes: {wid} no está vinculado en el piloto")

    # El manifiesto identifica el corte, las seis claves y los recibos exactos.
    try:
        if manifest is None:
            manifest = json.loads((Path(__file__).resolve().parent / "manifest.json").read_text(encoding="utf-8"))
        if manifest.get("base_main") != BASE:
            errors.append("manifiesto: base main distinta")
        if set(manifest.get("decision_ids", [])) != set(IDS) or len(manifest.get("decision_ids", [])) != 6:
            errors.append("manifiesto: conjunto de seis identidades incorrecto")
        if set(manifest.get("proposed_inclusions", [])) != I_IDS:
            errors.append("manifiesto: propuestas I no coinciden")
        if set(manifest.get("retained_pending", [])) != set(IDS) - I_IDS:
            errors.append("manifiesto: pendientes P no coinciden")
        if manifest.get("source_ids_proposed") != {"SRC-0261": "W111219300", "SRC-0262": "W1594773397"}:
            errors.append("manifiesto: relación SRC/identidad incorrecta")
        if manifest.get("public_binaries_included") != []:
            errors.append("manifiesto: se declara un binario público no previsto")
        if manifest.get("frozen_selection_snapshot", {}).get("sha256") != R6_SHA256 or manifest.get("frozen_matrix_snapshot", {}).get("sha256") != SALDO_SHA256:
            errors.append("manifiesto: huella de corte congelado incorrecta")
    except (OSError, json.JSONDecodeError):
        errors.append("manifiesto: falta o no se puede leer manifest.json")

    # La reducción se calcula a partir de cinco decisiones de #320 ya integradas.
    prior320 = {"W4386998813", "W4360845889", "W4285794235", "W2737869184", "W2891869745"}
    prior_in_matrix = prior320 & matrix_ids
    if len(prior_in_matrix) != 5 or len(matrix_ids - prior_in_matrix) != 878:
        errors.append("saldo MATRIZ: #320 no reduce 883 a 878 como se documentó")
    if len(matrix_ids - prior_in_matrix - I_IDS) != 876:
        errors.append("saldo MATRIZ proyectado: dos I no reducen 878 a 876")

    # Recibos: cada respuesta es pública, no autenticada, terminal y ligada al filtro exacto.
    receipt_ids = {r.get("id") for r in ledger}
    if receipt_ids != set(RECEIPTS) or len(ledger) != 4:
        errors.append("recibos: conjunto de cuatro IDs incorrecto")
    manifest_receipts = manifest.get("incoming_receipts", []) if isinstance(manifest, dict) else []
    manifest_by_id = {r.get("id"): r for r in manifest_receipts}
    ledger_by_id = {r.get("id"): r for r in ledger}
    if len(manifest_receipts) != 4 or set(manifest_by_id) != set(RECEIPTS):
        errors.append("manifiesto: conjunto de cuatro recibos incorrecto")
    for wid in set(manifest_by_id) & set(ledger_by_id):
        for field in ("raw_file", "filter", "response_bytes", "response_sha256", "declared_total", "returned_rows", "has_more"):
            if manifest_by_id[wid].get(field) != ledger_by_id[wid].get(field):
                errors.append(f"manifiesto/ledger: {field} no coincide para {wid}")
    raw_dir = Path(__file__).resolve().parent / "recibos-entrantes-propios" / "raw"
    expected_edges = []
    for entry in ledger:
        wid = entry.get("id", "")
        expected_filter = f"cites:{wid},to_publication_date:2026-12-12"
        if entry.get("filter") != expected_filter or entry.get("per_page") != 100:
            errors.append(f"recibo: filtro/per_page incorrecto para {wid}")
        if entry.get("auth") != "none (public unauthenticated)" or "api_key" in entry.get("request_url_without_credentials", ""):
            errors.append(f"recibo: la URL/registro no es no autenticado para {wid}")
        if entry.get("http_status") != 200 or entry.get("has_more") is not False or entry.get("page") != 1:
            errors.append(f"recibo: respuesta no terminal HTTP 200 para {wid}")
        raw_path = raw_dir / entry.get("raw_file", "")
        if not raw_path.exists():
            errors.append(f"recibo: falta JSON bruto {entry.get('raw_file')}")
            continue
        body = raw_path.read_bytes()
        if len(body) != entry.get("response_bytes") or sha(body) != entry.get("response_sha256"):
            errors.append(f"recibo: bytes/hash distintos para {wid}")
        try:
            payload = json.loads(body)
        except json.JSONDecodeError:
            errors.append(f"recibo: JSON inválido para {wid}")
            continue
        results = payload.get("results", [])
        if payload.get("meta", {}).get("count") != RECEIPTS.get(wid) or len(results) != RECEIPTS.get(wid):
            errors.append(f"recibo: total declarado/recibido incorrecto para {wid}")
        for work in results:
            expected_edges.append({
                "citant_openalex_id": work.get("id", "").rsplit("/", 1)[-1],
                "citant_doi": work.get("doi") or "",
                "citant_titulo": work.get("title") or "",
                "citant_anio": str(work.get("publication_year") or ""),
                "cited_openalex_id": wid,
                "citant_autores": "; ".join(a.get("author", {}).get("display_name", "") for a in work.get("authorships", [])),
            })
    keys = [(r.get("citant_openalex_id"), r.get("cited_openalex_id")) for r in edges]
    expected_keys = [(r["citant_openalex_id"], r["cited_openalex_id"]) for r in expected_edges]
    if len(edges) != 35 or len(set(keys)) != len(keys) or set(keys) != set(expected_keys):
        errors.append("pares entrantes: conjunto no coincide con 35 claves dirigidas exactas")
    actual_by_key = {(r.get("citant_openalex_id"), r.get("cited_openalex_id")): r for r in edges}
    expected_by_key = {(r["citant_openalex_id"], r["cited_openalex_id"]): r for r in expected_edges}
    for key in set(actual_by_key) & set(expected_by_key):
        for field in ("citant_doi", "citant_titulo", "citant_anio", "citant_autores"):
            if actual_by_key[key].get(field, "") != expected_by_key[key].get(field, ""):
                errors.append(f"pares entrantes: campo {field} no coincide para {key[0]}->{key[1]}")
    if len({r["citant_openalex_id"] for r in expected_edges}) != 35:
        errors.append("recibos: se esperaba un conjunto de 35 IDs citantes distintos")

    if list(pkg.rglob("*.pdf")):
        errors.append("custodia: se encontró un PDF bajo el paquete público")

    # SHA256SUMS cubre todos los artefactos del paquete salvo el propio archivo.
    sums_path = pkg / "SHA256SUMS"
    if not sums_path.exists():
        errors.append("manifiesto: falta SHA256SUMS")
    else:
        declared = {}
        try:
            for line in sums_path.read_text(encoding="utf-8").splitlines():
                digest, name = line.split("  ", 1)
                declared[name] = digest
            actual_names = {p.relative_to(pkg).as_posix() for p in pkg.rglob("*") if p.is_file() and p != sums_path}
            if set(declared) != actual_names:
                errors.append("SHA256SUMS: conjunto de rutas no coincide con los artefactos del expediente")
            for name, digest in declared.items():
                file_path = pkg / name
                if not file_path.is_file() or sha(file_path.read_bytes()) != digest:
                    errors.append(f"SHA256SUMS: huella distinta o falta {name}")
        except (ValueError, OSError):
            errors.append("SHA256SUMS: formato o lectura inválidos")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    repo = args.repo.resolve()
    pkg = Path(__file__).resolve().parent
    errors = validate(repo)
    if errors:
        print("FALLÓ:")
        print("\n".join(f"- {e}" for e in errors))
        return 1
    print("OK: seis identidades, dos propuestas I, cuatro P y cuatro recibos terminales/35 pares")
    if not args.self_test:
        return 0

    decisions = read_csv(pkg / "decisiones.csv")
    edges = read_csv(pkg / "recibos-entrantes-propios" / "pares-entrantes-4.csv")
    ledger = json.loads((pkg / "recibos-entrantes-propios" / "ledger.json").read_text(encoding="utf-8"))["ledger"]
    manifest = json.loads((pkg / "manifest.json").read_text(encoding="utf-8"))
    cases = []
    cases.append(("omisión", decisions[1:]))
    cases.append(("duplicación", decisions + [dict(decisions[0])]))
    changed = [dict(r) for r in decisions]; changed[0]["id_openalex"] = "W0000000000"; cases.append(("sustitución ID", changed))
    changed = [dict(r) for r in decisions]; changed[0]["doi"] = "10.0000/incorrecto"; cases.append(("sustitución DOI", changed))
    changed_edges = [dict(r) for r in edges]; changed_edges[0]["cited_openalex_id"] = "W0000000000"; cases.append(("sustitución destino", changed_edges))
    changed_ledger = [dict(r) for r in ledger]; changed_ledger[0]["response_sha256"] = "0" * 64; cases.append(("huella de respuesta", changed_ledger))
    changed_manifest = json.loads(json.dumps(manifest)); changed_manifest["incoming_receipts"][0]["raw_file"] = "W4386998813-p1.json"; cases.append(("ruta manifiesto", changed_manifest))
    for name, data in cases:
        kw = {"decisions": decisions, "edges": edges, "ledger": ledger}
        if name in {"omisión", "duplicación", "sustitución ID", "sustitución DOI"}:
            kw["decisions"] = data
        elif name == "sustitución destino":
            kw["edges"] = data
        elif name == "huella de respuesta":
            kw["ledger"] = data
        else:
            kw["manifest"] = data
        if not validate(repo, **kw):
            print(f"FALLÓ control negativo: {name} fue aceptado")
            return 1
    print("OK: siete controles negativos rechazaron alteraciones")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
