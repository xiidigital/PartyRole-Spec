#!/usr/bin/env python3
"""Reproduce la conciliación de pares semilla→citante R1/R2 desde Git blobs fijados."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

R1 = "12155fd4f7fa385188fa05d01e09eb8a8ab04c5c"
R2 = "465404299015010c2c24b6c63ab327fb311614a5"

P1 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/"
P2 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/"

SOURCES = {
    "r1_pairs": (R1, P1 + "pares-semilla-citante.csv", "56891540a6363417d72965901e9e8146c31ee3ca"),
    "r1_works": (R1, P1 + "obras-citantes-unicas.csv", "bd9857fd3bd5982139e0fce1cce32973b531ee01"),
    "r1_seeds": (R1, P1 + "semillas-verificadas.csv", "268848e7707ac03fb5771af6cfc7e5fc1d29eabe"),
    "r2_pairs": (R2, P2 + "citing_pairs.jsonl", "79875855b25c73aecfe463475dea9e38cecc441e"),
    "r2_crosswalk": (R2, P2 + "crosswalk-181.csv", "57aa38bc42354ffa011df8b70361ffb7bfe75396"),
    "r2_manifest": (R2, P2 + "seed_cites_manifest.json", "f493dcbf3acab964097aa2d16c6150d5a24c4ef6"),
}
BATCH_BLOBS = [
    "7cdc0af744b94c894f28cbe732fc5a3beae68950",
    "b5f34d77cda6bc168dfb9415ef74b47d7548929c",
    "e68a5b090d35e386323f92e6262194a6fd887164",
    "b31df62a4bf27acb0f64be1fcd2a60465ff2d73b",
    "1bda246b89e0cc440745881443870afec27c5ff2",
    "a07c2a66310d2dba6f81f5876febb99fd88b086f",
    "00b156dc4e6f3da1db5985b7c821dd3349d483fa",
    "1a533123f5d5527aac1fc26c2734630e96fab188",
]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def read_blob(commit: str, path: str, expected_blob: str) -> bytes:
    spec = f"{commit}:{path}"
    result = subprocess.run(
        ["git", "show", spec],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        detail = result.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"git show falló para el artefacto fijado: {path}: {detail}")
    actual = git_blob_sha(result.stdout)
    require(actual == expected_blob, f"Git blob distinto para {path}: {actual}")
    return result.stdout


def parse_csv(data: bytes, label: str, required: set[str]) -> list[dict[str, str]]:
    text = data.decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(text, newline=""))
    fields = set(reader.fieldnames or [])
    require(required <= fields, f"Columnas faltantes en {label}: {sorted(required - fields)}")
    return [dict(row) for row in reader]


def norm_doi(value: str | None) -> str:
    doi = (value or "").strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/"):
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
            break
    return doi


def expect_rejection(label: str, action) -> None:
    try:
        action()
    except AssertionError:
        print(f"Mutación rechazada: {label}")
        return
    raise AssertionError(f"La mutación no fue rechazada: {label}")


def validate_r1_pair_structure(
    rows: list[dict[str, str]],
) -> dict[str, set[str]]:
    seeds_by_citing: dict[str, set[str]] = defaultdict(set)
    directed_pairs = set()
    for row in rows:
        seed = row["seed_openalex_id"].strip()
        citing = row["citing_openalex_id"].strip()
        pair = (seed, citing)
        require(pair not in directed_pairs, "R1 contiene un par semilla→citante duplicado")
        directed_pairs.add(pair)
        seeds_by_citing[citing].add(seed)
    shared = {citing: seeds for citing, seeds in seeds_by_citing.items() if len(seeds) > 1}
    expected = {
        citing: {"W2099405401", "W2121939662"}
        for citing in ("W1522799395", "W1796076224", "W2276825710", "W2998269553")
    }
    require(shared == expected, "Destinos de R1 compartidos entre semillas no concilian")
    return shared


def main() -> None:
    raw = {}
    for name, (commit, path, blob) in SOURCES.items():
        raw[name] = read_blob(commit, path, blob)

    r1_pairs = parse_csv(
        raw["r1_pairs"], "R1 pares",
        {"seed_openalex_id", "citing_openalex_id", "doi"},
    )
    r1_works = parse_csv(
        raw["r1_works"], "R1 obras únicas",
        {"citing_openalex_id", "doi_normalizado"},
    )
    r1_seeds = parse_csv(raw["r1_seeds"], "R1 semillas", {"openalex_id"})
    seed_ids = {row["openalex_id"].strip() for row in r1_seeds if row["openalex_id"].strip()}
    r1_ids = {row["citing_openalex_id"].strip() for row in r1_works}
    r1_doi_by_id = {
        row["citing_openalex_id"].strip(): norm_doi(row["doi_normalizado"])
        for row in r1_works
    }
    r1_dois = {value for value in r1_doi_by_id.values() if value}
    r1_pair_ids = {row["citing_openalex_id"].strip() for row in r1_pairs}
    r1_pair_dois = {norm_doi(row["doi"]) for row in r1_pairs if norm_doi(row["doi"])}
    r1_seed_links = {row["seed_openalex_id"].strip() for row in r1_pairs}
    r1_pair_counts = Counter(row["citing_openalex_id"].strip() for row in r1_pairs)

    require(len(r1_pairs) == 167, "R1 debe conservar 167 pares")
    require(len(r1_ids) == 163 and len(r1_works) == 163, "R1 debe tener 163 IDs/obras")
    require(r1_pair_ids == r1_ids, "IDs de pares R1 difieren del archivo de obras únicas")
    require(len(r1_pair_dois) == 115 and r1_pair_dois == r1_dois, "DOIs R1 no concilian")
    require(len(seed_ids) == 4 and r1_seed_links == seed_ids, "R1 no concilia sus cuatro semillas")
    require(sum(count - 1 for count in r1_pair_counts.values()) == 4, "R1 debe tener cuatro pares repetidos entre semillas")
    require(all(count == 2 for count in r1_pair_counts.values() if count > 1), "R1 debe repetir cuatro IDs una sola vez")

    r2_pairs = []
    for line_no, line in enumerate(raw["r2_pairs"].decode("utf-8").splitlines(), 1):
        if not line.strip():
            continue
        obj = json.loads(line)
        require({"seed_id", "src", "citing_work"} <= set(obj), f"Campos de par R2 faltantes en línea {line_no}")
        work = obj["citing_work"]
        require({"openalex_id", "doi"} <= set(work), f"Campos de obra R2 faltantes en línea {line_no}")
        r2_pairs.append(obj)

    r2_ids = {obj["citing_work"]["openalex_id"].strip() for obj in r2_pairs}
    r2_doi_by_id = {
        obj["citing_work"]["openalex_id"].strip(): norm_doi(obj["citing_work"]["doi"])
        for obj in r2_pairs
    }
    r2_dois = {value for value in r2_doi_by_id.values() if value}

    manifest = json.loads(raw["r2_manifest"].decode("utf-8"))
    seeds = manifest.get("seeds", [])
    manifest_rows = {row.get("src"): row.get("cites_rows_total") for row in seeds}
    pair_rows_by_src = Counter({src: 0 for src in manifest_rows})
    pair_rows_by_src.update(obj["src"] for obj in r2_pairs)
    require(len(seeds) == 3, "El manifiesto R2 debe conservar tres semillas de entrada")
    require(manifest_rows == {"SRC-0001": 459, "SRC-0002": 0, "SRC-0003": 8}, "Conteos seguros del manifiesto R2 distintos")
    require(dict(pair_rows_by_src) == manifest_rows, "Pares R2 no concilian con el manifiesto")
    require(all(row.get("cites_complete") is True for row in seeds), "Hay una secuencia R2 no marcada completa")
    require(all(row.get("opaque_cursor_values_persisted") is False for row in seeds), "El manifiesto reporta valores de cursor persistidos")
    require(len(r2_pairs) == 467 and len(r2_ids) == 467, "R2 debe tener 467 pares e IDs distintos")
    require(len(r2_dois) == 338, "R2 debe tener 338 DOI no vacíos distintos")

    crosswalk = parse_csv(
        raw["r2_crosswalk"], "R2 crosswalk",
        {"citing_openalex_id", "citing_doi", "match_basis"},
    )
    r1_r2_id_overlap = r1_ids & r2_ids
    r1_r2_doi_overlap = r1_dois & r2_dois
    crosswalk_ids = {row["citing_openalex_id"].strip() for row in crosswalk}
    basis = Counter(row["match_basis"] for row in crosswalk)

    require(len(crosswalk) == 43 and len(crosswalk_ids) == 43, "Crosswalk debe tener 43 IDs únicos")
    require(crosswalk_ids == r1_r2_id_overlap, "Crosswalk no coincide con los 43 IDs compartidos")
    require(len(r1_r2_id_overlap) == 43, "Solape de ID entre R1/R2 distinto de 43")
    require(len(r1_r2_doi_overlap) == 28, "Solape DOI no vacío distinto de 28")
    require(basis == Counter({"ID+DOI_exact": 28, "ID_exact_only": 15}), "Bases del crosswalk no concilian")

    for row in crosswalk:
        work_id = row["citing_openalex_id"].strip()
        cross_doi = norm_doi(row["citing_doi"])
        r1_doi = r1_doi_by_id[work_id]
        r2_doi = r2_doi_by_id[work_id]
        if row["match_basis"] == "ID+DOI_exact":
            require(bool(cross_doi) and cross_doi == r1_doi == r2_doi, "Fila ID+DOI no concilia")
        else:
            require(not cross_doi and not r1_doi and not r2_doi, "Fila ID-only debe tener DOI ausente en ambos")

    r1_ids_by_doi: dict[str, set[str]] = defaultdict(set)
    r2_ids_by_doi: dict[str, set[str]] = defaultdict(set)
    for work_id, doi in r1_doi_by_id.items():
        if doi:
            r1_ids_by_doi[doi].add(work_id)
    for work_id, doi in r2_doi_by_id.items():
        if doi:
            r2_ids_by_doi[doi].add(work_id)
    doi_cross_id_pairs = {
        (doi, r1_id, r2_id)
        for doi in r1_r2_doi_overlap
        for r1_id in r1_ids_by_doi[doi]
        for r2_id in r2_ids_by_doi[doi]
        if r1_id != r2_id
    }
    require(not doi_cross_id_pairs, "Un DOI compartido enlaza IDs OpenAlex diferentes")
    doi_only = {
        doi for doi in r1_r2_doi_overlap
        if not (r1_ids_by_doi[doi] & r2_ids_by_doi[doi])
    }
    require(not doi_only, "Se encontró DOI compartido sin el mismo ID OpenAlex")

    batch_rows = []
    batch_sizes = []
    batch_sources = []
    for index, expected_blob in enumerate(BATCH_BLOBS, 1):
        path = P2 + f"screening-batch-{index:02d}.csv"
        data = read_blob(R2, path, expected_blob)
        required = {"openalex_id"}
        if index == 1:
            required.add("formal_inclusion")
        else:
            required.update({"canonical_ordinal", "decision_stage1", "formal_inclusion"})
        rows = parse_csv(data, f"R2 batch {index:02d}", required)
        batch_rows.append(rows)
        batch_sizes.append(len(rows))
        batch_sources.append(path)

    require(batch_sizes == [30, 60, 60, 60, 60, 60, 60, 34], "Tamaños de B1–B8 no concilian")
    b1 = batch_rows[0]
    ordinal_rows = [row for batch in batch_rows[1:] for row in batch]
    ordinals = [int(row["canonical_ordinal"]) for row in ordinal_rows]
    require(sorted(ordinals) == list(range(1, 395)), "Ordinales B2–B8 no son consecutivos 1–394")
    screen_ids = [row["openalex_id"].strip() for row in b1 + ordinal_rows]
    screen_id_set = set(screen_ids)
    require(len(screen_ids) == 424 and len(screen_id_set) == 424, "B1+ordinales debe tener 424 IDs únicos")
    require(not (screen_id_set & crosswalk_ids), "Crosswalk y filas de cribado R2 deben ser disjuntos")
    require(screen_id_set | crosswalk_ids == r2_ids, "Crosswalk y B1–B8 no particionan los IDs R2")
    stage_counts = Counter(row["decision_stage1"].strip() for row in ordinal_rows)
    require(stage_counts == Counter({"P": 391, "E1": 3}), "Etiquetas B2–B8 distintas de P=391/E1=3")
    require(all(row["formal_inclusion"].strip().casefold() == "no decidida" for row in b1),
            "Alguna fila B1 tiene decisión formal de inclusión")
    require(all(row["formal_inclusion"].strip().casefold() == "not decided" for row in ordinal_rows),
            "Alguna fila ordinal tiene decisión formal de inclusión")

    union_dois = r1_dois | r2_dois
    pair_total = len(r1_pairs) + len(r2_pairs)
    id_union = r1_ids | r2_ids
    require(pair_total == 634 and len(id_union) == 587, "Totales combinados no concilian")
    require(len(union_dois) == 425, "La unión de DOI no vacíos debe ser 425")

    def validate_crosswalk(rows: list[dict[str, str]]) -> None:
        ids = {row["citing_openalex_id"].strip() for row in rows}
        require(ids == r1_r2_id_overlap, "IDs del crosswalk no son iguales al solape R1/R2")

    def validate_seed_links(rows: list[dict[str, str]]) -> None:
        require(all(row["seed_openalex_id"].strip() in seed_ids for row in rows),
                "Par R1 refiere semilla fuera de las semillas verificadas")
        require(all(row["citing_openalex_id"].strip() in r1_ids for row in rows),
                "Par R1 refiere obra citante fuera de las obras fuente")

    validate_crosswalk(crosswalk)
    validate_seed_links(r1_pairs)
    shared_r1 = validate_r1_pair_structure(r1_pairs)

    mutated_crosswalk = [dict(row) for row in crosswalk]
    mutated_crosswalk[0]["citing_openalex_id"] = "W_MUTATION_NOT_IN_SOURCES"
    expect_rejection("ID del crosswalk reemplazado en memoria", lambda: validate_crosswalk(mutated_crosswalk))

    mutated_pairs = [dict(row) for row in r1_pairs]
    mutated_pairs[0]["seed_openalex_id"] = "W_MUTATION_NOT_IN_VERIFIED_SEEDS"
    expect_rejection("enlace semilla→citante alterado en memoria", lambda: validate_seed_links(mutated_pairs))

    duplicated_pairs = [dict(row) for row in r1_pairs]
    target = next(
        row for row in duplicated_pairs
        if row["citing_openalex_id"].strip() == "W1796076224"
        and row["seed_openalex_id"].strip() == "W2099405401"
    )
    target["seed_openalex_id"] = "W2121939662"
    require(len(duplicated_pairs) == 167, "El negativo no conserva las 167 filas")
    require(Counter(row["citing_openalex_id"].strip() for row in duplicated_pairs) == r1_pair_counts,
            "El negativo altera los destinos o su multiplicidad")
    require({row["seed_openalex_id"].strip() for row in duplicated_pairs} == seed_ids,
            "El negativo no conserva las cuatro semillas")
    validate_seed_links(duplicated_pairs)
    expect_rejection(
        "par semilla→citante duplicado con agregados intactos",
        lambda: validate_r1_pair_structure(duplicated_pairs),
    )
    for citing, seeds in sorted(shared_r1.items()):
        print(f"R1, destino compartido {citing}: {', '.join(sorted(seeds))}")

    print("R1: pares=167; IDs=163; DOI no vacíos distintos=115")
    print("R2: pares=467; IDs=467; DOI no vacíos distintos=338")
    print("Crosswalk: IDs comunes=43; DOI comunes=28; ID+DOI exactos=28; solo ID=15 (DOI ausente en ambos); DOI-only=0")
    print("R2 cribado: B1=30; ordinales=394; filas=424; B2-B8 P=391; E1=3; inclusiones formales=0")
    print("Unión: pares dirigidos=634; IDs distintos=587; DOI no vacíos distintos=425")


if __name__ == "__main__":
    main()
