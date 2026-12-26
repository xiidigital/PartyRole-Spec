#!/usr/bin/env python3
"""Verificación offline y de solo lectura del cruce de 75 locators."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def norm_doi(value):
    value = (value or "").strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/", "http://dx.doi.org/", "doi:"):
        if value.startswith(prefix):
            value = value[len(prefix):].strip()
            break
    return value.rstrip(".)];")


def canonical(row, source):
    identity = (row.get("identity") or "").strip()
    doi = norm_doi(row.get("doi"))
    if source == "historical_inventory_1969":
        return identity or ("doi:" + doi if doi else "")
    return identity


def validate(matrix=None, keys=None):
    matrix = read("matriz-75.csv") if matrix is None else matrix
    keys = read("claves-cruce.csv") if keys is None else keys
    assert len(matrix) == 75
    expected_sources = {"W7157077791": 31, "W4315491621": 44}
    counts = {}
    locs = set()
    for r in matrix:
        source = r["source_w"]
        counts[source] = counts.get(source, 0) + 1
        locator = (source, r["manifestation"], r["ref_no"], r["page_pdf"])
        assert locator not in locs, f"locator duplicado: {locator}"
        locs.add(locator)
    assert counts == expected_sources, counts

    ar = read("localizadores-arxiv.csv")
    sat = read("localizadores-satelite.csv")
    assert len(ar) == 31 and len(sat) == 44
    matrix_locs = {(r["source_w"], r["ref_no"], r["page_pdf"]) for r in matrix}
    file_locs = {(r["origen_w"], r["numero"], r["pagina_pdf_inicio"]) for r in ar + sat}
    assert matrix_locs == file_locs
    assert [int(r["numero"]) for r in ar] == list(range(1, 32))
    assert [int(r["numero"]) for r in sat] == list(range(1, 45))

    by_source = {}
    for r in keys:
        by_source.setdefault(r["source"], []).append(r)
    assert len(by_source["historical_inventory_1969"]) == 1969
    assert len(by_source["frozen_pilot_snapshot"]) == 379
    assert len(by_source["main_catalog"]) == 313
    assert len(by_source["main_pilot"]) == 753
    hist_ids = {canonical(r, "historical_inventory_1969") for r in by_source["historical_inventory_1969"]}
    frozen_ids = {canonical(r, "frozen_pilot_snapshot") for r in by_source["frozen_pilot_snapshot"]}
    assert "" not in hist_ids and "" not in frozen_ids
    assert len(hist_ids | frozen_ids) == 2346

    doi_rows = [r for r in matrix if r["source_w"] == "W4315491621" and r["doi"]]
    assert len(doi_rows) == 35
    doi_values = [norm_doi(r["doi"]) for r in doi_rows]
    assert len(set(doi_values)) == 35
    fixed_dois = {norm_doi(r["doi"]) for r in keys if r["source"] in ("historical_inventory_1969", "frozen_pilot_snapshot") and r["doi"]}
    exact = [r for r in doi_rows if norm_doi(r["doi"]) in fixed_dois]
    assert len(exact) == 1
    assert exact[0]["ref_no"] == "29" and norm_doi(exact[0]["doi"]) == "10.1017/s0269888905000317"
    assert exact[0]["identity_status"] == "EXACT_DOI_MATCH"
    assert exact[0]["stage"] == "P/I"
    all_explicit_dois = {norm_doi(r["doi"]) for r in keys if r["doi"]}
    assert sum(norm_doi(r["doi"]) in all_explicit_dois for r in doi_rows) == 1
    assert sum(r["identity_status"] == "EXACT_DOI_NO_MATCH" for r in doi_rows) == 34
    w715 = [r for r in matrix if r["source_w"] == "W7157077791"]
    tuple_match = [r for r in w715 if r["identity_status"] == "EXACT_BIBLIOGRAPHIC_TUPLE_MATCH"]
    assert len(tuple_match) == 1
    assert tuple_match[0]["ref_no"] == "22" and tuple_match[0]["stage"] == "P/I"
    assert tuple_match[0]["doi"] == "10.3233/ao-210256"
    assert tuple_match[0]["otro_identificador"] == ""
    assert sum(r["identity_status"] == "EXACT_DOI_NO_MATCH" for r in w715) == 1
    assert sum(r["identity_status"] == "EXACT_ARXIV_NO_MATCH" for r in w715) == 2
    assert sum(r["identity_status"] == "UNRESOLVED_OTHER_ID_NO_KEY" for r in w715) == 3
    assert sum(r["identity_status"] == "UNRESOLVED_BIBLIOGRAPHIC_METADATA_NO_EXACT_KEY" for r in w715) == 24
    assert sum(r["identity_status"] == "UNRESOLVED_NO_DOI" for r in matrix) == 9
    # The only exact DOI/identifier references in the 37 no-match set remain unlinked;
    # the other two evidence rows are explicit bibliographic-tuple matches.
    assert len([r for r in matrix if r["identity_status"] in ("EXACT_DOI_NO_MATCH", "EXACT_ARXIV_NO_MATCH")]) == 37
    assert any(r["source"] == "frozen_pilot_snapshot" and r["identity"] == "W4200230695" and norm_doi(r["doi"]) == "10.3233/ao-210256" and r["stage1"] == "P" and r["stage2"] == "I" for r in keys)
    metadata = read("referencias-w715-metadata.csv")
    assert len(metadata) == 31
    assert [int(r["ordinal"]) for r in metadata] == list(range(1, 32))
    assert all(r["origen_w"] == "W7157077791" and r["manifestacion"] == "arXiv:2604.23090v1" for r in metadata)
    w715_by = {int(r["ref_no"]): r for r in w715}
    for item in metadata:
        n = int(item["ordinal"])
        assert item["pagina_pdf"] == w715_by[n]["page_pdf"]
        assert item["identificador_impreso_o_coincidente"] in (w715_by[n]["otro_identificador"], w715_by[n]["doi"])
    assert w715_by[17]["otro_identificador"] == "arXiv:2412.20942"
    assert w715_by[21]["otro_identificador"] == "https://ceur-ws.org/Vol-2459/paper4.pdf"
    assert w715_by[22]["identity_status"] == "EXACT_BIBLIOGRAPHIC_TUPLE_MATCH"
    assert w715_by[24]["doi"] == "10.1016/j.artmed.2017.07.002"
    assert w715_by[30]["otro_identificador"] == "arXiv:2201.11903"
    evidence = read("identidad-evidencia.csv")
    assert {(r["origen_w"], r["ordinal"], r["identidad_destino"]) for r in evidence} == {("W7157077791", "22", "W4200230695"), ("W4315491621", "29", "10.1017/s0269888905000317")}
    return True


def self_test():
    original = read("matriz-75.csv")
    assert validate()
    try:
        validate(original[:-1], read("claves-cruce.csv"))
        raise AssertionError("negativo de omisión no detectado")
    except AssertionError as e:
        assert "negativo de omisión" not in str(e)
    duplicated = original + [dict(original[0])]
    try:
        validate(duplicated, read("claves-cruce.csv"))
        raise AssertionError("negativo de duplicidad no detectado")
    except AssertionError as e:
        assert "negativo de duplicidad" not in str(e)
    altered = [dict(r) for r in original]
    target = next(r for r in altered if r["source_w"] == "W4315491621" and r["ref_no"] == "29")
    target["doi"] = "10.0000/control-negativo"
    try:
        validate(altered, read("claves-cruce.csv"))
        raise AssertionError("negativo de DOI/identidad no detectado")
    except AssertionError as e:
        assert "negativo de DOI/identidad" not in str(e)


if __name__ == "__main__":
    validate()
    self_test()
    print("OK: 75 locators (31 + 44); 2,346 claves históricas; 35 DOI W431 únicos; 2 matches P/I de etapa 2 (no nueva semilla I); 37 referencias con identificador exacto sin clave; 36 sin identidad exacta resuelta; negativos de omisión, duplicidad y sustitución detectados.")
