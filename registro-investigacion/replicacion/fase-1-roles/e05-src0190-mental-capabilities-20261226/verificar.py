#!/usr/bin/env python3
"""Verificación offline del cotejo de SRC-0190 sin añadir un original."""
import csv
import hashlib
import io
import re
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = "fc28cb5e41e2de3ef375f47e1c50379719c85555"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
PDF = "ref/pub/SRC-0190_merrell-etal-2019.pdf"
PDF_BLOB = "bad9c7ac9c63664fa13b5d02bd036b746654ec45"
PDF_SHA256 = "6d768913f059871fdd16a721528ebe46e8388f604832fa4506c42e19db1cc14b"
ISSUE3 = "https://github.com/xiidigital/PartyRole-Spec/issues/3"
PR224 = "https://github.com/xiidigital/PartyRole-Spec/pull/224"
FROZEN = (
    "f281d75879a8c94e7334468c3f952f7e4f6a0953",
    "a7a5369a95c78b47ab14dc11ddc3f26adcfc6010",
)

def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def parse_csv(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))

def has_openalex_id(value):
    return re.search(r"(?<![A-Za-z0-9])W[0-9]+(?![A-Za-z0-9])", value) is not None

assert not has_openalex_id("CEUR-WS Vol. 2931 paper 25")
assert has_openalex_id("W123")

expected = [
    "2026-12-26",
    "César Benjamín",
    "SRC-0190",
    "P",
    "El texto completo propone una distinción conceptual entre roles de fundamento externo y capacidades/disposiciones de fundamento interno; se conserva P en etapa 1 como cribado preliminar.",
    "I",
    "",
    "",
    "“Do these Structures bear Roles?” y “Results”, p. 4 del PDF, distinguen roles fundamentados externamente de capacidades internamente fundamentadas; el ejemplo conceptual de estudiante relaciona tomar el rol y participar con reconocimiento institucional. I parcial comparativa para RQ-03/RQ-04/RQ-05. No acredita nombramiento real, asignación operativa, vigencia, revocación, mandato, autoridad ni ejercicio jurídico. La llamada conjunta de SRC-0003 no se atribuye en exclusiva a Merrell.",
]
buf = io.StringIO(newline="")
csv.writer(buf, lineterminator="\n").writerow(expected)

base = git("show", f"{BASE}:{PILOT}")
assert git("rev-parse", f"{BASE}:{PILOT}").decode().strip() == "d7c83505405708b0ab4417414fe0bb6900086823"
current = (ROOT / PILOT).read_bytes()
assert base.endswith(b"\n")
assert current == base + buf.getvalue().encode("utf-8")
rows = parse_csv(current)
assert len(rows) == 730
assert sum(row["id"] == "SRC-0190" for row in rows) == 1
assert rows[-1]["id"] == "SRC-0190"
assert rows[-1]["etapa1"] == "P" and rows[-1]["etapa2"] == "I"
assert Counter(row["etapa2"] for row in rows)["I"] == 201

source_base = git("show", f"{BASE}:{SOURCES}")
assert (ROOT / SOURCES).read_bytes() == source_base
source_rows = list(csv.reader(io.StringIO(source_base.decode("utf-8-sig"))))
assert len(source_rows) - 1 == 296
matches = [row for row in source_rows[1:] if row[0] == "SRC-0190"]
assert len(matches) == 1
assert matches[0][2] == "2019"
assert matches[0][3] == "Mental Capabilities"
assert matches[0][5] == ""  # no DOI was verified
assert not any(has_openalex_id(cell) for cell in matches[0])

pdf_bytes = (ROOT / PDF).read_bytes()
assert git("rev-parse", f"{BASE}:{PDF}").decode().strip() == PDF_BLOB
assert len(pdf_bytes) == 403387
assert hashlib.sha256(pdf_bytes).hexdigest() == PDF_SHA256

for blob in FROZEN:
    text = git("cat-file", "blob", blob).decode("utf-8").casefold()
    assert "src-0190" not in text
    assert "mental capabilities" not in text
    assert "eric merrell" not in text

for relpath in (
    "incidencias/indice.md",
    "STATUS.md",
    "registro-investigacion/bitacora-sesiones.md",
    "registro-investigacion/replicacion/fase-1-roles/e05-src0190-mental-capabilities-20261226/README.md",
):
    text = (ROOT / relpath).read_text(encoding="utf-8")
    assert ISSUE3 in text and PR224 in text

print("OK: SRC-0190 única; 730 registros; 201 I globales; 676/2346 y 178/198 sin cambio.")
