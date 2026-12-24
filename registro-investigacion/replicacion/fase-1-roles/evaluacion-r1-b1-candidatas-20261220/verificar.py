#!/usr/bin/env python3
"""Verificador offline de procedencia y estado de cinco decisiones etapa 2."""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[3]
EXPECTED = {
    "W4206325157": (1, 1, "10.3233/FAIA210371"),
    "W3161906559": (0, 1, "10.1016/j.datak.2021.101891"),
    "W2998269553": (2, 1, "10.48550/arXiv.1912.11599"),
    "W2133727307": (1, 1, "10.5381/jot.2007.6.2.a1"),
    "W3204449497": (1, 1, ""),
}


def main() -> int:
    r1_path = REPO / "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv"
    r2_path = REPO / "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl"

    r1 = {}
    with r1_path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            wid = row.get("citing_openalex_id", "")
            if wid in EXPECTED:
                r1[wid] = r1.get(wid, 0) + 1

    r2 = {}
    with r2_path.open(encoding="utf-8", newline="") as f:
        for line in f:
            row = json.loads(line)
            wid = (row.get("citing_work") or {}).get("openalex_id", "")
            if wid in EXPECTED:
                r2[wid] = r2.get(wid, 0) + 1

    with (ROOT / "decisiones-etapa2.csv").open(encoding="utf-8", newline="") as f:
        decisions = list(csv.DictReader(f))
    assert len(decisions) == len(EXPECTED)
    assert {row["openalex_id"] for row in decisions} == set(EXPECTED)
    for row in decisions:
        wid = row["openalex_id"]
        expected_r1, expected_r2, doi = EXPECTED[wid]
        actual = (r1.get(wid, 0), r2.get(wid, 0))
        assert actual == (expected_r1, expected_r2), (wid, actual)
        assert (row["doi"] or "") == doi, wid
        assert int(row["r1_pairs"]) == expected_r1, wid
        assert int(row["r2_pairs"]) == expected_r2, wid
        assert int(row["total_pairs"]) == expected_r1 + expected_r2, wid
        assert row["stage1_decision"] == "P", wid
        assert row["stage2_decision"] == "P", wid
        assert row["formal_inclusion"].startswith("no;"), wid
        assert row["stage1_basis"] and row["stage2_reason"] and row["source_locators"], wid
        assert row["r2_b1_priority"] == ("sí" if wid == "W3161906559" else "no"), wid
    assert "resumen editorial" in next(r for r in decisions if r["openalex_id"] == "W3161906559")["stage1_basis"]

    assert sum(int(r["total_pairs"]) for r in decisions) == 10
    print("VERIFICADO: 5 obras distintas; 10 pares R1/R2 conciliados por ID; 5 P de etapa 2; 0 inclusiones formales.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
