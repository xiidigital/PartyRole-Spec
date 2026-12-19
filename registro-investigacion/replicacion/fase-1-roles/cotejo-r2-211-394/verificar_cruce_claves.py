#!/usr/bin/env python3
"""Cruza las claves de B1/R2 1–210 contra R2 211–394 desde blobs fijados."""
import csv
import hashlib
import io
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[4]
PRIOR_HEAD = "9959890aada7645d9f442bbc11ddb61ea623f27d"
SOURCE_HEAD = "465404299015010c2c24b6c63ab327fb311614a5"

PRIOR_DIR = "registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b6-181-210-20261218/"
SOURCE_DIR = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/"

PRIOR_JSONL = {
    "prior-keys.jsonl": "0dcd030ab42ab76ac2e90b02155c093f2a6a7895",
    "b5-prior-keys.jsonl": "fdd026ab2436a8322cc9ee4554b7a51fd7d4a617",
    "source-rows.jsonl": "509cc74ea39f33bcbb3632a0bc894a877d1dbefb",
}
SOURCE_CSV = {
    "screening-batch-05.csv": ("1bda246b89e0cc440745881443870afec27c5ff2", 181, 240),
    "screening-batch-06.csv": ("a07c2a66310d2dba6f81f5876febb99fd88b086f", 241, 300),
    "screening-batch-07.csv": ("00b156dc4e6f3da1db5985b7c821dd3349d483fa", 301, 360),
    "screening-batch-08.csv": ("1a533123f5d5527aac1fc26c2734630e96fab188", 361, 394),
}


def require(condition, message):
    if not condition:
        raise SystemExit("ERROR: " + message)


def git_blob(commit, path, expected_sha):
    try:
        raw = subprocess.check_output(
            ["git", "show", commit + ":" + path],
            cwd=ROOT,
            stderr=subprocess.DEVNULL,
        )
    except subprocess.CalledProcessError:
        raise SystemExit("ERROR: no se pudo leer el blob fijado: " + path)
    header = ("blob " + str(len(raw)) + "\0").encode("ascii")
    actual = hashlib.sha1(header + raw).hexdigest()
    require(actual == expected_sha, "blob Git inesperado: " + path)
    return raw


def jsonl_records(raw, label):
    try:
        return [
            json.loads(line)
            for line in raw.decode("utf-8").splitlines()
            if line.strip()
        ]
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit("ERROR: JSONL inválido en " + label + ": " + str(exc))


def csv_records(raw, label):
    try:
        text = raw.decode("utf-8")
        return list(csv.DictReader(io.StringIO(text, newline="")))
    except (UnicodeDecodeError, csv.Error) as exc:
        raise SystemExit("ERROR: CSV inválido en " + label + ": " + str(exc))


def ordinals(rows, field):
    try:
        return [int(row[field]) for row in rows]
    except (KeyError, TypeError, ValueError) as exc:
        raise SystemExit("ERROR: ordinal inválido (" + field + "): " + str(exc))


def norm_doi(value):
    value = (value or "").strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/"):
        if value.startswith(prefix):
            value = value[len(prefix):]
    return value or None


def openalex_id(row):
    return (row.get("openalex_id") or "").strip()


def keys(rows):
    ids = [openalex_id(row) for row in rows]
    require(all(ids), "hay una fila sin openalex_id")
    dois = [norm_doi(row.get("doi")) for row in rows]
    return set(ids), {doi for doi in dois if doi}


def unique_count(rows, label):
    ids, dois = keys(rows)
    require(len(ids) == len(rows), "IDs OpenAlex duplicados en " + label)
    doi_rows = [norm_doi(row.get("doi")) for row in rows]
    doi_rows = [doi for doi in doi_rows if doi]
    require(len(dois) == len(doi_rows), "DOI normalizados duplicados en " + label)
    return ids, dois, len(doi_rows)


def intersections(previous, current):
    previous_ids, previous_dois = keys(previous)
    current_ids, current_dois = keys(current)
    return previous_ids & current_ids, previous_dois & current_dois


def main():
    prior = jsonl_records(
        git_blob(PRIOR_HEAD, PRIOR_DIR + "prior-keys.jsonl", PRIOR_JSONL["prior-keys.jsonl"]),
        "prior-keys.jsonl",
    )
    added = jsonl_records(
        git_blob(PRIOR_HEAD, PRIOR_DIR + "b5-prior-keys.jsonl", PRIOR_JSONL["b5-prior-keys.jsonl"]),
        "b5-prior-keys.jsonl",
    )
    b6 = jsonl_records(
        git_blob(PRIOR_HEAD, PRIOR_DIR + "source-rows.jsonl", PRIOR_JSONL["source-rows.jsonl"]),
        "source-rows.jsonl",
    )

    require(len(prior) == 180, "prior-keys.jsonl no contiene 180 filas")
    b1 = [row for row in prior if row.get("batch") == "B1"]
    earlier_r2 = [row for row in prior if row.get("batch") != "B1"]
    require(len(b1) == 30 and all(not row.get("ordinal") for row in b1),
            "el segmento B1 no coincide con las 30 claves esperadas")
    # El lote de #193 conserva sus claves, pero no lleva ordinal en este JSONL.
    legacy = [row for row in earlier_r2 if row.get("batch") == "193"]
    numbered = [row for row in earlier_r2 if row.get("batch") != "193"]
    require(len(legacy) == 30 and all(not row.get("ordinal") for row in legacy),
            "el tramo histórico #193 no contiene 30 claves sin ordinal")
    require(sorted(ordinals(numbered, "ordinal")) == list(range(31, 151)),
            "prior-keys.jsonl no cubre exactamente R2 31–150")
    name = "screening-batch-02.csv"
    origin = csv_records(
        git_blob(SOURCE_HEAD, SOURCE_DIR + name, "b5f34d77cda6bc168dfb9415ef74b47d7548929c"),
        name,
    )
    require(ordinals(origin, "canonical_ordinal") == list(range(1, 61)),
            "el CSV histórico no contiene R2 1–60 en orden")
    for old, source in zip(legacy, origin[:30]):
        require((openalex_id(old), norm_doi(old.get("doi"))) ==
                (openalex_id(source), norm_doi(source.get("doi"))),
                "la clave histórica #193 no coincide con R2 " + source["canonical_ordinal"])
    require(len(added) == 30 and all(row.get("batch") == "B5" for row in added),
            "b5-prior-keys.jsonl no contiene 30 claves B5")
    require(sorted(ordinals(added, "ordinal")) == list(range(151, 181)),
            "B5 no cubre exactamente R2 151–180")
    require(len(b6) == 30, "source-rows.jsonl no contiene 30 filas B6")
    require(sorted(ordinals(b6, "canonical_ordinal")) == list(range(181, 211)),
            "source-rows.jsonl no cubre exactamente R2 181–210")

    previous = prior + added + b6
    require(len(previous) == 240, "el conjunto previo no suma 240 filas")
    previous_ids, previous_dois, previous_doi_rows = unique_count(previous, "conjunto previo")
    require(len(previous_ids) == 240, "el conjunto previo no tiene 240 IDs distintos")
    require(previous_doi_rows == 198 and len(previous_dois) == 198,
            "el conjunto previo no tiene 198 DOI presentes y distintos")

    current = []
    for name, (expected_sha, start, end) in SOURCE_CSV.items():
        raw = git_blob(SOURCE_HEAD, SOURCE_DIR + name, expected_sha)
        rows = csv_records(raw, name)
        require(ordinals(rows, "canonical_ordinal") == list(range(start, end + 1)),
                "rango/orden fuente inesperado en " + name)
        current.extend(
            row for row in rows
            if 211 <= int(row["canonical_ordinal"]) <= 394
        )

    require(ordinals(current, "canonical_ordinal") == list(range(211, 395)),
            "el tramo actual no cubre exactamente los ordinales 211–394")
    require(len(current) == 184, "el tramo actual no contiene 184 filas")
    current_ids, current_dois, current_doi_rows = unique_count(current, "R2 211–394")
    require(len(current_ids) == 184, "el tramo actual no tiene 184 IDs distintos")
    require(current_doi_rows == 112 and len(current_dois) == 112,
            "el tramo actual no tiene 112 DOI presentes y distintos")

    id_hits, doi_hits = intersections(previous, current)
    require(not id_hits, "hay intersección por ID OpenAlex")
    require(not doi_hits, "hay intersección por DOI normalizado")

    # Negativo: cambia ambas claves en una copia; debe detectar ambas colisiones.
    mutated = [dict(row) for row in current]
    donor = next(row for row in previous if norm_doi(row.get("doi")))
    mutated[0]["openalex_id"] = openalex_id(donor)
    mutated[0]["doi"] = "https://doi.org/" + norm_doi(donor.get("doi"))
    mutated_id_hits, mutated_doi_hits = intersections(previous, mutated)
    require(mutated_id_hits == {openalex_id(donor)},
            "la mutación simultánea no detectó la colisión de ID")
    require(mutated_doi_hits == {norm_doi(donor.get("doi"))},
            "la mutación simultánea no detectó la colisión de DOI")

    print("Previas: 240 filas; 240 IDs OpenAlex; 198 DOI presentes y distintos.")
    print("R2 211–394: 184 filas; 184 IDs OpenAlex; 112 DOI presentes y distintos.")
    print("Intersecciones reales: 0 IDs; 0 DOI normalizados.")
    print("Negativo en copia en memoria: detectada 1 colisión de ID y 1 de DOI.")


if __name__ == "__main__":
    main()
