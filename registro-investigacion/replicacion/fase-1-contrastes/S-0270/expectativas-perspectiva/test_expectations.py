#!/usr/bin/env python3
"""Validación mínima de procedencia de expectativas sintéticas; no es código de producto."""
import json
from pathlib import Path
data=json.loads(Path(__file__).with_name("expectativas_sinteticas.json").read_text(encoding="utf-8"))
claims=data["claims"]
required={"claim_id","claimant_id","claimant_perspective","subject_id","role_term","assertion_kind","context_id","asserted_at","expected_for","source"}
assert len(claims)==3 and all(required <= c.keys() for c in claims)
assert {c["claimant_perspective"] for c in claims}=={"role_occupant_ego","counterparty_alter","organization"}
assert len({c["claimant_id"] for c in claims})==3 and len({c["role_term"] for c in claims})==3
assert all(c["assertion_kind"]=="expectation" for c in claims)
assert all(c["subject_id"]=="EU" and c["context_id"]=="SYN-EU-RUSSIA" for c in claims)
assert all(c["source"]["kind"]=="synthetic" for c in claims)
assert not any(k in c for c in claims for k in ("assignment","termination","exercise"))
assert data["derived_relations"]=={"assignments":[],"terminations":[],"exercises":[],"skos_exact_match":[]}
print("PASS: 3 expectativas, 3 perspectivas, 3 términos; 0 equivalencias SKOS y 0 inferencias de asignación, término o ejercicio.")
