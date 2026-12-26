#!/usr/bin/env python3
"""Construye el cruce exacto offline entre aristas de recibo y registros existentes."""
from __future__ import annotations

import csv
import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
E05 = ROOT / "registro-investigacion/replicacion/fase-1-roles/e05-relectura-0879-0799-0858-20261225"
OLD = E05 / "recibos-w338"
NEW = E05 / "recibos-w340"
PILOT = ROOT / "registro-investigacion/piloto.csv"
SOURCES = ROOT / "02-bibliografia/fuentes.csv"
SALDO = ROOT / "registro-investigacion/replicacion/fase-1-roles/saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv"
INVENTORY = ROOT / "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv"
ADJ = ROOT / "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv"

FIELDS = [
    "registro_recibo", "destino_w", "citante_w", "doi_primario", "doi_localizacion",
    "fecha_publicacion", "titulo", "identidad_exacta", "base_match", "estado_en_registro",
    "match_metadata_1708", "resumen_metadata_1708", "evaluacion_previa_1708", "dictamen_en_este_cruce",
]


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def norm_doi(value: str | None) -> str:
    if not value:
        return ""
    value = value.strip().lower()
    value = re.sub(r"^doi:\s*", "", value)
    value = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value)
    return value.rstrip("/ .")


def doi_values(value: str | None) -> list[str]:
    """Parse one DOI or a JSON/list-like DOI locations field conservatively."""
    if not value:
        return []
    raw = value.strip()
    try:
        parsed = json.loads(raw)
    except (json.JSONDecodeError, TypeError):
        parsed = None
    values: list[str] = []
    def collect(obj: Any) -> None:
        if isinstance(obj, str):
            values.append(obj)
        elif isinstance(obj, list):
            for item in obj:
                collect(item)
        elif isinstance(obj, dict):
            for key, item in obj.items():
                if key.lower() == "doi":
                    collect(item)
                elif isinstance(item, (dict, list)):
                    collect(item)
    if parsed is not None:
        collect(parsed)
    else:
        values = [part.strip() for part in re.split(r"[;|\n]", raw) if part.strip()]
    return values


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def exact_matches(work_id: str, dois: list[str], maps: dict[str, dict[str, list[dict[str, str]]]]) -> tuple[set[str], dict[str, set[str]]]:
    """Return exact identity keys and the exact fields that supplied each key."""
    found: dict[str, set[str]] = {}
    for label, idx in maps.items():
        for row in idx["w"].get(work_id, []):
            key = row.get("identidad") or row.get("id") or ""
            if key:
                found.setdefault(key, set()).add(label + ":W")
        for doi in filter(None, (norm_doi(x) for x in dois)):
            for row in idx["doi"].get(doi, []):
                key = row.get("identidad") or row.get("id") or ""
                if key:
                    found.setdefault(key, set()).add(label + ":DOI")
    return set(found), found


def _index_rows(rows: list[dict[str, str]], wcols: list[str], dcols: list[str], label: str, key_col: str) -> dict[str, list[dict[str, str]]]:
    wi: dict[str, list[dict[str, str]]] = {}
    di: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        for col in wcols:
            w = (row.get(col) or "").strip().rstrip("/").rsplit("/", 1)[-1]
            if w.startswith("W"):
                wi.setdefault(w, []).append({**row, "identidad": row.get(key_col, "")})
        for col in dcols:
            for value in doi_values(row.get(col)):
                d = norm_doi(value)
                if d:
                    di.setdefault(d, []).append({**row, "identidad": row.get(key_col, "")})
    return {"w": wi, "doi": di}


def make_maps() -> tuple[dict[str, dict[str, dict[str, str]]], dict[str, dict[str, list[dict[str, str]]]]]:
    pilot_rows = read_csv(PILOT)
    saldo_rows = read_csv(SALDO)
    source_rows = read_csv(SOURCES)
    inv_rows = read_csv(INVENTORY)
    adj_rows = read_csv(ADJ)
    pilot = {r["id"]: r for r in pilot_rows}
    saldo = {r["identidad"]: r for r in saldo_rows}

    maps = {
        "piloto": _index_rows(pilot_rows, ["id"], [], "piloto", "id"),
        "saldo_1749": _index_rows(saldo_rows, ["identidad"], [], "saldo_1749", "identidad"),
        "fuentes": _index_rows(source_rows, ["id"], ["doi"], "fuentes", "id"),
        "inventario_1969": _index_rows(inv_rows, ["identidad", "id_openalex"], ["doi"], "inventario_1969", "identidad"),
        "adjudicacion_1708": _index_rows(
            adj_rows,
            ["identidad", "id_openalex_solicitado", "id_openalex_respuesta"],
            ["doi_esperado", "doi_respuesta_primario", "dois_locations_respuesta"],
            "adjudicacion_1708", "identidad",
        ),
    }
    return {"pilot": pilot, "saldo": saldo}, maps


def verify_receipt(path: Path, target: str, cutoff: str, expected_sha: str | None = None, expected_bytes: int | None = None) -> list[dict[str, Any]]:
    raw = path.read_bytes()
    if expected_sha and digest(raw) != expected_sha:
        raise ValueError(f"SHA-256 divergente: {path}")
    if expected_bytes is not None and len(raw) != expected_bytes:
        raise ValueError(f"Tamaño divergente: {path}")
    obj = json.loads(raw)
    rows = obj.get("meta", {}).get("x_query", {}).get("oqo", {}).get("filter_rows", [])
    got = {row.get("column_id"): row.get("value") for row in rows}
    if got.get("referenced_works") != target or got.get("to_publication_date") != cutoff:
        raise ValueError(f"Filtro/meta no coincide con {target}: {path}")
    if obj.get("meta", {}).get("next_cursor"):
        raise ValueError(f"Respuesta no terminal para {target}")
    exact = []
    wanted = f"https://openalex.org/{target}"
    for item in obj.get("results", []):
        if wanted not in (item.get("referenced_works") or []):
            continue
        exact.append(item)
    if len(exact) != len(obj.get("results", [])):
        raise ValueError(f"Respuesta contiene resultado sin arista exacta a {target}")
    return exact


def load_edges() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    old_manifest = json.loads((OLD / "manifest.json").read_text(encoding="utf-8"))
    old_edges: list[dict[str, Any]] = []
    for req in old_manifest["requests_archived"]:
        target = req["target_w"]
        rel = req["raw_file"]
        works = verify_receipt(OLD / rel, target, "2026-12-12", req["raw_sha256"], req["raw_bytes"])
        if len(works) != req["exact_edges"]:
            raise ValueError(f"Conteo de aristas divergente en #340: {target}")
        for item in works:
            old_edges.append({"registro_recibo": "#340/recibos-w338", "destino_w": target, "work": item})
    if len(old_edges) != 26 or len({x["work"].get("id") for x in old_edges}) != 26:
        raise ValueError("El corte #340 debe contener 26 aristas y 26 citantes únicos")

    new_manifest = json.loads((NEW / "manifest.json").read_text(encoding="utf-8"))
    target = new_manifest["target_exact"]
    if target != "W7167065144" or new_manifest.get("http_status") != 200 or new_manifest.get("terminal") is not True:
        raise ValueError("El recibo nuevo no confirma exactamente el objetivo y terminal HTTP 200")
    ledger = read_csv(NEW / "ledger.csv")
    if len(ledger) != 1 or ledger[0].get("target_w") != target or ledger[0].get("http_status") != "200" or ledger[0].get("terminal") != "True":
        raise ValueError("Ledger del recibo nuevo no coincide con manifest")
    rel = new_manifest["response_file"]
    works = verify_receipt(NEW / rel, target, new_manifest["cutoff"], new_manifest["response_sha256"], new_manifest["response_bytes"])
    if len(works) != new_manifest["exact_edges"]:
        raise ValueError("Conteo de aristas del nuevo recibo no coincide con manifiesto")
    new_edges = [{"registro_recibo": "consulta exacta W7167065144", "destino_w": target, "work": item} for item in works]
    if len(new_edges) != 1 or new_edges[0]["work"].get("id") in {x["work"].get("id") for x in old_edges}:
        raise ValueError("El recibo nuevo debe añadir una sola arista/citante no repetido")
    return old_edges, new_edges


def create_rows() -> tuple[list[dict[str, str]], dict[str, Any]]:
    old_edges, new_edges = load_edges()
    registers, maps = make_maps()
    pilot, saldo = registers["pilot"], registers["saldo"]
    rows: list[dict[str, str]] = []
    exact_matches_count = 0
    for edge in old_edges + new_edges:
        item = edge["work"]
        wid = item.get("id", "").rstrip("/").rsplit("/", 1)[-1]
        primary = item.get("primary_location") or {}
        dois = [item.get("doi") or "", primary.get("doi") or "", primary.get("landing_page_url") or ""]
        ids, sources = exact_matches(wid, dois, maps)
        if len(ids) > 1:
            identity = ";".join(sorted(ids)); kind = "AMBIGUO:conflicto_ID_DOI"; state = "sin adjudicar por conflicto"
        elif len(ids) == 1:
            identity = next(iter(ids)); exact_matches_count += 1
            bases = sorted(sources[identity])
            kind = ";".join(bases)
            if identity in pilot:
                r = pilot[identity]
                state = f"piloto:{r.get('etapa1','')}/{r.get('etapa2','')}"
            elif identity in saldo:
                r = saldo[identity]
                state = f"saldo:{r.get('categoria_documental','')}/{r.get('estado_cientifico_en_main','')}"
            else:
                state = "catálogo/inventario; sin estado de piloto o saldo"
        else:
            identity = ""; kind = "sin_clave_W_ni_DOI_exacta"; state = "sin match exacto; sin adjudicar"

        metadata_ids, metadata_hits = exact_matches(wid, dois, {k: maps[k] for k in ("inventario_1969", "adjudicacion_1708")})
        if metadata_ids:
            metadata_text = ";".join(sorted(metadata_ids))
            adj_rows = read_csv(ADJ)
            matched_adj = [r for r in adj_rows if r.get("identidad") in metadata_ids and (r.get("id_openalex_respuesta", "").rstrip("/").rsplit("/", 1)[-1] == wid or r.get("id_openalex_solicitado", "").rstrip("/").rsplit("/", 1)[-1] == wid or norm_doi(r.get("doi_respuesta_primario")) in {norm_doi(x) for x in dois if norm_doi(x)})]
            summary = "resumen_presente=" + ",".join(sorted({r.get("resumen_presente","") for r in matched_adj})) if matched_adj else "sin resumen asignable en adjudicacion-semantica-1708"
            previous = ";".join(sorted({f"{r.get('decision_semantica','')}/{r.get('categoria_motivo_semantica','')}/resumen={r.get('resumen_presente','')}/{r.get('resumen_asignable_a_edicion','')}" for r in matched_adj})) if matched_adj else "sin fila semántica exacta"
        else:
            metadata_text = "no exacto en inventario/adjudicacion 1708"
            summary = "ningún resumen extraído por estos recibos bibliográficos"
            previous = "sin fila semántica exacta"

        rows.append({
            "registro_recibo": edge["registro_recibo"],
            "destino_w": edge["destino_w"],
            "citante_w": wid,
            "doi_primario": norm_doi(item.get("doi")),
            "doi_localizacion": norm_doi(primary.get("doi") or primary.get("landing_page_url")),
            "fecha_publicacion": item.get("publication_date") or str(item.get("publication_year") or ""),
            "titulo": item.get("title") or "",
            "identidad_exacta": identity,
            "base_match": kind,
            "estado_en_registro": state,
            "match_metadata_1708": metadata_text,
            "resumen_metadata_1708": summary,
            "evaluacion_previa_1708": previous,
            "dictamen_en_este_cruce": "sin cambio: una arista de cita no determina elegibilidad E-05",
        })

    match_counts = {}
    for r in rows:
        key = r["estado_en_registro"].split(":", 1)[0] if r["identidad_exacta"] else "sin_match_exacto"
        match_counts[key] = match_counts.get(key, 0) + 1
    summary = {
        "schema": "partyrole-e05-exact-receipt-crosswalk-v1",
        "base_main_sha": "47a46112fb83a69926b4ab4a33c37c4164ad053c",
        "cohort_size": 2346,
        "current_definitive": 673,
        "current_pending": 1673,
        "current_pending_breakdown": {"MATRIZ": 830, "NO_ASIGNABLE": 307, "ADMIN": 322, "OTRAS": 152, "ASIGNABLE": 50, "A": 12},
        "receipt_cutoff": "2026-12-12",
        "receipt_coverage_before_new_exact_query": "175/193; 18 pendientes",
        "new_exact_query": {"target_w": "W7167065144", "terminal": True, "results": len(new_edges), "exact_edges": len(new_edges)},
        "receipt_coverage_after_new_exact_query": "176/195; 19 sin recibo terminal (18 saldo previo + SRC-S-0879 sin W exacto)",
        "receipt_edge_rows": len(rows),
        "receipt_edges_from_340": len(old_edges),
        "receipt_edges_from_new_query": len(new_edges),
        "unique_citing_works": len({r["citante_w"] for r in rows}),
        "exact_identity_matches": exact_matches_count,
        "no_exact_identity_match": sum(1 for r in rows if not r["identidad_exacta"]),
        "ambiguous_identity_matches": sum(1 for r in rows if r["base_match"].startswith("AMBIGUO")),
        "match_counts_by_registry": match_counts,
        "selection_changes": 0,
        "inputs": {},
    }
    return rows, summary


def write_outputs(rows: list[dict[str, str]], summary: dict[str, Any]) -> None:
    with (OUT / "cruce-27.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    input_paths = [PILOT, SOURCES, SALDO, INVENTORY, ADJ, OLD / "manifest.json", OLD / "ledger.csv", OLD / "SHA256SUMS", NEW / "manifest.json", NEW / "ledger.csv", NEW / "SHA256SUMS", NEW / "responses/W7167065144/p001.json"]
    summary["inputs"] = {str(p.relative_to(ROOT)): {"bytes": p.stat().st_size, "sha256": digest(p.read_bytes())} for p in input_paths}
    output_csv = OUT / "cruce-27.csv"
    summary["crosswalk_sha256"] = digest(output_csv.read_bytes())
    (OUT / "manifest.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = []
    for path in sorted(p for p in OUT.rglob("*") if p.is_file() and p.name != "SHA256SUMS" and "__pycache__" not in p.parts and p.suffix != ".pyc"):
        sums.append(f"{digest(path.read_bytes())}  {path.relative_to(OUT).as_posix()}\n")
    (OUT / "SHA256SUMS").write_text("".join(sums), encoding="utf-8")


def main() -> None:
    rows, summary = create_rows()
    if len(rows) != 27 or summary["exact_identity_matches"] != 5 or summary["no_exact_identity_match"] != 22 or summary["ambiguous_identity_matches"] != 0:
        raise SystemExit(f"Cruce fuera de lo esperado; no se publican saldos: {summary}")
    write_outputs(rows, summary)
    print("OK: 27 aristas; 5 matches exactos (1 piloto y 4 saldo), 22 sin match y 0 ambiguos; 0 dictámenes nuevos.")


if __name__ == "__main__":
    main()
