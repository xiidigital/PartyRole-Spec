#!/usr/bin/env python3
"""Comprueba la conciliación de las doce A activas sin leer fuentes privadas."""

import copy
import csv
import io
import subprocess
from pathlib import Path

BASE = "f2e7396f408e0b21a9d317415b1c2c944e007bcf"
PILOT = "registro-investigacion/piloto.csv"
CATALOG = "02-bibliografia/fuentes.csv"
HISTORICAL = "registro-investigacion/piloto-cierre-fase-0.csv"
DISPOSITION = (
    "registro-investigacion/replicacion/fase-1-roles/"
    "auditoria-12-a-activas-20261226/disposicion.csv"
)
TARGET = "W4405285128"
TRUBINA_REASON = (
    "Segunda lectura (2026-12-26), edición editorial completa; pp. 112–114: modalidades de la "
    "persona urbana como proyecciones de un todo y posibilidades de elección "
    "de roles sociales. Inclusión parcial como contraste contextual; no "
    "acredita asignación ni ejercicio de un rol."
)
ACTIVE_A = {
    "W2013175759",
    "W4405285128",
    "W2198544034",
    "W4417469616",
    "W86882898",
    "W2012264922",
    "W2100180274",
    "W2117520906",
    "W2162152221",
    "W10714571",
    "W1584612305",
    "W3206217478",
}


def parse_csv(text):
    return list(csv.DictReader(io.StringIO(text, newline="")))


def git_text(root, ref, path):
    return subprocess.check_output(
        ["git", "-C", str(root), "show", f"{ref}:{path}"], text=True
    )


def unique_map(rows, field):
    result = {row[field]: row for row in rows}
    assert len(result) == len(rows), f"Identificador repetido: {field}"
    return result


def validate(pilot, baseline, catalog, base_catalog, historical, disposition):
    assert len(pilot) == len(baseline) == 727
    current = unique_map(pilot, "id")
    prior = unique_map(baseline, "id")
    assert current.keys() == prior.keys(), "Cambió el conjunto de filas del piloto"

    old_a = {row["id"] for row in baseline if row["etapa2"] == "A"}
    new_a = {row["id"] for row in pilot if row["etapa2"] == "A"}
    assert old_a == ACTIVE_A, "El conjunto base de A no coincide con la cohorte fijada"
    assert new_a == ACTIVE_A - {TARGET}, "Cambió indebidamente otra A"

    old_target = prior[TARGET]
    new_target = current[TARGET]
    assert old_target["etapa1"] == "P" and old_target["etapa2"] == "A"
    expected = dict(old_target)
    expected["etapa2"] = "I"
    expected["pendiente"] = ""
    expected["motivo_etapa2"] = TRUBINA_REASON
    assert new_target == expected, "La transición de Trubina difiere de la propuesta"

    changed = {key for key in current if current[key] != prior[key]}
    assert changed == {TARGET}, f"Filas del piloto cambiadas: {sorted(changed)}"
    assert sum(row["etapa2"] == "I" for row in pilot) == 198
    assert sum(row["etapa2"] == "A" for row in pilot) == 11

    disposition_map = unique_map(disposition, "id")
    assert set(disposition_map) == ACTIVE_A
    assert disposition_map[TARGET]["estado_propuesto"] == "I_parcial"
    assert sum(row["estado_propuesto"] == "A" for row in disposition) == 11
    assert sum(row["estado_propuesto"] == "I_parcial" for row in disposition) == 1

    old_sources = unique_map(base_catalog, "id")
    new_sources = unique_map(catalog, "id")
    assert len(base_catalog) == 295 and len(catalog) == 296
    assert new_sources.keys() == old_sources.keys() | {"SRC-0313"}
    assert all(new_sources[key] == old_sources[key] for key in old_sources)
    source = new_sources["SRC-0313"]
    assert source["doi"].lower() == "10.32326/2618-9267-2023-6-3-105-117"
    assert sum(
        row["doi"].lower() == source["doi"].lower() for row in catalog
    ) == 1
    assert source["status"] == "Incluida etapa 2"

    old_closure = unique_map(historical, "id_openalex")
    assert old_closure[TARGET]["primera_etapa"] == "P"
    assert old_closure[TARGET]["segunda_etapa"] == "I"


def must_fail(label, *args):
    try:
        validate(*args)
    except AssertionError:
        return label
    raise AssertionError(f"El control negativo no detectó {label}")


def main():
    root = Path(__file__).resolve().parents[4]
    pilot = parse_csv((root / PILOT).read_text(encoding="utf-8-sig"))
    baseline = parse_csv(git_text(root, BASE, PILOT))
    catalog = parse_csv((root / CATALOG).read_text(encoding="utf-8-sig"))
    base_catalog = parse_csv(git_text(root, BASE, CATALOG))
    historical = parse_csv((root / HISTORICAL).read_text(encoding="utf-8-sig"))
    disposition = parse_csv(
        (root / DISPOSITION).read_text(encoding="utf-8-sig")
    )

    validate(pilot, baseline, catalog, base_catalog, historical, disposition)

    wrong_reversion = copy.deepcopy(pilot)
    next(row for row in wrong_reversion if row["id"] == TARGET)["etapa2"] = "A"
    n1 = must_fail(
        "reversión A/I",
        wrong_reversion,
        baseline,
        catalog,
        base_catalog,
        historical,
        disposition,
    )

    wrong_promotion = copy.deepcopy(pilot)
    next(row for row in wrong_promotion if row["id"] == "W2013175759")[
        "etapa2"
    ] = "I"
    n2 = must_fail(
        "promoción de otra A",
        wrong_promotion,
        baseline,
        catalog,
        base_catalog,
        historical,
        disposition,
    )

    omitted = [row for row in pilot if row["id"] != "W2198544034"]
    n3 = must_fail(
        "omisión de identidad",
        omitted,
        baseline,
        catalog,
        base_catalog,
        historical,
        disposition,
    )

    print("OK: 727 filas, una transición P/A→P/I parcial y once A preservadas.")
    print("OK: 295→296 registros de fuente; SRC-0313 y DOI únicos.")
    print(f"OK: controles negativos detectaron {n1}, {n2} y {n3}.")


if __name__ == "__main__":
    main()
