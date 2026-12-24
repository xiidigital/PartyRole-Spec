#!/usr/bin/env python3
"""Verificación local de identidad y adición textual de dos fuentes E-05."""
from __future__ import annotations
import csv, hashlib, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
PKG = Path(__file__).resolve().parent
PILOT = ROOT / "registro-investigacion/piloto.csv"
BASE = "327c63a1a8ecc6770999e7e86bd3e5b3dd223086"
BASE_SHA256 = "a0df53cb61e023f8c450b503adeaedc8c1873b51be612f4d50e1f136e0bd7dc4"
CAPTURE = ROOT / "registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/cruce-identidades-entrantes.csv"
CAPTURE_SHA256 = "19b472aba718fd17760ee7ba91c3ed1fb3a295a4a38604ab1a6d4630323bb2a1"
EXPECTED = {
    "W1485087672": ("", "Regulating competence-based access to agent societies", "2011", "SRC-0180"),
    "W1677686081": ("10.4995/thesis/10251/28588", "Engineering Regulated Open Multiagent Systems", "2013", "SRC-0181"),
}

def read_csv_bytes(data: bytes):
    return list(csv.DictReader(data.decode("utf-8-sig").splitlines()))

def validate(pilot_bytes: bytes, evidence_rows: list[dict], identity_rows: list[dict]):
    pilot = read_csv_bytes(pilot_bytes)
    assert len(pilot) == 379, f"expected 379 data rows, got {len(pilot)}"
    assert len({r["id"] for r in pilot}) == 379, "duplicate pilot identity"
    ids = [r["id"] for r in pilot]
    assert ids.count("W1485087672") == ids.count("W1677686081") == 1
    selected = {r["id"]: r for r in pilot if r["id"] in EXPECTED}
    assert set(selected) == set(EXPECTED)
    for key, (doi, title, year, source) in EXPECTED.items():
        r = selected[key]
        assert (r["etapa1"], r["etapa2"], r["duplicado_de"]) == ("P", "I", "")
        assert source in r["motivo"] and r["motivo_etapa2"]
        if doi:
            assert doi in r["motivo"], f"pilot DOI mismatch for {key}"
    assert len(evidence_rows) == len(identity_rows) == 2
    assert {r["id"]: r for r in evidence_rows}.keys() == EXPECTED.keys()
    assert {r["openalex_id"] for r in identity_rows} == set(EXPECTED)
    for r in evidence_rows:
        k = r["id"]
        assert (r["doi"].lower(), r["titulo"], r["anio"], r["dictamen"]) == (
            EXPECTED[k][0], EXPECTED[k][1], EXPECTED[k][2], "I propuesta textual E-05"
        )
        assert len(r["sha256"]) == 64 and all(c in "0123456789abcdef" for c in r["sha256"])
        assert int(r["bytes"]) > 0 and r["pasajes"] and r["motivo"]
    for r in identity_rows:
        expected_doi = EXPECTED[r["openalex_id"]][0]
        assert r["doi_normalizado"] == expected_doi
        assert r["source_record"] == EXPECTED[r["openalex_id"]][3]
        assert r["decision"] == "P → I textual propuesta"
    return True

def main():
    base = subprocess.check_output(["git", "show", f"{BASE}:registro-investigacion/piloto.csv"])
    assert hashlib.sha256(base).hexdigest() == BASE_SHA256, "pinned baseline changed"
    current = PILOT.read_bytes()
    assert current.startswith(base), "historical pilot prefix changed"
    assert current[len(base):].count(b"\n") == 2, "expected exactly two appended rows"
    capture = CAPTURE.read_bytes()
    assert hashlib.sha256(capture).hexdigest() == CAPTURE_SHA256, "R6 capture changed"
    capture_rows = list(csv.reader(capture.decode("utf-8-sig").splitlines()))
    for line_no, openalex_id, title, doi, year in [
        (32, "W1485087672", "Regulating competence-based access to agent societies", "", "2011"),
        (109, "W1677686081", "Engineering Regulated Open Multiagent Systems", "https://doi.org/10.4995/thesis/10251/28588", "2013"),
    ]:
        physical = next(csv.reader([capture.decode("utf-8-sig").splitlines()[line_no - 1]]))
        assert (physical[0], physical[1], physical[2], physical[3]) == (openalex_id, doi, title, year)
    evidence = read_csv_bytes((PKG / "adjudicacion.csv").read_bytes())
    identities = read_csv_bytes((PKG / "identidades.csv").read_bytes())
    assert validate(current, evidence, identities)
    # Mutations must all fail, including exact-key substitutions and category changes.
    tests = []
    tests.append((current.replace(b"W1485087672", b"W1485087673", 1), evidence, identities))
    tests.append((b"\n".join(current.splitlines()[:-1]) + b"\n", evidence, identities))
    tests.append((current + current.splitlines()[-1] + b"\n", evidence, identities))
    tests.append((current.replace(b"W1485087672,P,", b"W1485087672,E1,", 1), evidence, identities))
    tests.append((current.replace(b"10.4995/thesis/10251/28588", b"10.4995/thesis/10251/28589", 1), evidence, identities))
    tests.append((current, evidence[:-1], identities))
    tests.append((current, evidence, identities[:-1]))
    rejected = 0
    for pilot, ev, ident in tests:
        try:
            validate(pilot, ev, ident)
        except (AssertionError, KeyError):
            rejected += 1
    assert rejected == len(tests), f"only rejected {rejected}/{len(tests)} negative controls"
    print("PASS: 377 historical rows preserved byte-for-byte; 379 total; exactly 2 textual I proposals; 7 negative controls rejected")

if __name__ == "__main__":
    main()
