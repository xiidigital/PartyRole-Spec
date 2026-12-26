#!/usr/bin/env python3
"""Regenera el cotejo de referencias desde blobs Git fijados, sin red."""
from __future__ import annotations
import csv, hashlib, io, json, re, subprocess, tempfile, unicodedata
from pathlib import Path

BASE = "9f586410061c27a727b1a25dc70cf8eea3509f52"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PHASE = "registro-investigacion/replicacion/fase-1-roles/"
SOURCES = [
    ("SRC-0237", "W7225471760", "ref/pub/SRC-0237_castellanos-et-al-2024.pdf"),
    ("SRC-0239", "W7239505276", "ref/pub/SRC-0239_danash-ziebelin-2022.pdf"),
    ("SRC-0241", "W7239705695", "ref/pub/SRC-0241_voskuil-et-al-2024.pdf"),
]
INPUT_PATHS = {
    "fuentes": "02-bibliografia/fuentes.csv",
    "piloto": "registro-investigacion/piloto.csv",
    "inventario_1969": PHASE + "campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv",
    "pr241_13": PHASE + "salientes-30i-20261221/referencias-dirigidas.csv",
    "pr241_38": PHASE + "salientes-43-nuevas-20261222/aristas-38-pr241.csv",
    "salientes43_58": PHASE + "salientes-43-nuevas-20261222/pares-salientes-unicos.csv",
    "salientes43_entrantes": PHASE + "salientes-43-nuevas-20261222/pares-entrantes-43.csv",
    "salientes43_cruce58": PHASE + "salientes-43-nuevas-20261222/cruce-58-vs-38-pr241.csv",
    "salientes43_biblio22": PHASE + "salientes-43-nuevas-20261222/bibliografia-exacta-22.csv",
    "incidentes35_direccion_distinta": PHASE + "salientes-43-nuevas-20261222/aristas-incidentes-35.csv",
    "salientes342_68": PHASE + "salientes-src0298-src0300-20261226/referencias.csv",
    "salientes342_cruce_previo": PHASE + "salientes-src0298-src0300-20261226/cruce-preexistente.csv",
    "salientes_inventario37": PHASE + "salientes-inventario-20261221.csv",
    "salientes_comparadores4": PHASE + "salientes-cuatro-comparadores-20261221.csv",
    "recibo_entrante_a_0237": PHASE + "citas-propias-2i-0236-0237-20261224/W7225471760-p1.json",
    "recibo_entrante_a_0239": PHASE + "adenda-siete-I-y-recibos-298-20261224/W7239505276-p1.json",
    "recibo_entrante_a_0241": PHASE + "adenda-siete-I-y-recibos-298-20261224/W7239705695-p1.json",
    "salientes122_anclas91": PHASE + "adenda-cobertura-citas-122-20261224/anclas-salientes.json",
    "salientes122_inventario_a": PHASE + "adenda-cobertura-citas-122-20261224/inventario-A-4-ediciones.json",
    "salientes122_inventario_b": PHASE + "adenda-cobertura-citas-122-20261224/inventario-B-4-ediciones.json",
    "src0237_ficha": "02-bibliografia/SRC-0237.md",
    "src0239_ficha": "02-bibliografia/SRC-0239.md",
    "src0241_ficha": "02-bibliografia/SRC-0241.md",
}

# Identidades que resultaron de revisar los datos locales completos y los IDs/DOI.
# Estos anclajes no son decisiones de elegibilidad.
TARGET_RULES = [
    {"target":"SRC-029 / W2108234081", "aliases":["SRC-029","W2108234081"], "title":"Ontological foundations for structural conceptual models", "required":["guizzardi","2005"]},
    {"target":"W4200230695 / DOI:10.3233/ao-210256", "aliases":["W4200230695","10.3233/ao-210256"], "title":"UFO: Unified foundational ontology", "required":["guizzardi","2022"], "doi":"10.3233/ao-210256"},
    {"target":"SRC-0061", "aliases":["SRC-0061"], "title":"Shapes Constraint Language (SHACL)", "required":["knublauch","2017"]},
    {"target":"SRC-0074", "aliases":["SRC-0074"], "title":"SKOS Simple Knowledge Organization System Reference", "required":["miles","2009"]},
    {"target":"SRC-0029", "aliases":["SRC-0029"], "title":"PROV-O: The PROV Ontology", "required":["lebo","2013"]},
    {"target":"SRC-0023", "aliases":["SRC-0023"], "title":"The Organization Ontology", "required":["reynolds","2014"]},
    {"target":"W4392988614", "aliases":["W4392988614","10.1007/s11229-024-04505-2"], "title":"Processes as variable embodiments", "required":["guarino","guizzardi","2024"]},
]

def git_bytes(path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), "show", f"{BASE}:{path}"])

def git_blob(path: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", f"{BASE}:{path}"], text=True).strip()

def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()

def doi_literal(text: str) -> str:
    m = re.search(r"(?:doi\s*:\s*|https?://(?:dx\.)?doi\.org/)?(10\.\d{4,9}/(?:\s*[A-Z0-9._;()/:+-])+)", text, re.I)
    return m.group(1).rstrip(").,;") if m else ""

def doi_norm(text: str) -> str:
    return re.sub(r"\s+", "", doi_literal(text)).rstrip(").,;").lower()

def pdf_text(raw: bytes) -> tuple[str, int]:
    with tempfile.NamedTemporaryFile(suffix=".pdf") as f:
        f.write(raw); f.flush()
        info = subprocess.check_output(["pdfinfo", f.name], text=True)
        pages = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
        text = subprocess.check_output(["pdftotext", "-layout", "-enc", "UTF-8", f.name, "-"], text=True)
    return text, pages

def parse_references(source_id: str, work_id: str, text: str, pages: int) -> list[dict]:
    out, active, started = [], None, False
    for page_no, page in enumerate(text.split("\f"), 1):
        if page_no > pages: break
        stop = False
        for line in page.splitlines():
            if not started:
                if re.fullmatch(r"\s*References\s*", line, re.I): started = True
                continue
            # SRC-0241 inicia un apéndice en la misma página que la última
            # referencia. El encabezado se fija antes de incorporar esa línea.
            if source_id == "SRC-0241" and re.fullmatch(r"\s*A\.\s+Appendix:\s+the TOOI ontology and OntoUML\s*", line, re.I):
                if active: out.append(active); active = None
                stop = True
                break
            m = re.match(r"^\s*\[(\d{1,3})\]\s*(.*)$", line)
            if m:
                if active: out.append(active)
                active = {"source_id":source_id,"source_work_id":work_id,"ordinal":int(m.group(1)),"page_pdf":page_no,"raw_reference":m.group(2).strip()}
            elif active and line.strip() and not re.fullmatch(r"\s*\d+\s*", line):
                active["raw_reference"] += " " + line.strip()
        if stop: break
    if active: out.append(active)
    for r in out:
        r["doi_literal"] = doi_literal(r["raw_reference"])
        r["doi_normalizado"] = doi_norm(r["raw_reference"])
        r["autoria_titulo_anio_edicion_literal"] = r["raw_reference"]
    return out

def read_csv(raw: bytes) -> list[dict]:
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))

def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(rows)

def discover_matches(refs: list[dict], inputs: dict[str, list[dict]]) -> list[dict]:
    matches=[]
    for rule in TARGET_RULES:
        t=norm(rule["title"])
        for r in refs:
            raw=norm(r["raw_reference"])
            if (t in raw and all(tok in raw for tok in rule["required"])) or (rule.get("doi") and r["doi_normalizado"]==rule["doi"]):
                matches.append({"source_id":r["source_id"],"source_work_id":r["source_work_id"],"ordinal":r["ordinal"],"page_pdf":r["page_pdf"],"target_identity":rule["target"],"target_aliases":";".join(rule.get("aliases",[])),"target_title":rule["title"],"target_doi":r["doi_normalizado"] if rule.get("doi") and r["doi_normalizado"]==rule["doi"] else (rule["doi"] if rule.get("doi") else ""),"match_basis":"DOI exacto o título completo + metadatos discriminantes","estado_par_previo":"SIN_PAR_PREVIO","localizador_previo":""})
    # Normaliza la dirección de cada archivo: origen/citante -> destino/semilla.
    prior=[]
    def add_pair(source,dest,locator):
        prior.append((str(source),str(dest),locator))
    for key,source_col,dest_col in [("pr241_13","origen_id","destino_id"),("pr241_38","origen_id","destino_id"),("salientes43_58","origin_id","destination_id"),("salientes_comparadores4","origen_id","destino_id")]:
        for i,x in enumerate(inputs[key],2): add_pair(x.get(source_col,""),x.get(dest_col,""),f"{INPUT_PATHS[key]}:{i}")
    for key in ("salientes_inventario37","salientes43_biblio22"):
        for i,x in enumerate(inputs[key],2):
            source=x.get("origen_id","")
            dests=x.get("destino_ids","").split(";")
            for dest in dests:
                if dest.strip(): add_pair(source,dest.strip(),f"{INPUT_PATHS[key]}:{i}")
    for i,x in enumerate(inputs["incidentes35_direccion_distinta"],2):
        add_pair(x.get("citing_openalex_id",""),x.get("seed_openalex_id",""),f"{INPUT_PATHS['incidentes35_direccion_distinta']}:{i} (R{x.get('round','')}/p{x.get('page','')}/o{x.get('occurrence','')})")
    for i,x in enumerate(inputs["salientes43_entrantes"],2):
        add_pair(x.get("citing_openalex_id",""),x.get("seed_id",""),f"{INPUT_PATHS['salientes43_entrantes']}:{i} (p{x.get('page','')}:{x.get('ordinal','')})")
    for row in matches:
        aliases=set(row["target_aliases"].split(";"))
        loc=[loc for src,dst,loc in prior if src==row["source_work_id"] and dst in aliases]
        if loc: row["estado_par_previo"]="YA_CUBIERTO"; row["localizador_previo"]=" | ".join(sorted(loc))
    return sorted(matches, key=lambda r:(r["source_id"],r["ordinal"],r["target_identity"]))

def pair_audit(inputs: dict[str, list[dict]]) -> list[dict]:
    a=inputs["pr241_13"]; b=inputs["pr241_38"]; c=inputs["salientes43_58"]; cr=inputs["salientes43_cruce58"]
    keys13={(r["origen_id"],r["destino_id"]) for r in a}
    keys38={(r["origen_id"],r["destino_id"]) for r in b}
    keys58={(r["origin_id"],r["destination_id"]) for r in c}
    inter13=len(keys13 & keys38); inter58=len(keys58 & keys38)
    origins={"W7225471760","W7239505276","W7239705695"}
    out=[]
    def row(artifact, entries, unique_pairs, overlap38, relation):
        origin_field = "origen_id" if entries and "origen_id" in entries[0] else "origin_id" if entries and "origin_id" in entries[0] else "source" if entries and "source" in entries[0] else "citing_openalex_id" if entries and "citing_openalex_id" in entries[0] else ""
        exact_origin_hits=sum(r.get(origin_field,"") in origins for r in entries) if origin_field else 0
        out.append({"artifact":artifact,"registros":len(entries),"pares_unicos":unique_pairs,"interseccion_con_38":overlap38,"origenes_0237_0239_0241_encontrados":exact_origin_hits,"relacion":relation})
    row("#241 · conjunto inicial",a,len(keys13),inter13,"Los 13 pares están incluidos en el archivo de 38.")
    row("#241 · aristas",b,len(keys38),len(keys38),"38 pares; intersección consigo mismo 38; contiene exactamente los 13 iniciales.")
    row("Salientes-43 · pares únicos",c,len(keys58),inter58,"58 pares disjuntos de los 38; unión 96.")
    incoming=inputs["salientes43_entrantes"]
    incoming_keys={(r["citing_openalex_id"],r["seed_id"]) for r in incoming}
    row("Salientes-43 · recibos entrantes (dirigidos citante→semilla)",incoming,len(incoming_keys),0,"Contiene aristas donde las tres fuentes figuran como citantes de W4200230695; son los tres pares UFO ya cubiertos.")
    row("#342 · bibliografía SRC-0298/SRC-0300",inputs["salientes342_68"],"",0,"68 apariciones bibliográficas de otros orígenes; no sumar como obras/aristas. DOI de UFO compartido no duplica estos pares.")
    row("Salientes-43 · bibliografía exacta",inputs["salientes43_biblio22"],"",0,"22 apariciones de bibliografía exacta de las 43 fuentes; no es el conjunto de 58 pares.")
    row("Inventario saliente previo",inputs["salientes_inventario37"],"",0,"37 referencias registradas; no se tratan como 37 obras distintas.")
    row("Cuatro comparadores",inputs["salientes_comparadores4"],"",0,"Cuatro expedientes de comparadores; no añadidos al universo.")
    row("Incidentes de R2/R4 (dirección distinta)",inputs["incidentes35_direccion_distinta"],"",0,"35 menciones incidentales; dirección distinta y no bibliografía saliente de estos orígenes.")
    row("#290 · anclas salientes",inputs["salientes122_anclas91"],"",0,"91 anclas documentales; referencia de cobertura, no aristas sumadas aquí.")
    for key,sid in [("recibo_entrante_a_0237","W7225471760"),("recibo_entrante_a_0239","W7239505276"),("recibo_entrante_a_0241","W7239705695")]:
        receipt=inputs[key]
        out.append({"artifact":f"Recibo entrante a {sid}","registros":len(receipt.get("results",[])),"pares_unicos":"","interseccion_con_38":"","origenes_0237_0239_0241_encontrados":"","relacion":f"HTTP {receipt.get('http_status')}, declarado {receipt.get('declared_total')}; la fuente es semilla/destino, no origen de salientes."})
    return out

def build() -> dict[str, bytes]:
    source_rows=[]; source_info={}
    for sid,wid,path in SOURCES:
        raw=git_bytes(path); text,pages=pdf_text(raw)
        source_info[sid]={"path":path,"git_blob":git_blob(path),"sha256":hashlib.sha256(raw).hexdigest(),"bytes":len(raw),"pdf_pages":pages}
        source_rows.extend(parse_references(sid,wid,text,pages))
    inputs_raw={k:git_bytes(p) for k,p in INPUT_PATHS.items()}
    inputs={}
    for k,raw in inputs_raw.items():
        if INPUT_PATHS[k].endswith(".csv"): inputs[k]=read_csv(raw)
        elif INPUT_PATHS[k].endswith(".json"): inputs[k]=json.loads(raw)
    refs_fields=["source_id","source_work_id","ordinal","page_pdf","doi_literal","doi_normalizado","autoria_titulo_anio_edicion_literal","raw_reference"]
    refbuf=io.StringIO(); w=csv.DictWriter(refbuf,fieldnames=refs_fields,lineterminator="\n");w.writeheader();w.writerows(source_rows)
    found=discover_matches(source_rows,inputs)
    found_fields=["source_id","source_work_id","ordinal","page_pdf","target_identity","target_aliases","target_title","target_doi","match_basis","estado_par_previo","localizador_previo"]
    mbuf=io.StringIO();w=csv.DictWriter(mbuf,fieldnames=found_fields,lineterminator="\n");w.writeheader();w.writerows(found)
    audit=pair_audit(inputs)
    afields=["artifact","registros","pares_unicos","interseccion_con_38","origenes_0237_0239_0241_encontrados","relacion"]
    abuf=io.StringIO();w=csv.DictWriter(abuf,fieldnames=afields,lineterminator="\n");w.writeheader();w.writerows(audit)
    all_inputs={}
    for sid,wid,path in SOURCES:
        raw=git_bytes(path); all_inputs[path]={"git_blob":git_blob(path),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    for name,path in INPUT_PATHS.items():
        raw=inputs_raw[name]; all_inputs[path]={"git_blob":git_blob(path),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
    summary={"main_commit":BASE,"fuentes":source_info,"inputs":all_inputs,"dataset_counts":{"fuentes_catalogo":len(inputs["fuentes"]),"piloto":len(inputs["piloto"]),"inventario_1969":len(inputs["inventario_1969"])},"resultados":{"referencias":len(source_rows),"referencias_con_doi":sum(bool(r['doi_normalizado']) for r in source_rows),"pares_identidad_exacta":len(found),"pares_ya_cubiertos":sum(r["estado_par_previo"]=="YA_CUBIERTO" for r in found),"pares_sin_cobertura_previa":sum(r["estado_par_previo"]!="YA_CUBIERTO" for r in found),"filas_no_conciliadas":len(source_rows)-len(found),"identidades_destino":len({r['target_identity'] for r in found})},"produced_by":"reproducir.py; sin red; leyendo blobs git del commit fijado"}
    outputs={"referencias-100.csv":refbuf.getvalue().encode(),"coincidencias-identidad.csv":mbuf.getvalue().encode(),"auditoria-pares-previos.csv":abuf.getvalue().encode()}
    output_hashes={name:hashlib.sha256(data).hexdigest() for name,data in outputs.items()}
    summary["output_sha256"]=output_hashes
    summary["scripts"]={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (HERE/"reproducir.py",HERE/"verificar.py") if p.exists()}
    if (HERE/"README.md").exists(): summary["readme_sha256"]=hashlib.sha256((HERE/"README.md").read_bytes()).hexdigest()
    outputs["manifest.json"]=(json.dumps(summary,ensure_ascii=False,indent=2)+"\n").encode()
    return outputs

def main():
    outputs=build()
    for name,data in outputs.items(): (HERE/name).write_bytes(data)
    print(json.dumps(json.loads(outputs["manifest.json"]),ensure_ascii=False,indent=2))
if __name__=="__main__": main()
