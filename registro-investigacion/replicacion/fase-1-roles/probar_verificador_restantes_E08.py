#!/usr/bin/env python3
"""Prueba que el validador E-08 no reescribe evidencia versionada.

Construye solo copias temporales a partir de SHA256SUMS más las fuentes
textuales requeridas. No copia PDFs ni accede a la red.
"""
import csv
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[3]
BASE = pathlib.Path("registro-investigacion/replicacion/fase-1-roles")
MANIFEST = ROOT / BASE / "SHA256SUMS"
VALIDATOR = BASE / "verificar_restantes_E08.py"
EXTRA = [
    "registro-investigacion/piloto.csv",
    "registro-investigacion/piloto-cierre-fase-0.csv",
    "registro-investigacion/salida-fase-0.md",
    "registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/decisiones-S-0268.json",
    "02-bibliografia/pases-piloto.md",
    "02-bibliografia/semillas.md",
    "02-bibliografia/referencias.bib",
]

def fail(message):
    raise SystemExit("FAIL: " + message)

def manifest_paths():
    entries = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        digest, rel = line.split("  ", 1)
        if rel.lower().endswith((".pdf", ".zip", ".owl", ".png", ".jpg")):
            fail("manifiesto contiene binario fuera de este test: " + rel)
        entries[rel] = digest
    return entries

def copy_fixture(target):
    paths = set(manifest_paths()) | set(EXTRA) | {str(BASE / "SHA256SUMS")}
    for rel in sorted(paths):
        src = ROOT / rel
        if not src.is_file():
            fail("falta insumo textual: " + rel)
        dst = target / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)

def run_validator(target):
    script = target / VALIDATOR
    return subprocess.run([sys.executable, str(script)], cwd=target,
                          check=False, text=True, encoding="utf-8",
                          capture_output=True)

def update_manifest_hash(target, rel):
    path = target / rel
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest = target / (BASE / "SHA256SUMS")
    lines = manifest.read_text(encoding="utf-8").splitlines()
    replaced = False
    for i, line in enumerate(lines):
        old_digest, old_rel = line.split("  ", 1)
        if old_rel == rel:
            lines[i] = digest + "  " + rel
            replaced = True
    if not replaced:
        fail("la ruta mutada no aparece en SHA256SUMS: " + rel)
    manifest.write_text("\n".join(lines) + "\n", encoding="utf-8")

def edit_csv(path, predicate, field, value):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        rows = list(reader)
    selected = [r for r in rows if predicate(r)]
    if len(selected) != 1 or field not in (fields or []):
        fail("no se encontró una única fila/campo para mutación negativa")
    selected[0][field] = value
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def negative_case(name, relative, mutation, expected_failure):
    with tempfile.TemporaryDirectory(prefix="e08-negative-") as temp:
        target = pathlib.Path(temp)
        copy_fixture(target)
        mutation(target)
        path = target / relative
        before = path.read_bytes()
        result = run_validator(target)
        after = path.read_bytes() if path.exists() else None
        combined = result.stdout + result.stderr
        if result.returncode == 0:
            fail(name + ": la mutación no fue rechazada")
        if expected_failure not in combined:
            fail(name + ": error distinto al esperado: " + combined.strip())
        if before != after:
            fail(name + ": el validador reescribió los bytes alterados")
        return {"resultado": "FAIL esperado", "bytes_mutados_intactos": True,
                "razon": expected_failure}

def main():
    with tempfile.TemporaryDirectory(prefix="e08-positive-") as temp:
        target = pathlib.Path(temp)
        copy_fixture(target)
        before = {str(rel): (target / rel).read_bytes() for rel in [
            BASE / "disposiciones-resto-E08.csv",
            BASE / "cruce-piloto-E08.csv",
            BASE / "ambiguedades-piloto-E08.csv",
            BASE / "disposiciones-E08.json",
            BASE / "resultado-cruce-piloto-E08.json",
        ]}
        first, second = run_validator(target), run_validator(target)
        if first.returncode or second.returncode or first.stdout != second.stdout:
            fail("las dos validaciones positivas deben pasar con salida idéntica")
        if first.stdout.encode("utf-8") != (target / (BASE / "corrida-1-restantes-E08.json")).read_bytes():
            fail("salida positiva difiere de la corrida registrada")
        if any((target / rel).read_bytes() != data for rel, data in before.items()):
            fail("validación positiva alteró un artefacto versionado")
        positive = {"corridas": 2, "resultado": "PASS", "salidas_identicas": True,
                    "artefactos_versionados_intactos": True,
                    "sha256_salida": hashlib.sha256(first.stdout.encode("utf-8")).hexdigest()}

    disposition_path = BASE / "disposiciones-resto-E08.csv"
    def mutate_disposition(target):
        rel = str(disposition_path)
        edit_csv(target / rel, lambda r: r.get("fila") == "W2121939662",
                 "disposicion_E08", "ambiguo_metadatos_solo")
        update_manifest_hash(target, rel)
    disposition = negative_case("disposición de Loebe", disposition_path,
                                mutate_disposition,
                                "artefacto versionado difiere de la generación aislada")

    crosswalk_path = BASE / "cruce-piloto-E08.csv"
    def mutate_locator(target):
        rel = str(crosswalk_path)
        edit_csv(target / rel, lambda r: r.get("openalex_id_o_fila") == "W2121939662",
                 "locator", "localizador alterado deliberadamente")
        update_manifest_hash(target, rel)
    locator = negative_case("localizador de Loebe", crosswalk_path,
                             mutate_locator,
                             "artefacto versionado difiere de la generación aislada")

    with tempfile.TemporaryDirectory(prefix="e08-missing-") as temp:
        target = pathlib.Path(temp)
        copy_fixture(target)
        missing = target / crosswalk_path
        missing.unlink()
        result = run_validator(target)
        if result.returncode == 0 or "falta archivo versionado en SHA256SUMS" not in result.stderr:
            fail("el archivo ausente no fue rechazado")
        if missing.exists():
            fail("el validador recreó el archivo ausente")
        absent = {"resultado": "FAIL esperado", "archivo_ausente_no_recreado": True,
                  "razon": "falta archivo versionado en SHA256SUMS"}

    audit_path = BASE / "auditoria-alcance-E08.md"
    def mutate_audit_bytes(target):
        path = target / audit_path
        path.write_bytes(path.read_bytes() + b"\nbyte de control negativo\n")
    audit_hash = negative_case(
        "huella de auditoría E-08",
        audit_path,
        mutate_audit_bytes,
        "SHA-256 no coincide con SHA256SUMS: " + str(audit_path),
    )

    report = {"red": False, "copias_temporales_solo_textuales": True,
              "positiva": positive,
              "negativas": {"disposicion_loebe": disposition,
                            "localizador_loebe": locator,
                            "cruce_ausente": absent,
                            "huella_e08_bytes_distintos": audit_hash}}
    sys.stdout.write(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n")

if __name__ == "__main__":
    main()
