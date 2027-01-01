#!/usr/bin/env python3
"""Verifica la custodia byte a byte y los metadatos físicos declarados."""
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CASE = ROOT / "registro-investigacion/replicacion/fase-1-roles/custodia-w7239712623-20261230"
MANIFEST = CASE / "manifest.json"
PDF = ROOT / "ref/pub/SRC-0473_moher-2026.pdf"


def bytes_at(path: Path) -> bytes:
    if path.is_file():
        return path.read_bytes()
    relative = path.relative_to(ROOT).as_posix()
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"HEAD:{relative}"])


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    data = bytes_at(PDF)
    actual_sha = hashlib.sha256(data).hexdigest()
    assert len(data) == manifest["bytes"], (len(data), manifest["bytes"])
    assert actual_sha == manifest["sha256"], (actual_sha, manifest["sha256"])
    assert data.startswith(b"%PDF-") and b"%%EOF" in data[-2048:]
    assert manifest["access_date"] == "2026-12-30"
    assert manifest["reading_level"]["full_text_read"] is False
    assert "lectura selectiva" in manifest["reading_level"]["scope"].lower()
    assert manifest["scientific_state"].startswith("P;")

    info = subprocess.run(["pdfinfo", "-"], input=data, check=True, capture_output=True).stdout.decode()
    pages_match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
    assert pages_match, "pdfinfo no reportó el total de páginas"
    pages = int(pages_match.group(1))
    assert pages == manifest["pages"], (pages, manifest["pages"])

    sums = (CASE / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    entries = {}
    for line in sums:
        digest, path = line.split(maxsplit=1)
        entries[path.lstrip("*")] = digest
    for path in (
        "ref/pub/SRC-0473_moher-2026.pdf",
        "registro-investigacion/replicacion/fase-1-roles/custodia-w7239712623-20261230/README.md",
        "registro-investigacion/replicacion/fase-1-roles/custodia-w7239712623-20261230/manifest.json",
        "registro-investigacion/replicacion/fase-1-roles/custodia-w7239712623-20261230/verificar.py",
    ):
        actual = hashlib.sha256(bytes_at(ROOT / path)).hexdigest()
        assert entries.get(path) == actual, (path, entries.get(path), actual)

    print(f"OK: {manifest['source_id']} · {pages} páginas · {len(data)} bytes · SHA-256 {actual_sha}")
    print("OK: manifiesto, PDF y cuatro entradas de SHA256SUMS comprobados")
    print("Límite: verifica custodia y metadatos físicos; no cambia el estado científico ni el catálogo")


if __name__ == "__main__":
    main()
