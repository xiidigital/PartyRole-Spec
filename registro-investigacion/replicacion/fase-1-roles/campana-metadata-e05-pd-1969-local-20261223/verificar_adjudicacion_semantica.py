#!/usr/bin/env python3
"""Valida unión semántica y controles negativos sin red."""
import copy
import importlib.util
import shutil
import subprocess
import tempfile
from pathlib import Path

PKG = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("sem", PKG / "consolidar_adjudicacion_semantica.py")
sem = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sem)


def rejects(source, fragments):
    try:
        sem.validate_and_join(source, fragments)
    except (AssertionError, KeyError):
        return True
    return False


def main():
    with tempfile.TemporaryDirectory(prefix="e05-semantic-clean-") as temp:
        clean = Path(temp) / "renamed-semantic-package"
        clean.mkdir()
        clean_files = (sem.SOURCE, *sem.FRAGMENTS, "consolidar_adjudicacion_semantica.py")
        for name in clean_files:
            shutil.copy2(PKG / name, clean / name)
        subprocess.run(["python3", str(clean / "consolidar_adjudicacion_semantica.py")], cwd=clean, check=True, stdout=subprocess.DEVNULL)
        for name in (sem.OUT, sem.MANIFEST):
            assert (clean / name).read_bytes() == (PKG / name).read_bytes(), f"clean output differs: {name}"

    source = sem.read_csv(sem.SOURCE)
    fragments = [sem.read_csv(name) for name in sem.FRAGMENTS]
    positive = sem.validate_and_join(source, fragments)
    assert len(positive) == 1708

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

    changed = copy.deepcopy(fragments)
    changed[0][0]["reason"] = ""
    changed[0][0]["motivo"] = ""
    changed[0][0]["motivo_especifico"] = ""
    assert rejects(source, changed), "missing reason accepted"

    print("ok: clean regeneration byte-identical; 1708 exact; rejected ID/DOI substitution, duplicate, omission, E1 replacement, missing reason; network_calls=0")


if __name__ == "__main__":
    main()
