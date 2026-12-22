#!/usr/bin/env python3
"""Compatibilidad: ejecuta el verificador corregido del consolidado E-05."""
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).resolve().parents[1]/"consolidado-cierre-e05-20261222"/"verificar.py"),run_name="__main__")
