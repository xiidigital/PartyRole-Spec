#!/usr/bin/env python3
"""Verificación offline de dos recibos propios exactos de OpenAlex."""
from __future__ import annotations

import argparse
import copy
import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path
from urllib.parse import urlencode

PKG = Path(__file__).resolve().parent
BASE = "6be4bffb1749156d9ad641a1cd0a48e172cc0e7a"
TREE = "a8656f1de048f32688ab0cc54af13656c9ea672b"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
CUTOFF = "2026-12-12"
SELECT = "id,doi,title,publication_date,publication_year,authorships,referenced_works,locations,type"
SEEDS = {
    "W1551910683": {
        "historical_id": "SRC-S-0808", "source_id": "SRC-0277", "doi": "",
        "count": 0, "note": "Terminal zero bajo el filtro OpenAlex y corte indicados; no representa ausencia universal de citas.",
    },
    "W2927031970": {
        "historical_id": "W2927031970", "source_id": "SRC-0278", "doi": "10.1016/j.eswa.2019.04.001",
        "count": 49, "note": "49 obras citantes distintas con ID citado exacto en referenced_works.",
    },
}
EXPECTED_COVERAGE = {
    "before": "160/169", "after": "162/169", "terminal_before": 160,
    "terminal_after": 162, "denominator": 169, "pending_after": 7,
}
EXPECTED_FILES = {
    "README.md", "ledger.json", "manifest.json", "semillas.csv",
    "pares-entrantes.csv", "verificar.py", "raw/W1551910683-p001.json",
    "raw/W2927031970-p001.json",
}
PAIR_FIELDS = [
    "citant_openalex_id", "citant_doi", "citant_titulo", "citant_fecha_publicacion",
    "citant_anio", "citant_tipo", "citant_autores", "cited_openalex_id",
    "identidad_historica", "doi_objetivo_registro", "evidencia",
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


def build_expected(raw_payloads: dict[str, dict]) -> tuple[list[dict[str, object]], list[dict[str, object]]]:
    expected_pairs: list[dict[str, object]] = []
    expected_seeds: list[dict[str, object]] = []
    for seed, info in SEEDS.items():
        payload = raw_payloads[seed]
        results = payload.get("results", [])
        target = f"https://openalex.org/{seed}"
        matches: list[dict[str, object]] = []
        seen: set[str] = set()
        for work in results:
            citer = short_id(work.get("id", ""))
            if not citer or citer in seen:
                raise ValueError(f"ID citante vacío o duplicado para {seed}")
            seen.add(citer)
            refs = work.get("referenced_works") or []
            if target not in refs:
                raise ValueError(f"resultado no contiene ID citado exacto para {seed}: {citer}")
            authors = "; ".join(
                item.get("author", {}).get("display_name", "")
                for item in work.get("authorships", [])
            )
            matches.append({
                "citant_openalex_id": citer,
                "citant_doi": work.get("doi") or "",
                "citant_titulo": work.get("title") or "",
                "citant_fecha_publicacion": work.get("publication_date") or "",
                "citant_anio": str(work.get("publication_year") or ""),
                "citant_tipo": work.get("type") or "",
                "citant_autores": authors,
                "cited_openalex_id": seed,
                "identidad_historica": info["historical_id"],
                "doi_objetivo_registro": info["doi"],
                "evidencia": f"{seed} aparece literalmente en referenced_works del registro OpenAlex; recibo del grafo, sin lectura de la obra citante.",
            })
        if len(matches) != info["count"]:
            raise ValueError(f"conteo de resultados distinto para {seed}")
        expected_pairs.extend(matches)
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
        payloads: dict[str, dict] = {}
        for seed in SEEDS:
            payloads[seed] = json.loads(data[f"raw/{seed}-p001.json"].decode("utf-8"))
    except (KeyError, UnicodeDecodeError, json.JSONDecodeError, csv.Error):
        return ["paquete: JSON/CSV inválido o incompleto"]

    if len(ledgers) != 2 or {x.get("id") for x in ledgers} != set(SEEDS):
        errors.append("ledger: deben existir exactamente los dos W fijados")
    ledger_by_seed = {x.get("id"): x for x in ledgers}
    expected_pairs: list[dict[str, object]] = []
    expected_seed_rows: list[dict[str, object]] = []
    for seed, info in SEEDS.items():
        entry = ledger_by_seed.get(seed)
        payload = payloads[seed]
        if entry is None:
            errors.append(f"ledger: falta {seed}")
            continue
        expected_filter = f"cites:{seed},to_publication_date:{CUTOFF}"
        expected_filter_rows = [
            {"column_id": "referenced_works", "value": seed},
            {"column_id": "to_publication_date", "value": CUTOFF},
        ]
        params = {"filter": expected_filter, "per-page": "100", "cursor": "*", "select": SELECT}
        expected_url = "https://api.openalex.org/works?" + urlencode(params)
        raw_name = f"{seed}-p001.json"
        raw = data[f"raw/{raw_name}"]
        meta = payload.get("meta", {})
        results = payload.get("results", [])
        checks = [
            (entry.get("page") == 1, "página distinta de 1"),
            (entry.get("filter") == expected_filter, "filtro/corte distinto"),
            (entry.get("per_page") == 100, "per-page distinto de 100"),
            (entry.get("select") == SELECT, "select distinto"),
            (entry.get("cursor") == "*", "cursor inicial distinto"),
            (entry.get("request_url_without_credentials") == expected_url, "URL sin credenciales distinta"),
            (entry.get("auth") in ("Authorization: Bearer; secret value not saved", "none (public unauthenticated)"), "registro de autorización no válido"),
            (entry.get("http_status") == 200, "HTTP no terminal 200"),
            (entry.get("response_headers_saved") is False, "encabezados HTTP no debieron guardarse"),
            (entry.get("raw_file") == raw_name, "raw_file incorrecto"),
            (entry.get("response_bytes") == len(raw), "tamaño JSON distinto"),
            (entry.get("response_sha256") == digest(raw), "SHA-256 JSON distinto"),
            (entry.get("declared_total") == info["count"], "total declarado distinto"),
            (entry.get("returned_rows") == info["count"] == len(results), "filas declaradas/recibidas distintas"),
            (entry.get("has_more") is False and entry.get("next_cursor") is None, "ledger no terminal"),
            (meta.get("count") == info["count"] and meta.get("next_cursor") is None, "respuesta no terminal o total distinto"),
            (meta.get("x_query", {}).get("oqo", {}).get("filter_rows") == expected_filter_rows,
             "respuesta: identidad o corte de x_query.oqo.filter_rows distinto"),
        ]
        for ok, reason in checks:
            if not ok:
                errors.append(f"{seed}: {reason}")
        try:
            pairs_for_seed, seed_summary = build_expected({seed: payload, **{s: payloads[s] for s in SEEDS if s != seed}})
            # build_expected handles both seeds; keep the exact rows for this seed.
            expected_pairs.extend([r for r in pairs_for_seed if r["cited_openalex_id"] == seed])
            expected_seed_rows.extend([r for r in seed_summary if r["openalex_id"] == seed])
        except ValueError as exc:
            errors.append(f"{seed}: {exc}")

    if pair_rows != expected_pairs:
        errors.append("pares-entrantes.csv no reproduce exactamente las aristas del JSON")
    expected_seed_csv = [{key: str(value) for key, value in row.items()} for row in expected_seed_rows]
    if seed_rows != expected_seed_csv:
        errors.append("semillas.csv no reproduce exactamente los dos recibos terminales")

    if manifest.get("package") != "recibos-propios-w155-w292-20261225" or manifest.get("base_commit") != BASE or manifest.get("base_tree") != TREE:
        errors.append("manifest: paquete/base/tree incorrectos")
    if manifest.get("merged_pr") != 330 or manifest.get("historical_cohort_size") != 2346:
        errors.append("manifest: integración o denominador histórico incorrectos")
    if manifest.get("pilot_rows_after_merge") != 674 or manifest.get("bibliographic_sources_after_merge") != 263:
        errors.append("manifest: conteos posteriores a #330 incorrectos")
    if manifest.get("selection_decisions_added") != 0 or manifest.get("cutoff") != CUTOFF:
        errors.append("manifest: corte o efecto de selección incorrecto")
    if manifest.get("request_count") != 2 or manifest.get("page_count") != 2 or manifest.get("terminal_requests") != 2:
        errors.append("manifest: número de solicitudes/páginas/terminalidad incorrecto")
    if manifest.get("negative_controls") != 11:
        errors.append("manifest: número de controles negativos incorrecto")
    if manifest.get("directed_pairs") != 49 or manifest.get("receipt_coverage") != EXPECTED_COVERAGE:
        errors.append("manifest: aristas o balance de recibos incorrectos")
    if manifest.get("private_material_published") is not False:
        errors.append("manifest: estado de material privado incorrecto")
    if manifest.get("seeds") != expected_seed_rows:
        errors.append("manifest: resumen de semillas distinto de los recibos")
    expected_responses = []
    for entry in ledgers:
        expected_responses.append({
            "openalex_id": entry.get("id"), "page": entry.get("page"),
            "raw_file": "raw/" + str(entry.get("raw_file")),
            "http_status": entry.get("http_status"), "response_bytes": entry.get("response_bytes"),
            "response_sha256": entry.get("response_sha256"), "declared_total": entry.get("declared_total"),
            "returned_rows": entry.get("returned_rows"), "terminal": entry.get("has_more") is False,
        })
    if manifest.get("responses") != expected_responses:
        errors.append("manifest: respuestas no corresponden al ledger")

    try:
        pilot_rows = table(base_pilot)
        source_rows = table(base_sources)
        if len(pilot_rows) != 674 or len(source_rows) != 263:
            errors.append("main base: conteos posteriores a #330 incorrectos")
        pilot_by_id = {r.get("id", ""): r for r in pilot_rows}
        source_by_id = {r.get("id", ""): r for r in source_rows}
        for seed, info in SEEDS.items():
            p = pilot_by_id.get(seed)
            s = source_by_id.get(info["source_id"])
            if p is None or s is None:
                errors.append(f"main base: falta identidad o fuente exacta para {seed}")
                continue
            if p.get("etapa1") != "P" or p.get("etapa2") != "I":
                errors.append(f"main base: decisión del objetivo cambiada para {seed}")
            if s.get("doi", "") != info["doi"]:
                errors.append(f"main base: DOI objetivo distinto para {seed}")
            if info["historical_id"] not in p.get("motivo", "") and info["historical_id"] != seed:
                errors.append(f"main base: mapeo histórico distinto para {seed}")
    except (UnicodeDecodeError, csv.Error):
        errors.append("main base: CSV inválido")

    for name, content in data.items():
        if name.lower().endswith((".pdf", ".zip")):
            errors.append(f"paquete: binario no esperado {name}")
        if name == "verificar.py":
            continue
        if b"libfile_" in content.lower() or b"api_key=" in content.lower():
            errors.append(f"paquete: identificador privado o posible secreto en {name}")
    return errors


def load_package() -> dict[str, bytes]:
    return {p.relative_to(PKG).as_posix(): p.read_bytes() for p in PKG.rglob("*") if p.is_file() and p.name != "SHA256SUMS"}


def verify(repo: Path) -> list[str]:
    try:
        base_pilot = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT}"])
        base_sources = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{SOURCES}"])
    except subprocess.CalledProcessError:
        return ["no se pudo leer el main exacto posterior a #330"]
    data = load_package()
    errors = validate(data, base_pilot, base_sources)
    try:
        sums: dict[str, str] = {}
        for line in (PKG / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
            digest_value, name = line.split("  ", 1)
            sums[name] = digest_value
        actual = {p.relative_to(PKG).as_posix() for p in PKG.rglob("*") if p.is_file() and p.name != "SHA256SUMS"}
        if actual != EXPECTED_FILES or set(sums) != EXPECTED_FILES:
            errors.append("SHA256SUMS no cubre exactamente los archivos esperados")
        for name, digest_value in sums.items():
            path = PKG / name
            if not path.is_file() or digest(path.read_bytes()) != digest_value:
                errors.append(f"SHA256SUMS no coincide para {name}")
    except (OSError, ValueError):
        errors.append("SHA256SUMS inválido")
    return errors


def self_test(repo: Path) -> list[str]:
    base_pilot = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT}"])
    base_sources = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{SOURCES}"])
    good = load_package()
    cases: list[tuple[str, dict[str, bytes]]] = []
    def json_change(name: str, mutate) -> dict[str, bytes]:
        changed = dict(good)
        obj = json.loads(changed[name].decode("utf-8"))
        mutate(obj)
        changed[name] = (json.dumps(obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        return changed
    def refresh_response_integrity(changed: dict[str, bytes], seed: str) -> dict[str, bytes]:
        raw_name = f"raw/{seed}-p001.json"
        raw = changed[raw_name]
        ledger_obj = json.loads(changed["ledger.json"].decode("utf-8"))
        entry = next(x for x in ledger_obj["ledger"] if x.get("id") == seed)
        entry["response_bytes"] = len(raw)
        entry["response_sha256"] = digest(raw)
        changed["ledger.json"] = (json.dumps(ledger_obj, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        manifest = json.loads(changed["manifest.json"].decode("utf-8"))
        response = next(x for x in manifest["responses"] if x.get("openalex_id") == seed)
        response["response_bytes"] = len(raw)
        response["response_sha256"] = digest(raw)
        changed["manifest.json"] = (json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        return changed
    rows = table(good["pares-entrantes.csv"])
    for label, mutate in [
        ("ID citado sustituido", lambda x: x[0].update(cited_openalex_id="W0000000000")),
        ("ID citante sustituido", lambda x: x[0].update(citant_openalex_id="W0000000000")),
        ("DOI objetivo sustituido", lambda x: x[0].update(doi_objetivo_registro="10.0000/wrong")),
    ]:
        changed = dict(good)
        changed["pares-entrantes.csv"] = render_csv(PAIR_FIELDS, (lambda q: (mutate(q), q)[1])(copy.deepcopy(rows)))
        cases.append((label, changed))
    changed = dict(good)
    changed["pares-entrantes.csv"] = render_csv(PAIR_FIELDS, rows[:-1])
    cases.append(("arista omitida", changed))
    changed = dict(good)
    changed["pares-entrantes.csv"] = render_csv(PAIR_FIELDS, rows + [dict(rows[0])])
    cases.append(("arista duplicada", changed))
    cases.append(("filtro sustituido", json_change("ledger.json", lambda x: x["ledger"][0].update(filter="cites:W0000000000,to_publication_date:2026-12-12"))))
    cases.append(("hash sustituido", json_change("ledger.json", lambda x: x["ledger"][1].update(response_sha256="0"*64))))
    cases.append(("cursor no terminal", json_change("ledger.json", lambda x: x["ledger"][0].update(has_more=True,next_cursor="cursor-falso"))))
    cases.append(("cobertura sustituida", json_change("manifest.json", lambda x: x["receipt_coverage"].update(after="160/169"))))
    changed = json_change(
        "raw/W1551910683-p001.json",
        lambda x: x["meta"]["x_query"]["oqo"]["filter_rows"][0].update(value="W0000000000"),
    )
    cases.append(("filtro de respuesta vacío sustituido con hashes recalculados", refresh_response_integrity(changed, "W1551910683")))
    changed = dict(good)
    payload = json.loads(changed["raw/W2927031970-p001.json"].decode("utf-8"))
    payload["results"][0]["referenced_works"].remove("https://openalex.org/W2927031970")
    changed["raw/W2927031970-p001.json"] = (json.dumps(payload, ensure_ascii=False).encode("utf-8"))
    cases.append(("referenced_works sin destino exacto", changed))
    errors=[]
    for label, case in cases:
        if not validate(case,base_pilot,base_sources):
            errors.append(f"control negativo no detectado: {label}")
    return errors


def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,default=Path.cwd())
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    errors=verify(args.repo.resolve())
    if errors:
        print("FALLÓ:\n"+"\n".join(f"- {e}" for e in errors)); return 1
    print("OK: 2 W exactos, 2 páginas terminales, 49 aristas dirigidas y cobertura 162/169")
    if args.self_test:
        negatives=self_test(args.repo.resolve())
        if negatives:
            print("FALLÓ en negativos:\n"+"\n".join(f"- {e}" for e in negatives)); return 1
        print("OK: 11 controles negativos")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
