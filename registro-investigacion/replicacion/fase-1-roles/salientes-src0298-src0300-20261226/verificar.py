#!/usr/bin/env python3
"""Verificador de solo lectura; reproduce extracción, cruces y negativos en memoria."""
import csv, json, hashlib, io
from pathlib import Path
from extraer import (OUT, SOURCES, INPUTS, CROSS_FIELDS, DOI, build_cross, csv_bytes,
                     catalog_match_ids,
                     extract_references, read_csv_bytes, verify_input_pins)

def fail_if(condition, message):
    if condition:
        raise AssertionError(message)

def validate_doi_rows(rows):
    for row in rows:
        doi = row["doi_normalizado"]
        compact = "".join(row["raw_reference"].split()).lower()
        if doi:
            fail_if(doi != doi.lower() or doi not in compact, f"DOI no literal/normalizado: {row['source']}:{row['ordinal']}")
        else:
            raw = row["raw_reference"].lower()
            fail_if("doi:10." in raw or "doi.org/10." in raw, f"DOI impreso sin normalizar: {row['source']}:{row['ordinal']}")

def validate_shared_destination(rows):
    by = {(r["source"], r["ordinal"]): r for r in rows}
    a = by.get(("SRC-0298", "8")); b = by.get(("SRC-0300", "19"))
    fail_if(a is None or b is None, "faltan las dos procedencias del destino UFO")
    fail_if("unified foundational ontology" not in a["raw_reference"].lower() or "unified foundational ontology" not in b["raw_reference"].lower(), "el destino compartido no se sostiene en ambas citas")
    fail_if(a["doi_normalizado"] != "" or b["doi_normalizado"] != "10.3233/ao-210256", "DOI del destino compartido no conserva procedencia")

def validate_cross(rows, expected):
    fail_if(rows != expected, "cruce-preexistente.csv no concuerda con el cálculo de los insumos fijados")

def catalog_doi_index(rows):
    idx = {}
    for row in rows:
        doi = row.get("doi", "").strip().lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
        if doi:
            idx.setdefault(doi, set()).add(row.get("id", ""))
    return idx

def negatives(rows, cross, expected):
    keys = [(r["source"], r["ordinal"]) for r in rows]
    assert len(rows) == 68 and len(set(keys)) == 68
    assert len(rows[:-1]) != 68
    assert len(rows + [rows[0]]) != 68
    collapsed = [r for r in rows if (r["source"], r["ordinal"]) != ("SRC-0298", "8")]
    try:
        validate_shared_destination(collapsed)
    except AssertionError:
        collapse_negative = "rejected (both directed origins required)"
    else:
        raise AssertionError("no detectó colapso de una procedencia UFO")
    altered_doi = [dict(r) for r in rows]
    altered_doi[0]["doi_normalizado"] = "10.0000/unsupported"
    try:
        validate_doi_rows(altered_doi)
    except AssertionError:
        doi_negative = "rejected"
    else:
        raise AssertionError("no detectó DOI que la cita no sustenta")
    changed_cross = [dict(r) for r in cross]
    changed_cross[0]["artifact_rows"] = str(int(changed_cross[0]["artifact_rows"]) + 1)
    try:
        validate_cross(changed_cross, expected)
    except AssertionError:
        count_negative = "rejected"
    else:
        raise AssertionError("no detectó cambio de conteo del cruce")
    cited_doi = next(r["doi_normalizado"] for r in rows if r["doi_normalizado"])
    catalog = [{"id":"SRC-A","doi":cited_doi},{"id":"SRC-B","doi":cited_doi}]
    try:
        catalog_match_ids(cited_doi, catalog_doi_index(catalog))
    except ValueError:
        ambiguity_negative = "rejected (two distinct catalog IDs)"
    else:
        raise AssertionError("no detectó identidad DOI ambigua")
    return {"omission":"rejected","duplicate":"rejected","shared_destination_collapse":collapse_negative,"unsupported_doi":doi_negative,"changed_cross_count":count_negative,"ambiguous_catalog_identity":ambiguity_negative}

def main():
    directory = OUT
    actual_inputs = verify_input_pins()
    manifest = json.loads((directory / "manifest.json").read_text(encoding="utf-8"))
    fail_if(manifest.get("inputs") != actual_inputs, "manifest de insumos no coincide con objetos fijados")
    fail_if(manifest.get("base_main") != "3216065e3304241f4d1c43ae3d82985fe0a4ccc7" or manifest.get("pr241_head") != "6093728e483ad3fd536e83bd4a4c5f724cd58051", "commit base o head de #241 alterado")
    expected_sources = {k:{"file":v["file"],"sha256":v["sha256"],"references":34,"openalex_id":v["work_id"]} for k,v in SOURCES.items()}
    fail_if(manifest.get("sources") != expected_sources, "manifest de originales no coincide")
    expected_rows, footnotes = extract_references()
    refs = read_csv_bytes((directory / "referencias.csv").read_bytes())
    fail_if(refs != expected_rows, "CSV no reproduce las entradas exactas de los PDF")
    fail_if(len(refs) != 68 or sum(r["source"] == "SRC-0298" for r in refs) != 34 or sum(r["source"] == "SRC-0300" for r in refs) != 34, "denominador 34+34 alterado")
    validate_doi_rows(refs)
    fail_if(sum(bool(r["doi_normalizado"]) for r in refs) != 30, "conteo de DOI impresos distinto de 30")
    fail_if(manifest.get("bibliography_appearances") != 68 or manifest.get("unique_source_ordinal_locators") != 68 or manifest.get("doi_normalized_count") != 30, "conteos generales del manifest alterados")
    by = {(r["source"],r["ordinal"]):r for r in refs}
    fail_if("forthcoming" not in by[("SRC-0298","11")]["raw_reference"].lower(), "estado forthcoming no conserva SRC-0298:11")
    fail_if("forthcoming" in by[("SRC-0300","11")]["raw_reference"].lower(), "atribución errónea de forthcoming a SRC-0300:11")
    fail_if("waymo.com" in by[("SRC-0300","2")]["raw_reference"].lower() or "nuscenes.org" in by[("SRC-0300","2")]["raw_reference"].lower(), "pie de página permanece dentro de SRC-0300:2")
    validate_shared_destination(refs)
    shared = manifest.get("shared_destination_provisional", {})
    fail_if(shared.get("reference_a") != "SRC-0298:8" or shared.get("reference_b") != "SRC-0300:19" or shared.get("preserve_two_edges") is not True or manifest.get("provisional_unique_destinations") != 67, "anotación del destino compartido alterada")
    expected_cross, summary = build_cross(refs)
    cross = read_csv_bytes((directory / "cruce-preexistente.csv").read_bytes())
    validate_cross(cross, expected_cross)
    fail_if(manifest.get("cross_summary") != summary, "saldo del cruce en manifest cambió")
    fail_if(footnotes != manifest.get("excluded_footnotes"), "registro de pie excluido cambió")
    fail_if(summary["pr241_pairs"] != 38 or summary["salientes43_pairs"] != 58, "denominadores de artefactos previos distintos")
    passed = negatives(refs,cross,expected_cross)
    print(json.dumps({"result":"OK","references":68,"dois_literal_verified":30,"source_pages_footnote_excluded":footnotes,"cross":summary,"negative_controls":passed},ensure_ascii=False,sort_keys=True))

if __name__ == "__main__":
    main()
