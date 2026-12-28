#!/usr/bin/env python3
"""Verifica el expediente de esquemas y ejemplos sintéticos; no valida criptografía."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from jsonschema import Draft7Validator, FormatChecker
from jsonschema.exceptions import ValidationError


ROOT = Path(__file__).resolve().parent
AUTH_FILE = "ecr-authorization-vlei-credential.json"
ROLE_FILE = "legal-entity-engagement-context-role-vLEI-credential.json"
ENTITY_FILE = "legal-entity-vLEI-credential.json"
LICENSE_FILE = "LICENSE"

EXPECTED = {
    AUTH_FILE: (
        "9bf403fcfcef5445a110e4db34eb9b65f21dcbe4",
        "b980ae686d2bc9f8116699204986e311c6c3fc347dd0440270093c6c8bf09850",
        "EH6ekLjSr8V32WyFbGe1zXjTzFs9PkTYmupJ9H65O14g",
    ),
    ROLE_FILE: (
        "d5c6828be1e83db692f3a6b62716ab3dd07123cd",
        "8fa4579ada66684eb49a2f91cd0786a91699bb1360fb50e80cbc3a3386618dd0",
        "EEy9PkikFcANV1l7EHukCeXqrzT1hNZjGlUk7wuMO5jw",
    ),
    ENTITY_FILE: (
        "77996d61ad146681dece66bf90399161c3aa52ea",
        "0d6eab3918a945ac66199fb45a506d6ec3db2687aa4498b0672c18a282a5da7a",
        "ENPXp1vQzRF6JwIuS-mp2U8Uf1MoADoP_GqQ62VsDZWY",
    ),
    LICENSE_FILE: (
        "261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64",
        "c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4",
        None,
    ),
}

AUTH_ID = EXPECTED[AUTH_FILE][2]
ROLE_ID = EXPECTED[ROLE_FILE][2]
ENTITY_ID = EXPECTED[ENTITY_FILE][2]
QVI_SCHEMA_ID = "EBfdlu8R27Fbx-ehrqwImnK-8Cm79sqbAQ4MmvEAYqao"
DATE = "2026-12-28T14:00:00Z"


def check_hashes() -> None:
    for filename, (expected_git, expected_sha256, _) in EXPECTED.items():
        payload = (ROOT / filename).read_bytes()
        header = f"blob {len(payload)}\0".encode("ascii")
        actual_git = hashlib.sha1(header + payload).hexdigest()
        actual_sha256 = hashlib.sha256(payload).hexdigest()
        assert actual_git == expected_git, f"SHA de blob distinto: {filename}"
        assert actual_sha256 == expected_sha256, f"SHA-256 distinto: {filename}"


def load_schema(filename: str) -> dict:
    schema = json.loads((ROOT / filename).read_text(encoding="utf-8"))
    Draft7Validator.check_schema(schema)
    return schema


def expanded_block(schema: dict, key: str) -> dict:
    return next(
        part
        for part in schema["properties"][key]["oneOf"]
        if part.get("type") == "object"
    )


def check_schema_shape(auth: dict, role: dict, entity: dict) -> None:
    assert auth["$id"] == AUTH_ID and auth["version"] == "1.0.0"
    assert role["$id"] == ROLE_ID and role["version"] == "1.0.0"
    assert entity["$id"] == ENTITY_ID and entity["version"] == "1.0.0"

    auth_attrs = expanded_block(auth, "a")
    role_attrs = expanded_block(role, "a")
    entity_attrs = expanded_block(entity, "a")
    assert set(auth_attrs["required"]) == {
        "i", "dt", "AID", "LEI", "personLegalName", "engagementContextRole"
    }
    assert set(role_attrs["required"]) == {
        "i", "dt", "LEI", "personLegalName", "engagementContextRole"
    }
    assert set(entity_attrs["required"]) == {"i", "dt", "LEI"}

    auth_edges = expanded_block(auth, "e")
    role_edge_alternatives = [
        part for part in role["properties"]["e"]["oneOf"]
        if part.get("type") == "object"
    ]
    entity_edges = expanded_block(entity, "e")
    assert "le" in auth_edges["properties"]
    role_edge_keys = {
        next(iter(set(part["properties"]) - {"d"}))
        for part in role_edge_alternatives
    }
    assert role_edge_keys == {"auth", "le"}
    role_auth_edge = next(part["properties"]["auth"] for part in role_edge_alternatives if "auth" in part["properties"])
    role_le_edge = next(part["properties"]["le"] for part in role_edge_alternatives if "le" in part["properties"])
    assert role_auth_edge["properties"]["s"]["const"] == AUTH_ID
    assert role_auth_edge["properties"]["o"]["const"] == "I2I"
    assert role_le_edge["properties"]["s"]["const"] == ENTITY_ID
    assert "qvi" in entity_edges["properties"]

    forbidden_explicit_fields = {
        "assignmentId", "validFrom", "validUntil", "effectiveFrom", "effectiveUntil",
        "mandate", "businessAct", "actId",
    }
    found: set[str] = set()

    def walk(value: object) -> None:
        if isinstance(value, dict):
            properties = value.get("properties")
            if isinstance(properties, dict):
                found.update(properties)
            for child in value.values():
                walk(child)
        elif isinstance(value, list):
            for child in value:
                walk(child)

    walk(auth)
    walk(role)
    walk(entity)
    assert found.isdisjoint(forbidden_explicit_fields), sorted(found & forbidden_explicit_fields)


def check_synthetic_structure(auth: dict, role: dict, entity: dict) -> int:
    checker = FormatChecker()

    legal_entity = {
        "i": "synthetic-legal-entity-aid",
        "ri": "synthetic-status-registry",
        "s": ENTITY_ID,
        "d": "synthetic-entity-credential-said",
        "a": {
            "i": "synthetic-legal-entity-aid",
            "dt": DATE,
            "LEI": "549300SYNTHETIC000000",
        },
        "e": {"d": "synthetic-edges-said", "qvi": {"n": "synthetic-qvi-credential-said", "s": QVI_SCHEMA_ID}},
        "r": "synthetic-rules-said",
    }

    auth_credential = {
        "i": "synthetic-legal-entity-aid",
        "ri": "synthetic-status-registry",
        "s": AUTH_ID,
        "d": "synthetic-auth-credential-said",
        "a": {
            "i": "synthetic-qvi-aid",
            "dt": DATE,
            "AID": "synthetic-intended-recipient-aid",
            "LEI": "549300SYNTHETIC000000",
            "personLegalName": "Ejemplo sintético",
            "engagementContextRole": "Rol de ejemplo",
        },
        "e": {"d": "synthetic-edges-said", "le": {"n": "synthetic-entity-credential-said", "s": ENTITY_ID}},
        "r": "synthetic-rules-said",
    }

    role_common = {
        "v": "synthetic-version",
        "u": "synthetic-nonce",
        "i": "synthetic-issuer-aid",
        "ri": "synthetic-status-registry",
        "s": ROLE_ID,
        "d": "synthetic-role-credential-said",
        "a": {
            "i": "synthetic-person-aid",
            "dt": DATE,
            "LEI": "549300SYNTHETIC000000",
            "personLegalName": "Ejemplo sintético",
            "engagementContextRole": "Rol de ejemplo",
        },
        "r": "synthetic-rules-said",
    }
    role_with_auth = {
        **role_common,
        "e": {
            "d": "synthetic-edges-said",
            "auth": {"n": "synthetic-auth-credential-said", "s": AUTH_ID, "o": "I2I"},
        },
    }
    role_direct_from_entity = {
        **role_common,
        "e": {
            "d": "synthetic-edges-said",
            "le": {"n": "synthetic-entity-credential-said", "s": ENTITY_ID},
        },
    }

    for schema, instance in (
        (entity, legal_entity),
        (auth, auth_credential),
        (role, role_with_auth),
        (role, role_direct_from_entity),
    ):
        Draft7Validator(schema, format_checker=checker).validate(instance)

    missing_issue_date = json.loads(json.dumps(role_with_auth))
    del missing_issue_date["a"]["dt"]
    try:
        Draft7Validator(role, format_checker=checker).validate(missing_issue_date)
    except ValidationError:
        pass
    else:
        raise AssertionError("el control negativo sin dt debió rechazarse")

    wrong_auth_schema = json.loads(json.dumps(role_with_auth))
    wrong_auth_schema["e"]["auth"]["s"] = "synthetic-wrong-schema-id"
    try:
        Draft7Validator(role, format_checker=checker).validate(wrong_auth_schema)
    except ValidationError:
        pass
    else:
        raise AssertionError("el control negativo con schema SAID incorrecto debió rechazarse")

    return 4


def main() -> None:
    check_hashes()
    auth = load_schema(AUTH_FILE)
    role = load_schema(ROLE_FILE)
    entity = load_schema(ENTITY_FILE)
    check_schema_shape(auth, role, entity)
    valid_count = check_synthetic_structure(auth, role, entity)
    print("OK: cuatro SHA de blob Git y cuatro SHA-256 coinciden")
    print("OK: tres schemas Draft 7, IDs, campos requeridos y alternativas de enlace")
    print(f"OK: {valid_count} instancias sintéticas válidas; dos controles inválidos rechazados")
    print("Límite: no se validaron SAID/AID reales, firmas, confianza ni ejecución")


if __name__ == "__main__":
    main()
