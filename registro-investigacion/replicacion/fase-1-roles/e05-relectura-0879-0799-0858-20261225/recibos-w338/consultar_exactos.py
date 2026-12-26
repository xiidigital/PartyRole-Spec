#!/usr/bin/env python3
"""Captura recibos propios de 12 W exactos; no amplía semillas ni reintenta errores."""
from __future__ import annotations

import csv
import datetime as dt
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
TARGETS = [
    "W4381888725", "W7215567094", "W2766479452", "W7239690225",
    "W7161129002", "W7213994258", "W127870036", "W2106046707",
    "W4235234849", "W4283727054", "W4399357471", "W4391660785",
]
CUTOFF = "2026-12-12"
ATTEMPTED_NOT_ARCHIVED = "W4381888725"
FIELDS = "id,doi,title,publication_year,authorships,referenced_works,primary_location,type,publication_date"


def now_pair() -> tuple[str, str]:
    now = dt.datetime.now(dt.timezone.utc)
    return now.isoformat(), now.astimezone(ZoneInfo("America/Mexico_City")).isoformat()


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def write_ledger(rows: list[dict[str, str]]) -> None:
    path = ROOT / "ledger.csv"
    fields = ["target_w", "page", "http_status", "utc_time", "cdmx_time", "query_without_secret", "cursor_in", "cursor_out", "raw_file", "raw_bytes", "raw_sha256", "results", "exact_edges", "filter_rows", "terminal", "note"]
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    if "--execute" not in sys.argv:
        raise SystemExit("Red de OpenAlex deshabilitada por defecto; use --execute solo para la allowlist fijada en el script.")
    key = os.environ.get("OPENALEX_API_KEY")
    if not key:
        raise SystemExit("OPENALEX_API_KEY no está presente; no se hizo ninguna consulta.")
    if any((ROOT / name).exists() for name in ("ledger.csv", "manifest.json", "SHA256SUMS")):
        raise SystemExit("El destino ya contiene evidencia; no se sobrescribe ni se repiten consultas.")
    response_root = ROOT / "responses"
    if response_root.exists() and any(response_root.rglob("*.json")):
        raise SystemExit("Ya hay respuestas archivadas; no se sobrescribe ni se repiten consultas.")
    (ROOT / "responses").mkdir(parents=True, exist_ok=True)
    for target in TARGETS:
        (ROOT / "responses" / target).mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, str]] = []
    work_ids: set[str] = set()
    terminal_targets: set[str] = set()
    stop_all = False
    rows.append({
        "target_w": ATTEMPTED_NOT_ARCHIVED,
        "page": "1",
        "http_status": "unknown",
        "utc_time": "",
        "cdmx_time": "",
        "query_without_secret": f"filter=cites:{ATTEMPTED_NOT_ARCHIVED},to_publication_date:{CUTOFF}&per-page=100&cursor=*&select={FIELDS}",
        "cursor_in": "*",
        "cursor_out": "",
        "raw_file": "",
        "raw_bytes": "0",
        "raw_sha256": "",
        "results": "unknown",
        "exact_edges": "unknown",
        "filter_rows": "",
        "terminal": "false",
        "note": "Una solicitud exacta se intentó antes de crear la carpeta de respuesta; el guardado local falló antes de conservar estado/cuerpo. No se reemitió.",
    })
    for target in TARGETS:
        if target == ATTEMPTED_NOT_ARCHIVED:
            continue
        cursor = "*"
        page = 0
        target_complete = False
        while True:
            page += 1
            params = {
                "filter": f"cites:{target},to_publication_date:{CUTOFF}",
                "per-page": "100",
                "cursor": cursor,
                "select": FIELDS,
            }
            url = "https://api.openalex.org/works?" + urlencode(params)
            request = Request(url, headers={"Authorization": f"Bearer {key}", "Accept": "application/json"})
            utc_time, cdmx_time = now_pair()
            status = 0
            raw = b""
            note = ""
            try:
                with urlopen(request, timeout=60) as response:
                    status = int(response.status)
                    raw = response.read()
            except HTTPError as exc:
                status = int(exc.code)
                raw = exc.read()
                note = f"HTTP {status}; no se reintentó"
            except (URLError, TimeoutError, OSError) as exc:
                status = 0
                note = f"error de transporte {type(exc).__name__}; no se reintentó"
            rel = Path("responses") / target / f"p{page:03d}.json"
            rel.parent.mkdir(parents=True, exist_ok=True)
            (ROOT / rel).write_bytes(raw)
            parsed = None
            try:
                parsed = json.loads(raw) if raw else None
            except json.JSONDecodeError:
                note = (note + "; cuerpo no JSON").strip("; ")
            results = parsed.get("results", []) if isinstance(parsed, dict) else []
            meta = parsed.get("meta", {}) if isinstance(parsed, dict) else {}
            next_cursor = meta.get("next_cursor") if isinstance(meta, dict) else None
            exact_edges = 0
            for item in results:
                wid = item.get("id", "").rstrip("/").split("/")[-1]
                if wid:
                    work_ids.add(wid)
                refs = item.get("referenced_works", [])
                if f"https://openalex.org/{target}" in refs:
                    exact_edges += 1
            oq = meta.get("x_query", {}).get("oqo", {}).get("filter_rows", []) if isinstance(meta, dict) else []
            query_string = urlencode(params)
            rows.append({
                "target_w": target,
                "page": str(page),
                "http_status": str(status),
                "utc_time": utc_time,
                "cdmx_time": cdmx_time,
                "query_without_secret": query_string,
                "cursor_in": cursor,
                "cursor_out": str(next_cursor or ""),
                "raw_file": str(rel),
                "raw_bytes": str(len(raw)),
                "raw_sha256": digest(raw),
                "results": str(len(results)),
                "exact_edges": str(exact_edges),
                "filter_rows": json.dumps(oq, ensure_ascii=False, separators=(",", ":")),
                "terminal": "true" if status == 200 and not next_cursor else "false",
                "note": note,
            })
            if status in (401, 403, 429):
                stop_all = True
                note = f"HTTP {status}; se detuvo la campaña exacta y no se reintentó"
                rows[-1]["note"] = note
                break
            if status != 200 or not next_cursor:
                target_complete = status == 200 and not next_cursor
                break
            cursor = str(next_cursor)
            time.sleep(0.15)
        if target_complete:
            terminal_targets.add(target)
        if stop_all:
            break
        time.sleep(0.15)
    write_ledger(rows)
    manifest = {
        "schema": "e05-receipts-w338-v1",
        "targets_exact": TARGETS,
        "cutoff": CUTOFF,
        "filter": "cites:WID,to_publication_date:2026-12-12",
        "per_page": 100,
        "fields": FIELDS,
        "api_key_location": "Authorization: Bearer; value not written to URL, logs, or files",
        "terminal_targets": sorted(terminal_targets),
        "terminal_count": len(terminal_targets),
        "attempted_targets": sorted({r["target_w"] for r in rows}),
        "attempted_response_not_archived": [ATTEMPTED_NOT_ARCHIVED],
        "unique_citing_work_ids": len(work_ids),
        "exact_edges": sum(int(r["exact_edges"]) for r in rows if r["exact_edges"].isdigit()),
        "requests": len(rows),
        "stopped_on_auth_or_rate_limit": stop_all,
        "publicly_reproducible_from_raw": True,
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sums = []
    for path in sorted(p for p in ROOT.rglob("*") if p.is_file() and p.name != "SHA256SUMS"):
        sums.append(f"{digest(path.read_bytes())}  {path.relative_to(ROOT).as_posix()}\n")
    (ROOT / "SHA256SUMS").write_text("".join(sums), encoding="utf-8")
    print(f"OK: {len(terminal_targets)}/{len(TARGETS)} terminales; 1 respuesta perdida por fallo local no repetida; {len(rows)-1} páginas HTTP archivadas.")


if __name__ == "__main__":
    main()
