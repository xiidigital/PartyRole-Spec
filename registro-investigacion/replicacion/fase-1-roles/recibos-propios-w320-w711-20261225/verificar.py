#!/usr/bin/env python3
"""Verificación offline de recibos de cita para dos IDs OpenAlex exactos."""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import io
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode

PKG = Path(__file__).resolve().parent
BASE = "2344b27ecc1fef6fa880806d3d183e95458b6aa2"
BASE_TREE = "b65d98254fa59f4a049f518bd03d65463a760c10"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
CUTOFF = "2026-12-12"
SELECT = "id,doi,title,publication_date,publication_year,authorships,referenced_works,locations,type"
SEEDS = {
    "W3205241569": {
        "historical_id": "W3205241569", "source_id": "SRC-0279",
        "doi": "10.1109/TPWRS.2021.3120195", "count": 48,
        "note": "La arista se consulta por W exacto. El DOI corresponde a la edición relacionada registrada; no se infiere equivalencia entre arXiv v1 y la edición final.",
    },
    "W7115949444": {
        "historical_id": "SRC-S-0772", "source_id": "SRC-0280",
        "doi": "10.65643/nazariyat.11.2.m0257en", "count": 1,
        "note": "La arista se consulta por W exacto y corresponde a la identidad editorial registrada; no se infiere elegibilidad de ninguna obra citante.",
    },
}
EXPECTED_COVERAGE = {
    "before_integrating_two_new_I": "162/169",
    "after_integration_before_receipts": "162/171",
    "after_receipts": "164/171",
    "terminal_before_integration": 162,
    "denominator_before_integration": 169,
    "terminal_after_integration_before_receipts": 162,
    "denominator_after_integration": 171,
    "new_terminal_receipts": 2,
    "terminal_after_receipts": 164,
    "pending_after": 7,
}
EXPECTED_FILES = {
    "README.md", "ledger.json", "manifest.json", "semillas.csv",
    "pares-entrantes.csv", "verificar.py", "SHA256SUMS",
    "raw/W3205241569-p001.json", "raw/W7115949444-p001.json",
}
PAIR_FIELDS = [
    "citant_openalex_id", "citant_doi", "citant_titulo", "citant_fecha_publicacion",
    "citant_anio", "citant_tipo", "citant_autores", "cited_openalex_id",
    "identidad_historica", "source_id", "doi_objetivo_registro", "evidencia",
]
SEED_FIELDS = [
    "openalex_id", "identidad_historica", "source_id", "doi_objetivo_registro",
    "etapa1_piloto", "etapa2_piloto", "filter", "http_status", "pages",
    "declared_results", "directed_pairs", "terminal", "note",
]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def table(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def render_csv(fields: list[str], rows: list[dict[str, object]]) -> bytes:
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def short_id(value: str) -> str:
    return value.rstrip("/").rsplit("/", 1)[-1]


def build_expected(payloads: dict[str, dict]) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    expected_pairs: list[dict[str, object]] = []
    expected_seeds: list[dict[str, object]] = []
    for seed, info in SEEDS.items():
        payload = payloads[seed]
        results = payload.get("results", [])
        target = f"https://openalex.org/{seed}"
        seen: set[str] = set()
        for work in results:
            citer = short_id(work.get("id", ""))
            if not citer or citer in seen:
                raise ValueError(f"ID citante vacío o duplicado para {seed}")
            seen.add(citer)
            if target not in (work.get("referenced_works") or []):
                raise ValueError(f"respuesta contiene una arista sin destino exacto {seed}: {citer}")
            authors = "; ".join(
                item.get("author", {}).get("display_name", "")
                for item in work.get("authorships", [])
            )
            expected_pairs.append({
                "citant_openalex_id": citer,
                "citant_doi": work.get("doi") or "",
                "citant_titulo": work.get("title") or "",
                "citant_fecha_publicacion": work.get("publication_date") or "",
                "citant_anio": str(work.get("publication_year") or ""),
                "citant_tipo": work.get("type") or "",
                "citant_autores": authors,
                "cited_openalex_id": seed,
                "identidad_historica": info["historical_id"],
                "source_id": info["source_id"],
                "doi_objetivo_registro": info["doi"],
                "evidencia": f"{seed} aparece literalmente en referenced_works del registro OpenAlex; recibo del grafo, sin lectura ni dictamen de la obra citante.",
            })
        if len(results) != info["count"]:
            raise ValueError(f"conteo de resultados distinto para {seed}")
        expected_seeds.append({
            "openalex_id": seed,
            "identidad_historica": info["historical_id"],
            "source_id": info["source_id"],
            "doi_objetivo_registro": info["doi"],
            "etapa1_piloto": "P",
            "etapa2_piloto": "I",
            "filter": f"cites:{seed},to_publication_date:{CUTOFF}",
            "http_status": 200,
            "pages": 1,
            "declared_results": info["count"],
            "directed_pairs": info["count"],
            "terminal": True,
            "note": info["note"],
        })
    return expected_pairs, expected_seeds


def validate(data: dict[str, bytes], base_pilot: bytes, base_sources: bytes) -> list[str]:
    errors: list[str] = []
    if not EXPECTED_FILES.issubset(data):
        return ["paquete: faltan archivos requeridos"]
    try:
        ledger_obj = json.loads(data["ledger.json"].decode("utf-8"))
        manifest = json.loads(data["manifest.json"].decode("utf-8"))
        ledgers = ledger_obj["ledger"]
        seed_rows = table(data["semillas.csv"])
        pair_rows = table(data["pares-entrantes.csv"])
        payloads = {
            seed: json.loads(data[f"raw/{seed}-p001.json"].decode("utf-8"))
            for seed in SEEDS
        }
        pilot_rows = table(base_pilot)
        source_rows = table(base_sources)
    except (KeyError, UnicodeDecodeError, json.JSONDecodeError, csv.Error):
        return ["paquete: JSON/CSV inválido o incompleto"]

    if ledger_obj.get("base_commit") != BASE or manifest.get("base_commit") != BASE:
        errors.append("base: commit distinto")
    if ledger_obj.get("cutoff") != CUTOFF or manifest.get("cutoff") != CUTOFF:
        errors.append("corte: fecha distinta")
    if len(ledgers) != 2 or {x.get("id") for x in ledgers} != set(SEEDS):
        errors.append("ledger: deben existir exactamente los dos W fijados")
    ledger_by_seed = {x.get("id"): x for x in ledgers}
    for seed, info in SEEDS.items():
        entry = ledger_by_seed.get(seed)
        payload = payloads[seed]
        if entry is None:
            errors.append(f"ledger: falta {seed}")
            continue
        raw_name = f"raw/{seed}-p001.json"
        raw = data[raw_name]
        expected_filter = f"cites:{seed},to_publication_date:{CUTOFF}"
        params = {"filter": expected_filter, "per-page": "100", "cursor": "*", "select": SELECT}
        expected_url = "https://api.openalex.org/works?" + urlencode(params)
        meta = payload.get("meta", {})
        results = payload.get("results", [])
        expected_filter_rows = [
            {"column_id": "referenced_works", "value": seed},
            {"column_id": "to_publication_date", "value": CUTOFF},
        ]
        checks = [
            (entry.get("filter") == expected_filter, f"{seed}: filtro distinto"),
            (entry.get("request_url_without_credentials") == expected_url, f"{seed}: URL de consulta distinta"),
            (not re.search(r"(?:api[_-]?key|token|authorization)=", entry.get("request_url_without_credentials", ""), re.I), f"{seed}: URL expone credencial"),
            (entry.get("per_page") == 100 and entry.get("cursor") == "*", f"{seed}: página/cursor inicial distinto"),
            (entry.get("select") == SELECT, f"{seed}: selección de campos distinta"),
            (entry.get("auth") == "Authorization: Bearer; secret value not saved", f"{seed}: estado de autenticación no acotado"),
            (entry.get("http_status") == 200 and entry.get("response_headers_saved") is False, f"{seed}: estado HTTP/encabezados incorrecto"),
            (entry.get("response_bytes") == len(raw) and entry.get("response_sha256") == digest(raw), f"{seed}: tamaño/hash de respuesta distinto"),
            (entry.get("raw_file") == raw_name, f"{seed}: ruta raw distinta"),
            (entry.get("declared_total") == meta.get("count") == len(results), f"{seed}: total declarado y filas no coinciden"),
            (entry.get("returned_rows") == len(results), f"{seed}: filas del ledger distintas"),
            (entry.get("has_more") is False and entry.get("next_cursor") is None and entry.get("terminal") is True and meta.get("next_cursor") is None, f"{seed}: terminalidad incorrecta"),
            (((meta.get("x_query") or {}).get("oqo") or {}).get("filter_rows") == expected_filter_rows, f"{seed}: filtro de identidad/corte en raw distinto"),
        ]
        for ok, message in checks:
            if not ok:
                errors.append(message)
        for key in ("started_cdmx", "completed_cdmx"):
            try:
                parsed = datetime.fromisoformat(entry[key])
                if parsed.utcoffset() is None or not entry[key].endswith("-06:00"):
                    errors.append(f"{seed}: fecha {key} sin zona CDMX explícita")
            except (KeyError, ValueError):
                errors.append(f"{seed}: fecha {key} inválida")
        if meta.get("count") != info["count"]:
            errors.append(f"{seed}: conteo esperado distinto")
        for work in results:
            pub_date = work.get("publication_date")
            if pub_date and pub_date > CUTOFF:
                errors.append(f"{seed}: resultado fuera del corte {pub_date}")
                break

    try:
        expected_pairs, expected_seeds = build_expected(payloads)
    except (KeyError, TypeError, ValueError) as exc:
        expected_pairs, expected_seeds = [], []
        errors.append(f"raw: no reconstruye aristas dirigidas exactas ({exc})")
    if pair_rows != expected_pairs:
        errors.append("pares: CSV no coincide con las aristas exactas reconstruidas desde raw")
    expected_seed_csv = [{key: str(value) for key, value in row.items()} for row in expected_seeds]
    if seed_rows != expected_seed_csv:
        errors.append("semillas: CSV no coincide con identidad, estado, filtro y conteo reconstruidos")

    pilot_by_id = {row.get("id"): row for row in pilot_rows}
    source_by_id = {row.get("id"): row for row in source_rows}
    if len(pilot_rows) != 676:
        errors.append("piloto base: número de filas distinto de 676")
    if len(source_rows) != 265:
        errors.append("fuentes base: número de filas distinto de 265")
    for seed, info in SEEDS.items():
        p = pilot_by_id.get(info["historical_id"])
        src = source_by_id.get(info["source_id"])
        if not p or p.get("etapa1") != "P" or p.get("etapa2") != "I":
            errors.append(f"base: estado de piloto no coincide para {seed}")
        if not src or src.get("doi") != info["doi"] or seed not in (src.get("notes") or ""):
            errors.append(f"base: fuente/DOI/ID no coincide para {seed}")

    directed = len(expected_pairs)
    manifest_expect = {
        "package": "recibos-propios-w320-w711-20261225",
        "base_tree": BASE_TREE,
        "merged_pr": 332,
        "historical_cohort_size": 2346,
        "pilot_rows_after_merge": 676,
        "bibliographic_sources_after_merge": 265,
        "selection_decisions_added": 2,
        "request_count": 2,
        "page_count": 2,
        "terminal_requests": 2,
        "negative_controls": 10,
        "directed_pairs": directed,
        "receipt_coverage": EXPECTED_COVERAGE,
    }
    for key, expected in manifest_expect.items():
        if manifest.get(key) != expected:
            errors.append(f"manifest: valor distinto para {key}")
    if manifest.get("seeds") != expected_seeds:
        errors.append("manifest: semillas distintas de los datos reconstruidos")
    response_expected = []
    for seed in SEEDS:
        entry = ledger_by_seed.get(seed, {})
        response_expected.append({
            "openalex_id": seed, "page": 1, "raw_file": f"raw/{seed}-p001.json",
            "http_status": 200, "response_bytes": entry.get("response_bytes"),
            "response_sha256": entry.get("response_sha256"),
            "declared_total": entry.get("declared_total"),
            "returned_rows": entry.get("returned_rows"), "terminal": True,
        })
    if manifest.get("responses") != response_expected:
        errors.append("manifest: respuestas no coinciden con el ledger y raw")
    if manifest.get("private_material_published") is not False:
        errors.append("manifest: material privado marcado como publicado")
    if manifest.get("scope") != "Dos filtros de citas entrantes por IDs W exactos del piloto; no se leyó ninguna obra citante ni se le asignó elegibilidad.":
        errors.append("manifest: alcance distinto")
    if manifest.get("unresolved_rule") != "Solo se consultaron W3205241569 y W7115949444. Un DOI relacionado no sustituye el ID exacto; no se trataron IDs faltantes ni errores como cero.":
        errors.append("manifest: regla de identidades sin recibo distinta")
    return errors


def load_data() -> dict[str, bytes]:
    data = {}
    for rel in EXPECTED_FILES:
        path = PKG / rel
        if path.exists():
            data[rel] = path.read_bytes()
    return data


def base_files(repo: Path) -> tuple[bytes, bytes, str]:
    tree = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"], text=True).strip()
    pilot = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT}"])
    sources = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{SOURCES}"])
    return pilot, sources, tree


def reseal(data: dict[str, bytes], seed: str) -> None:
    raw_path = f"raw/{seed}-p001.json"
    raw = data[raw_path]
    ledger = json.loads(data["ledger.json"].decode("utf-8"))
    manifest = json.loads(data["manifest.json"].decode("utf-8"))
    le = next(x for x in ledger["ledger"] if x["id"] == seed)
    me = next(x for x in manifest["responses"] if x["openalex_id"] == seed)
    le["response_bytes"] = me["response_bytes"] = len(raw)
    le["response_sha256"] = me["response_sha256"] = digest(raw)
    data["ledger.json"] = (json.dumps(ledger, ensure_ascii=False, indent=2) + "\n").encode()
    data["manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode()


def self_test(data: dict[str, bytes], base_pilot: bytes, base_sources: bytes) -> list[str]:
    failures = []
    if validate(data, base_pilot, base_sources):
        failures.append("fixture base no valida")
    cases: list[tuple[str, callable, str]] = []

    def wrong_target(d):
        obj = json.loads(d["raw/W3205241569-p001.json"].decode())
        obj["results"][0]["referenced_works"] = ["https://openalex.org/W0000000000"]
        d["raw/W3205241569-p001.json"] = (json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
        reseal(d, "W3205241569")
    cases.append(("sustitución del destino exacto", wrong_target, "destino exacto"))

    def wrong_filter(d):
        obj = json.loads(d["raw/W7115949444-p001.json"].decode())
        obj["meta"]["x_query"]["oqo"]["filter_rows"][0]["value"] = "W0000000000"
        d["raw/W7115949444-p001.json"] = (json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
        reseal(d, "W7115949444")
    cases.append(("sustitución del filtro de identidad", wrong_filter, "filtro de identidad/corte"))

    def wrong_doi(d):
        rows = table(d["semillas.csv"])
        rows[0]["doi_objetivo_registro"] = "10.0000/falso"
        d["semillas.csv"] = render_csv(SEED_FIELDS, rows)
    cases.append(("sustitución del DOI registrado", wrong_doi, "semillas: CSV"))

    def duplicate_pair(d):
        rows = table(d["pares-entrantes.csv"])
        rows.append(rows[0])
        d["pares-entrantes.csv"] = render_csv(PAIR_FIELDS, rows)
    cases.append(("duplicación de una arista", duplicate_pair, "pares: CSV"))

    def omit_raw(d):
        del d["raw/W7115949444-p001.json"]
    cases.append(("omisión de captura", omit_raw, "faltan archivos"))

    def wrong_count(d):
        obj = json.loads(d["raw/W3205241569-p001.json"].decode())
        obj["meta"]["count"] += 1
        d["raw/W3205241569-p001.json"] = (json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
        reseal(d, "W3205241569")
    cases.append(("sustitución del conteo declarado", wrong_count, "total declarado y filas"))

    def wrong_coverage(d):
        m = json.loads(d["manifest.json"].decode())
        m["receipt_coverage"]["after_receipts"] = "165/171"
        d["manifest.json"] = (json.dumps(m, ensure_ascii=False, indent=2) + "\n").encode()
    cases.append(("sustitución de cobertura", wrong_coverage, "manifest: valor distinto para receipt_coverage"))

    def wrong_seed(d):
        rows = table(d["semillas.csv"])
        rows[0]["openalex_id"] = "W0000000000"
        d["semillas.csv"] = render_csv(SEED_FIELDS, rows)
    cases.append(("sustitución de semilla", wrong_seed, "semillas: CSV"))

    def leak_credential(d):
        l = json.loads(d["ledger.json"].decode())
        l["ledger"][0]["request_url_without_credentials"] += "&api_key=LEAK"
        d["ledger.json"] = (json.dumps(l, ensure_ascii=False, indent=2) + "\n").encode()
    cases.append(("URL con credencial", leak_credential, "URL expone credencial"))

    def wrong_base(d):
        m = json.loads(d["manifest.json"].decode())
        m["base_tree"] = "0" * 40
        d["manifest.json"] = (json.dumps(m, ensure_ascii=False, indent=2) + "\n").encode()
    cases.append(("sustitución del árbol base", wrong_base, "manifest: valor distinto para base_tree"))

    for name, mutate, expected in cases:
        altered = copy.deepcopy(data)
        mutate(altered)
        errors = validate(altered, base_pilot, base_sources)
        if not any(expected in error for error in errors):
            failures.append(f"control negativo no detectó {name}: {errors}")
    return failures


def verify_hashes() -> list[str]:
    errors = []
    path = PKG / "SHA256SUMS"
    if not path.exists():
        return ["SHA256SUMS ausente"]
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            expected, rel = line.split("  ", 1)
        except ValueError:
            errors.append("SHA256SUMS: línea inválida")
            continue
        target = PKG / rel
        if not target.is_file() or digest(target.read_bytes()) != expected:
            errors.append(f"SHA256SUMS: discrepancia en {rel}")
    listed = {line.split("  ", 1)[1] for line in path.read_text(encoding="utf-8").splitlines() if "  " in line}
    actual = {str(p.relative_to(PKG)) for p in PKG.rglob("*") if p.is_file() and p.name != "SHA256SUMS"}
    if listed != actual:
        errors.append("SHA256SUMS: el conjunto de archivos no coincide")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    data = load_data()
    try:
        pilot, sources, tree = base_files(args.repo.resolve())
    except subprocess.CalledProcessError as exc:
        print(f"ERROR base Git: {exc}")
        return 1
    errors = validate(data, pilot, sources)
    if tree != BASE_TREE:
        errors.append("base: árbol Git distinto")
    errors.extend(verify_hashes())
    if args.self_test:
        errors.extend(self_test(data, pilot, sources))
    if errors:
        print("ERROR: " + "\nERROR: ".join(errors))
        return 1
    print("OK: base, identidad W/DOI, 2 respuestas terminales, 49 aristas exactas, filtro/corte, cobertura, manifest y SHA256SUMS.")
    if args.self_test:
        print("OK: 10 controles negativos offline detectaron el defecto específico.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
