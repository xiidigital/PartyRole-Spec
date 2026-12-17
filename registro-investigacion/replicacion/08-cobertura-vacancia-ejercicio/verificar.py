#!/usr/bin/env python3
"""Clasificador sintético de evidencia acotada; no es razonador ni regla universal."""
import json
import sys
from datetime import date
from pathlib import Path

IDENTITY_KEYS = ("position_id", "role_type", "organization_context")
def parse_interval(value):
    """Acepta únicamente [YYYY-MM-DD, YYYY-MM-DD), inicio inclusivo y fin exclusivo."""
    if not isinstance(value, str):
        raise ValueError(f"intervalo no textual: {value!r}")
    if not (value.startswith("[") and value.endswith(")")):
        raise ValueError(f"intervalo fuera de la sintaxis fijada por el fixture: {value!r}")
    parts = value[1:-1].split(", ")
    if len(parts) != 2:
        raise ValueError(f"intervalo fuera de la sintaxis fijada por el fixture: {value!r}")
    start, end = (date.fromisoformat(part) for part in parts)
    if start.isoformat() != parts[0] or end.isoformat() != parts[1]:
        raise ValueError(f"fecha no canónica en intervalo: {value!r}")
    if start >= end:
        raise ValueError(f"intervalo vacío o invertido: {value!r}")
    return start, end


def same_identity(item, scope):
    return all(item.get(key) == scope[key] for key in IDENTITY_KEYS)


def intervals_intersect(left, right):
    left_start, left_end = parse_interval(left)
    right_start, right_end = parse_interval(right)
    return left_start < right_end and right_start < left_end


def row_matches_scope(row, scope):
    return same_identity(row, scope) and intervals_intersect(row["interval"], scope["interval"])


def coverage_is_exact(coverage, scope):
    return (
        coverage.get("status") == "complete"
        and same_identity(coverage, scope)
        and coverage.get("interval") == scope["interval"]
    )


def claim_is_exact_explicit_vacancy(claim, scope):
    return (
        claim.get("kind") == "explicit_vacancy_declaration"
        and same_identity(claim, scope)
        and claim.get("interval") == scope["interval"]
    )


def classify(case, scope):
    coverage = case["assignment_coverage"]
    coverage_applies = coverage_is_exact(coverage, scope)
    in_scope_assignments = [
        row for row in case["assignment_records"] if row_matches_scope(row, scope)
    ]
    outside_scope_assignment_ids = sorted(
        row["assignment_id"] for row in case["assignment_records"]
        if not row_matches_scope(row, scope)
    )
    in_scope_vacancy_claims = [
        claim for claim in case["vacancy_assertions"]
        if claim_is_exact_explicit_vacancy(claim, scope)
    ]

    if in_scope_assignments and in_scope_vacancy_claims:
        raise ValueError(
            f"{case['id']}: asignación y vacancia explícita coinciden en el mismo alcance; "
            "la evidencia contradictoria está fuera de este fixture"
        )

    if in_scope_assignments:
        assignment_state = "asignacion_documentada_en_alcance"
        register_state = "fila_de_asignacion_intersecta_alcance_consultado"
        vacancy_state = "sin_declaracion_para_alcance"
        exercise_state = (
            "Hay un registro de actividad; no se infiere su relación con la asignación"
            if case["activity_records"]
            else "Sin evidencia de ejercicio en los registros de actividad disponibles"
        )
    elif in_scope_vacancy_claims:
        assignment_state = "fuente_declara_vacancia_para_alcance_exacto"
        register_state = (
            "registro_completo_sin_fila_coincidente"
            if coverage_applies else "cobertura_no_completa_para_alcance_exacto"
        )
        vacancy_state = "fuente_declara_vacancia_en_alcance"
        exercise_state = "No inferido"
    elif coverage_applies:
        assignment_state = "sin_asignacion_en_registro_completo_para_alcance"
        register_state = "registro_completo_sin_fila_coincidente"
        vacancy_state = "vacancia_no_establecida_por_ausencia_en_registro"
        exercise_state = "Sin evidencia; la cobertura de actividad es parcial"
    else:
        assignment_state = "asignacion_no_acreditada"
        register_state = "cobertura_parcial_o_alcance_no_coincidente"
        vacancy_state = "indeterminado"
        exercise_state = "Sin evidencia; la cobertura de actividad es parcial"

    return {
        "case_id": case["id"],
        "query_scope": scope,
        "assignment_evidence": assignment_state,
        "assignment_register_result": register_state,
        "vacancy_evidence": vacancy_state,
        "exercise_evidence": exercise_state,
        "assignment_coverage_applies_to_query": coverage_applies,
        "assignment_ids_in_scope": sorted(row["assignment_id"] for row in in_scope_assignments),
        "assignment_ids_outside_scope": outside_scope_assignment_ids,
        "rule_note": "Las filas de asignación requieren coincidencia de posición, tipo y contexto, e intersección no vacía de intervalos semiabiertos; las declaraciones explícitas de vacancia requieren coincidencia exacta del alcance."
    }


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    scope = data["query_scope"]
    parse_interval(scope["interval"])
    for case in data["cases"]:
        parse_interval(case["assignment_coverage"]["interval"])
        for row in case["assignment_records"]:
            parse_interval(row["interval"])
        for claim in case["vacancy_assertions"]:
            parse_interval(claim["interval"])
    results = [classify(case, scope) for case in data["cases"]]
    by_id = {result["case_id"]: result for result in results}
    assert by_id["A-no-assignment-evidence"]["vacancy_evidence"] == "indeterminado"
    assert by_id["B-complete-register-no-row"]["vacancy_evidence"] == "vacancia_no_establecida_por_ausencia_en_registro"
    assert by_id["C-source-declares-vacancy"]["vacancy_evidence"] == "fuente_declara_vacancia_en_alcance"
    assert by_id["D-assignment-no-exercise-record"]["assignment_evidence"] == "asignacion_documentada_en_alcance"
    assert by_id["D-assignment-no-exercise-record"]["exercise_evidence"] == "Sin evidencia de ejercicio en los registros de actividad disponibles"
    assert by_id["E-vacancy-context-mismatch"]["vacancy_evidence"] == "indeterminado"
    assert by_id["F-assignment-outside-interval"]["assignment_ids_outside_scope"] == ["ASG-OUT"]
    assert by_id["F-assignment-outside-interval"]["assignment_ids_in_scope"] == []
    assert by_id["F-assignment-outside-interval"]["vacancy_evidence"] == "vacancia_no_establecida_por_ausencia_en_registro"
    assert by_id["G-assignment-partial-overlap"]["assignment_ids_in_scope"] == ["ASG-PARTIAL"]
    assert by_id["G-assignment-partial-overlap"]["assignment_evidence"] == "asignacion_documentada_en_alcance"
    assert by_id["H-assignment-touches-query-end"]["assignment_ids_in_scope"] == []
    assert by_id["H-assignment-touches-query-end"]["assignment_ids_outside_scope"] == ["ASG-TOUCH"]
    assert by_id["H-assignment-touches-query-end"]["assignment_evidence"] == "sin_asignacion_en_registro_completo_para_alcance"
    untyped = {
        "id": "untyped-vacancy-control",
        "assignment_coverage": {
            "status": "complete", **{k: scope[k] for k in IDENTITY_KEYS},
            "interval": scope["interval"]
        },
        "assignment_records": [],
        "vacancy_assertions": [{
            **{k: scope[k] for k in IDENTITY_KEYS},
            "interval": scope["interval"], "statement": "vacant"
        }],
        "activity_records": []
    }
    assert classify(untyped, scope)["vacancy_evidence"] == "vacancia_no_establecida_por_ausencia_en_registro"
    contradictory = {
        "id": "contradictory-scope-control",
        "assignment_coverage": {
            "status": "complete", **{k: scope[k] for k in IDENTITY_KEYS},
            "interval": scope["interval"]
        },
        "assignment_records": [{
            "assignment_id": "ASG-CONFLICT",
            **{k: scope[k] for k in IDENTITY_KEYS},
            "interval": scope["interval"]
        }],
        "vacancy_assertions": [{
            "kind": "explicit_vacancy_declaration",
            **{k: scope[k] for k in IDENTITY_KEYS},
            "interval": scope["interval"]
        }],
        "activity_records": []
    }
    try:
        classify(contradictory, scope)
    except ValueError as error:
        assert "fuera de este fixture" in str(error)
    else:
        raise AssertionError("contradictory exact-scope evidence must be rejected")
    output = {
        "fixture_version": data["fixture_version"],
        "synthetic": data["synthetic"],
        "position_evidence": data["position_evidence"],
        "query_scope": scope,
        "cases": results,
        "limits": [
            "Un registro completo solo permite la afirmación negativa acotada sobre las filas que figuran en ese registro.",
            "La declaración de vacancia solo se reconoce con el tipo explícito de afirmación y coincidencia exacta de identidad, contexto e intervalo; se atribuye a la fuente sintética y no se valida de forma independiente.",
            "Una fila de asignación sin una fila de actividad no demuestra que no haya ocurrido actividad.",
            "Los intervalos se limitan al formato semiabierto estricto con fechas ISO de este fixture; otros calendarios y convenciones quedan fuera del alcance.",
            "La evidencia contradictoria de asignación y vacancia para el mismo alcance exacto queda fuera de este fixture y provoca un error de entrada."
        ]
    }
    print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 verificar.py entrada.json")
    main(sys.argv[1])
