#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

PKG = Path(__file__).resolve().parent
TARGET = "W137437123"
BASE = "ca7e683c80b1c7d4352dbe78e5a241c2b175b676"
SOURCE = "SRC-0267"
DOI = ""
FIELDS = [
    "citant_openalex_id", "citant_doi", "citant_titulo", "citant_anio",
    "cited_openalex_id", "citant_autores",
]


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    args = parser.parse_args()
    ledger = json.loads((PKG / "ledger.json").read_text(encoding="utf-8"))
    pages = ledger.get("pages", [])
    if len(pages) != 1 or pages[0].get("seed_id") != TARGET:
        raise SystemExit("ledger no identifica una única consulta W137437123")
    raw_path = PKG / "raw" / "W137437123-p001.json"
    payload = json.loads(raw_path.read_text(encoding="utf-8"))
    result = payload.get("results", [])
    pairs = []
    for work in result:
        pairs.append({
            "citant_openalex_id": (work.get("id") or "").rsplit("/", 1)[-1],
            "citant_doi": work.get("doi") or "",
            "citant_titulo": work.get("title") or "",
            "citant_anio": str(work.get("publication_year") or ""),
            "cited_openalex_id": TARGET,
            "citant_autores": "; ".join(
                author.get("author", {}).get("display_name", "")
                for author in work.get("authorships", [])
            ),
        })
    with (PKG / "pares-entrantes.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(pairs)
    page = pages[0]
    manifest = {
        "base_main": BASE,
        "selection_candidate": {
            "identity": "W2903799494",
            "source_id": "SRC-0270",
            "prior_proposal": "E2 propuesta en #131/8070306424",
            "candidate_decision": "I parcial",
            "scope": "parte, participación y posición contextual derivada de relaciones",
            "copy_version": "copia pública expurgada del repositorio; la copia declara versión UNSPECIFIED",
            "work_doi": "10.22024/UniKent/01.02.69133",
            "receipt_query": "no consultado en este paquete",
        },
        "receipt_target": {
            "openalex_id": TARGET,
            "doi": DOI,
            "source_id": SOURCE,
            "pilot_status_in_base": "I",
        },
        "query": page,
        "results": {
            "terminal_receipts_added": 1,
            "citation_pairs": len(pairs),
            "unique_citing_ids": len({pair["citant_openalex_id"] for pair in pairs}),
            "counts_by_target": {TARGET: len(pairs)},
        },
        "coverage_before_candidate": {
            "confirmed": 156,
            "denominator": 161,
            "pending": ["ECGI", "SRC-S-0285", "SRC-S-0316", "SRC-S-0332", TARGET],
        },
        "coverage_after_candidate": {
            "confirmed": 157,
            "denominator": 162,
            "pending": ["ECGI", "SRC-S-0285", "SRC-S-0316", "SRC-S-0332", "W2903799494"],
        },
        "selection_counts_after_candidate": {
            "pilot_rows": 666,
            "sources_rows": 255,
            "included_stage2": 162,
            "historical_decisions": 613,
            "historical_denominator": 2346,
            "historical_pending": 1733,
            "otras_pending": 161,
        },
        "decision_boundary": "Un recibo terminal solo acredita el resultado del índice para el W exacto. La fuente SRC-S-0095 es una I parcial comparativa, no un modelo formal de asignación de rol o autoridad. Las copias privadas no se publican.",
    }
    write_json(PKG / "manifest.json", manifest)
    files = sorted(path for path in PKG.rglob("*") if path.is_file() and path.name != "SHA256SUMS")
    lines = [f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(PKG).as_posix()}" for path in files]
    (PKG / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Construido desde respuesta congelada: {len(pairs)} pares; 1 recibo terminal")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
