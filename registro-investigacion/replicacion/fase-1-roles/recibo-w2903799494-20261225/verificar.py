#!/usr/bin/env python3
"""Verifica un recibo OpenAlex exacto, sin consultar la red."""

from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import json
from pathlib import Path
from typing import Any


PKG = Path(__file__).resolve().parent
RAW_NAME = "W2903799494-p001.json"
EXPECTED_SEED = "W2903799494"
EXPECTED_CITER = "W7220791789"
EXPECTED_HISTORICAL = "SRC-S-0095"
EXPECTED_TITLE = (
    "Collaborative conservation governance in multifunctional landscapes: "
    "a contextual analysis of two South African Biosphere Reserves in the Boland"
)
EXPECTED_SHA = "582b3762018b628760569fd88dc1520cc715a74757d736280c47af660a26d300"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_csv(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(data.decode("utf-8").splitlines()))


def check(
    *,
    raw: bytes,
    ledger: dict[str, Any],
    manifest: dict[str, Any],
    pairs: list[dict[str, str]],
) -> list[str]:
    errors: list[str] = []
    try:
        payload = json.loads(raw)
    except (UnicodeDecodeError, json.JSONDecodeError):
        return ["respuesta JSON inválida"]

    if ledger.get("id") != EXPECTED_SEED:
        errors.append("ledger: semilla sustituida")
    if ledger.get("identidad_historica") != EXPECTED_HISTORICAL:
        errors.append("ledger: identidad histórica sustituida")
    if ledger.get("http_status") != 200:
        errors.append("ledger: HTTP distinto de 200")
    if ledger.get("filter") != "cites:W2903799494,to_publication_date:2026-12-12":
        errors.append("ledger: filtro o corte E-05 distinto")
    if ledger.get("cursor") != "*" or ledger.get("per_page") != 100:
        errors.append("ledger: página inicial o tamaño distinto")
    if ledger.get("select") != "id,doi,title,publication_date,publication_year,authorships,referenced_works,locations,type":
        errors.append("ledger: campos solicitados distintos")
    if ledger.get("has_more") is not False or ledger.get("next_cursor") is not None:
        errors.append("ledger: la respuesta no está marcada terminal")
    if ledger.get("raw_file") != RAW_NAME:
        errors.append("ledger: nombre del JSON bruto distinto")
    if ledger.get("response_bytes") != len(raw):
        errors.append("ledger: tamaño de respuesta distinto")
    digest = sha(raw)
    if ledger.get("response_sha256") != digest or digest != EXPECTED_SHA:
        errors.append("ledger: SHA-256 de respuesta distinto")

    meta = payload.get("meta", {})
    results = payload.get("results", [])
    if meta.get("count") != 1 or len(results) != 1:
        errors.append("respuesta: no hay exactamente una fila declarada y recibida")
    if meta.get("next_cursor") is not None:
        errors.append("respuesta: existe cursor siguiente pese al estado terminal")
    if len(results) == 1:
        work = results[0]
        if work.get("id", "").rsplit("/", 1)[-1] != EXPECTED_CITER:
            errors.append("respuesta: ID citante sustituido")
        if work.get("title") != EXPECTED_TITLE:
            errors.append("respuesta: título citante distinto")
        target = f"https://openalex.org/{EXPECTED_SEED}"
        refs = work.get("referenced_works", [])
        if target not in refs:
            errors.append("respuesta: no contiene el ID citado exacto en referenced_works")
        authors = "; ".join(
            item.get("author", {}).get("display_name", "")
            for item in work.get("authorships", [])
        )
        expected_pair = {
            "citant_openalex_id": EXPECTED_CITER,
            "citant_doi": work.get("doi") or "",
            "citant_titulo": EXPECTED_TITLE,
            "citant_fecha_publicacion": work.get("publication_date") or "",
            "citant_anio": str(work.get("publication_year") or ""),
            "citant_tipo": work.get("type") or "",
            "citant_autores": authors,
            "cited_openalex_id": EXPECTED_SEED,
            "identidad_historica": EXPECTED_HISTORICAL,
            "doi_objetivo_registro": "10.22024/UniKent/01.02.69133",
            "evidencia": "W2903799494 aparece en referenced_works del registro OpenAlex; no se inspeccionó el texto de la tesis citante.",
        }
    else:
        expected_pair = None

    if len(pairs) != 1:
        errors.append("pares-entrantes.csv: debe contener exactamente una arista")
    else:
        pair = pairs[0]
        if expected_pair is None or pair != expected_pair:
            errors.append("CSV: la arista o sus metadatos no reproducen exactamente el JSON")

    if manifest.get("seed") != {
        "openalex_id": EXPECTED_SEED,
        "historical_id": EXPECTED_HISTORICAL,
        "doi": "10.22024/UniKent/01.02.69133",
    }:
        errors.append("manifest: semilla/DOI no corresponde a la identidad fijada")
    if manifest.get("request_count") != 1 or manifest.get("page_count") != 1:
        errors.append("manifest: número de consultas o páginas distinto")
    if manifest.get("terminal") is not True or manifest.get("results") != 1:
        errors.append("manifest: terminalidad o número de resultados distinto")
    if manifest.get("directed_pairs") != 1 or manifest.get("citing_work_id") != EXPECTED_CITER:
        errors.append("manifest: arista o ID citante distinto")
    if manifest.get("receipt_coverage") != {
        "before": "157/164",
        "after": "158/164",
        "pending_after": 6,
    }:
        errors.append("manifest: saldo de recibos distinto")
    if manifest.get("response_bytes") != len(raw) or manifest.get("response_sha256") != digest:
        errors.append("manifest: tamaño o SHA-256 distinto")
    if manifest.get("raw_file") != f"raw/{RAW_NAME}":
        errors.append("manifest: ruta relativa del JSON distinta")
    if manifest.get("private_material_published") is not False:
        errors.append("manifest: estado de material privado distinto")

    return errors


def verify(repo: Path) -> list[str]:
    errors: list[str] = []
    try:
        raw = (PKG / "raw" / RAW_NAME).read_bytes()
        ledgers = json.loads((PKG / "ledger.json").read_text(encoding="utf-8"))["ledger"]
        manifest = json.loads((PKG / "manifest.json").read_text(encoding="utf-8"))
        pairs = load_csv((PKG / "pares-entrantes.csv").read_bytes())
        if len(ledgers) != 1:
            errors.append("ledger.json: debe describir exactamente una consulta")
        else:
            errors.extend(check(raw=raw, ledger=ledgers[0], manifest=manifest, pairs=pairs))
    except (OSError, KeyError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return errors + [f"paquete incompleto o inválido: {type(exc).__name__}"]

    expected_files = {"README.md", "ledger.json", "manifest.json", "pares-entrantes.csv", "verificar.py", f"raw/{RAW_NAME}"}
    sums_path = PKG / "SHA256SUMS"
    try:
        declared: dict[str, str] = {}
        for line in sums_path.read_text(encoding="utf-8").splitlines():
            digest, name = line.split("  ", 1)
            declared[name] = digest
        actual = {
            p.relative_to(PKG).as_posix()
            for p in PKG.rglob("*")
            if p.is_file() and p.name != "SHA256SUMS"
        }
        if actual != expected_files or set(declared) != expected_files:
            errors.append("SHA256SUMS no cubre exactamente el paquete esperado")
        for name, digest in declared.items():
            path = PKG / name
            if not path.is_file() or sha(path.read_bytes()) != digest:
                errors.append(f"SHA256SUMS no coincide para {name}")
    except (OSError, ValueError):
        errors.append("SHA256SUMS no se puede validar")

    public_text = b"\n".join(
        (PKG / name).read_bytes()
        for name in ("README.md", "ledger.json", "manifest.json", "pares-entrantes.csv")
    ).lower()
    if b"api_key=" in public_text or b"authorization: bearer " in public_text and b"valor de la clave no conservado" not in public_text:
        errors.append("el paquete contiene un posible secreto de autenticación")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    errors = verify(args.repo.resolve())
    if errors:
        print("FALLÓ:\n" + "\n".join(f"- {error}" for error in errors))
        return 1
    print("OK: recibo exacto, terminal y con una arista dirigida; sin decisión sobre la obra citante")
    if not args.self_test:
        return 0

    raw = (PKG / "raw" / RAW_NAME).read_bytes()
    ledger = json.loads((PKG / "ledger.json").read_text(encoding="utf-8"))["ledger"][0]
    manifest = json.loads((PKG / "manifest.json").read_text(encoding="utf-8"))
    pairs = load_csv((PKG / "pares-entrantes.csv").read_bytes())
    tests: list[tuple[str, bytes, dict[str, Any], dict[str, Any], list[dict[str, str]]]] = []

    bad_target = copy.deepcopy(json.loads(raw))
    bad_target["results"][0]["referenced_works"].remove("https://openalex.org/W2903799494")
    tests.append(("ID citado sustituido", json.dumps(bad_target).encode(), ledger, manifest, pairs))
    bad_origin = copy.deepcopy(pairs)
    bad_origin[0]["citant_openalex_id"] = "W0000000000"
    tests.append(("ID citante sustituido", raw, ledger, manifest, bad_origin))
    bad_target_csv = copy.deepcopy(pairs)
    bad_target_csv[0]["cited_openalex_id"] = "W0000000000"
    tests.append(("destino CSV sustituido", raw, ledger, manifest, bad_target_csv))
    tests.append(("fila omitida", raw, ledger, manifest, []))
    tests.append(("fila duplicada", raw, ledger, manifest, pairs + [dict(pairs[0])]))
    bad_hash = dict(ledger, response_sha256="0" * 64)
    tests.append(("hash sustituido", raw, bad_hash, manifest, pairs))
    bad_cursor = copy.deepcopy(json.loads(raw))
    bad_cursor["meta"]["next_cursor"] = "cursor-falso"
    tests.append(("cursor terminal sustituido", json.dumps(bad_cursor).encode(), ledger, manifest, pairs))
    for label, raw_case, ledger_case, manifest_case, pair_case in tests:
        if not check(raw=raw_case, ledger=ledger_case, manifest=manifest_case, pairs=pair_case):
            print(f"FALLÓ: control negativo aceptado: {label}")
            return 1
    print(f"OK: {len(tests)} controles negativos rechazaron ID citado/citante, omisión, duplicación, hash y cursor")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
