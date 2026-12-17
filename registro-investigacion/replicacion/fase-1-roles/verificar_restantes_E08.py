#!/usr/bin/env python3
"""Reproduce y valida el cruce offline entre 300 filas E-05 y el piloto."""
import csv
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
BASE = ROOT / "registro-investigacion/replicacion/fase-1-roles"
MANIFEST = BASE / "SHA256SUMS"
GENERATOR = BASE / "verificar_cruce_piloto_E08.py"
CSV = BASE / "cruce-piloto-E08.csv"
SUMMARY = BASE / "resultado-cruce-piloto-E08.json"
REST = BASE / "disposiciones-resto-E08.csv"
AMBIG = BASE / "ambiguedades-piloto-E08.csv"

def fail(message):
    raise SystemExit("FAIL: " + message)

# El generador vuelve a cotejar exportaciones E-05, fuentes de piloto, capas,
# claves únicas y disposiciones. Capturamos su JSON para emitir una salida estable.
run = subprocess.run([sys.executable, str(GENERATOR)], cwd=ROOT, check=False,
                     text=True, encoding="utf-8", capture_output=True)
if run.returncode:
    fail("falló el cruce piloto: " + run.stderr.strip() + run.stdout.strip())
summary = json.loads(run.stdout)
cross = list(csv.DictReader(CSV.open(encoding="utf-8", newline="")))
rest = list(csv.DictReader(REST.open(encoding="utf-8", newline="")))
ambiguities = list(csv.DictReader(AMBIG.open(encoding="utf-8", newline="")))
exact = [r for r in cross if r["match"] == "antecedente_piloto_exacto"]
if len(cross) != 300 or len(exact) != 13 or len(rest) != 267:
    fail("recuento esperado: 300 filas, 267 residuales, 13 coincidencias exactas")
if len({r["work_key"] for r in exact}) != 10:
    fail("10 obras piloto únicas esperadas entre las 13 filas proveedor")
for row in exact:
    if not all(row[k] for k in ("basis", "pilot_record", "work_key", "level", "refs", "edition", "ambiguity")):
        fail("coincidencia exacta sin registro de identidad/evidencia: " + row["fila"])
    if row["capa"] == "267_residuales" and row["disposicion_capa"] == "ambiguo_metadatos_solo":
        fail("lectura/coincidencia piloto exacta volvió a figurar solo como metadatos: " + row["fila"])
exact_residual = [r for r in exact if r["capa"] == "267_residuales"]
exact_s0268 = [r for r in exact if r["capa"] == "S0268_33"]
if len(exact_residual) != 12 or len({r["work_key"] for r in exact_residual}) != 9 or len(exact_s0268) != 1:
    fail("estratos esperados: 12 filas/9 obras residuales y 1 fila/obra S-0268")
expected_records = {
    "W7250647378", "W4405285128", "W4381888725", "W2121939662",
    "W2099405401", "W2760571717", "W2804814898", "W2013175759",
    "W2198544034", "W3012288473",
}
if {r["pilot_record"] for r in exact} != expected_records:
    fail("conjunto de obras enlazadas al piloto no coincide con el cruce auditado")
if len(ambiguities) != 10 or not any(r["codigo"] == "WITT_TITULO_SIN_ID_DOI" for r in ambiguities):
    fail("faltan ambigüedades de versión/procedencia o colisión de título Witt")
if summary["filas"]["titulo_exacto_sin_id_doi_ambiguo"] != 1:
    fail("la colisión de título sin ID/DOI debe quedar separada como ambigua")
if summary["residuales_disposicion"].get("ambiguo_metadatos_solo") != 252:
    fail("recuento incorrecto de residuales solo metadatos")
if summary["filas"]["sin_cruce_exactamente_identificable"] != 287:
    fail("deben quedar 287 filas sin correspondencia piloto exacta")
if summary["S0268_decisiones"] != {
    "dudoso_conservado": 18, "dudoso_sin_doi": 2,
    "fuera_del_alcance_directo": 6, "priorizar_lectura_dirigida": 7,
}:
    fail("se modificó la distribución histórica S-0268")
result = {
    "verificacion": "PASS", "red": False, "consultas_nuevas": 0,
    "filas": {"E05_recuperadas": 300, "residuales": 267, "S0268": 33,
              "cruces_piloto_exactos": 13, "obras_piloto_distintas": 10,
              "residuales_con_cruce": 12, "obras_en_residuales": 9,
              "S0268_con_cruce": 1, "filas_sin_cruce_exactamente_identificable": 287,
              "colision_titulo_sin_ID_DOI": 1},
    "residuales_disposicion": summary["residuales_disposicion"],
    "niveles_lectura": summary["niveles_lectura_filas"],
    "seguimientos_preexistentes": 3,
    "S0268_historico_preservado": summary["S0268_decisiones"],
    "sha256_exportaciones_E05": summary["exportaciones_E05_sha256"],
    "ambiguedades_separadas": len(ambiguities),
    "limite": "El cruce enlaza antecedentes documentados y niveles de lectura; no relee fuentes, no cambia E-05, no adjudica E-08 ni ratifica E-06. Título exacto sin ID/DOI no transmite identidad ni lectura.",
}
sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
