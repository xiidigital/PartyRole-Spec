#!/usr/bin/env python3
"""Comprueba copias locales ref/pub contra el manifiesto privado sin exponer hashes."""
from __future__ import annotations

import hashlib
import json
import subprocess
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
PRIVATE = ROOT / "ref/priv/e05-custodia-textos-20261225"
EXPECTED = {
    "SRC-S-0262": "ref/pub/SRC-0283_casanovas-2012.pdf",
    "SRC-S-0234": "ref/pub/SRC-0285_font-participacion-1990.pdf",
    "SRC-059": "ref/pub/SRC-0286_franco-estevao-2010.pdf",
}


def main() -> None:
    manifests = list(PRIVATE.glob("*manifest*.json"))
    if len(manifests) != 1:
        raise SystemExit("custodia local no verificable: falta el manifiesto de custodia")
    manifest = json.loads(manifests[0].read_text(encoding="utf-8"))
    entries = {item["identity"]: item for item in manifest.get("sources", [])}
    if set(EXPECTED) - set(entries):
        raise SystemExit("custodia local no verificable: falta una identidad en el manifiesto")
    for identity, public_rel in EXPECTED.items():
        item = entries[identity]
        private_file = PRIVATE / item["filename"]
        local_file = ROOT / public_rel
        if not private_file.is_file() or not local_file.is_file():
            raise SystemExit(f"custodia local no verificable para {identity}: falta una copia")
        private_bytes = private_file.read_bytes()
        local_bytes = local_file.read_bytes()
        expected_hash = item.get("sha256", "")
        if len(private_bytes) != item.get("bytes") or hashlib.sha256(private_bytes).hexdigest() != expected_hash:
            raise SystemExit(f"custodia local no verificable para {identity}: manifiesto inconsistente")
        if local_bytes != private_bytes:
            raise SystemExit(f"custodia local no verificable para {identity}: las copias difieren")
        tracked = subprocess.run(
            ["git", "-C", str(ROOT), "ls-files", "--error-unmatch", public_rel],
            capture_output=True, text=True,
        )
        if tracked.returncode == 0:
            raise SystemExit(f"custodia local no verificable para {identity}: el original está rastreado por Git")
    print("OK: 3 copias exactas en ref/pub, cotejadas localmente y excluidas de Git; no se imprimen huellas.")


if __name__ == "__main__":
    main()
