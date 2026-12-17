#!/usr/bin/env python3
"""Clasificador sintético de evidencia acotada; no es razonador ni regla universal."""
import json
import sys
from pathlib import Path

SCOPE_KEYS = ("position_id", "role_type", "organization_context", "interval")


def matches(item, scope):
    return all(item.get(key) == scope[key] for key in SCOPE_KEYS)


def classify(case, scope):
    coverage = case["assignment_coverage"]
    coverage_applies = coverage.get("status") == "complete" and matches(coverage, scope)
    in_scope_assignments = [row for row in case["assignment_records"] if matches(row, scope)]
    outside_scope_assignment_ids = sorted(
        row["assignment_id"] for row in case["assignment_records"] if not matches(row, scope)
    )
    in_scope_vacancy_claims = [
        claim for claim in case["vacancy_assertions"]
        if matches(claim, scope) and claim.get("statement")
    ]

    if in_scope_assignments:
        assignment_state = "assignment_documented_in_scope"
        register_state = "assignment_row_found"
        vacancy_state = "not_asserted_for_scope"
        exercise_state = (
            "activity_record_present; relation_to_assignment_not_inferred"
            if case["activity_records"]
            else "no_exercise_evidence_in_available_activity_records"
        )
    elif in_scope_vacancy_claims:
        assignment_state = "source_declares_vacancy_for_exact_scope"
        register_state = (
            "complete_register_has_no_matching_row"
            if coverage_applies else "coverage_not_complete_for_exact_scope"
        )
        vacancy_state = "source_explicitly_declares_vacancy_in_scope"
        exercise_state = "not_inferred"
    elif coverage_applies:
        assignment_state = "no_assignment_recorded_in_complete_register_for_scope"
        register_state = "complete_register_has_no_matching_row"
        vacancy_state = "not_established_by_register_absence"
        exercise_state = "not_evidenced; activity coverage is partial"
    else:
        assignment_state = "assignment_not_evidenced"
        register_state = "coverage_does_not_match_exact_scope_or_is_partial"
        vacancy_state = "indeterminate"
        exercise_state = "not_evidenced; activity coverage is partial"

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
        "rule_note": "A missing row/triple never becomes a vacancy claim; a source statement applies only to its matching context and interval."
    }


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    scope = data["query_scope"]
    results = [classify(case, scope) for case in data["cases"]]
    by_id = {result["case_id"]: result for result in results}
    assert by_id["A-no-assignment-evidence"]["vacancy_evidence"] == "indeterminate"
    assert by_id["B-complete-register-no-row"]["vacancy_evidence"] == "not_established_by_register_absence"
    assert by_id["C-source-declares-vacancy"]["vacancy_evidence"] == "source_explicitly_declares_vacancy_in_scope"
    assert by_id["D-assignment-no-exercise-record"]["assignment_evidence"] == "assignment_documented_in_scope"
    assert by_id["D-assignment-no-exercise-record"]["exercise_evidence"] == "no_exercise_evidence_in_available_activity_records"
    assert by_id["E-vacancy-context-mismatch"]["vacancy_evidence"] == "indeterminate"
    assert by_id["F-assignment-outside-interval"]["assignment_ids_outside_scope"] == ["ASG-OUT"]
    assert by_id["F-assignment-outside-interval"]["vacancy_evidence"] == "not_established_by_register_absence"
    output = {
        "fixture_version": data["fixture_version"],
        "synthetic": data["synthetic"],
        "position_evidence": data["position_evidence"],
        "query_scope": scope,
        "cases": results,
        "limits": [
            "A complete register supports only the scoped negative statement about rows in that register.",
            "A vacancy statement is attributed to the synthetic source and is not independently validated.",
            "An assignment record without an activity record does not prove that no activity occurred."
        ]
    }
    print(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 verificar.py entrada.json")
    main(sys.argv[1])
