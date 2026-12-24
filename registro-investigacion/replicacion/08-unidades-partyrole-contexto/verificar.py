import json
import sys


def proyectar(rows):
    by_type = {}
    by_bearer_type = {}
    by_assignment = {}
    for row in rows:
        k_type = (row["role_spec_id"], row["role_label"])
        by_type.setdefault(k_type, []).append(row)
        k_bearer = (row["party_id"], row["role_spec_id"])
        by_bearer_type.setdefault(k_bearer, []).append(row)
        by_assignment[row["party_role_assignment_id"]] = row

    type_only = [{"role_spec_id": k[0], "role_label": k[1]} for k in sorted(by_type)]
    bearer_type = [
        {"party_id": k[0], "role_spec_id": k[1], "source_rows": len(v)}
        for k, v in sorted(by_bearer_type.items())
    ]
    contextual = [
        {
            "tmf_party_role_id": row["tmf_party_role_id"],
            "party_role_assignment_id": row["party_role_assignment_id"],
            "party_id": row["party_id"],
            "role_spec_id": row["role_spec_id"],
            "role_label": row["role_label"],
            "context_id": row["context_id"],
            "valid_for": row["valid_for"],
        }
        for _, row in sorted(by_assignment.items())
    ]
    return {
        "source_records": len(rows),
        "distinct_role_types": len(type_only),
        "bearer_type_pairs": len(bearer_type),
        "contextual_assignments": len(contextual),
        "type_projection": type_only,
        "bearer_type_projection": bearer_type,
        "assignment_projection": contextual,
        "technical_vs_ontological_identifier_control": {
            "tmf_party_role_record_ids": sorted(r["tmf_party_role_id"] for r in rows),
            "arts_party_role_assignment_ids": sorted(r["party_role_assignment_id"] for r in rows),
            "ontological_instance_ids": sorted({r["ontological_instance_id"] for r in rows if r["ontological_instance_id"] is not None}),
            "mapping_asserted": False,
        },
        "limitations": [
            "El conteo BFO de instancias de rol de P2 entre C1 y C2 no se deduce; la identidad a través de contextos queda sin resolver.",
            "context_id es un campo sintético del fixture, no una columna nativa de ARTS ODM 7.3 ni un campo TMF669; party_role_assignment_id corresponde al atributo técnico que ARTS denomina PartyRoleAssignmentID.",
            "tmf_party_role_id y party_role_assignment_id son IDs técnicos de recurso/fila; no se equiparan a un identificador de instancia ontológica.",
            "La salida prueba pérdida por estas proyecciones de datos, no equivalencia ontológica ni restricciones de implementación TMF/ARTS.",
        ],
    }

payload = json.load(sys.stdin)
rows = payload["registros"]
result = proyectar(rows)
assert len(rows) == 3
assert result["distinct_role_types"] == 1
assert result["bearer_type_pairs"] == 2
assert result["contextual_assignments"] == 3
assert {r["party_id"] for r in rows} == {"P1", "P2"}
p2_contexts = {r["context_id"] for r in rows if r["party_id"] == "P2"}
assert p2_contexts == {"C1", "C2"}
tmf_ids = [r["tmf_party_role_id"] for r in rows]
assignment_ids = [r["party_role_assignment_id"] for r in rows]
assert len(set(tmf_ids)) == len(rows)
assert len(set(assignment_ids)) == len(rows)
assert set(tmf_ids).isdisjoint(assignment_ids)
assert all(r["ontological_instance_id"] is None for r in rows)
assert result["technical_vs_ontological_identifier_control"]["mapping_asserted"] is False
assert {r["tmf_party_role_id"] for r in result["assignment_projection"]} == set(tmf_ids)
assert {r["party_role_assignment_id"] for r in result["assignment_projection"]} == set(assignment_ids)
print(json.dumps(result, ensure_ascii=False, indent=2))
