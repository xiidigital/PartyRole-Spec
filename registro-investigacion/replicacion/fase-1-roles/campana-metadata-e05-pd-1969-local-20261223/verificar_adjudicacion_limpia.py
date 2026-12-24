#!/usr/bin/env python3
"""Reproduce adjudicación y controles en un directorio temporal limpio, sin red."""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FILES = [
    "adjudicar_respuestas.py",
    "respuestas-reconstruidas-1708.csv",
    "adjudicacion-lotes-L01-L05.csv",
    "adjudicacion-lotes-L01-L05-manifest.json",
    "adjudicacion-lotes-L06-L10.csv",
    "adjudicacion-lotes-L06-L10-manifest.json",
    "adjudicacion-lotes-L11-L14.csv",
    "adjudicacion-lotes-L11-L14-manifest.json",
    "adjudicacion-lotes-L15-L18.csv",
    "adjudicacion-lotes-L15-L18-manifest.json",
    "transport-manifest.json",
    "respuestas-reconstruidas-manifest.json",
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    expected = sha(ROOT / "adjudicacion-propuesta-1708.csv")
    with tempfile.TemporaryDirectory(prefix="e05-adjudicacion-clean-") as td:
        clean = Path(td)
        for name in FILES:
            shutil.copy2(ROOT / name, clean / name)
        proc = subprocess.run(
            [sys.executable, "-B", "adjudicar_respuestas.py"],
            cwd=clean,
            check=True,
            text=True,
            capture_output=True,
        )
        actual = sha(clean / "adjudicacion-propuesta-1708.csv")
        if actual != expected:
            raise SystemExit(f"salida limpia distinta: {actual} != {expected}")
        m = json.loads((clean / "adjudicacion-propuesta-manifest.json").read_text(encoding="utf-8"))
        if m["filas"] != 1708 or m["decisiones_propuestas"] != {"P": 1690, "E1": 18}:
            raise SystemExit("saldo o denominador de salida limpia incorrecto")
        print(json.dumps({"ok": True, "filas": m["filas"], "decisiones": m["decisiones_propuestas"], "output_sha256": actual, "negative_tests": m["negative_tests"], "reproduction_stdout": proc.stdout.strip()}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
