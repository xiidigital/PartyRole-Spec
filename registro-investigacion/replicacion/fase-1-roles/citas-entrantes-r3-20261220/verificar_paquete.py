#!/usr/bin/env python3
"""Verificación offline y de solo lectura del corte de cuatro semillas."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEEDS = {
    "W7138911676": (0, 0),
    "W4404868183": (2, 2),
    "W7241990778": (0, 0),
    "W7134900205": (0, 0),
}


def main() -> int:
    pair_ids: list[str] = []
    total_declared = 0
    total_rows = 0
    for seed, (declared, rows) in SEEDS.items():
        path = ROOT / "datos" / f"{seed}-p1.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["seed_id"] == seed, (seed, data.get("seed_id"))
        assert data["http_status"] == 200, (seed, data["http_status"])
        assert data["declared_total"] == declared, (seed, data["declared_total"])
        assert data["returned_rows"] == rows == len(data["results"]), seed
        assert data["has_more"] is False, seed
        assert data["filter"] == f"cites:{seed},to_publication_date:2026-12-12", seed
        assert data["per_page"] == 100 and data["page"] == 1, seed
        assert "next_cursor" not in json.dumps(data), seed
        assert "Authorization" not in json.dumps(data), seed
        if rows < 100:
            assert data["has_more"] is False, seed
        for row in data["results"]:
            assert set(row) == {"citing_openalex_id", "doi", "title", "publication_year", "authors"}
            assert row["citing_openalex_id"].startswith("W")
            assert row["title"] and row["publication_year"] and row["authors"]
            pair_ids.append(row["citing_openalex_id"])
        total_declared += declared
        total_rows += rows

    assert len(pair_ids) == total_rows == 2
    assert len(set(pair_ids)) == 2

    with (ROOT / "cribado-r3.csv").open(encoding="utf-8", newline="") as f:
        screened = list(csv.DictReader(f))
    assert len(screened) == 2
    assert {r["citing_openalex_id"] for r in screened} == set(pair_ids)
    assert {r["stage1_decision"] for r in screened} == {"P", "E1"}
    by_id = {r["citing_openalex_id"]: r for r in screened}
    assert by_id["W7166826703"]["stage1_decision"] == "P"
    assert by_id["W7166826703"]["formal_inclusion"] == "no elegible tras etapa 2"
    assert by_id["W7166826703"]["stage2_status"].startswith("E1")
    assert by_id["W7118111458"]["stage1_decision"] == "E1"
    assert by_id["W7118111458"]["stage2_status"] == "no evaluada; solo título/metadatos"
    for row in screened:
        assert row["reason"] and row["stage2_status"] and row["formal_inclusion"]

    print(
        "VERIFICADO: 4 semillas (3 ceros HTTP 200, 2 filas declaradas/devueltas en 1 página), "
        "2 IDs únicos, cribado completo, 1 P titular→E1 texto y 1 E1 titular; "
        "sin páginas pendientes ni inclusión formal."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
