#!/usr/bin/env python3
"""Reconstruye un cruce aditivo R5 contra las aristas canónicas R1–R4.

Los campos de semilla y citante se seleccionan por esquema explícito. Esta
herramienta no modifica recibos, cribados ni decisiones originales.
"""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

R = Path(__file__).resolve().parent
BASE = R.parent

def norm_doi(value):
    value = (value or "").strip()
    value = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value, flags=re.I)
    return value.lower().rstrip(" .")

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def add_edge(store, round_name, seed, citer, doi, locator, stage=""):
    if not re.fullmatch(r"W\d+", seed or "") or not re.fullmatch(r"W\d+", citer or ""):
        raise ValueError(f"ID no interpretable en {locator}: seed={seed!r}, citer={citer!r}")
    store.append({"ronda": round_name, "semilla": seed, "citante": citer,
                  "doi": norm_doi(doi), "locator": locator, "etapa": stage})

def classify(id_hits, doi_alias_hits, seed_hits):
    if id_hits: return "CITANTE_ID_EXACTO"
    if doi_alias_hits: return "DOI_ALIAS_OTRO_ID"
    if seed_hits: return "COINCIDE_SOLO_SEMILLA"
    return "SIN_COINCIDENCIA"

def canonical_edges():
    edges = []
    # R1: archivo canónico de pares dirigidos; los agregados de obras y semillas
    # no son fuentes de aristas.
    r1 = BASE / "citas-entrantes-r1-20261218/pares-semilla-citante.csv"
    for n, row in enumerate(read_csv(r1), 2):
        add_edge(edges, "R1", row["seed_openalex_id"], row["citing_openalex_id"],
                 row.get("doi", ""), f"{r1.relative_to(BASE)}:{n}", row.get("eligibility_stage", ""))
    # R2: un objeto JSON por línea; citing_work es el citante. seed_id no lo es.
    r2 = BASE / "citas-entrantes-r2-20261218/citing_pairs.jsonl"
    for n, line in enumerate(r2.read_text(encoding="utf-8").splitlines(), 1):
        obj = json.loads(line); work = obj["citing_work"]
        add_edge(edges, "R2", obj["seed_id"], work["openalex_id"], work.get("doi", ""),
                 f"{r2.relative_to(BASE)}:{n}")
    # R3/R4: cada resultado en recibos de página es una arista semilla→citante.
    for rn in ("R3", "R4"):
        folder = BASE / f"citas-entrantes-{rn.lower()}-20261220/datos"
        for path in sorted(folder.glob("W*-p*.json")):
            obj = json.loads(path.read_text(encoding="utf-8"))
            for ordinal, work in enumerate(obj.get("results", []), 1):
                add_edge(edges, rn, obj["seed_id"], work["citing_openalex_id"], work.get("doi", ""),
                         f"{path.relative_to(BASE)}:results[{ordinal}]", "")
    return edges

def write_csv(path, fields, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", extrasaction="ignore")
        w.writeheader(); w.writerows(rows)

def build():
    previous = canonical_edges()
    r4_csv = BASE / "citas-entrantes-r4-20261220/cribado-r4.csv"
    r4_screen = {(x["seed_id"], int(x["page"]), int(x["ordinal"])): x for x in read_csv(r4_csv)}
    by_id, by_doi, by_seed = defaultdict(list), defaultdict(list), defaultdict(list)
    for e in previous:
        by_id[e["citante"]].append(e)
        if e["doi"]: by_doi[e["doi"]].append(e)
        by_seed[e["semilla"]].append(e)

    screen = read_csv(R / "cribado-r5.csv")
    dispositions = {x["citante_id"]: x for x in read_csv(R / "disposicion-editorial-r5.csv")}
    title_rows = {x["citante_id"]: x for x in read_csv(R / "evaluacion-titular-integral-r5.csv")}
    receipts = {}
    for p in (R / "datos").glob("W*-p*.json"):
        o=json.loads(p.read_text(encoding="utf-8")); receipts[(o["seed_id"], int(o["page"]))] = (p,o)

    out=[]
    for row in screen:
        seed=row["semilla_id"]; page=int(row["pagina"]); ordinal=int(row["ordinal"])
        p, receipt=receipts[(seed,page)]; raw=receipt["results"][ordinal-1]
        citer=row["citante_id"]; doi=norm_doi(row.get("doi_normalizado") or raw.get("doi", ""))
        ids=by_id.get(citer, []); dois=by_doi.get(doi, []) if doi else []
        alias=[e for e in dois if e["citante"] != citer]
        seed_hits=by_seed.get(citer, [])
        # Exact citer identity determines prior citation overlap. DOI aliases and
        # seed-only matches are kept as separate evidence, never promoted to it.
        kind=classify(ids, alias, seed_hits)
        disp=dispositions.get(citer, {})
        tit=title_rows.get(citer, {})
        r4matches=[]
        for e in ids:
            if e["ronda"] == "R4":
                m=re.search(r"results\[(\d+)\]$", e["locator"])
                source_path=e["locator"].split(":results[")[0]
                source_stem=Path(source_path).stem
                prior_seed=source_stem.split("-p",1)[0]
                prior_page=int(source_stem.rsplit("-p",1)[1])
                old=r4_screen.get((prior_seed,prior_page,int(m.group(1)))) if m else None
                r4matches.append((e,old))
        out.append({
            "r5_semilla_id":seed,"r5_pagina":page,"r5_ordinal":ordinal,
            "r5_citante_id":citer,"r5_doi_normalizado":doi,
            "r5_locator":f"datos/{p.name}:results[{ordinal}]",
            "decision_titular_original":row["decision_titular"],"motivo_original":row["motivo"],
            "disposicion_editorial_383_separada":disp.get("disposicion_editorial", ""),
            "matriz_titular_373_separada":tit.get("decision_titular_aditiva", ""),
            "matriz_373_locator":tit.get("localizador_r5", ""),
            "clase_cruce":kind,
            "locators_citante_id_previo":";".join(f'{e["ronda"]}:{e["locator"]}' for e in ids),
            "locators_doi_previo":";".join(f'{e["ronda"]}:{e["locator"]}' for e in dois),
            "locators_alias_doi_otro_id":";".join(f'{e["ronda"]}:{e["locator"]}' for e in alias),
            "locators_coincidencia_solo_semilla":";".join(f'{e["ronda"]}:{e["locator"]}' for e in seed_hits),
            "etapas_r4_si_aplica":";".join(f'{e["locator"]} [{old.get("stage1_decision", "sin etiqueta") if old else "sin cruce cribado"}]' for e,old in r4matches),
            "arista_preservada":"sí"})

    outpath=R/"cruce-r5-r1-r4-corregido.csv"
    write_csv(outpath, list(out[0]), out)
    schema=[
      {"ronda":"R1","archivo":"citas-entrantes-r1-20261218/pares-semilla-citante.csv","semilla":"seed_openalex_id","citante":"citing_openalex_id","doi":"doi","uso":"arista canónica; se cuenta"},
      {"ronda":"R1","archivo":"citas-entrantes-r1-20261218/obras-citantes-unicas.csv","semilla":"no presente","citante":"citing_openalex_id","doi":"doi","uso":"agregado por obra; no se cuenta como arista"},
      {"ronda":"R1","archivo":"citas-entrantes-r1-20261218/semillas-verificadas.csv","semilla":"openalex_id","citante":"no presente","doi":"—","uso":"manifiesto de semillas; nunca citante"},
      {"ronda":"R1","archivo":"citas-entrantes-r1-20261218/cribado-163-obras.csv","semilla":"no presente","citante":"openalex_id","doi":"doi","uso":"cribado por obra; sin semilla/arista"},
      {"ronda":"R2","archivo":"citas-entrantes-r2-20261218/citing_pairs.jsonl","semilla":"seed_id","citante":"citing_work.openalex_id","doi":"citing_work.doi","uso":"arista canónica; se cuenta; el objeto seed no es citante"},
      {"ronda":"R2","archivo":"citas-entrantes-r2-20261218/crosswalk-181.csv","semilla":"seed_openalex_id","citante":"citing_openalex_id","doi":"citing_doi","uso":"cruce derivado; no se cuenta otra vez"},
      {"ronda":"R2","archivo":"citas-entrantes-r2-20261218/screening-batch-*.csv","semilla":"seed_openalex_id","citante":"openalex_id","doi":"doi","uso":"cribado derivado; no se cuenta otra vez"},
      {"ronda":"R3/R4","archivo":"citas-entrantes-r3/r4-20261220/datos/*.json","semilla":"top-level seed_id","citante":"results[].citing_openalex_id","doi":"results[].doi","uso":"recibo de página canónico; una arista por resultado"},
      {"ronda":"R3/R4","archivo":"citas-entrantes-r3/r4-20261220/cribado-r3/r4.csv","semilla":"seed_id","citante":"citing_openalex_id","doi":"doi","uso":"cribado derivado con locator; se coteja, no se suma"},
      {"ronda":"R4","archivo":"citas-entrantes-r4-20261220/cribado-aditivo-resumen-r4.csv","semilla":"no por arista","citante":"por obra agregada","doi":"doi","uso":"resumen editorial/por obra; no se cuenta como arista"},
    ]
    write_csv(R/"inventario-esquemas-r1-r4.csv", list(schema[0]), schema)
    counts=Counter(x["clase_cruce"] for x in out)
    all_ids={x["r5_citante_id"] for x in out}; exact_ids={x["r5_citante_id"] for x in out if x["locators_citante_id_previo"]}
    exact_doi=[x for x in out if x["locators_doi_previo"]]
    alias_rows=[x for x in out if x["locators_alias_doi_otro_id"]]
    r4=Counter(); r4ids=set(); r4id_labels={}
    for x in out:
        if "R4:" in x["locators_citante_id_previo"]:
            for label in re.findall(r"\[(P|D|E1)\]", x["etapas_r4_si_aplica"]): r4[label]+=1
            r4ids.add(x["r5_citante_id"])
            labels=set(re.findall(r"\[(P|D|E1)\]", x["etapas_r4_si_aplica"]))
            r4id_labels.setdefault(x["r5_citante_id"], set()).update(labels)
    summary={"rondas_previas":{"aristas":len(previous),"citantes_unicos":len({x['citante'] for x in previous}),"dois_unicos":len({x['doi'] for x in previous if x['doi']}),"por_ronda":dict(Counter(x['ronda'] for x in previous))},
      "r5":{"apariciones_aristas":len(out),"citantes_unicos":len(all_ids),"con_id_citante_previo":sum(bool(x['locators_citante_id_previo']) for x in out),"ids_citantes_previos":len(exact_ids),"con_doi_previo":len(exact_doi),"ids_con_doi_previo":len({x['r5_citante_id'] for x in exact_doi}),"doi_alias_otro_id":len(alias_rows),"coincidencia_solo_semilla":sum(x['clase_cruce']=='COINCIDE_SOLO_SEMILLA' for x in out),"sin_coincidencia":counts['SIN_COINCIDENCIA'],"clases":dict(counts),"r4_directo_etiqueta_apariciones":dict(r4),"r4_directo_etiqueta_ids":dict(Counter(label for labels in r4id_labels.values() for label in labels)),"r4_ids_distintos":len(r4ids),"matriz_373_ids_encontrados_en_r5":len({x['r5_citante_id'] for x in out if x['matriz_titular_373_separada']}),"disposiciones_383_ids_encontradas_en_r5":len({x['r5_citante_id'] for x in out if x['disposicion_editorial_383_separada']})},
      "salvedad":"Aristas R1–R4 son pares dirigidos. El total de citas previas no equivale a obras únicas globales; DOI se usa como corroboración/alias y no fusiona IDs. La coincidencia con una semilla no es cita entrante previa.",
      "entradas_sha256":{str(p.relative_to(BASE)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [R/'cribado-r5.csv',R/'disposicion-editorial-r5.csv',R/'evaluacion-titular-integral-r5.csv']}}
    (R/"resumen-cruce-corregido.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__ == "__main__": build()
