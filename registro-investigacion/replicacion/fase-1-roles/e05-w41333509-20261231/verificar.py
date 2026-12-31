#!/usr/bin/env python3
"""Valida una propuesta E-05 sin leer ni incluir el PDF privado."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CASE = ROOT / "registro-investigacion/replicacion/fase-1-roles/e05-w41333509-20261231"
ID = "SRC-0476"
DOI = "10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e"

def rows(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

def main():
    decision = json.loads((CASE / "decision.json").read_text(encoding="utf-8"))
    catalog = rows(ROOT / "02-bibliografia/fuentes.csv")
    pilot = rows(ROOT / "registro-investigacion/piloto.csv")
    source_rows = [r for r in catalog if r["id"] == ID]
    pilot_rows = [r for r in pilot if r["id"] == "W41333509"]
    assert len(source_rows) == 1 and len(pilot_rows) == 1
    source, item = source_rows[0], pilot_rows[0]
    assert source["doi"] == DOI and source["status"] == "I parcial etapa 2 propuesta"
    assert item["id"] == "W41333509"
    assert item["etapa1"] == "P" and item["etapa2"] == "I"
    assert decision["decision"]["fixed_identity"] == "W41333509"
    assert decision["decision"]["pilot_id"] == "W41333509"
    assert decision["decision"]["stage1"].startswith("P")
    assert decision["decision"]["stage2_proposed"] == "I parcial"
    assert decision["source"]["source_id"] == ID
    assert decision["rights"]["pdf_included"] is False
    assert decision["rights"]["redistribution_claim"] is False
    assert decision["projection_if_integrated"]["fixed_definitive_after"] == 816
    assert decision["projection_if_integrated"]["pending_after"] == 1530
    assert not (ROOT / "ref/pub/SRC-0476_de-jong-2013.pdf").exists()
    assert "https://doi.org/" + DOI in decision["source"]["public_locator"]
    source_keys = set(decision["source"])
    assert "sha256" not in source_keys and "local_path" not in source_keys and "acquisition_url" not in source_keys
    print("OK: W41333509; P etapa 1; I parcial etapa 2; DOI y proyección verificados; PDF, hash y datos de custodia ausentes")

if __name__ == "__main__":
    main()
