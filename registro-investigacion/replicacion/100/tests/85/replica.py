"""REPLICA sintética de los tres casos descritos en el borrador #85. No es original."""
import json
from pathlib import Path

FIXTURES = Path(__file__).with_name("fixtures.json")
data = json.loads(FIXTURES.read_text())

def decide(c):
    if c["assignment_subject_matches"] is False:
        return "RECHAZAR_ENLACE_FALSO"
    if (c["party_match_qualified"] is True and c["invoice_event_bridge"] is True
            and c["assignment_subject_matches"] is True and c["scope_matches"] is True
            and c["period_compatible"] is True):
        return "SUSTENTADO_EN_FIXTURE"
    return "AMBIGUO_ABSTENERSE"

trace = []
for case in data["casos"]:
    observed = decide(case)
    assert observed == case["expected"], (case["id"], observed, case["expected"])
    row = {"case": case["id"], "expected": case["expected"], "observed": observed}
    trace.append(row)
    print(f"{case['id']}: esperado={row['expected']} observado={observed}")
assert len(trace) == 3
print("TOTAL casos=3; sustentados=1; ambiguos=1; rechazados=1")
(Path(__file__).with_name("trace.json")).write_text(json.dumps(trace, ensure_ascii=False, indent=2) + "\n")
