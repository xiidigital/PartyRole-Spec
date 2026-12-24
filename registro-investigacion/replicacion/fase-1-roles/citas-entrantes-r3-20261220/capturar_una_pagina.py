#!/usr/bin/env python3
"""Recupera y conserva una sola página OpenAlex cites, sin guardar cursores."""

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
ALLOWED_SEEDS = {
    "W7138911676": {
        "title": "Roles and Relationships",
        "doi": "10.1007/978-981-96-5290-7_8",
        "author_initial": "Joris Hulstijn",
        "year": 2026,
    },
    "W4404868183": {
        "title": "The Dual Nature of Organizational Policies",
        "doi": "10.1007/978-3-031-77908-4_17",
        "author_initial": "Hans Weigand",
        "year": 2024,
    },
    "W7241990778": {
        "title": "SocialRbSC Language for Social Agents and Role Identity Development with Smart Contract Technology",
        "doi": "10.3390/software5040055",
        "author_initial": "Orçun Oruç",
        "year": 2026,
    },
    "W7134900205": {
        "title": "Systematik zur Entwicklung von unternehmensspezifischen Rollenmodellen für das Advanced Systems Engineering",
        "doi": "10.17619/unipb/1-2520",
        "author_initial": "Eva-Maria Grote",
        "year": 2026,
    },
}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("seed_id", choices=sorted(ALLOWED_SEEDS))
    args = ap.parse_args()
    seed = args.seed_id
    api_key = os.environ.get("OPENALEX_API_KEY")
    if not api_key:
        raise SystemExit("OPENALEX_API_KEY no está configurada; no se hizo ninguna solicitud.")
    DATA.mkdir(parents=True, exist_ok=True)
    target = DATA / f"{seed}-p1.json"
    if target.exists():
        raise SystemExit(f"La captura ya existe: {target.name}; no se sobrescribe ni se consulta.")

    params = {
        "filter": f"cites:{seed},to_publication_date:2026-12-12",
        "per_page": "100",
        "cursor": "*",
        "select": "id,doi,title,publication_year,authorships",
    }
    url = "https://api.openalex.org/works?" + urlencode(params)
    safe_url = url.replace("%2A", "*")
    started = datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
    req = Request(url, headers={"Authorization": f"Bearer {api_key}", "Accept": "application/json"})
    status = 0
    error = None
    response = None
    try:
        with urlopen(req, timeout=60) as resp:
            status = resp.status
            response = json.loads(resp.read())
    except HTTPError as exc:
        status = exc.code
        error = f"HTTP {exc.code}; respuesta de proveedor conservada solo como diagnóstico saneado."
    except (URLError, TimeoutError) as exc:
        error = f"Error de conexión: {type(exc).__name__}; no se conservó URL ni cabeceras sensibles."

    completed = datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
    out = {
        "seed_id": seed,
        "seed_identity_from_local_records": ALLOWED_SEEDS[seed],
        "http_status": status,
        "request_started_cdmx": started,
        "request_completed_cdmx": completed,
        "request_url_without_credentials": safe_url,
        "filter": params["filter"],
        "per_page": 100,
        "page": 1,
        "fields": ["id", "doi", "title", "publication_year", "authorships.author.display_name"],
        "error": error,
    }
    if response is not None:
        results = []
        for row in response.get("results", []):
            authors = [
                (a.get("author") or {}).get("display_name", "")
                for a in (row.get("authorships") or [])
            ]
            results.append({
                "citing_openalex_id": (row.get("id") or "").rsplit("/", 1)[-1],
                "doi": row.get("doi") or "",
                "title": row.get("title") or "",
                "publication_year": row.get("publication_year"),
                "authors": authors,
            })
        body = {
            "meta": {"count": (response.get("meta") or {}).get("count")},
            "results": results,
        }
        compact = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
        out.update({
            "declared_total": body["meta"]["count"],
            "returned_rows": len(results),
            "has_more": bool((response.get("meta") or {}).get("next_cursor")),
            "sanitized_page_sha256": hashlib.sha256(compact).hexdigest(),
            "results": results,
        })
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{seed}: HTTP {status or 'sin respuesta'}; captura saneada en {target.relative_to(ROOT)}")
    return 0 if status == 200 else 2


if __name__ == "__main__":
    raise SystemExit(main())
