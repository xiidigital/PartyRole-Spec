#!/usr/bin/env python3
"""Captura una sola página OpenAlex cites por invocación; oculta cursores siguientes."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "datos"
STATE = ROOT / ".cursor_state"
SEEDS = {
    "W4206325157": {"title": "Towards a Unified Dispositional Framework for Realizable Entities", "doi": "10.3233/faia210371", "author_initial": "Fumiaki Toyoshima", "year": 2021},
    "W3161906559": {"title": "Types and taxonomic structures in conceptual modeling: A novel ontological theory and engineering support", "doi": "10.1016/j.datak.2021.101891", "author_initial": "Giancarlo Guizzardi", "year": 2021},
    "W2998269553": {"title": "A Logical Model for Supporting Social Commonsense Knowledge Acquisition", "doi": "10.48550/arXiv.1912.11599", "author_initial": "Zhenzhen Gu", "year": 2019},
    "W2133727307": {"title": "Interaction between Objects in powerJava.", "doi": "10.5381/jot.2007.6.2.a1", "author_initial": "Matteo Baldoni", "year": 2007},
    "W3204449497": {"title": "Roles and Their Siblings in Basic Formal Ontology.", "doi": "", "author_initial": "Fumiaki Toyoshima", "year": 2019},
}
SELECT = "id,doi,title,publication_year,authorships"


def cdmx_now() -> str:
    return datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("seed_id", choices=sorted(SEEDS))
    ap.add_argument("--continue", dest="continuation", action="store_true", help="usa internamente el cursor temporal de la página previa")
    args = ap.parse_args()
    api_key = os.environ.get("OPENALEX_API_KEY")
    if not api_key:
        raise SystemExit("OPENALEX_API_KEY no está configurada; no se hizo ninguna solicitud.")
    DATA.mkdir(parents=True, exist_ok=True)
    state_path = STATE / f"{args.seed_id}.json"
    if args.continuation:
        if not state_path.exists():
            raise SystemExit("No hay continuación pendiente para esa semilla; no se hizo ninguna solicitud.")
        state = json.loads(state_path.read_text(encoding="utf-8"))
        cursor = state["cursor"]
        page = state["page"]
        cursor_label = "[cursor opaco redactado]"
    else:
        if state_path.exists():
            raise SystemExit("Hay una continuación pendiente; no se inicia otra secuencia.")
        cursor = "*"
        page = 1
        cursor_label = "*"
    target = DATA / f"{args.seed_id}-p{page}.json"
    if target.exists():
        raise SystemExit(f"La captura ya existe ({target.name}); no se sobrescribe ni se consulta.")

    params = {"filter": f"cites:{args.seed_id},to_publication_date:2026-12-12", "per_page": "100", "cursor": cursor, "select": SELECT}
    url = "https://api.openalex.org/works?" + urlencode(params)
    safe_params = {**params, "cursor": cursor_label}
    safe_url = "https://api.openalex.org/works?" + urlencode(safe_params)
    start = cdmx_now()
    req = Request(url, headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"})
    status, response, error = 0, None, None
    try:
        with urlopen(req, timeout=60) as resp:
            status = resp.status
            response = json.loads(resp.read())
    except HTTPError as exc:
        status = exc.code
        error = f"HTTP {exc.code}; cuerpo y cabeceras sensibles no se conservaron."
    except (URLError, TimeoutError) as exc:
        error = f"Error de conexión: {type(exc).__name__}; no se conservaron cabeceras sensibles."
    completed = cdmx_now()

    out = {
        "seed_id": args.seed_id,
        "seed_identity_from_local_records": SEEDS[args.seed_id],
        "http_status": status,
        "request_started_cdmx": start,
        "request_completed_cdmx": completed,
        "request_url_without_credentials": safe_url,
        "filter": params["filter"],
        "per_page": 100,
        "page": page,
        "fields": ["id", "doi", "title", "publication_year", "authorships.author.display_name"],
        "error": error,
    }
    if response is not None:
        rows = []
        for result in response.get("results", []):
            rows.append({
                "citing_openalex_id": (result.get("id") or "").rsplit("/", 1)[-1],
                "doi": result.get("doi") or "",
                "title": result.get("title") or "",
                "publication_year": result.get("publication_year"),
                "authors": [(a.get("author") or {}).get("display_name", "") for a in (result.get("authorships") or [])],
            })
        body = {"meta": {"count": (response.get("meta") or {}).get("count")}, "results": rows}
        payload = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        has_more = bool((response.get("meta") or {}).get("next_cursor"))
        out.update({"declared_total": body["meta"]["count"], "returned_rows": len(rows), "has_more": has_more,
                    "sanitized_page_sha256": hashlib.sha256(payload).hexdigest(), "results": rows})
        if status == 200 and has_more:
            STATE.mkdir(parents=True, exist_ok=True)
            state_path.write_text(json.dumps({"cursor": (response.get("meta") or {}).get("next_cursor"), "page": page + 1}), encoding="utf-8")
            state_path.chmod(0o600)
        elif state_path.exists():
            state_path.unlink()
            if not any(STATE.iterdir()):
                STATE.rmdir()
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{args.seed_id} p{page}: HTTP {status or 'sin respuesta'}; filas {out.get('returned_rows', 0)}; continuación {'sí' if out.get('has_more') else 'no'}; captura saneada guardada.")
    return 0 if status == 200 else 2


if __name__ == "__main__":
    raise SystemExit(main())
