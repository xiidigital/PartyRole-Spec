#!/usr/bin/env python3
"""Verificación de solo lectura de la conciliación saliente de 30 I."""
import csv
import io
import json
import subprocess
import sys
from pathlib import Path

REV = "a7fdf6257aa3410bf8c3217aab93740993736a50"
BASE = "b5f3f048e0d9d897051d672a03a24b7db1b2d933"
PR222 = "405866b84c01d786693c62134cd3f427f180de65"


def show(repo: Path, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{REV}:{path}"])


def fail_if_bad(rows, expected_count, label):
    pairs = [(r["origen_id"], r["destino_id"]) for r in rows]
    if len(rows) != expected_count:
        raise ValueError(f"{label}: cantidad {len(rows)}; esperada {expected_count}")
    if len(set(pairs)) != expected_count:
        raise ValueError(f"{label}: par dirigido duplicado")


def must_fail(rows, expected_count, label):
    try:
        fail_if_bad(rows, expected_count, label)
    except ValueError:
        return
    raise AssertionError(f"el control negativo no detectó {label}")


def canonical_pairs(rows, canonical):
    return [(canonical(r["origen_id"]), canonical(r["destino_id"])) for r in rows]


def require_edge_set(rows, expected_pairs, canonical, label):
    actual = canonical_pairs(rows, canonical)
    if len(actual) != len(expected_pairs) or len(set(actual)) != len(actual) or set(actual) != expected_pairs:
        raise ValueError(f"{label}: conjuntos de pares canónicos distintos")


def must_fail_edge_set(rows, expected_pairs, canonical, label):
    try:
        require_edge_set(rows, expected_pairs, canonical, label)
    except ValueError:
        return
    raise AssertionError(f"el control negativo no detectó {label}")


def main(repo: Path):
    commit = subprocess.check_output(["git", "-C", str(repo), "show", "-s", "--format=%H %P", REV], text=True).strip().split()
    if commit != [REV, BASE, PR222]:
        raise ValueError(f"identidad/base de commit inesperada: {commit}")

    pilot = list(csv.DictReader(io.StringIO(show(repo, "registro-investigacion/piloto.csv").decode("utf-8"))))
    included = {r["id"] for r in pilot if r["etapa2"] == "I"}
    if len(included) != 30:
        raise ValueError(f"piloto: {len(included)} I, esperadas 30 únicas")

    here = Path(__file__).resolve().parent
    edges = list(csv.DictReader((here / "referencias-dirigidas.csv").open(encoding="utf-8", newline="")))
    fail_if_bad(edges, 13, "pares adicionales")
    aliases = {"W2038429440": "SRC-0001", "W7250647378": "SRC-0002", "W3135634956": "SRC-0003"}
    canonical = lambda work_id: aliases.get(work_id, work_id)
    for r in edges:
        if canonical(r["origen_id"]) not in included or canonical(r["destino_id"]) not in included:
            raise ValueError(f"extremo fuera de las I: {r['origen_id']} -> {r['destino_id']}")

    status = list(csv.DictReader((here / "cohorte-30i.csv").open(encoding="utf-8", newline="")))
    ids = [r["id"] for r in status]
    if len(ids) != 30 or len(set(ids)) != 30 or set(ids) != included:
        raise ValueError("matriz de cohorte no coincide exactamente con las 30 I")
    counts = {}
    for r in status:
        counts[r["estado_saliente_en_este_corte"]] = counts.get(r["estado_saliente_en_este_corte"], 0) + 1
    expected = {
        "cotejo_delimitado_existente": 3,
        "arista_saliente_existente": 8,
        "aristas_salientes_existentes": 2,
        "negativo_parcial_sin_arista": 1,
        "sin_traza_saliente_local_en_el_corte": 16,
    }
    if counts != expected:
        raise ValueError(f"balance por origen no coincide: {counts}")

    rastreo = show(repo, "02-bibliografia/rastreo-semillas.md").decode("utf-8")
    balance = show(repo, "registro-investigacion/replicacion/fase-1-roles/cobertura-plan-20261218.md").decode("utf-8")
    if "14 títulos" not in rastreo or "15 menciones / 14 obras citadas" not in balance:
        raise ValueError("balance #207 no coincide con el artefacto fijado")
    mapa = show(repo, "registro-investigacion/replicacion/fase-1-roles/mapa-de-dependencias-cierre-20261219.md").decode("utf-8")
    map_pairs = [
        ("W4404868183", "W7250647378"), ("W4404868183", "W3135634956"),
        ("W7134900205", "W2038429440"), ("W2760571717", "W7250647378"),
        ("W2121939662", "W7250647378"), ("W2099405401", "W7250647378"),
        ("W3135634956", "W7250647378"),
    ]
    map_lines = mapa.splitlines()
    for source, target in map_pairs:
        if not any(source in line and target in line for line in map_lines):
            raise ValueError(f"relación del mapa no hallada en mismo pasaje: {source} -> {target}")
    r4 = show(repo, "registro-investigacion/replicacion/fase-1-roles/adjudicacion-cohorte-15-20261220/cotejo-saliente-cinco-altas-r4.md").decode("utf-8")
    r4_pairs = [
        ("W7140189198", "W3161906559"), ("W4319881075", "W3161906559"),
        ("W3199651620", "W3161906559"), ("W3199651620", "W2133727307"),
        ("W2145906432", "W2133727307"), ("W2160536524", "W2133727307"),
    ]
    for source, target in r4_pairs:
        if f"{source} → {target}" not in r4:
            raise ValueError(f"relación R4 no hallada: {source} -> {target}")
    if len(map_pairs) != 7 or len(r4_pairs) != 6:
        raise ValueError("subtotal de relaciones del mapa/R4 cambió")
    expected_pairs = {(canonical(source), canonical(target)) for source, target in map_pairs + r4_pairs}
    if len(expected_pairs) != 13:
        raise ValueError("fuentes map+R4 no producen 13 pares canónicos distintos")
    require_edge_set(edges, expected_pairs, canonical, "pares CSV frente a mapa+R4")

    inventory = list(csv.DictReader(io.StringIO(show(repo, "registro-investigacion/replicacion/fase-1-roles/salientes-inventario-20261221.csv").decode("utf-8"))))
    exact = sum(r["tipo_coincidencia"] == "exacta" for r in inventory)
    family = sum(r["tipo_coincidencia"] == "familia" for r in inventory)
    origins = {r["origen_id"] for r in inventory}
    if len(inventory) != 37 or exact != 36 or family != 1 or origins & included:
        raise ValueError("inventario previo de seis fuentes cambiado o mezclado con las 30 I")

    must_fail(edges[:-1], 13, "omisión")
    must_fail(edges + edges[:1], 13, "duplicación")
    substituted = [dict(row) for row in edges]
    for row in substituted:
        if row["origen_id"] == "W4404868183" and row["destino_id"] == "W7250647378":
            row["destino_id"] = "W2038429440"
            break
    else:
        raise ValueError("no existe el par para el negativo de sustitución")
    if len(substituted) != 13 or len(set((r["origen_id"], r["destino_id"]) for r in substituted)) != 13:
        raise AssertionError("negativo de sustitución alteró la cardinalidad/identidad de pares")
    must_fail_edge_set(substituted, expected_pairs, canonical, "sustitución de igual tamaño")
    output = {
        "commit": REV,
        "base_main": BASE,
        "parent_pr222": PR222,
        "I_unicas": len(included),
        "balance_origenes": counts,
        "pares_adicionales_exactos": len(edges),
        "pares_csv_canonicos": len(set(canonical_pairs(edges, canonical))),
        "pares_fuente_canonicos_map_mas_r4": len(expected_pairs),
        "pares_mapa_dependencias": len(map_pairs),
        "pares_cinco_altas_r4": len(r4_pairs),
        "rastreo_207": {"menciones": 15, "obras": 14, "alias_destinos": aliases},
        "inventario_seis_fuentes_fuera_de_las_30_I": {"filas": len(inventory), "exactas": exact, "familia": family},
        "controles_negativos": ["omisión detectada", "duplicación detectada", "sustitución de igual tamaño detectada"],
        "red": "no usada",
        "escrituras_en_checkout": False,
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 verificar.py /ruta/al/checkout")
    main(Path(sys.argv[1]).resolve())
