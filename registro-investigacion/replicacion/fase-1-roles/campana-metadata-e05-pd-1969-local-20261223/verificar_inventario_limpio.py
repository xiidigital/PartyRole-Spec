#!/usr/bin/env python3
"""Comprueba el inventario desde un checkout temporal con otro nombre, sin red."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PKG_REL = Path("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223")
SOURCE_RELS = [
    Path("registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/cribado-1467.csv"),
    Path("registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicacion-final.csv"),
    Path("registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/formalizacion-8-e1.csv"),
    Path("registro-investigacion/replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/consultas-dirigidas-openalex-13-20261223/dictamenes-e05-13.csv"),
    Path("registro-investigacion/replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/impedimentos-sin-reintento-2.csv"),
]
PKG_FILES = [
    "construir.py", "inventario-pd-1969.csv", "consultas-planificadas-si-autorizacion.csv",
    "lotes-disjuntos.csv", "manifest.json", "entradas/resumenes-json-exactos.csv",
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    repo = here.parents[3]
    expected = {name: sha(here / name) for name in PKG_FILES if name != "construir.py"}
    with tempfile.TemporaryDirectory(prefix="e05-renamed-clean-checkout-") as td:
        checkout = Path(td) / "PartyRole-Spec-renamed-clean"
        for rel in SOURCE_RELS:
            dest = checkout / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(repo / rel, dest)
        for name in PKG_FILES:
            src = here / name
            dest = checkout / PKG_REL / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
        cwd = checkout / PKG_REL
        outputs = []
        for command in ("verify", "build", "verify"):
            proc = subprocess.run([sys.executable, "-B", "construir.py", command], cwd=cwd, check=True, text=True, capture_output=True)
            result = json.loads(proc.stdout)
            if result.get("ok") is False:
                raise SystemExit(f"falló {command}: {proc.stdout}")
            outputs.append(command)
        actual = {name: sha(cwd / name) for name in expected}
        if actual != expected:
            raise SystemExit("la reconstrucción limpia cambió salidas del inventario")
        manifest = json.loads((cwd / "manifest.json").read_text(encoding="utf-8"))
        if any(key.startswith("PartyRole-") for key in manifest["source_sha256"]):
            raise SystemExit("source_hashes depende del nombre del checkout")
        print(json.dumps({"ok": True, "checkout_name": checkout.name, "commands": outputs, "outputs_byte_identical": True, "inventory": 1969, "planned": 1708}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
