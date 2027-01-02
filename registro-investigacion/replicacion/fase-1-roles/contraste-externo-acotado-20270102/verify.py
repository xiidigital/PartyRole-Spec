#!/usr/bin/env python3
"""Verify internal distinctions in the dossier's original synthetic fixtures.

This checks only the fixture schema and expected conceptual separations. It does
not implement RBAC, Comma, or AgentCoRe, and makes no claim about model
expressivity or scientific results beyond the documented source locators.
"""
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "fixtures.json").read_text(encoding="utf-8"))


def check(label: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(label)
    print(f"PASS {label}")


def main() -> None:
    cases = {case["id"]: case for case in DATA["cases"]}
    check("unique fixture IDs", len(cases) == len(DATA["cases"]))
    check("fixture count is eight", len(cases) == 8)

    a1, a2, a3, a4, a5 = (cases[f"A{i}"] for i in range(1, 6))
    check("A1 membership does not imply active authorization", a1["expected"]["member"] and not a1["expected"]["authorized_in_session"])
    check("A1 absent execution remains absent", a1["execution_event"] is None and not a1["expected"]["execution_observed"])
    check("A2 authorization does not imply execution", a2["expected"]["authorized_in_session"] and not a2["expected"]["execution_observed"])
    check("A3 obligation does not create permission", a3["expected"]["obligation_recorded"] and not a3["expected"]["permission_assigned_to_role"] and not a3["expected"]["authorized_in_session"])
    check("A4 delegation does not imply completion", a4["delegated"] and not a4["completed"] and not a4["expected"]["execution_observed"])
    check("A5 static exclusion does not imply a transition", not a5["expected"]["transition_observed"] and a5["execution_event"] is None)

    b1, b2, b3 = (cases[f"B{i}"] for i in range(1, 4))
    check("B1 preserves agent identity across role change", b1["agent_before"]["id"] == b1["agent_after"]["id"] and b1["agent_before"]["current_role"] != b1["agent_after"]["current_role"])
    check("B2 reifies task assignment without inventing role-assignment object", bool(b2["task_assignment"]["id"]) and not b2["separate_role_assignment_entity"])
    check("B3 authority does not imply task assignment", b3["authority"] is not None and b3["task_assignment"] is None and not b3["expected"]["task_assignment_present"])

    # Negative controls: mutation-style checks that must remain false.
    check("negative: A1 cannot infer execution from membership", not (a1["expected"]["member"] and a1["expected"]["execution_observed"]))
    check("negative: A3 cannot infer approval permission from obligation", a3["commitment"] is not None and a3["role_permission"] is None)
    check("negative: A4 cannot infer task completion from delegation", a4["delegated"] and not a4["completed"])
    check("negative: B3 cannot infer assignment from authority", b3["authority"] is not None and b3["task_assignment"] is None)

    c1 = DATA["evidence_controls"][0]
    check("C1 exact identifier and license recorded", c1["work_id"] == "W7147738205" and c1["license"].startswith("CC BY 4.0"))
    check("C1 does not claim a second primary read", not c1["independent_second_primary_read"])
    check("C1 absence in note is not treated as proof of absence", not c1["expected"]["formal_role_mechanism_established"] and not c1["expected"]["absence_of_mechanism_established"] and c1["expected"]["conclusion_provisional"])

    c2 = DATA["synthetic_controls"][0]
    check("C2 synthetic label count does not identify assignment instances", c2["synthetic_only"] and len(set(c2["observed_labels"])) == 3 and len(c2["assignment_records"]) == 2 and c2["label_without_assignment_record"] not in {row["role"] for row in c2["assignment_records"]})
    print(f"RESULT fixtures={len(cases)} evidence_controls={len(DATA['evidence_controls'])} synthetic_controls={len(DATA['synthetic_controls'])} checks=19 status=pass")


if __name__ == "__main__":
    main()
