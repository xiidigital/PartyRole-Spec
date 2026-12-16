#!/usr/bin/env python3
"""Validación mínima de procedencia de expectativas sintéticas; no es código de producto."""
import json
from pathlib import Path

data = json.loads(Path(__file__).with_name("expectativas_sinteticas.json").read_text(encoding="utf-8"))
claims = data["claims"]
required = {"claim_id", "claimant_id", "claimant_perspective", "subject_id", "role_term", "assertion_kind", "context_id", "asserted_at", "expected_for", "source"}
assert len(claims) == 4 and all(required <= c.keys() for c in claims)
sent = [c for c in claims if c["assertion_kind"] == "sent_expectation"]
received = [c for c in claims if c["assertion_kind"] == "received_role_interpretation"]
assert len(sent) == 3 and len(received) == 1
assert {c["claimant_perspective"] for c in sent} == {"role_occupant_ego", "counterparty_alter", "organization"}
assert len({c["claimant_id"] for c in sent}) == 3 and len({c["role_term"] for c in sent}) == 3
assert all(c["subject_id"] == "EU" and c["context_id"] == "SYN-EU-RUSSIA" for c in sent)
assert received[0]["claimant_id"] == "EU" and received[0]["subject_id"] == "EU"
assert received[0]["received_from_claim_ids"] == ["SYN-02"]
assert received[0]["role_term"] != next(c["role_term"] for c in sent if c["claim_id"] == "SYN-02")
assert all(c["source"]["kind"] == "synthetic" for c in claims)
assert not any(k in c for c in claims for k in ("assignment", "termination", "exercise"))
assert data["derived_relations"] == {"assignments": [], "terminations": [], "exercises": [], "observed_role_behaviours": [], "skos_exact_match": []}
print("PASS: 3 expectativas enviadas, 3 perspectivas, 1 interpretación recibida discrepante; 0 asignaciones, terminaciones, conductas observadas o equivalencias SKOS inferidas.")
