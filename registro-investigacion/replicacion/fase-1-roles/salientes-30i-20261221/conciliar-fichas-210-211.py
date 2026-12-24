#!/usr/bin/env python3
"""Concilia referencias ya documentadas en #210 y #211 contra el corte local."""
import argparse
import csv
import json
import subprocess
from pathlib import Path

BASE = "a7fdf6257aa3410bf8c3217aab93740993736a50"
R = "registro-investigacion/replicacion/fase-1-roles/"
MATRIX = R + "e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv"
COUPLES = (
    ("#210", "W7138911676", "Allen 1983", "10.1145/182.358434"),
    ("#210", "W7138911676", "Castelfranchi 1998", "10.1016/S0004-3702(98)00056-3"),
    ("#210", "W7138911676", "Schank y Abelson 1977", "Scripts, plans, goals and understanding"),
    ("#210", "W7138911676", "Goffman 1981", "Forms of talk"),
    ("#210", "W7138911676", "Wooldridge 2009, 2.ª ed.", "An introduction to multiagent systems"),
    ("#210", "W7138911676", "McBurney y Parsons 2002", "10.1023/A:1015586128739"),
    ("#210", "W7138911676", "Bresciani et al. 2004", "10.1023/B:AGNT.0000018806.20944.ef"),
    ("#210", "W7138911676", "Partsakoulakis y Vouros 2004", "Roles in MAS"),
    ("#210", "W7138911676", "Austin 1962", "How to do things with words"),
    ("#210", "W7138911676", "Malone y Crowston 1994", "10.1145/174666.174668"),
    ("#211, ref. 16", "W4404868183", "Bringuente, Falbo y Guizzardi 2011", "Using a Foundational Ontology for Reengineering a Software Process Ontology"),
    ("#211, ref. 17", "W4404868183", "Poletaeva et al. 2017", "10.1007/978-3-319-57955-9_14"),
)
EXPECTED = {"registro_recuperado": 1, "solo_bibliografia_anidada": 3, "sin_coincidencia_literal": 8}

def run(root):
    sha = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
    if sha != BASE:
        raise SystemExit("El checkout no corresponde al corte fijado.")
    with (root / MATRIX).open(encoding="utf-8-sig", newline="") as f:
        recovered = {r["doi"].casefold(): r for r in csv.DictReader(f) if r["doi"]}
    texts = {}
    for folder in ("02-bibliografia", "registro-investigacion"):
        for f in sorted((root / folder).rglob("*")):
            if f.is_file() and f.suffix.lower() in {".md", ".csv", ".json", ".jsonl", ".tsv", ".txt", ".yml", ".yaml"}:
                texts[f.relative_to(root).as_posix()] = f.read_text(encoding="utf-8-sig").casefold()
    stored = []
    for relative in sorted(texts):
        if "consultas-modelado-conceptual-20261218/crossref_" not in relative or not relative.endswith("_page1.json"):
            continue
        with (root / relative).open(encoding="utf-8-sig") as f:
            items = json.load(f)["message"]["items"]
        stored.append((relative, items))
    out = []
    for source, origin, label, term in COUPLES:
        needle = term.casefold()
        paths = [name for name, content in texts.items() if needle in content]
        locators = []
        for relative, items in stored:
            for i, item in enumerate(items):
                for j, ref in enumerate(item.get("reference", [])):
                    for key, value in ref.items():
                        if isinstance(value, str) and needle in value.casefold():
                            locators.append({"archivo": relative, "puntero_json": f"/message/items/{i}/reference/{j}/{key}"})
        if needle in recovered:
            r = recovered[needle]
            state = "registro_recuperado"
            evidence = {"matriz": MATRIX, "archivo_origen": r["source"], "ordinal": r["ordinal"], "etiqueta_historica": r["clasificacion"]}
        elif paths and locators and set(paths) == {x["archivo"] for x in locators}:
            state = "solo_bibliografia_anidada"
            evidence = locators
        elif not paths:
            state = "sin_coincidencia_literal"
            evidence = []
        else:
            raise RuntimeError(f"Coincidencia local no adjudicada para {label}: {paths!r}")
        out.append({"ficha": source, "obra_citante": origin, "referencia": label, "clave_literal": term, "disposicion": state, "evidencia": evidence})
    summary = {k: sum(item["disposicion"] == k for item in out) for k in EXPECTED}
    if len({(r["obra_citante"], r["clave_literal"].casefold()) for r in out}) != 12 or summary != EXPECTED:
        raise RuntimeError(f"El resultado difiere del corte: {summary!r}")
    return {"base": BASE, "resumen": summary, "registros": out, "seleccion_oficial_modificada": False}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, required=True, help="Checkout local limpio fijado al commit base")
    args = ap.parse_args()
    print(json.dumps(run(args.root), ensure_ascii=False, indent=2))
