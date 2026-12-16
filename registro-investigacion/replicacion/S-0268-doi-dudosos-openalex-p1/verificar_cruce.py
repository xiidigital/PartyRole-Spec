#!/usr/bin/env python3
"""Valida offline la conciliación S-0268 contra el corte E-05 archivado."""
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
BASE = ROOT.parent / "fase-1-roles"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    page = list(csv.DictReader((BASE / "openalex-metadatos.csv").open(encoding="utf-8", newline="")))
    old = json.loads((BASE / "decisiones.json").read_text(encoding="utf-8"))["openalex"]
    doubt_positions = {int(p) for group in old["dudoso"] for p in group.split(",")}
    doubts = [r for r in page if int(r["orden"]) in doubt_positions]
    cross = json.loads((ROOT / "crossref-dois-pagina-1.json").read_text(encoding="utf-8"))
    other = json.loads((ROOT / "otros-registros-doi-pagina-1.json").read_text(encoding="utf-8"))
    decisions = json.loads((ROOT / "decisiones-S-0268.json").read_text(encoding="utf-8"))

    manifest = {}
    for line in (BASE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        h, name = line.split(None, 1)
        manifest[name.strip()] = h
    assert sha(BASE / "openalex-metadatos.csv") == manifest["registro-investigacion/replicacion/fase-1-roles/openalex-metadatos.csv"]
    assert sha(BASE / "decisiones.json") == manifest["registro-investigacion/replicacion/fase-1-roles/decisiones.json"]
    assert len(doubts) == 33 and len(decisions["filas"]) == 33
    assert len({x["openalex_id"] for x in decisions["filas"]}) == 33
    by_id = {r["id_indice"]:r for r in doubts}
    assert {x["openalex_id"] for x in decisions["filas"]} == set(by_id)
    for x in decisions["filas"]:
        source = by_id[x["openalex_id"]]
        assert x["doi"] == (source["doi"] or None)
        assert x["titulo_openalex"] == source["titulo"]
        assert x["decision_original_e05"] == "dudoso"
        assert x["cambio_corte_original"].startswith("ninguno")

    doi_rows = [r for r in doubts if r["doi"]]
    cross_responses = cross["respuestas"]
    assert len(doi_rows) == len(cross_responses) == 31
    assert len({r["doi"] for r in cross_responses}) == 31
    alt_dois = {x["doi"].lower():x for x in other["consultas"]}
    assert len(alt_dois) == 4
    assert {x["doi"].lower() for x in cross_responses if x["http"] == 404} == set(alt_dois)
    c = Counter(x["decision_s0268"] for x in decisions["filas"])
    counts = {
        "dudosos_pagina1": len(doubts),
        "doi_unicos": len(doi_rows),
        "crossref_200": sum(r["http"] == 200 for r in cross_responses),
        "crossref_404_seguido_en_otro_registro": sum(r["datacite"]["http"] == 200 or r.get("doi_org", {}).get("http") == 200 for r in other["consultas"]),
        "sin_doi": len(doubts) - len(doi_rows),
        "priorizar_lectura_dirigida": c["priorizar_lectura_dirigida"],
        "fuera_del_alcance_directo": c["fuera_del_alcance_directo"],
        "dudoso_conservado": c["dudoso_conservado"],
        "dudoso_sin_doi": c["dudoso_sin_doi"],
    }
    result = {
        "id": "S-0268",
        "resultado": "correcto",
        "verificaciones": 8,
        "conteos": counts,
        "observaciones_metadatos": [
            "W4381888725: Crossref registra el DOI de libro como ‘Social Goodness’ (título abreviado frente a OpenAlex).",
            "W2768146385: Crossref fecha el artículo de roles temáticos en 2018; OpenAlex lo registra como 2017.",
            "Un HTTP 404 en Crossref no se interpretó como DOI inválido: cuatro DOI se resolvieron con DataCite (tres) o DOI.org/Japan Link Center (uno).",
        ],
        "limite": "Las llamadas por DOI verifican identidad y metadatos; no reemplazan la lectura de texto completo ni alteran el cribado histórico por título E-05.",
    }
    (ROOT / "resultado.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
