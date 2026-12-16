#!/usr/bin/env python3
"""Derivar clasificación auditable y reconciliar coincidencias sin eliminar filas."""
import argparse
import csv
import hashlib
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

VERSION = "2026-12-16"
def fold(text):
    return " ".join(re.findall(r"\w+", unicodedata.normalize("NFKC", text or "").casefold()))

def reader(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def writer(path, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        w = csv.DictWriter(stream, list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def canonical(doi):
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", (doi or "").strip(), flags=re.I).lower()

def identity(r):
    t, a, y = fold(r["titulo"]), fold(r["autor_inicial"]), str(r["anio"] or "")
    return (t, a, y) if t and a and y else None

def reasons(groups):
    out = {}
    for classification, decisions in groups.items():
        for ranks, why in decisions.items():
            for k in (int(x) for x in ranks.split(",")):
                if k in out or not 1 <= k <= 100:
                    raise ValueError(f"Decisión duplicada o fuera de página: {k}")
                out[k] = (classification, why)
    return out

def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("openalex", type=Path)
    arg.add_argument("crossref", type=Path)
    arg.add_argument("reglas", type=Path)
    arg.add_argument("salida", type=Path)
    x = arg.parse_args()
    x.salida.mkdir(parents=True, exist_ok=False)
    cfg = json.loads(x.reglas.read_text(encoding="utf-8"))
    files = {"openalex": x.openalex, "crossref": x.crossref}
    db, log = {}, {}
    for indice, path in files.items():
        rows = reader(path)
        ranks = [int(r["orden"]) for r in rows]
        assert ranks == list(range(1, 101)), (indice, len(rows))
        assert all(r["id_indice"] for r in rows)
        decisions = reasons(cfg[indice])
        for k, r in enumerate(rows, 1):
            rule = decisions.get(k, ("ajeno", "El título no señala un rol o relación Party–Role como objeto de análisis."))
            r["doi"] = canonical(r["doi"])
            r["clasificacion_titulo"], r["motivo_titulo"] = rule
        db[indice] = rows
        tally = Counter(r["clasificacion_titulo"] for r in rows)
        assert sum(tally.values()) == len(rows)
        log[indice] = {"recuperados": len(rows), "clasificacion": dict(tally),
          "precision_titulo": tally["pertinente"]/len(rows), "sin_doi": sum(not r["doi"] for r in rows),
          "ids_distintos": len({r["id_indice"] for r in rows}),
          "dois_distintos": len({r["doi"] for r in rows if r["doi"]}),
          "sha256_entrada": hashlib.sha256(path.read_bytes()).hexdigest()}
        writer(x.salida/f"{indice}-pagina-1.csv", rows)
    doi_groups, title_groups = defaultdict(list), defaultdict(list)
    for indice, rows in db.items():
        for r in rows:
            tag = dict(indice=indice, orden=r["orden"], id_indice=r["id_indice"])
            if r["doi"]:
                doi_groups[r["doi"]].append(tag)
            sig = identity(r)
            if sig:
                title_groups[sig].append((r["doi"], tag))
    overlaps = {key: group for key, group in sorted(doi_groups.items()) if len(group)>1}
    fallback = [{"titulo_autor_anio": k, "registros": [tag for _,tag in records]}
        for k, records in sorted(title_groups.items())
        if len(records)>1 and any(not d for d,_ in records)
        and len({d for d,_ in records if d})<=1]
    cross = sum(len({r["indice"] for r in group})>1 for group in overlaps.values())
    out = {"version": VERSION, "paginas": log, "doi_grupos_repetidos": overlaps,
           "doi_comunes_entre_indices": cross, "candidatos_sin_doi":fallback}
    (x.salida/"conciliacion.json").write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({"paginas":log,"doi_comunes":cross,"grupos_doi_repetido":len(overlaps),"candidatos_sin_doi":len(fallback)},ensure_ascii=False))
if __name__ == "__main__":
    main()
