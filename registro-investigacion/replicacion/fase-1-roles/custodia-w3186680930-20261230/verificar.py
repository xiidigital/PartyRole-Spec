#!/usr/bin/env python3
"""Verifica tamaño, SHA-256 y número de páginas del PDF preservado."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CASE = ROOT / "registro-investigacion/replicacion/fase-1-roles/custodia-w3186680930-20261230"

def main() -> None:
    manifest = json.loads((CASE / "manifest.json").read_text(encoding="utf-8"))
    pdf = ROOT / manifest["local_path"]
    data = pdf.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert len(data) == manifest["bytes"], (len(data), manifest["bytes"])
    assert digest == manifest["sha256"], (digest, manifest["sha256"])
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True, text=True).stdout
    match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
    assert match, "pdfinfo no informó el número de páginas"
    pages = int(match.group(1))
    assert pages == manifest["pages"], (pages, manifest["pages"])
    assert manifest["scientific_status"].startswith("P;")
    assert manifest["catalog_row_added"] is False
    assert manifest["pilot_changed"] is False and manifest["counts_changed"] is False
    print(f"OK: {len(data)} bytes; SHA-256 {digest}; {pages} páginas; estado P; sin cambio de catálogo/piloto/conteos")

if __name__ == "__main__":
    main()
