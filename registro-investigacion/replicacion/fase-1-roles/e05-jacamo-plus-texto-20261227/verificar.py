#!/usr/bin/env python3
"""Verifica el expediente público usando únicamente árboles y blobs Git."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

BASE = "274842c07f7c04e6f1862b9830baabdc11da4745"
FOLDER = Path("registro-investigacion/replicacion/fase-1-roles/e05-jacamo-plus-texto-20261227")
PILOT = Path("registro-investigacion/piloto.csv")
SOURCES = Path("02-bibliografia/fuentes.csv")
P23 = Path("registro-investigacion/replicacion/fase-1-roles/e05-salientes-indexadas-198-20261226/p23-local-abstract-audit.csv")
EXPECTED_PDF_BYTES = 577404
EXPECTED_PDF_SHA256 = "7b096a3a77e1c5bfdc3187f97551a69d88493b37d64a0236f5a87214da17f6a5"
EXPECTED_PATHS = {
    "02-bibliografia/fuentes.csv",
    "STATUS.md",
    "registro-investigacion/bitacora-sesiones.md",
    "registro-investigacion/piloto.csv",
    str(FOLDER / "README.md"),
    str(FOLDER / "SHA256SUMS.txt"),
    str(FOLDER / "controles.csv"),
    str(FOLDER / "dictamen.json"),
    str(FOLDER / "manifest.json"),
    str(FOLDER / "verificar.py"),
}


def git(repo: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), *args])


def git_tree(repo: Path, revision: str) -> dict[str, tuple[str, str, str]]:
    """Return versioned entries only; never inspect the checkout filesystem."""
    raw = git(repo, "ls-tree", "-r", "-z", "--full-tree", revision)
    entries: dict[str, tuple[str, str, str]] = {}
    for record in raw.split(b"\0"):
        if not record:
            continue
        meta, path = record.split(b"\t", 1)
        mode, kind, oid = meta.decode("ascii").split()
        entries[path.decode("utf-8")] = (mode, kind, oid)
    return entries


def git_blob(repo: Path, entries: dict[str, tuple[str, str, str]], rel: str) -> bytes:
    entry = entries.get(rel)
    if entry is None or entry[1] != "blob":
        raise SystemExit("FAIL: no es un blob Git versionado: " + rel)
    return git(repo, "cat-file", "blob", entry[2])


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check(ok: bool, message: str) -> None:
    if not ok:
        raise SystemExit("FAIL: " + message)
    print("OK: " + message)


def rows_bytes(data: bytes):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))


ap = argparse.ArgumentParser(description="Compara solo árboles/blobs Git; no recorre .git ni usa git archive.")
ap.add_argument("--repo", default=".", help="repositorio que contiene el commit congelado #434")
ap.add_argument("--tree", default=".", help="repositorio Git cuyo HEAD es la versión candidata")
a = ap.parse_args()
repo, tree = Path(a.repo).resolve(), Path(a.tree).resolve()

base_entries = git_tree(repo, BASE)
candidate_head = git(tree, "rev-parse", "--verify", "HEAD^{commit}").decode("ascii").strip()
candidate_entries = git_tree(tree, "HEAD")
manifest_path = str(FOLDER / "manifest.json")
manifest = json.loads(git_blob(tree, candidate_entries, manifest_path).decode("utf-8"))
check(manifest["base_commit"] == BASE, "el manifiesto fija exactamente #434")
base_tree = git(repo, "rev-parse", "--verify", f"{BASE}^{{tree}}").decode("ascii").strip()
check(manifest["base_tree"] == base_tree, "la huella del árbol base coincide con #434")
check(bool(candidate_head), "HEAD candidato es un commit Git")

# Compare only entries recorded in Git trees. This excludes .git/, ignored and
# untracked files by construction, and compares LFS pointer blobs without smudge.
changed = {
    path
    for path in set(base_entries) | set(candidate_entries)
    if base_entries.get(path) != candidate_entries.get(path)
}
check(changed == EXPECTED_PATHS, "el árbol candidato difiere de #434 solo en las 10 rutas declaradas")

for rel, expected in manifest["base_inputs"].items():
    check(digest(git_blob(repo, base_entries, rel)) == expected, "huella de insumo congelado " + rel)

source_rows = rows_bytes(git_blob(tree, candidate_entries, str(SOURCES)))
base_source_rows = rows_bytes(git_blob(repo, base_entries, str(SOURCES)))
new_source = [r for r in source_rows if r["id"] == "SRC-0420"]
check(len(source_rows) == len(base_source_rows) + 1 and len(new_source) == 1, "se agrega un registro de fuente")
check([r for r in source_rows if r["id"] != "SRC-0420"] == base_source_rows, "todas las filas previas de fuentes permanecen iguales")
src = new_source[0]
check(src["title"] == "Programming with Commitments and Goals in JaCaMo+ (Extended Abstract)", "identidad bibliográfica exacta de JaCaMo+")
check(src["doi"] == "" and src["url"].endswith("2318/1551728"), "DOI vacío y handle institucional conservado")
check(EXPECTED_PDF_SHA256 in src["access_level"] and "redistribución" in src["access_level"], "huella del PDF y límite de redistribución conservados")

pilot_rows = rows_bytes(git_blob(tree, candidate_entries, str(PILOT)))
base_pilot_rows = rows_bytes(git_blob(repo, base_entries, str(PILOT)))
check(len(pilot_rows) == len(base_pilot_rows) == 875, "el número de filas del piloto permanece en 875")
old_w226 = [r for r in base_pilot_rows if r["id"] == "W2268617385"]
w226 = [r for r in pilot_rows if r["id"] == "W2268617385"]
check(len(old_w226) == len(w226) == 1 and old_w226[0]["etapa1"] == "P" and w226[0]["etapa1"] == "P" and w226[0]["etapa2"] == "I", "solo cambia etapa 2 de W226; etapa 1 permanece P")
check([r for r in pilot_rows if r["id"] != "W2268617385"] == [r for r in base_pilot_rows if r["id"] != "W2268617385"], "todas las demás filas del piloto permanecen iguales")
w225 = [r for r in pilot_rows if r["id"] == "W2250713304"]
check(len(w225) == 1 and w225[0]["etapa1"] == "D" and w225[0]["duplicado_de"] == "W2268617385", "W225 permanece D como duplicado")
p23 = rows_bytes(git_blob(tree, candidate_entries, str(P23)))
w712 = [r for r in p23 if r.get("work_id") == "W7124158316"]
check(len(w712) == 1 and w712[0]["status"].startswith("P") and w712[0]["doi"] == "10.65109/pjpt6607", "W712 permanece P; no se transfiere el DOI")
check(len(pilot_rows) == 875 and sum(r["etapa2"] == "I" for r in pilot_rows) == 293, "piloto con 875 filas y 293 I de etapa 2")
check(len(source_rows) == 403, "catálogo con 403 registros")

sm = manifest["source_manifestation"]
check(set(sm) == {"id", "doi", "handle", "pdf_bytes", "pdf_sha256", "second_reader_confirmation"}, "el manifiesto conserva solo identidad y huella pública del PDF")
check(sm["pdf_bytes"] == EXPECTED_PDF_BYTES and sm["pdf_sha256"] == EXPECTED_PDF_SHA256, "huella del PDF fuente conservada")
check("lectura independiente" in sm["second_reader_confirmation"] and "no se redistribuye" in sm["second_reader_confirmation"], "confirmación de segunda lectura en español")
counts = manifest["counts"]
check(counts["fixed_definitive"] == ["797/2346", "798/2346"] and counts["fixed_P_A"] == [1549, 1548], "delta de cohorte fija: +1 definitiva y -1 P/A")
check(counts["pilot_rows"] == [875, 875] and counts["stage2_I"] == [292, 293] and counts["catalog_rows"] == [402, 403], "conteos del manifiesto concuerdan con el cambio de una decisión")

dictamen = json.loads(git_blob(tree, candidate_entries, str(FOLDER / "dictamen.json")).decode("utf-8"))
check(dictamen["custody"]["source"] == "PDF aportado por el usuario", "procedencia del PDF expresada en español")
check("no se acreditó licencia de redistribución" in dictamen["custody"]["redistribution_license"].lower(), "límite de licencia expresado en español")
check("lectura independiente" in dictamen["custody"]["second_reader_confirmation"], "segunda lectura expresada en español")
check(dictamen["neighbor_dispositions"]["W2250713304"].startswith("D; duplicado") and dictamen["neighbor_dispositions"]["W7124158316"].startswith("P; conservar por separado el DOI"), "disposiciones vecinas traducidas sin cambiar claves")
check("No se agrega PDF" in dictamen["repository_limits"], "límites del repositorio expresados en español")

# Inspect only blobs whose versioned paths are inside the dossier.
dossier_paths = sorted(path for path in candidate_entries if path.startswith(str(FOLDER) + "/"))
check(not any(Path(path).suffix.lower() in {".pdf", ".zip"} for path in dossier_paths), "el expediente versionado no incluye PDF ni ZIP")
data_contents = []
for rel in dossier_paths:
    data = git_blob(tree, candidate_entries, rel)
    check(b"\0" not in data, "bytes de texto UTF-8 " + Path(rel).name)
    text = data.decode("utf-8")
    if Path(rel).name != "verificar.py":
        data_contents.append(text)
joined = "\n".join(data_contents).lower()
check("libfile_" not in joined and not re.search(r"file_[0-9a-f]{20,}", joined), "sin identificadores de Library o archivo de respaldo")
check(not re.search(r"(?i)(?:library|archive)[_-](?:id|sha256|bytes)", joined), "sin metadatos de custodia privada")

expected_outputs = {
    "02-bibliografia/fuentes.csv",
    "registro-investigacion/piloto.csv",
    "STATUS.md",
    "registro-investigacion/bitacora-sesiones.md",
    str(FOLDER / "README.md"),
    str(FOLDER / "dictamen.json"),
    str(FOLDER / "controles.csv"),
    str(FOLDER / "verificar.py"),
}
check(set(manifest["repository_output_sha256"]) == expected_outputs, "conjunto exacto de huellas de salidas públicas")
for rel, expected in manifest["repository_output_sha256"].items():
    check(digest(git_blob(tree, candidate_entries, rel)) == expected, "huella de salida pública " + rel)

sum_path = str(FOLDER / "SHA256SUMS.txt")
sum_lines = git_blob(tree, candidate_entries, sum_path).decode("utf-8").splitlines()
checksums: dict[str, str] = {}
for line in sum_lines:
    parts = line.split(maxsplit=1)
    check(len(parts) == 2 and re.fullmatch(r"[0-9a-f]{64}", parts[0]) is not None, "sintaxis de línea de huella")
    checksums[parts[1].strip()] = parts[0]
expected_checksum_paths = expected_outputs | {manifest_path}
check(set(checksums) == expected_checksum_paths, "checksums cubren exactamente otras nueve rutas públicas")
for rel, expected in checksums.items():
    check(rel in candidate_entries and digest(git_blob(tree, candidate_entries, rel)) == expected, "checksum " + rel)

print("PASS: árboles y blobs versionados; alcance, identidad, conteos, privacidad y huellas exactos")
