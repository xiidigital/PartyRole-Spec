#!/usr/bin/env python3
"""Verifica solo los vínculos declarados en el fixture sintético."""
import json
import sys
from datetime import date
from pathlib import Path


def parse_day(value):
    return date.fromisoformat(value)


def resolve_executor_for_assignment(event, assignment):
    """Identifica al ejecutor del evento solo si el enlace a la asignación es explícito y consistente."""
    if event is None or assignment is None:
        return None
    if event.get("assignment_ref") != assignment.get("id"):
        return None
    if event.get("context") != assignment.get("context"):
        return None
    when = parse_day(event["occurred_at"])
    if not (parse_day(assignment["valid_from"]) <= when < parse_day(assignment["valid_to"])):
        return None
    executor = event.get("executed_by")
    return executor if isinstance(executor, str) and executor else None


def authority_status(_event, _assignment, instruments):
    """No convierte membresía ni acto en autoridad; este fixture no contiene instrumentos."""
    return "not_inferred" if not instruments else "requires_separate_review"


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    assert data["synthetic"] is True
    assert data["interval_semantics"] == "start inclusive, end exclusive"
    assert len(data["assignments"]) == 1
    assignment = data["assignments"][0]
    assert assignment["assignee_party"].startswith("ORG-")
    assert len(data["memberships"]) == 1
    member = data["memberships"][0]
    assert member["organization"] == assignment["assignee_party"]
    assert not data["authority_instruments"]

    events = {event["id"]: event for event in data["events"]}
    assert len(events) == len(data["events"])
    checks = []
    for check in data["checks"]:
        event = events[check["event_id"]]
        executor = resolve_executor_for_assignment(event, assignment)
        authority = authority_status(event, assignment, data["authority_instruments"])
        passed = (
            executor == check["expected_executor_for_assignment"]
            and authority == check["expected_authority"]
        )
        checks.append({
            "id": check["id"],
            "pass": passed,
            "executor_for_assignment": executor,
            "authority_inference": authority,
        })
        assert passed, "Control fallido: " + check["id"]

    assert checks[0]["executor_for_assignment"] is None, (
        "No se debe inferir el miembro desde la asignación a la organización."
    )
    assert checks[1]["authority_inference"] == "not_inferred", (
        "La pertenencia no establece facultad."
    )
    assert checks[2]["executor_for_assignment"] == member["member_party"], (
        "El vínculo explícito del evento debe identificar al ejecutor del fixture."
    )
    assert checks[2]["authority_inference"] == "not_inferred", (
        "Identificar ejecutor no prueba mandato."
    )
    assert checks[3]["executor_for_assignment"] is None, (
        "Control negativo: el contexto incompatible debe romper el enlace."
    )

    print(json.dumps({
        "synthetic_only": True,
        "checks": checks,
        "passed": len(checks),
        "total": len(checks),
        "legal_authority_conclusion": "not_determined",
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 verificar.py casos.json")
    main(sys.argv[1])
