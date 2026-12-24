#!/usr/bin/env python3
"""Verifica offline las dos copias privadas de #202 sin mostrar su contenido."""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MANIFEST = BASE / "custodia-privada.csv"
EXPECTED = {
    "M-SIG-GOD-02": {
        "pages": 30,
        "sections": {9: "6.1.2", 11: "6.1.3", 15: "6.2.2", 18: "6.2.3"},
    },
    "L-SIG-GGD-04": {
        "pages": 32,
        "sections": {
            11: "5.1.2",
            15: "5.3 Usuarios, roles y permisos",
            19: "5.7 Trazabilidad",
        },
    },
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def run_capture(args: list[str]) -> str:
    try:
        return subprocess.run(args, check=True, capture_output=True, text=True).stdout
    except FileNotFoundError as exc:
        fail(f"falta el programa requerido: {exc.filename}")
    except subprocess.CalledProcessError:
        fail(f"falló una comprobación PDF ({Path(args[0]).name}); no se muestra su salida")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--private-root", required=True, type=Path,
        help="raíz privada que contiene la ruta ref/pub/ indicada por el manifiesto",
    )
    args = parser.parse_args()
    root = args.private_root.expanduser().resolve()
    if not root.is_dir():
        fail("la raíz privada no existe o no es un directorio")

    with MANIFEST.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != len(EXPECTED) or {r["identificador_documento"] for r in rows} != set(EXPECTED):
        fail("el manifiesto no contiene exactamente los dos documentos esperados")

    for row in rows:
        doc = row["identificador_documento"]
        spec = EXPECTED[doc]
        relative = Path(row["ruta_privada_relativa"])
        if relative.is_absolute() or ".." in relative.parts:
            fail(f"ruta privada relativa inválida para {doc}")
        path = (root / relative).resolve()
        if root not in path.parents or not path.is_file():
            fail(f"no se encontró la copia privada indicada para {doc}")
        if path.stat().st_size != int(row["bytes"]):
            fail(f"tamaño distinto al manifiesto para {doc}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            fail(f"SHA-256 distinto al manifiesto para {doc}")

        info = run_capture(["pdfinfo", str(path)])
        match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
        if not match or int(match.group(1)) != int(row["paginas_pdf"]) or int(match.group(1)) != spec["pages"]:
            fail(f"número de páginas distinto al manifiesto para {doc}")

        for page, heading in spec["sections"].items():
            extracted = run_capture([
                "pdftotext", "-f", str(page), "-l", str(page), "-layout", str(path), "-"
            ])
            if heading not in extracted:
                fail(f"no se confirmó el localizador hoja {page} de {doc}")
        print(f"OK {doc}: tamaño, SHA-256, {spec['pages']} hojas y localizadores")

    print(f"PASS: {len(rows)} documentos; no se imprime texto PDF ni ruta privada")


if __name__ == "__main__":
    main()
