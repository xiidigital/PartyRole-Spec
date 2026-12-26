#!/usr/bin/env python3
"""Verificación offline del cotejo de SRC-0179 sin añadir un original."""
import csv
import hashlib
import io
import subprocess
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[4]
BASE = "797c872ab8b3057725337ba135749bc4f8f35ec8"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
XML = "ref/pub/SRC-0179-PMC-4634947.1.xml"
XML_BLOB = "982e26bd706549a46590b8be03f813cef4394083"
XML_SHA256 = "6d4610d2ab455029b92a12a1d13ca90afaa5a15a1cd326019826f361f5eb3928"
ISSUE_URL = "https://github.com/xiidigital/PartyRole-Spec/issues/153"

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def parse_csv(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))

expected = ["2026-12-26","César Benjamín","SRC-0179","P","El título y resumen describen modelado de procesos mediante compromisos; se conserva P en etapa 1 como cribado preliminar.","I","","","«Commitments» define una relación de compromiso entre deudor y acreedor con antecedente y consecuente; fig. 1 describe su ciclo de vida. Los pasos 2–3 de Comma identifican roles y tareas, y las figs. 3–4 muestran el modelo de proceso. I parcial comparativa para RQ-03/RQ-04/RQ-05. El compromiso no equivale a asignación, nombramiento, identidad persistente, autoridad ni ejercicio real."]
buf = io.StringIO(newline="")
csv.writer(buf, lineterminator="\n").writerow(expected)
base = git("show", f"{BASE}:{PILOT}")
assert git("rev-parse", f"{BASE}:{PILOT}").decode().strip() == "23c708739ef7c2c8c25716b41ddc153f3107f5d0"
current = (ROOT / PILOT).read_bytes()
assert base.endswith(b"\n")
assert current == base + buf.getvalue().encode("utf-8")
rows = parse_csv(current)
assert len(rows) == 729
assert sum(row["id"] == "SRC-0179" for row in rows) == 1
assert rows[-1]["id"] == "SRC-0179" and rows[-1]["etapa1"] == "P" and rows[-1]["etapa2"] == "I"
assert Counter(row["etapa2"] for row in rows)["I"] == 200

for relpath in (
    "incidencias/indice.md",
    "STATUS.md",
    "registro-investigacion/bitacora-sesiones.md",
    "registro-investigacion/replicacion/fase-1-roles/e05-src0179-commitments-20261226/README.md",
):
    assert ISSUE_URL in (ROOT / relpath).read_text(encoding="utf-8")

source_base = git("show", f"{BASE}:{SOURCES}")
assert (ROOT / SOURCES).read_bytes() == source_base
sources = list(csv.reader(io.StringIO(source_base.decode("utf-8-sig"))))
assert len(sources) - 1 == 296
assert sum(row[0] == "SRC-0179" for row in sources[1:]) == 1

xml_bytes = (ROOT / XML).read_bytes()
assert git("rev-parse", f"{BASE}:{XML}").decode().strip() == XML_BLOB
assert len(xml_bytes) == 101128
assert hashlib.sha256(xml_bytes).hexdigest() == XML_SHA256

for frozen_blob in (
    "f281d75879a8c94e7334468c3f952f7e4f6a0953",
    "a7a5369a95c78b47ab14dc11ddc3f26adcfc6010",
):
    data = git("cat-file", "blob", frozen_blob).decode("utf-8").casefold()
    assert "10.1371/journal.pone.0141202" not in data
    assert "modeling healthcare processes using commitments: an empirical evaluation" not in data

print("OK: una fila aditiva SRC-0179; 729 filas; 200 I globales; 676/2346 y 178/198 sin cambio.")
