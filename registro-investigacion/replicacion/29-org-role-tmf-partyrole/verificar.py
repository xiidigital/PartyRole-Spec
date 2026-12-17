#!/usr/bin/env python3
"""Cuenta unidades explícitas en el fixture sintético; no valida ontologías ni APIs."""
import json
import sys
from pathlib import Path

PROCEDURE_VERSION = "1.0.0"


def require(condition, message):
    if not condition:
        raise SystemExit("ERROR: " + message)


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    org = data["org"]
    roles = org["roles"]
    memberships = org["memberships"]
    party_roles = data["tmf669_projection"]["party_roles"]

    role_by_id = {role["id"]: role for role in roles}
    require(len(role_by_id) == len(roles), "IDs org:Role deben ser únicos")
    require(len({row["id"] for row in memberships}) == len(memberships), "IDs Membership deben ser únicos")
    require(all(row["role_id"] in role_by_id for row in memberships), "cada Membership debe referir un rol existente")
    require(len({(row["member_id"], row["organization_id"]) for row in memberships}) == len(memberships), "pares miembro/organización deben distinguir las Membership")
    require(len({row["id"] for row in party_roles}) == len(party_roles), "IDs TMF PartyRole deben ser únicos")
    require(len({row["engagedParty"]["id"] for row in party_roles}) == len(party_roles), "participantes TMF deben ser distintos")
    require(len({row["role"] for row in party_roles}) == 1, "las dos PartyRole deben compartir la misma etiqueta de rol")
    require(len(roles) == 1 and len(memberships) == 2 and len(party_roles) == 2, "fixture esperado: 1 Role, 2 Membership, 2 PartyRole")
    require(len({role["label"] for role in roles}) == 1 and roles[0]["label"] == party_roles[0]["role"], "etiqueta sintética común CTO")

    result = {
        "fixture_version": data["fixture_version"],
        "procedure_version": PROCEDURE_VERSION,
        "counts": {
            "org_role_concepts": len(roles),
            "org_memberships": len(memberships),
            "tmf_partyrole_resources": len(party_roles)
        },
        "controls": {
            "one_org_role_reused_by_two_memberships": True,
            "two_tmf_resources_share_role_label_but_have_distinct_parties": True,
            "skos_relation_asserted": False
        },
        "limits": [
            "fixture sintético; los identificadores son locales",
            "proyección estructural de datos; no valida conformidad de TMF669 ni razona sobre OWL/RDF",
            "el conteo no prueba equivalencia entre org:Role, org:Membership y TMF PartyRole",
            "no es evidencia de asignación real ni de ejercicio observado"
        ]
    }
    sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 verificar.py entrada.json")
    main(sys.argv[1])
