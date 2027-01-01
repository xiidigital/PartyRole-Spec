#!/usr/bin/env python3
"""Comprueba cuatro testigos finitos de CROI, Def. 2.9 condiciones 3–4."""

import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
FIXTURE = json.loads((HERE / "casos.json").read_text(encoding="utf-8"))


def evaluate(case):
    objects = case["objects"]
    compartments = case["compartments"]
    roles = case["roles"]
    plays = [tuple(row) for row in case["plays"]]
    violations = []

    domain = set(objects) | set(compartments) | set(roles)
    if set(objects) & set(compartments) or set(objects) & set(roles) or set(compartments) & set(roles):
        violations.append("shape:domain_partition")
    if not domain:
        violations.append("shape:nonempty_domain")
    if set(objects.values()) - set(FIXTURE["natural_types"]):
        violations.append("shape:object_type")
    if set(compartments.values()) - set(FIXTURE["compartment_types"]):
        violations.append("shape:compartment_type")
    if set(roles.values()) - set(FIXTURE["role_types"]):
        violations.append("shape:role_type")

    fills = {tuple(pair) for pair in FIXTURE["fills"]}
    parts = {tuple(pair) for pair in FIXTURE["parts"]}
    seen_role_pairs = {}
    role_to_pairs = {role: set() for role in roles}
    for obj, compartment, role in plays:
        if obj not in objects and obj not in compartments:
            violations.append("shape:play_object")
            continue
        if compartment not in compartments:
            violations.append("shape:play_compartment")
            continue
        if role not in roles:
            violations.append("shape:play_role")
            continue
        object_type = objects.get(obj, compartments.get(obj))
        role_type = roles[role]
        if (object_type, role_type) not in fills:
            violations.append("constraint_1:fills")
        if (compartments[compartment], role_type) not in parts:
            violations.append("constraint_2:parts")
        key = (obj, compartment, role_type)
        previous = seen_role_pairs.get(key)
        if previous is not None and previous != role:
            violations.append("constraint_3:one_role_instance_per_type_and_context")
        else:
            seen_role_pairs[key] = role
        role_to_pairs[role].add((obj, compartment))

    for role, pairs in role_to_pairs.items():
        if len(pairs) != 1:
            violations.append("constraint_4:one_object_compartment_pair_per_role_instance")

    links = {}
    for entry in case["links"]:
        key = (entry["relation_type"], entry["compartment"])
        if key in links:
            violations.append("shape:links_function")
        links[key] = {tuple(pair) for pair in entry["pairs"]}
    expected_link_keys = {
        (relationship_type, compartment)
        for relationship_type in FIXTURE["relationship_types"]
        for compartment in compartments
    }
    if set(links) != expected_link_keys:
        violations.append("shape:links_total_function")
    rel = {tuple(pair) for pair in FIXTURE["rel"]}
    played_role_pairs = {(compartment, role) for _, compartment, role in plays}
    for (relationship_type, compartment), role_pairs in links.items():
        if relationship_type not in FIXTURE["relationship_types"] or compartment not in compartments:
            violations.append("shape:links_domain")
        for first, second in role_pairs:
            if first not in roles or second not in roles:
                violations.append("constraint_5:linked_roles_exist")
                continue
            if (compartment, first) not in played_role_pairs or (compartment, second) not in played_role_pairs:
                violations.append("constraint_5:linked_roles_played_in_compartment")
            if (roles[first], roles[second]) not in rel:
                violations.append("constraint_6:relation_type_respected")

    return sorted(set(violations))


def main():
    results = {
        "scope": FIXTURE["scope"],
        "cases": [
            {"id": case["id"], "violations": evaluate(case)}
            for case in FIXTURE["cases"]
        ],
    }
    expected = json.loads((HERE / "results.json").read_text(encoding="utf-8"))
    if results != expected:
        raise SystemExit("FAIL: la salida no coincide con results.json")
    print(json.dumps(results, ensure_ascii=False, sort_keys=True, indent=2))
    print("OK: 4 casos y resultados esperados coinciden")


if __name__ == "__main__":
    main()
