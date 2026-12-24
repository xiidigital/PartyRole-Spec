#!/usr/bin/env python3
"""Valida artefactos E-08 versionados contra una regeneración aislada, sin red.

El modo normal solo lee este árbol y genera en un temporal. --regenerate DIR es
una operación explícita y escribe los resultados únicamente en un directorio
nuevo/vacío fuera del repositorio.
"""
import argparse
import csv
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
BASE_REL = pathlib.Path("registro-investigacion/replicacion/fase-1-roles")
BASE = ROOT / BASE_REL
MANIFEST_REL = BASE_REL / "SHA256SUMS"
MANIFEST = ROOT / MANIFEST_REL
GENERATOR_REL = BASE_REL / "verificar_cruce_piloto_E08.py"
GENERATED = [
    BASE_REL / "cruce-piloto-E08.csv",
    BASE_REL / "ambiguedades-piloto-E08.csv",
    BASE_REL / "disposiciones-E08.json",
    BASE_REL / "disposiciones-resto-E08.csv",
    BASE_REL / "resultado-cruce-piloto-E08.json",
]
RUN_SNAPSHOT = BASE_REL / "corrida-1-restantes-E08.json"

def fail(message):
    raise SystemExit("FAIL: " + message)

def read_manifest():
    if not MANIFEST.is_file():
        fail("falta manifiesto versionado: " + str(MANIFEST_REL))
    entries = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        try:
            digest, rel = line.split("  ", 1)
        except ValueError:
            fail("línea inválida en SHA256SUMS")
        if rel in entries:
            fail("ruta duplicada en SHA256SUMS: " + rel)
        entries[rel] = digest
    return entries

def validate_manifest(entries):
    for rel, expected in entries.items():
        path = ROOT / rel
        if not path.is_file():
            fail("falta archivo versionado en SHA256SUMS: " + rel)
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != expected:
            fail("SHA-256 no coincide con SHA256SUMS: " + rel)

def stage_files(destination, entries):
    """Copia solo archivos de texto del manifiesto para la generación aislada."""
    paths = set(entries)
    paths.add(str(MANIFEST_REL))
    paths.add(str(GENERATOR_REL))
    # Fuentes primarias textuales de la auditoría local; nunca se copian PDF/binarios.
    paths.update({
        "registro-investigacion/piloto.csv",
        "registro-investigacion/piloto-cierre-fase-0.csv",
        "registro-investigacion/salida-fase-0.md",
        "registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/decisiones-S-0268.json",
        "02-bibliografia/pases-piloto.md",
        "02-bibliografia/semillas.md",
        "02-bibliografia/referencias.bib",
    })
    for rel in sorted(paths):
        src = ROOT / rel
        if not src.is_file():
            fail("falta fuente necesaria para regeneración aislada: " + rel)
        target = destination / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, target)

def run_generator(destination):
    script = destination / GENERATOR_REL
    return subprocess.run([sys.executable, str(script)], cwd=destination,
                          check=False, text=True, encoding="utf-8",
                          capture_output=True)

def regenerate(destination):
    target = pathlib.Path(destination).expanduser().resolve()
    root = ROOT.resolve()
    if target == root or root in target.parents:
        fail("--regenerate requiere un destino fuera del repositorio")
    if target.exists() and any(target.iterdir()):
        fail("el destino de --regenerate debe ser nuevo o estar vacío")
    target.mkdir(parents=True, exist_ok=True)
    entries = read_manifest()
    validate_manifest(entries)
    stage_files(target, entries)
    run = run_generator(target)
    if run.returncode:
        fail("falló generación aislada: " + run.stderr.strip() + run.stdout.strip())
    sys.stdout.write(json.dumps({
        "regeneracion": "PASS",
        "destino": str(target),
        "artefactos": [str(target / rel) for rel in GENERATED],
        "sin_escrituras_en_repositorio": True,
    }, ensure_ascii=False, sort_keys=True, indent=2) + "\n")

def validate_versioned():
    entries = read_manifest()
    validate_manifest(entries)
    with tempfile.TemporaryDirectory(prefix="e08-crosswalk-verify-") as tmp:
        staged = pathlib.Path(tmp)
        stage_files(staged, entries)
        run = run_generator(staged)
        if run.returncode:
            fail("falló generación aislada: " + run.stderr.strip() + run.stdout.strip())
        for rel in GENERATED:
            expected_path = ROOT / rel
            actual_path = staged / rel
            if not expected_path.is_file():
                fail("falta artefacto versionado; no se regenera automáticamente: " + str(rel))
            if not actual_path.is_file():
                fail("la generación aislada no produjo: " + str(rel))
            expected = expected_path.read_bytes()
            actual = actual_path.read_bytes()
            if expected != actual:
                fail("artefacto versionado difiere de la generación aislada: " + str(rel))
    # Las comprobaciones de estructura leen solamente los artefactos versionados.
    summary = json.loads((ROOT / (BASE_REL / "resultado-cruce-piloto-E08.json")).read_text(encoding="utf-8"))
    cross_path = ROOT / (BASE_REL / "cruce-piloto-E08.csv")
    rest_path = ROOT / (BASE_REL / "disposiciones-resto-E08.csv")
    ambiguity_path = ROOT / (BASE_REL / "ambiguedades-piloto-E08.csv")
    cross = list(csv.DictReader(cross_path.open(encoding="utf-8", newline="")))
    rest = list(csv.DictReader(rest_path.open(encoding="utf-8", newline="")))
    ambiguities = list(csv.DictReader(ambiguity_path.open(encoding="utf-8", newline="")))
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
    if summary["residuales_disposicion"].get("ambiguo_metadatos_solo") != 252:
        fail("recuento incorrecto de residuales solo metadatos")
    if summary["filas"]["sin_cruce_exactamente_identificable"] != 287:
        fail("deben quedar 287 filas sin correspondencia piloto exacta")
    if len(ambiguities) != 10 or not any(r["codigo"] == "WITT_TITULO_SIN_ID_DOI" for r in ambiguities):
        fail("faltan ambigüedades de versión/procedencia o colisión de título Witt")
    if len({(r["indice"], r["fila"]) for r in rest}) != 267:
        fail("la capa residual no conserva 267 claves de fila únicas")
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
    return json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regenerate", metavar="DIRECTORIO", help="genera una copia aislada fuera del repositorio; nunca reescribe artefactos versionados")
    args = parser.parse_args()
    if args.regenerate:
        regenerate(args.regenerate)
        return
    sys.stdout.write(validate_versioned())

if __name__ == "__main__":
    main()
