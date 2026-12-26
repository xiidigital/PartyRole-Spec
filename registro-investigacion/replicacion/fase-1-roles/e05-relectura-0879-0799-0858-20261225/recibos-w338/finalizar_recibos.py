#!/usr/bin/env python3
"""Construye manifest y checksums desde respuestas ya archivadas; sin red."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGETS = [
    "W4381888725", "W7215567094", "W2766479452", "W7239690225",
    "W7161129002", "W7213994258", "W127870036", "W2106046707",
    "W4235234849", "W4283727054", "W4399357471", "W4391660785",
]
LOST = "W4381888725"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    with (ROOT / "ledger.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    terminal = sorted({r["target_w"] for r in rows if r["terminal"] == "true"})
    works = set()
    pairs = 0
    raw_summaries = []
    for row in rows:
        if not row["raw_file"]:
            continue
        path = ROOT / row["raw_file"]
        raw = path.read_bytes()
        obj = json.loads(raw)
        for item in obj.get("results", []):
            wid = item.get("id", "").rstrip("/").split("/")[-1]
            if wid:
                works.add(wid)
        pairs += int(row["exact_edges"])
        raw_summaries.append({
            "target_w": row["target_w"],
            "page": int(row["page"]),
            "http_status": int(row["http_status"]),
            "raw_file": row["raw_file"],
            "raw_bytes": int(row["raw_bytes"]),
            "raw_sha256": row["raw_sha256"],
            "results": int(row["results"]),
            "exact_edges": int(row["exact_edges"]),
            "terminal": row["terminal"] == "true",
        })
    manifest = {
        "schema": "e05-receipts-w338-v1",
        "targets_exact": TARGETS,
        "cutoff": "2026-12-12",
        "filter": "cites:WID,to_publication_date:2026-12-12",
        "per_page": 100,
        "fields": "id,doi,title,publication_year,authorships,referenced_works,primary_location,type,publication_date",
        "api_key_location": "Authorization: Bearer; value not written to URL, logs, or files",
        "terminal_targets": terminal,
        "terminal_count": len(terminal),
        "attempted_targets": sorted(TARGETS),
        "attempted_response_not_archived": [LOST],
        "unique_citing_work_ids": len(works),
        "exact_edges": pairs,
        "requests_archived": raw_summaries,
        "stopped_on_auth_or_rate_limit": any(r["http_status"] in {"401", "403", "429"} for r in rows),
        "receipt_coverage_base": "164/193",
        "receipt_coverage_candidate": "175/193; 18 pendientes; W4381888725 desconocido/no reintentado",
        "publicly_reproducible_from_raw": True,
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    files = [p for p in ROOT.rglob("*") if p.is_file() and p.name != "SHA256SUMS"]
    entries = [f"{digest(path.read_bytes())}  {path.relative_to(ROOT).as_posix()}\n" for path in sorted(files)]
    (ROOT / "SHA256SUMS").write_text("".join(entries), encoding="utf-8")
    print(f"OK: {len(terminal)}/12 terminales, {pairs} aristas exactas, {len(works)} citantes únicos; manifest y sums rehechos offline.")


if __name__ == "__main__":
    main()
