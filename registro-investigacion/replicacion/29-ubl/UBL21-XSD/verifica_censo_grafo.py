#!/usr/bin/env python3
"""Replica dos veces el censo y comprueba invariantes y determinismo."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
BASE = REPO / "registro-investigacion/replicacion/29-ubl/UBL21-XSD"
GENERATOR = BASE / "genera_censo_grafo.py"
QA_PATH = BASE / "censo-grafo-qa.json"
EXPECTED = {
    "root_schemas": 65,
    "xsd_files": 79,
    "type_nodes": 1282,
    "reachable_type_nodes": 1174,
    "edges": 4009,
    "candidate_function_edges": 609,
    "unresolved": 0,
    "cyclic_sccs": 13,
    "max_shortest_depth": 13,
    "focused_route_queries": 18,
    "focused_route_rows": 24,
}
OUTPUTS = [
    "censo-grafo-ubl21.json", "grafo-componentes-ubl21.csv",
    "nodos-componentes-ubl21.csv", "funciones-anidadas-ubl21.csv",
    "alcance-raices-ubl21.csv", "rutas-focales-fuera-invoice.csv",
    "ciclos-tipos-ubl21.csv", "tipos-no-resueltos-ubl21.csv",
]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(filename: str) -> list[dict[str, str]]:
    with (BASE / filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def run_once() -> dict:
    p = subprocess.run(
        [sys.executable, str(GENERATOR)], cwd=REPO,
        text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if p.returncode != 0 or p.stderr:
        raise RuntimeError(f"generador: rc={p.returncode}; stderr={p.stderr!r}")
    observed = json.loads(p.stdout)
    if observed != EXPECTED:
        raise AssertionError(f"conteos distintos: {observed!r}")
    return {"comando": f"{sys.executable} {GENERATOR.relative_to(REPO)}", "codigo_salida": p.returncode,
            "stdout": p.stdout.rstrip("\n"), "stderr": p.stderr}


def main() -> None:
    first = run_once()
    hashes_first = {name: digest(BASE / name) for name in OUTPUTS}
    second = run_once()
    hashes_second = {name: digest(BASE / name) for name in OUTPUTS}

    assert hashes_first == hashes_second, "los artefactos cambiaron entre corridas"
    summary = json.loads((BASE / "censo-grafo-ubl21.json").read_text(encoding="utf-8"))
    graph = rows("grafo-componentes-ubl21.csv")
    nodes = rows("nodos-componentes-ubl21.csv")
    functions = rows("funciones-anidadas-ubl21.csv")
    roots = rows("alcance-raices-ubl21.csv")
    focal = rows("rutas-focales-fuera-invoice.csv")
    cycles = rows("ciclos-tipos-ubl21.csv")
    unresolved = rows("tipos-no-resueltos-ubl21.csv")

    node_ids = {r["tipo_complejo"] for r in nodes}
    assert len(nodes) == len(node_ids) == EXPECTED["type_nodes"]
    assert len(roots) == EXPECTED["root_schemas"]
    assert sum(r["alcanzable_desde_raiz_documental"] == "True" for r in nodes) == EXPECTED["reachable_type_nodes"]
    assert len(graph) == EXPECTED["edges"]
    assert len(functions) == EXPECTED["candidate_function_edges"]
    assert sum(int(r["n_raices_alcanzables"]) > 1 for r in functions) == 245
    assert len(cycles) == EXPECTED["cyclic_sccs"]
    assert len(unresolved) == EXPECTED["unresolved"]
    assert Counter(int(r["n_tipos"]) for r in cycles) == Counter({1: 10, 3: 1, 8: 1, 20: 1})
    assert max(int(r["max_profundidad_minima_tipos"]) for r in roots) == EXPECTED["max_shortest_depth"]
    root_names = {r["raiz_documental"] for r in roots}
    assert {r["name"] for r in summary["roots"]} == root_names
    assert all(set(filter(None, r["raices_documentales_alcanzables"].split(";"))) <= root_names for r in functions)
    assert all(r["desde"] in node_ids for r in graph)
    assert all(r["hacia"] in node_ids for r in graph if r["relacion"] in {"elemento", "extiende"})
    assert all(r["componente_destino"] in node_ids for r in functions)
    assert all(int(r["linea_particula"]) > 0 for r in functions)
    assert all(int(r["linea_declaracion"]) > 0 for r in functions)
    source_line_cache: dict[str, int] = {}
    for r in functions:
        for path_key, line_key in (("archivo_particula", "linea_particula"), ("archivo_declaracion", "linea_declaracion")):
            source_path = r[path_key]
            if source_path not in source_line_cache:
                source_line_cache[source_path] = len((REPO / source_path).read_text(encoding="utf-8").splitlines())
            assert 1 <= int(r[line_key]) <= source_line_cache[source_path], (source_path, r[line_key])
    assert len(focal) == EXPECTED["focused_route_rows"]
    assert any(r["raiz"] == "TransportExecutionPlan" and r["funcion_candidata"] == "CarrierParty" for r in focal)
    assert any(r["raiz"] == "TransportExecutionPlanRequest" and r["funcion_candidata"] == "PayeeParty" and r["estado"].startswith("resuelta") and r["ejemplos_locales"] == "1" for r in focal)
    assert any(r["raiz"] == "DespatchAdvice" and r["funcion_candidata"] == "CarrierParty" for r in focal)
    assert any(r["raiz"] == "InventoryReport" and r["funcion_candidata"] == "InventoryReportingParty" and r["ejemplos_locales"] == "1" for r in focal)
    assert any(r["raiz"] == "CallForTenders" and r["funcion_candidata"] == "ContractingParty" and r["ejemplos_locales"] == "0" for r in focal)
    assert any(r["raiz"] == "TransportExecutionPlan" and r["funcion_candidata"] == "PayeeParty" and r["estado"] == "sin_borde_candidato_alcanzable_en_el_grafo_tipado" for r in focal)
    assert summary["cobertura"]["reachable_types_shared_by_multiple_roots"] == 850
    assert summary["cobertura"]["candidate_edge_counts_by_lexical_category"] == {
        "context_or_document_named": 171,
        "other_lexical_candidate": 45,
        "party_role_named": 369,
        "person_or_contact_named": 24,
    }

    qa = {
        "base_commit": summary["base_commit"],
        "entrada": summary["entrada"],
        "entorno": summary["entorno"],
        "replicas": [first, second],
        "observado": EXPECTED,
        "consultas_focales": 18,
        "rutas_focales_resueltas": len(focal),
        "reutilizacion_observada": {
            "tipos_alcanzables_desde_multiples_raices": 850,
            "bordes_candidatos_compartidos_por_multiples_raices": 245,
            "candidatos_por_categoria_lexica": summary["cobertura"]["candidate_edge_counts_by_lexical_category"],
        },
        "comprobaciones": {
            "determinismo_sha256_8_salidas": hashes_first == hashes_second,
            "nodos_unicos_y_destinos_de_arista_resueltos": True,
            "referencias_a_raices_validas": True,
            "localizadores_de_candidatos_en_rango_de_archivo": True,
            "ciclos_por_tamano": {str(k): v for k, v in sorted(Counter(int(r["n_tipos"]) for r in cycles).items())},
            "casos_focales": {
                "inventario_con_ejemplo": True,
                "licitacion_sin_ejemplo_sin_inferir_ausencia_normativa": True,
                "transporte_y_despacho_con_rutas_carrier": True,
                "payee_en_solicitud_de_plan_de_transporte": True,
                "payee_sin_borde_candidato_reportado_como_limite_de_filtro": True,
            },
        },
        "sha256_salidas": hashes_second,
        "limites": [
            "La etiqueta candidato proviene de una expresión regular de nombres, no de clasificación semántica.",
            "Las instancias locales solo se cuentan para rutas focales; cero ejemplos no implica que el XSD no permita la función.",
            "El grafo refleja tipos XSD 2.1; no demuestra persistencia, identidad longitudinal, mandato, ejercicio ni conducta de aplicaciones.",
        ],
    }
    QA_PATH.write_text(json.dumps(qa, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"qa": "PASS", "replicas": 2, "salidas_estables": len(OUTPUTS), "casos_focales": len(focal), "conteos": EXPECTED}, ensure_ascii=False))


if __name__ == "__main__":
    main()
