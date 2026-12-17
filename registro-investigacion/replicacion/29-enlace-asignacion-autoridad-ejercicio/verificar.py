#!/usr/bin/env python3
"""Valida reglas locales de inferencia; no extrae ni autentica documentos fuente."""
import argparse
import copy
import json
from datetime import date
from pathlib import Path


def in_interval(day, start, end):
    d = date.fromisoformat(day)
    return date.fromisoformat(start) <= d < date.fromisoformat(end)


def evaluate(case):
    appointment = case.get("appointment")
    action = case.get("action")
    mandate = case.get("mandate")
    doc_function = case.get("document_function")

    selection = "documented" if appointment and appointment.get("scope") == "selected_for_committee" else "not_established"
    assignment = "identified" if appointment and appointment.get("assignment_id") else "not_established"
    participation = "reported" if action and action.get("subject") and action.get("event") else "not_established"
    document_role = "declared_in_document" if doc_function and doc_function.get("function") else "not_established"

    authority = "not_established"
    if mandate and mandate.get("explicit") is True and action:
        if (mandate.get("subject") == action.get("subject")
                and mandate.get("action") == action.get("event")
                and mandate.get("context") == action.get("context")
                and in_interval(action["date"], mandate["from"], mandate["to_exclusive"])):
            authority = "supported_within_synthetic_scope"
    elif mandate and mandate.get("explicit") is True and not action:
        authority = "instrument_recorded_scope_not_tested_against_act"

    exercise = "not_established"
    if appointment and action and appointment.get("assignment_id"):
        same = (
            appointment.get("subject") == action.get("subject")
            and appointment.get("context") == action.get("context")
            and action.get("assignment_ref") == appointment.get("assignment_id")
            and appointment.get("position") == action.get("capacity_claim")
            and in_interval(action["date"], appointment["from"], appointment["to_exclusive"])
        )
        if same:
            exercise = "supported_by_explicit_synthetic_link"

    return {
        "id": case["id"],
        "selection": selection,
        "assignment": assignment,
        "reported_role_status": "reported_at_source_date" if case.get("role_status") else "not_established",
        "document_function": document_role,
        "participation": participation,
        "authority": authority,
        "exercise_of_assigned_role": exercise,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="cases.json")
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    results = [evaluate(case) for case in data["cases"]]
    by_id = {r["id"]: r for r in results}
    assert len(by_id) == len(results), "case IDs must be unique"

    # Positive and negative controls ensure the dimensions remain independent.
    assert by_id["raskin_registros_separados"]["selection"] == "documented"
    assert by_id["raskin_registros_separados"]["participation"] == "reported"
    assert by_id["raskin_registros_separados"]["exercise_of_assigned_role"] == "not_established"
    assert by_id["raskin_registros_separados"]["authority"] == "not_established"
    assert by_id["ubl_invoice_function_only"]["document_function"] == "declared_in_document"
    assert by_id["ubl_invoice_function_only"]["assignment"] == "not_established"
    assert by_id["ubl_invoice_function_only"]["authority"] == "not_established"
    assert by_id["synthetic_mandate_without_event"]["authority"] == "instrument_recorded_scope_not_tested_against_act"
    assert by_id["synthetic_mandate_without_event"]["exercise_of_assigned_role"] == "not_established"
    assert by_id["synthetic_mandate_action_unlinked"]["authority"] == "supported_within_synthetic_scope"
    assert by_id["synthetic_mandate_action_unlinked"]["exercise_of_assigned_role"] == "not_established"
    assert by_id["positivo_sintetico"]["exercise_of_assigned_role"] == "supported_by_explicit_synthetic_link"
    assert by_id["positivo_sintetico"]["authority"] == "not_established"
    assert by_id["negativo_sintetico_solo_coincidencia"]["exercise_of_assigned_role"] == "not_established"
    assert by_id["negativo_sintetico_contexto_distinto"]["exercise_of_assigned_role"] == "not_established"

    positive = next(c for c in data["cases"] if c["id"] == "positivo_sintetico")
    no_reference = copy.deepcopy(positive)
    no_reference["action"]["assignment_ref"] = None
    wrong_context = copy.deepcopy(positive)
    wrong_context["action"]["context"] = "transaction T-9"
    outside_interval = copy.deepcopy(positive)
    outside_interval["action"]["date"] = "2027-01-01"
    mandate_only = next(c for c in data["cases"] if c["id"] == "synthetic_mandate_without_event")
    without_mandate = copy.deepcopy(mandate_only)
    without_mandate["mandate"] = None
    mutations = [
        {"id": "quitar_referencia_asignacion", "expected": "not_established", "actual": evaluate(no_reference)["exercise_of_assigned_role"]},
        {"id": "cambiar_contexto", "expected": "not_established", "actual": evaluate(wrong_context)["exercise_of_assigned_role"]},
        {"id": "fecha_fuera_intervalo", "expected": "not_established", "actual": evaluate(outside_interval)["exercise_of_assigned_role"]},
        {"id": "retirar_instrumento", "expected": "not_established", "actual": evaluate(without_mandate)["authority"]},
    ]
    assert all(item["expected"] == item["actual"] for item in mutations)

    output = {
        "fixture_version": data["version"],
        "evidence_limit": data["provenance_note"],
        "assertions": "PASS",
        "case_count": len(results),
        "mutation_controls": mutations,
        "results": results,
        "interpretation_limit": "Rule checks on declared synthetic/transcribed fields only; no source extraction, legal validation, schema conformance, or source authentication."
    }
    print(json.dumps(output, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
