#!/usr/bin/env python3
"""Verificación offline de W3003391406 como I parcial fuera de la cohorte fija."""
import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[4]
BASE = "463abde40ae59ced9783a63aaa9aab182c54e7c1"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
PDF = "ref/pub/pdf/SRC-0012_toyoshima-2019.pdf"
PDF_BLOB = "9e3de0a0cd3fd4430798d6b19f4b09c9f9060ced"
PDF_SHA256 = "7f70fce25cca9f1bbc51ac15893b53f73d150dcf231a9f59ba1c029745492768"

def git_bytes(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)

def blob(sha):
    return git_bytes("cat-file", "blob", sha)

def read_csv(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))

expected = [
    "2026-12-26",
    "César Benjamín",
    "W3003391406",
    "P",
    "Título y resumen lo sitúan en la discusión fundacional de roles para modelado conceptual; se conserva P de etapa 1 como cribado preliminar.",
    "I",
    "",
    "",
    "§§2.2–2.3, p. 4 distinguen especificación y posición relativa; §2.4, p. 5 trata el potencial como capacidad circunstancial fundamentada en un jugador, sin realización requerida; §3.5, p. 6 y §§3.14–3.15, pp. 7–8 abordan adquisición, abandono y dependencia del jugador; §4, p. 9 presenta un módulo como vía prospectiva. I parcial comparativa para RQ-03/RQ-04/RQ-06; no es un criterio universal de identidad ni evidencia de nombramiento, asignación, mandato, autoridad o ejercicio. Fuera de la cohorte fija de 2.346; no modifica el denominador.",
]
stream = io.StringIO(newline="")
csv.writer(stream, lineterminator="\n").writerow(expected)
base = git_bytes("show", BASE + ":" + PILOT)
current = (ROOT / PILOT).read_bytes()
assert git_bytes("rev-parse", BASE + ":" + PILOT).strip().decode() == "fcf08df6d47865211f65d94bc2644201bc71790a"
assert base.endswith(b"\n")
assert current == base + stream.getvalue().encode("utf-8")

rows = read_csv(current)
assert len(rows) == 728
assert rows[-1]["id"] == "W3003391406"
assert rows[-1]["etapa1"] == "P" and rows[-1]["etapa2"] == "I"
counts = Counter(r["etapa2"] for r in rows)
assert counts["I"] == 199
assert rows[-1]["pendiente"] == "" and rows[-1]["duplicado_de"] == ""
assert sum(r["id"] == "W3003391406" for r in rows) == 1

source_base = git_bytes("show", BASE + ":" + SOURCES)
assert (ROOT / SOURCES).read_bytes() == source_base
source_rows = list(csv.reader(io.StringIO(source_base.decode("utf-8-sig"))))
assert len(source_rows) - 1 == 296
assert sum(bool(r) and r[0] == "SRC-0012" for r in source_rows[1:]) == 1

pdf = (ROOT / PDF).read_bytes()
assert hashlib.sha256(pdf).hexdigest() == PDF_SHA256
assert git_bytes("rev-parse", BASE + ":" + PDF).strip().decode() == PDF_BLOB

frozen_tokens = [
    b"w3003391406",
    b"src-0012",
    b"a foundational view on roles in conceptual modeling",
]
for old_blob in [
    "f281d75879a8c94e7334468c3f952f7e4f6a0953",
    "a7a5369a95c78b47ab14dc11ddc3f26adcfc6010",
]:
    data = blob(old_blob).lower()
    assert all(token not in data for token in frozen_tokens)

candidate = blob("7c150b0712e1d260026d0f05198146ee9c70b64b").decode("utf-8")
candidate_lines = [line for line in candidate.splitlines() if "W3003391406" in line]
assert len(candidate_lines) == 2
assert all("PERTINENTE_TITULO" in line for line in candidate_lines)

dedup = blob("0ed7253478afc6304d03901d1b6fda5deb176f36").decode("utf-8")
dedup_lines = [line for line in dedup.splitlines() if "W3003391406" in line]
assert len(dedup_lines) == 2

incoming = blob("79875855b25c73aecfe463475dea9e38cecc441e").decode("utf-8")
pairs = [json.loads(line) for line in incoming.splitlines() if line.strip()]
matches = [p for p in pairs if p.get("citing_work", {}).get("openalex_id") == "W3003391406"]
assert len(matches) == 1
assert matches[0].get("seed_id") == "W2038429440"
assert matches[0].get("page") == 3 and matches[0].get("position") == 59

print("OK: 728 filas; 199 I etapa 2; 676/2346 y 178/198 conservados; W300 fuera de la cohorte congelada.")
