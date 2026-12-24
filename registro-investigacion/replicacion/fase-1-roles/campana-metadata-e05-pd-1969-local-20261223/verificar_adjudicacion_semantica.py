#!/usr/bin/env python3
"""Valida unión semántica y controles negativos sin red."""
import copy
import hashlib
import json
import importlib.util
import shutil
import subprocess
import tempfile
from pathlib import Path

PKG = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sem", PKG / "consolidar_adjudicacion_semantica.py")
sem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sem)


def rejects(source, fragments, override_rows=None):
    try:
        sem.validate_and_join(source, fragments, override_rows)
    except (AssertionError, KeyError):
        return True
    return False


def validate_candidate_crosswalk(output_rows, candidates, manifest):
    by_key = {r["identidad"]: r for r in output_rows}
    seen = set()
    for c in candidates:
        key = c["identidad_candidata"]
        assert key not in seen, f"duplicate candidate {key}"
        seen.add(key)
        assert c["estado"] == "MATCH_EXACTO_IDENTIDAD" and c["identidad_campana"] == key, f"identity mismatch {key}"
        assert key in by_key, f"candidate missing from campaign {key}"
        r = by_key[key]
        for field, source_field in (("decision_revisada", "decision_semantica"), ("id_openalex_solicitado", "id_openalex_solicitado"), ("doi_esperado", "doi_esperado"), ("sha256_resumen_utf8", "sha256_resumen_utf8")):
            assert c[field] == r[source_field], f"candidate crosswalk mismatch {key}: {field}"
    assert len(seen) == manifest["filas"] == 88
    assert len(seen) == manifest["identidades_unicas"] == manifest["coincidencias_exactas"]
    assert sum(c["decision_revisada"] == "E1" for c in candidates) == manifest["E1_actuales"] == 51
    assert sum(c["decision_revisada"] == "P" for c in candidates) == manifest["P_actuales"] == 37
    return True


def rejects_candidate(output_rows, candidates, manifest):
    try:
        validate_candidate_crosswalk(output_rows, candidates, manifest)
    except (AssertionError, KeyError):
        return True
    return False



def validate_priorities(output_rows, priorities, manifest):
    by_identity = {r["identidad"]: r for r in output_rows}
    ids = [r["identidad"] for r in priorities]
    assert len(ids) == len(set(ids)) == manifest["filas"] == manifest["identidades_unicas"] == 20
    assert [int(r["orden"]) for r in priorities] == list(range(1, 21))
    for item in priorities:
        assert item["identidad"] in by_identity, f"priority identity missing {item['identidad']}"
        exact = by_identity[item["identidad"]]
        assert item["decision_actual"] == exact["decision_semantica"] == "P", f"priority decision mismatch {item['identidad']}"
        for field, csv_field in (("id_openalex_solicitado", "id_openalex_solicitado"), ("doi_esperado", "doi_esperado"), ("titulo_capturado", "titulo_exacto"), ("sha256_resumen_utf8", "sha256_resumen_utf8")):
            assert item[csv_field] == exact[field], f"priority identity mismatch {item['identidad']}: {field}"
    return True


def rejects_priority(output_rows, priorities, manifest):
    try:
        validate_priorities(output_rows, priorities, manifest)
    except (AssertionError, KeyError):
        return True
    return False


def main():
    with tempfile.TemporaryDirectory(prefix="e05-semantic-clean-") as temp:
        clean = Path(temp) / "renamed-semantic-package"
        clean.mkdir()
        clean_files = (sem.SOURCE, sem.OVERRIDES, *sem.FRAGMENTS, sem.OUT, sem.MANIFEST,
                       "validacion-subconjunto-propuestas-e1.csv", "validacion-subconjunto-propuestas-e1-manifest.json",
                       "prioridades-tecnicas-top20.csv", "prioridades-tecnicas-top20-manifest.json",
                       "consolidar_adjudicacion_semantica.py")
        for name in clean_files:
            shutil.copy2(PKG / name, clean / name)
        subprocess.run(["python3", str(clean / "consolidar_adjudicacion_semantica.py")], cwd=clean, check=True, stdout=subprocess.DEVNULL)
        for name in (sem.OUT, sem.MANIFEST):
            assert (clean / name).read_bytes() == (PKG / name).read_bytes(), f"clean output differs: {name}"

    source = sem.read_csv(sem.SOURCE)
    fragments = [sem.read_csv(name) for name in sem.FRAGMENTS]
    positive = sem.validate_and_join(source, fragments)
    assert len(positive) == 1708
    candidate_rows = sem.read_csv("validacion-subconjunto-propuestas-e1.csv")
    candidate_manifest = json.loads((PKG / "validacion-subconjunto-propuestas-e1-manifest.json").read_text(encoding="utf-8"))
    candidate_path = PKG / "validacion-subconjunto-propuestas-e1.csv"
    assert hashlib.sha256(candidate_path.read_bytes()).hexdigest() == candidate_manifest["sha256"], "candidate manifest hash mismatch"
    validate_candidate_crosswalk(positive, candidate_rows, candidate_manifest)

    changed_candidates = copy.deepcopy(candidate_rows)
    changed_candidates[0]["identidad_campana"] = "SRC-S-REPLACED"
    assert rejects_candidate(positive, changed_candidates, candidate_manifest), "candidate identity substitution accepted"
    changed_candidates = copy.deepcopy(candidate_rows[:-1])
    assert rejects_candidate(positive, changed_candidates, candidate_manifest), "candidate omission accepted"
    changed_candidates = copy.deepcopy(candidate_rows)
    changed_candidates[0]["decision_revisada"] = "P" if changed_candidates[0]["decision_revisada"] == "E1" else "E1"
    assert rejects_candidate(positive, changed_candidates, candidate_manifest), "candidate decision substitution accepted"

    priority_rows = sem.read_csv("prioridades-tecnicas-top20.csv")
    priority_manifest = json.loads((PKG / "prioridades-tecnicas-top20-manifest.json").read_text(encoding="utf-8"))
    priority_path = PKG / "prioridades-tecnicas-top20.csv"
    assert hashlib.sha256(priority_path.read_bytes()).hexdigest() == priority_manifest["sha256"], "priority manifest hash mismatch"
    validate_priorities(positive, priority_rows, priority_manifest)
    changed_priorities = copy.deepcopy(priority_rows)
    changed_priorities[0]["decision_actual"] = "E1"
    assert rejects_priority(positive, changed_priorities, priority_manifest), "priority classification substitution accepted"

    changed = copy.deepcopy(fragments)
    changed[0][0]["id_openalex_solicitado"] = "W0000000000"
    assert rejects(source, changed), "ID substitution accepted"

    changed = copy.deepcopy(fragments)
    changed[0][0]["doi_esperado"] = "10.0000/substituted"
    assert rejects(source, changed), "DOI substitution accepted"

    changed = copy.deepcopy(fragments)
    changed[0].append(copy.deepcopy(changed[0][0]))
    assert rejects(source, changed), "duplicate accepted"

    changed = copy.deepcopy(fragments)
    changed[3].pop()
    assert rejects(source, changed), "omission accepted"

    # Change a canonic E1 in its supplemental decision; original E1 must remain E1.
    e1 = next(r for r in source if r["decision_propuesta"] == "E1")
    target_key = (e1["cohorte"], e1["identidad"])
    changed = copy.deepcopy(fragments)
    for fragment in changed:
        for row in fragment:
            if (row["cohorte"], row["identidad"]) == target_key:
                row["decision_semantica"] = "P"
                row["decision_propuesta"] = "P"
    assert rejects(source, changed), "original E1 replacement accepted"

    # The exact abstract for W2647408970 makes E1 invalid until full text.
    changed = copy.deepcopy(fragments)
    target = next(r for f in changed for r in f if r.get("id_openalex_solicitado") == "W2647408970")
    target["decision_semantica"] = "E1"
    assert rejects(source, changed), "P2 W2647408970 E1 regression accepted"

    # An original E1 may be revised only through the explicit, hash-bound override.
    changed = copy.deepcopy(fragments)
    target = next(r for f in changed for r in f if r.get("id_openalex_solicitado") == "W4411095839")
    target["decision_semantica"] = "E1"
    assert rejects(source, changed), "reviewed E1 override ignored"

    override_rows = sem.read_csv(sem.OVERRIDES)
    invalid_override = copy.deepcopy(override_rows)
    invalid_override[0]["decision_revisada"] = "E1"
    assert rejects(source, fragments, invalid_override), "invalid E1 override accepted"

    changed = copy.deepcopy(fragments)
    target = next(r for f in changed for r in f if r.get("id_openalex_solicitado") == "W2647408970")
    for field in ("reason", "motivo_especifico", "motivo"):
        if field in target:
            target[field] = ""
    assert rejects(source, changed), "missing reason accepted"

    print("ok: clean regeneration byte-identical; 1708 exact; rejected ID/DOI substitution, duplicate, omission, unreviewed E1 replacement, P2 E1 regression, invalid override, missing reason, candidate ID/decision substitution/omission, and priority decision substitution; network_calls=0")


if __name__ == "__main__":
    main()
