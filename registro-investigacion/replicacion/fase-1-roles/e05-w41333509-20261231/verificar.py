#!/usr/bin/env python3
"""Verifica la propuesta E-05 contra el predecesor local real y el head publicado."""
import argparse
import csv
import io
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CASE = ROOT / "registro-investigacion/replicacion/fase-1-roles/e05-w41333509-20261231"
ID = "SRC-0476"
DOI = "10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
BIB = "02-bibliografia/referencias.bib"
REAL_PREDECESSOR = "e640f8b5f8c1a5a237e4ebce176dc6dfae3b04c4"
REAL_PREDECESSOR_TREE = "479cd3f9277d8b96cd23ebd92aa46560a4749a5f"
REAL_CANDIDATE = "53d64fb44236132fedccb46ea64a5d0de5adb24d"
REAL_CANDIDATE_TREE = "46b08d3606f9c688a45f6b838c08ca560903d5a9"
PUBLISHED_ORIGINAL_PR476_HEAD = "d9d73f138557bda7a29be3746031cc8d5c20ec7c"
PUBLISHED_PR476_HEAD = "0d3fe3cb3bb52983eaaf3907f1366b9154f8542a"
BIB_ENTRY = """@phdthesis{SRC0476,
  author = {de Jong, Johannes},
  title = {A Method for Enterprise Ontology based Design of Enterprise Information Systems},
  school = {Technische Universiteit Delft},
  year = {2013},
  doi = {10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e},
  url = {https://doi.org/10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e}
}
"""


def parse_csv(data: bytes):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"), newline="")))


def gitshow(spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", spec])


def fail(message: str):
    raise AssertionError(message)


def exact_delta(before, after, key: str, expected: set[str], label: str):
    old = {r[key]: r for r in before}
    new = {r[key]: r for r in after}
    if len(old) != len(before) or len(new) != len(after):
        fail("IDs duplicados en " + label)
    if set(old) - set(new):
        fail("se eliminó una fila del predecesor real: " + label)
    if any(new[k] != row for k, row in old.items()):
        fail("se alteró una fila del predecesor real: " + label)
    if set(new) - set(old) != expected:
        fail("delta inesperado en " + label + ": " + str(sorted(set(new) - set(old))))


def validate_transition(base_pilot, base_sources, pilot, sources, decision):
    exact_delta(base_pilot, pilot, "id", {"W41333509"}, "piloto")
    exact_delta(base_sources, sources, "id", {"SRC-0476"}, "catálogo")
    item = next(r for r in pilot if r["id"] == "W41333509")
    source = next(r for r in sources if r["id"] == ID)
    assert item["etapa1"] == "P" and item["etapa2"] == "I" and not item["duplicado_de"]
    assert source["doi"] == DOI and source["status"] == "I parcial etapa 2 propuesta"
    assert source["accessed_on"] == "2026-12-30"
    assert "derechos reservados" in source["access_level"].lower()
    assert "no se afirma permiso de redistribución" in source["access_level"].lower()
    assert decision["decision"]["fixed_identity"] == "W41333509"
    assert decision["decision"]["stage1"].startswith("P")
    assert decision["decision"]["stage2_proposed"] == "I parcial"
    assert decision["source"]["source_id"] == ID and decision["source"]["doi"] == DOI
    assert decision["rights"]["redistribution_claim"] is False
    assert len(pilot) == 948 and len(sources) == 454
    projection = decision["projection_if_integrated"]
    assert projection["fixed_definitive_before"] == 863 and projection["fixed_definitive_after"] == 864
    assert projection["fixed_total"] == 2346
    assert projection["pending_before"] == 1483 and projection["pending_after"] == 1482
    assert projection["pending_after_P"] == 1471 and projection["pending_after_A"] == 11
    assert projection["global_I_before"] == 333 and projection["global_I_after"] == 334
    assert projection["pilot_rows_before"] == 947 and projection["pilot_rows_after"] == len(pilot) == 948
    assert projection["catalog_sources_before"] == 453 and projection["catalog_sources_after"] == len(sources) == 454
    assert projection["receipts_incoming"] == "297/334 proyectado; numerador sin cambio"
    assert projection["outgoing_lists"] == "298/334 proyectado; numerador sin cambio"


def validate_bibtex(candidate_bib: bytes, current_bib: bytes):
    suffix = (b"\n" if candidate_bib.endswith(b"\n") else b"\n\n") + BIB_ENTRY.encode("utf-8")
    if current_bib != candidate_bib + suffix:
        fail("BibTeX SRC0476 falta o difiere del registro verificado")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pruebas", action="store_true")
    args = ap.parse_args()
    decision = json.loads((CASE / "decision.json").read_text(encoding="utf-8"))
    head = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    if decision["base_commit"] != REAL_PREDECESSOR:
        fail("base declarada distinta del predecesor real #475")
    if subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", REAL_PREDECESSOR + "^{tree}"], text=True).strip() != REAL_PREDECESSOR_TREE:
        fail("árbol del predecesor local #475 distinto")
    if subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", REAL_CANDIDATE + "^{tree}"], text=True).strip() != REAL_CANDIDATE_TREE:
        fail("árbol del merge local #476 distinto")
    parents = subprocess.check_output(["git", "-C", str(ROOT), "rev-list", "--parents", "-n", "1", REAL_CANDIDATE], text=True).split()[1:]
    if parents != [REAL_PREDECESSOR, PUBLISHED_PR476_HEAD]:
        fail("padres del merge local #476 no coinciden con #475 real y head publicado")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", PUBLISHED_PR476_HEAD, head]).returncode != 0:
        fail("el head publicado actual #476 no es ancestro del checkout local")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", PUBLISHED_ORIGINAL_PR476_HEAD, PUBLISHED_PR476_HEAD]).returncode != 0:
        fail("el head publicado actual #476 no conserva su head original como ancestro")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", REAL_PREDECESSOR, PUBLISHED_PR476_HEAD]).returncode == 0:
        fail("se atribuyó falsamente la nueva base #475 a la ascendencia antigua de #476")
    if subprocess.run(["git", "-C", str(ROOT), "merge-base", "--is-ancestor", REAL_CANDIDATE, head]).returncode != 0:
        fail("el merge local #476 no es ancestro de HEAD")
    actual_paths = subprocess.check_output(["git", "-C", str(ROOT), "diff", "--name-only", REAL_PREDECESSOR, REAL_CANDIDATE], text=True).splitlines()
    expected_paths = decision["local_reconciliation"]["changed_paths"]
    if not expected_paths or sorted(expected_paths) != actual_paths:
        fail("lista exacta de archivos del delta #475→#476 distinta")

    pilot_bytes = (ROOT / PILOT).read_bytes()
    source_bytes = (ROOT / SOURCES).read_bytes()
    candidate_pilot = gitshow(REAL_CANDIDATE + ":" + PILOT)
    candidate_sources = gitshow(REAL_CANDIDATE + ":" + SOURCES)
    if pilot_bytes != candidate_pilot or source_bytes != candidate_sources:
        fail("masters actuales distintos del árbol exacto del merge #476")
    candidate_bib = gitshow(REAL_CANDIDATE + ":" + BIB)
    current_bib = (ROOT / BIB).read_bytes()
    validate_bibtex(candidate_bib, current_bib)
    base_pilot = parse_csv(gitshow(REAL_PREDECESSOR + ":" + PILOT))
    base_sources = parse_csv(gitshow(REAL_PREDECESSOR + ":" + SOURCES))
    pilot = parse_csv(pilot_bytes)
    sources = parse_csv(source_bytes)
    validate_transition(base_pilot, base_sources, pilot, sources, decision)
    published_pilot = parse_csv(gitshow(PUBLISHED_PR476_HEAD + ":" + PILOT))
    published_sources = parse_csv(gitshow(PUBLISHED_PR476_HEAD + ":" + SOURCES))
    if next(r for r in pilot if r["id"] == "W41333509") != next(r for r in published_pilot if r["id"] == "W41333509"):
        fail("la fila W41333509 del merge difiere del head publicado #476")
    if next(r for r in sources if r["id"] == ID) != next(r for r in published_sources if r["id"] == ID):
        fail("la fila SRC-0476 del merge difiere del head publicado #476")
    negatives = 0
    if args.pruebas:
        changed = [dict(r) for r in pilot]
        changed[0]["etapa1"] = "I"
        cases = [
            (base_pilot, base_sources, changed, sources),
            (base_pilot, base_sources, pilot[:-1], sources),
            (base_pilot, base_sources, pilot, [r for r in sources if r["id"] != ID]),
        ]
        for bp, bs, p, s in cases:
            try:
                validate_transition(bp, bs, p, s, decision)
            except (AssertionError, StopIteration):
                negatives += 1
            else:
                fail("mutación negativa aceptada")
        if negatives != 3:
            fail("no se rechazaron tres mutaciones negativas")
        try:
            validate_bibtex(candidate_bib, current_bib)
        except AssertionError:
            fail("BibTeX válido del candidato fue rechazado")
        bad_bib = current_bib.replace(b"10.4233/uuid:66c177e8-9da2-407a-83b4-fa80789a676e", b"10.4233/uuid:invalid")
        if bad_bib == current_bib:
            fail("no se pudo crear mutación negativa BibTeX")
        try:
            validate_bibtex(candidate_bib, bad_bib)
        except AssertionError:
            negatives += 1
        else:
            fail("mutación negativa BibTeX aceptada")
        if negatives != 4:
            fail("no se rechazaron cuatro mutaciones negativas")
    print(json.dumps({"result": "OK", "real_predecessor": REAL_PREDECESSOR,
        "real_predecessor_tree": REAL_PREDECESSOR_TREE, "real_candidate_merge": REAL_CANDIDATE,
        "real_candidate_tree": REAL_CANDIDATE_TREE, "published_original_head": PUBLISHED_ORIGINAL_PR476_HEAD,
        "published_current_head": PUBLISHED_PR476_HEAD,
        "local_head": head, "pilot_rows": len(pilot), "catalog_sources": len(sources),
        "fixed_identity": "W41333509", "pilot_stage1": "P", "pilot_stage2": "I",
        "source_id": ID, "redistribution_claim": False,
        "negative_mutations_rejected": negatives}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
