#!/usr/bin/env python3
"""Valida reglas locales de inferencia; no extrae ni autentica documentos fuente."""
import argparse
import copy
import hashlib
import json
from datetime import date
from pathlib import Path
import sys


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
    mandate_fields = ("subject", "principal", "action", "context", "from", "to_exclusive", "instrument_id")
    mandate_complete = bool(mandate) and mandate.get("explicit") is True and all(mandate.get(k) not in (None, "") for k in mandate_fields)
    if mandate_complete and action:
        if (mandate.get("subject") == action.get("subject")
                and mandate.get("action") == action.get("event")
                and mandate.get("context") == action.get("context")
                and in_interval(action["date"], mandate["from"], mandate["to_exclusive"])):
            authority = "supported_within_synthetic_scope"
    elif mandate_complete and not action:
        authority = "instrument_recorded_scope_not_tested_against_act"

    exercise = "not_established"
    assignment_fields = ("subject", "position", "context", "assignment_id", "from", "to_exclusive")
    action_fields = ("subject", "event", "context", "date", "assignment_ref", "capacity_claim")
    assignment_complete = bool(appointment) and all(appointment.get(k) not in (None, "") for k in assignment_fields)
    action_complete = bool(action) and all(action.get(k) not in (None, "") for k in action_fields)
    if assignment_complete and action_complete:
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
    package_dir = Path(__file__).resolve().parent
    parser.add_argument("--input", default=str(package_dir / "cases.json"))
    parser.add_argument("--check-references", action="store_true", help="Compara la salida calculada con run-1.json y run-2.json sin escribir esos archivos.")
    args = parser.parse_args()
    input_bytes = Path(args.input).read_bytes()
    data = json.loads(input_bytes.decode("utf-8"))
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
    no_capacity = copy.deepcopy(positive)
    no_capacity["action"]["capacity_claim"] = None
    both_capacity_missing = copy.deepcopy(positive)
    both_capacity_missing["appointment"]["position"] = None
    both_capacity_missing["action"]["capacity_claim"] = None
    empty_link = copy.deepcopy(positive)
    empty_link["action"]["assignment_ref"] = ""
    wrong_context = copy.deepcopy(positive)
    wrong_context["action"]["context"] = "transaction T-9"
    wrong_subject = copy.deepcopy(positive)
    wrong_subject["action"]["subject"] = "P-99"
    outside_interval = copy.deepcopy(positive)
    outside_interval["action"]["date"] = "2027-01-01"
    mandate_case = next(c for c in data["cases"] if c["id"] == "synthetic_mandate_action_unlinked")
    action_changed = copy.deepcopy(mandate_case)
    action_changed["action"]["event"] = "approve_order"
    mandate_without_instrument = copy.deepcopy(mandate_case)
    mandate_without_instrument["mandate"] = None
    mandate_wrong_context = copy.deepcopy(mandate_case)
    mandate_wrong_context["mandate"]["context"] = "transaction T-9"
    mandate_wrong_action = copy.deepcopy(mandate_case)
    mandate_wrong_action["mandate"]["action"] = "approve_order"
    mandate_wrong_subject = copy.deepcopy(mandate_case)
    mandate_wrong_subject["mandate"]["subject"] = "P-99"
    mandate_expired = copy.deepcopy(mandate_case)
    mandate_expired["mandate"]["to_exclusive"] = "2026-12-17"

    positive_result = evaluate(mandate_case)
    removed_instrument_result = evaluate(mandate_without_instrument)
    assert positive_result["authority"] == "supported_within_synthetic_scope"
    assert positive_result["participation"] == "reported"
    assert removed_instrument_result["authority"] == "not_established"
    assert removed_instrument_result["participation"] == "reported"
    assert removed_instrument_result["participation"] == positive_result["participation"]

    mutations = [
        {"id": "acto_sin_referencia_asignacion", "expected": "not_established", "actual": evaluate(no_reference)["exercise_of_assigned_role"]},
        {"id": "acto_sin_capacidad", "expected": "not_established", "actual": evaluate(no_capacity)["exercise_of_assigned_role"]},
        {"id": "capacidad_ausente_en_ambos", "expected": "not_established", "actual": evaluate(both_capacity_missing)["exercise_of_assigned_role"]},
        {"id": "enlace_vacio", "expected": "not_established", "actual": evaluate(empty_link)["exercise_of_assigned_role"]},
        {"id": "asignacion_contexto_distinto", "expected": "not_established", "actual": evaluate(wrong_context)["exercise_of_assigned_role"]},
        {"id": "asignacion_sujeto_distinto", "expected": "not_established", "actual": evaluate(wrong_subject)["exercise_of_assigned_role"]},
        {"id": "asignacion_vencida", "expected": "not_established", "actual": evaluate(outside_interval)["exercise_of_assigned_role"]},
        {"id": "mandato_ausente_con_acto", "baseline_authority": positive_result["authority"], "baseline_participation": positive_result["participation"], "expected": "not_established", "actual": removed_instrument_result["authority"], "participation_after": removed_instrument_result["participation"]},
        {"id": "mandato_contexto_distinto", "expected": "not_established", "actual": evaluate({**mandate_case, "mandate": mandate_wrong_context["mandate"]})["authority"]},
        {"id": "mandato_accion_distinta", "expected": "not_established", "actual": evaluate({**mandate_case, "mandate": mandate_wrong_action["mandate"]})["authority"]},
        {"id": "mandato_sujeto_distinto", "expected": "not_established", "actual": evaluate({**mandate_case, "mandate": mandate_wrong_subject["mandate"]})["authority"]},
        {"id": "mandato_vencido_extremo_exclusivo", "expected": "not_established", "actual": evaluate({**mandate_case, "mandate": mandate_expired["mandate"]})["authority"]},
        {"id": "acto_distinto_del_alcance", "expected": "not_established", "actual": evaluate(action_changed)["authority"]},
    ]
    assert all(item["expected"] == item["actual"] for item in mutations)

    output = {
        "fixture_version": data["version"],
        "input_sha256": hashlib.sha256(input_bytes).hexdigest(),
        "evidence_limit": data["provenance_note"],
        "assertions": "PASS",
        "case_count": len(results),
        "mutation_controls": mutations,
        "results": results,
        "interpretation_limit": "Rule checks on declared synthetic/transcribed fields only; no source extraction, legal validation, schema conformance, or source authentication."
    }
    serialized_bytes = (json.dumps(output, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")
    if args.check_references:
        for name in ("run-1.json", "run-2.json"):
            expected = (package_dir / name).read_bytes()
            if serialized_bytes != expected:
                print(f"La salida calculada difiere byte a byte de {name}; manifiesto y trazas deben revisarse.", file=sys.stderr)
                return 1
    sys.stdout.buffer.write(serialized_bytes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
