#!/usr/bin/env python3
"""Verify the sanitized C1/C2 evidence and its file manifest."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = json.loads((ROOT / "evidence.json").read_text(encoding="utf-8"))


def find(records, record_id):
    return next(r for r in records if r["id"] == record_id)


def row_dates(rows):
    return sorted((r["fromDate"], r["thruDate"]) for r in rows)


def check_manifest():
    checked = 0
    for line in (ROOT / "manifest.sha256").read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, name = line.split("  ", 1)
        path = ROOT / name
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        assert actual == digest, f"hash mismatch: {name}"
        checked += 1
    assert checked >= 4, f"manifest unexpectedly short: {checked} files"
    return checked


def check_service_calls(section):
    for call in section["service_calls"]:
        assert call["http_status"] == "200", call["id"]
        assert call["response_message"] == "success", call["id"]
        assert len(call["response"]["body_sha256"]) == 64, call["id"]


def check_reads(section, ids):
    reads = {r["id"]: r for r in section["reads"]}
    for record_id in ids:
        r = reads[record_id]
        assert r["http_status"] == "200", record_id
        assert len(r["response"]["body_sha256"]) == 64, record_id
    return reads


def main():
    checked = check_manifest()
    c1 = EVIDENCE["c1"]
    check_service_calls(c1)
    c1r = check_reads(c1, [
        "after-create-all", "after-nonpk-all", "after-service-specific-all", "after-restart-all"
    ])
    assert row_dates(c1r["after-create-all"]["rows"]) == [("2025-01-10 00:00:00.000", "2025-02-01 00:00:00.000")]
    assert row_dates(c1r["after-nonpk-all"]["rows"]) == [("2025-01-10 00:00:00.000", "2025-02-15 00:00:00.000")]
    expected_c1 = [("2025-01-05 00:00:00.000", "2025-02-15 00:00:00.000"),
                   ("2025-01-10 00:00:00.000", "2025-02-15 00:00:00.000")]
    assert row_dates(c1r["after-service-specific-all"]["rows"]) == expected_c1
    assert c1r["after-restart-all"]["rows"] == c1r["after-service-specific-all"]["rows"]

    gap = EVIDENCE["c2_gap"]
    check_service_calls(gap)
    gapr = check_reads(gap, ["c2-gap-all", "c2-gap-active-0115", "c2-gap-active-0215",
                              "c2-gap-active-0315", "c2-gap-after-restart-all",
                              "c2-gap-after-restart-active-0115", "c2-gap-after-restart-active-0215",
                              "c2-gap-after-restart-active-0315"])
    assert row_dates(gapr["c2-gap-all"]["rows"]) == [
        ("2025-01-01 00:00:00.000", "2025-02-01 00:00:00.000"),
        ("2025-03-01 00:00:00.000", "2025-04-01 00:00:00.000")]
    assert [len(gapr[f"c2-gap-active-{p}"]["rows"]) for p in ("0115", "0215", "0315")] == [1, 0, 1]
    assert [len(gapr[f"c2-gap-after-restart-active-{p}"]["rows"]) for p in ("0115", "0215", "0315")] == [1, 0, 1]
    assert gapr["c2-gap-after-restart-all"]["rows"] == gapr["c2-gap-all"]["rows"]

    cont = EVIDENCE["c2_continuous"]
    check_service_calls(cont)
    contr = check_reads(cont, ["c2-cont-all", "c2-cont-active-0115", "c2-cont-active-0215",
                                "c2-cont-active-0315", "c2-cont-after-restart-all-reauthed",
                                "c2-cont-after-restart-active-0115-reauthed",
                                "c2-cont-after-restart-active-0215-reauthed",
                                "c2-cont-after-restart-active-0315-reauthed"])
    assert row_dates(contr["c2-cont-all"]["rows"]) == [("2025-01-01 00:00:00.000", "2025-04-01 00:00:00.000")]
    assert [len(contr[f"c2-cont-active-{p}"]["rows"]) for p in ("0115", "0215", "0315")] == [1, 1, 1]
    assert [len(contr[f"c2-cont-after-restart-active-{p}-reauthed"]["rows"]) for p in ("0115", "0215", "0315")] == [1, 1, 1]
    assert contr["c2-cont-after-restart-all-reauthed"]["rows"] == contr["c2-cont-all"]["rows"]
    assert cont["auth_recovery"]["authenticated_main_check"]["logout_link_present"] is True
    assert cont["auth_recovery"]["mutation_repeated"] is False

    # Confirm both alternatives used the same P/O/R/type values.
    gap_rel = find(gap["service_calls"], "create-disjoint-jan")["request"]["service_parameters"]
    cont_rel = find(cont["service_calls"], "create-continuous")["request"]["service_parameters"]
    keys = ("partyIdFrom", "partyIdTo", "roleTypeIdFrom", "roleTypeIdTo", "partyRelationshipTypeId")
    assert {k: gap_rel[k] for k in keys} == {k: cont_rel[k] for k in keys}
    assert all(m["available"] >= EVIDENCE["space"]["gate_bytes"] for m in EVIDENCE["space"]["measurements_bytes"])

    public_text = (ROOT / "evidence.json").read_text(encoding="utf-8")
    assert "externalLoginKey=" not in public_text
    assert "PASSWORD=ofbiz" not in public_text
    print(f"OK manifest: {checked} files")
    print("OK C1: original key update, second start row, post-restart equality")
    print("OK C2-gap: 1/0/1 before and after restart")
    print("OK C2-continuous: 1/1/1 before and after restart")
    print("OK same P/O/R/type; space gates; no raw credential/session material")


if __name__ == "__main__":
    main()
