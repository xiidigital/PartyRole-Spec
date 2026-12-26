#!/usr/bin/env python3
"""Verifica copias CC BY exactas y que el bloque no altere decisiones históricas."""

from __future__ import annotations

import csv
import hashlib
import json
import subprocess
from pathlib import Path


BASE = "3216065e3304241f4d1c43ae3d82985fe0a4ccc7"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE / "manifest.json"
PILOT = Path("registro-investigacion/piloto.csv")
SOURCES = Path("02-bibliografia/fuentes.csv")
BIB = Path("02-bibliografia/referencias.bib")
INVENTORY = Path(
    "registro-investigacion/replicacion/fase-1-roles/"
    "campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv"
)


def base_bytes(path: Path) -> bytes:
    return subprocess.check_output(
        ["git", "show", f"{BASE}:{path.as_posix()}"], cwd=ROOT
    )


def comprobar_pdf(root: Path, record: dict) -> None:
    path = root / record["archivo"]
    if not path.is_file():
        raise ValueError(f"Falta el PDF: {record['archivo']}")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != record["sha256"]:
        raise ValueError(f"Huella divergente: {record['archivo']}")
    info = subprocess.check_output(["pdfinfo", str(path)], text=True)
    pages_line = next(line for line in info.splitlines() if line.startswith("Pages:"))
    if int(pages_line.split(":", 1)[1].strip()) != record["paginas_pdf"]:
        raise ValueError(f"Número de páginas incorrecto: {record['archivo']}")
    page = subprocess.check_output(
        ["pdftotext", "-f", "1", "-l", "1", "-layout", str(path), "-"],
        text=True,
    )
    if " ".join(record["titulo"].split()) not in " ".join(page.split()):
        raise ValueError(f"Título no verificado: {record['archivo']}")
    if "Creative Commons License Attribution 4.0 International (CC BY 4.0)" not in page:
        raise ValueError(f"Licencia literal no verificada: {record['archivo']}")


def verificar(root: Path = ROOT) -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest["base_commit"] != BASE:
        raise ValueError("La base del manifiesto no coincide.")
    if (root / PILOT).read_bytes() != base_bytes(PILOT):
        raise ValueError("El piloto cambió respecto de la base integrada.")
    with (root / PILOT).open(encoding="utf-8-sig", newline="") as stream:
        pilot_rows = list(csv.DictReader(stream))
    if sum(row["etapa2"] == "I" for row in pilot_rows) != 195:
        raise ValueError("El conteo histórico de etapa 2 I no es 195.")

    source_bytes = (root / SOURCES).read_bytes()
    if not source_bytes.startswith(base_bytes(SOURCES)):
        raise ValueError("El prefijo histórico de fuentes.csv cambió.")
    with (root / SOURCES).open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    additions = rows[-2:]
    if [row["id"] for row in additions] != ["SRC-0309", "SRC-0310"]:
        raise ValueError("Las dos filas añadidas al catálogo no son exactas.")
    if len(rows) != 293 or len({row["id"] for row in rows}) != len(rows):
        raise ValueError("El catálogo tiene un total inesperado o IDs duplicados.")
    expected_urls = {
        "SRC-0309": "https://ceur-ws.org/Vol-4129/short3.pdf",
        "SRC-0310": "https://ceur-ws.org/Vol-4246/llms4kgoe-9.pdf",
    }
    for row in additions:
        if row["url"] != expected_urls[row["id"]] or row["doi"]:
            raise ValueError(f"URL o DOI de edición no exacto: {row['id']}")

    bib_bytes = (root / BIB).read_bytes()
    old_bib = base_bytes(BIB)
    if not bib_bytes.startswith(old_bib):
        raise ValueError("El prefijo histórico de referencias.bib cambió.")
    bib_tail = bib_bytes[len(old_bib):].decode("utf-8")
    if bib_tail.count("@inproceedings{SRC0309,") != 1 or bib_tail.count("@inproceedings{SRC0310,") != 1:
        raise ValueError("Las dos entradas BibTeX no aparecen exactamente una vez.")

    with (root / INVENTORY).open(encoding="utf-8-sig", newline="") as stream:
        inventory = {row["identidad"]: row for row in csv.DictReader(stream)}
    for work_id in ("W7135890419", "W7157077791"):
        row = inventory[work_id]
        if row["decision_actual"] != "P" or row["decision_origen"] != "P_PENDIENTE":
            raise ValueError(f"El saldo histórico de {work_id} cambió.")

    for record in manifest["fuentes"]:
        comprobar_pdf(root, record)
    print("OK: piloto byte idéntico con 195 I en etapa 2; prefijos bibliográficos intactos; 2 PDFs CC BY 4.0 exactos; P conservada.")


if __name__ == "__main__":
    verificar()
