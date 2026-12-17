#!/usr/bin/env python3
"""Check a manually transcribed, context-scoped roster/vote join; not source extraction."""
import json
import sys
from copy import deepcopy
from pathlib import Path


def person_key(person):
    name = " ".join((person.get("name") or "").casefold().split())
    state = person.get("state")
    return (name, state.upper() if state else None)


def context_complete(context):
    return bool(context.get("committee") and context.get("meeting_date") and context.get("event_page"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_selections(data):
    selection = data.get("selection")
    report = data.get("ranking_member_report")
    require(isinstance(selection, dict), "falta la evidencia de selección H. Res. 15")
    require(selection.get("person") == {"name": "Jamie Raskin", "state": "MD"}, "persona de selección inesperada")
    require(selection.get("committee") == "Committee on Oversight and Accountability", "comité de selección inesperado")
    require(selection.get("date") == "2023-01-10", "fecha de selección inesperada")
    require(selection.get("claim") == "elected to committee", "la fuente no acredita la selección declarada")
    require(selection.get("ranking_member_designation") is False, "H. Res. 15 no debe convertirse en designación de Ranking Member")
    require(isinstance(report, dict), "falta la fuente separada sobre Ranking Member")
    require(report.get("person") == selection.get("person"), "persona distinta entre fuentes")
    require(report.get("role") == "Ranking Member", "función reportada inesperada")
    require(report.get("date") == "2022-12-22", "fecha del comunicado inesperada")
    require(report.get("claim") == "office reports Democratic caucus election", "el comunicado no acredita la afirmación delimitada")
    require(report.get("is_house_resolution_15") is False, "el comunicado no es H. Res. 15")
    return True


def reject_if_missing(data, key):
    mutated = deepcopy(data)
    mutated.pop(key, None)
    try:
        validate_selections(mutated)
    except ValueError:
        return True
    raise AssertionError(f"no se rechazó entrada sin {key}")


def can_join(person_a, person_b, context_a, context_b):
    if not context_complete(context_a or {}) or not context_complete(context_b or {}):
        return False
    same_context = all(context_a[key] == context_b[key] for key in ("committee", "meeting_date", "event_page"))
    key_a, key_b = person_key(person_a), person_key(person_b)
    return same_context and key_a == key_b and key_a[1] is not None


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_selections(data)
    missing_selection_rejected = reject_if_missing(data, "selection")
    missing_role_report_rejected = reject_if_missing(data, "ranking_member_report")
    ctx = data["shared_context"]
    if not context_complete(ctx):
        raise SystemExit("contexto externo incompleto")
    roster = {person_key(row["person"]): row for row in data["roster"]}
    vote_rows = {person_key(row["person"]): row for row in data["vote"]["rows"]}
    target = ("jamie raskin", "MD")
    control = ("eleanor holmes norton", "DC")
    assert target in roster and target in vote_rows
    assert control in roster and control in vote_rows
    assert can_join(roster[target]["person"], vote_rows[target]["person"], ctx, ctx)
    assert can_join(roster[control]["person"], vote_rows[control]["person"], ctx, ctx)
    assert not can_join(roster[target]["person"], data["name_only_control"]["person"], ctx, data["name_only_control"].get("context"))
    assert not can_join(roster[target]["person"], vote_rows[control]["person"], ctx, ctx)
    assert roster[target]["role_label"] == "Ranking Member"
    assert vote_rows[target]["role_label"] == "Ranking Member"
    assert vote_rows[target]["vote"] == "Aye"
    assert vote_rows[control]["vote"] == "Aye"
    assert target != control
    assert not data["shared_context"]["source_rows_cite_member_id"]
    assert not data["shared_context"]["source_rows_cite_assignment_id"]
    assert not data["shared_context"]["vote_row_cites_resolution_id"]
    result = {
        "case_id": data["case_id"],
        "selection_for_committee_documented": True,
        "ranking_member_report_is_separate_source": True,
        "missing_selection_mutation": "rejected" if missing_selection_rejected else "unexpectedly accepted",
        "missing_ranking_member_report_mutation": "rejected" if missing_role_report_rejected else "unexpectedly accepted",
        "roster_to_vote_join": "accepted: exact name+state and same externally documented committee/date context",
        "raskin_vote_recorded": vote_rows[target]["vote"],
        "other_named_row_control": "Norton DC remains a separate participant row",
        "name_only_without_state_or_context": "rejected",
        "assignment_id_cited_by_vote": False,
        "resolution_id_cited_by_vote": False,
        "supports_action_exclusively_in_virtue_of_role": False,
        "supports_authority_or_mandate": False,
        "interpretation": "recorded committee participation only; not causal attribution to the role"
    }
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 verify.py case.json")
    main(sys.argv[1])
