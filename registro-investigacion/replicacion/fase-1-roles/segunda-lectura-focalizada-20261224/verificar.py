#!/usr/bin/env python3
"""Verifica el corte de segunda lectura E-05 y su adenda candidata; no escribe el piloto."""
import argparse
import copy
import csv
import hashlib
import io
import json
from collections import Counter
from pathlib import Path

BASE = "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223"
BLOB_CSV = "7999906fc1e023f3b74896f4283880a66cc30673"
BLOB_PILOTO = "3a7ad77ecd838da95968882bbf6f720ede76823f"
E1 = {"W7120497295", "W3122888072", "W4404816453", "W4404938648"}
SALDO = {("A", "P"): 72, ("B", "P"): 51, ("B", "E1"): 1,
         ("C", "P"): 49, ("C", "E1"): 3}

def require(cond, message):
    if not cond:
        raise ValueError(message)

def gitblob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def sha(data):
    return hashlib.sha256(data).hexdigest()

def normalize(value):
    return value.strip().lower().removeprefix("https://doi.org/").removeprefix("doi:")

def evidence(root):
    base = root / BASE
    raw = (base / "adjudicacion-semantica-1708.csv").read_bytes()
    require(gitblob(raw) == BLOB_CSV, "blob CSV distinto")
    # csv.reader conserva número de líneas físicas incluso en campos multilínea.
    reader = csv.reader(io.StringIO(raw.decode("utf-8"), newline=""))
    header = next(reader)
    records = {}
    previous = reader.line_num
    for values in reader:
        require(len(values) == len(header), "ancho CSV fuente")
        line = previous + 1
        previous = reader.line_num
        records[line] = dict(zip(header, values))
    pilot = (root / "registro-investigacion/piloto.csv").read_bytes()
    body = Path(__file__).with_name("adenda-piloto-propuesta.csv").read_bytes().split(b"\n", 1)[1]
    require(bool(body) and pilot.endswith(body), "adenda candidata distinta o ausente")
    historical = pilot[:-len(body)]
    require(gitblob(historical) == BLOB_PILOTO, "prefijo piloto base distinto: no continuar")
    p = list(csv.DictReader(io.StringIO(historical.decode("utf-8"), newline="")))
    require(len(p) == 517 and len({r["id"] for r in p}) == 517, "piloto base inválido")
    return base, records, {normalize(r["id"]) for r in p}

def verify(rows, base, source, pilot_ids):
    require(len(rows) == 176, "recuento cohorte")
    require(len({r["identidad"] for r in rows}) == 176, "identidad duplicada")
    doi = [normalize(r["doi_primario"]) for r in rows if r["doi_primario"]]
    require(len(set(doi)) == len(doi), "DOI duplicado")
    require(Counter((r["cohorte"],r["propuesta"]) for r in rows) == SALDO, "saldo por cohorte")
    require({r["identidad"] for r in rows if r["propuesta"] == "E1"} == E1, "conjunto E1 distinto")
    pages = {}
    for r in rows:
        identity = r["identidad"]
        require(normalize(identity) not in pilot_ids and (not r["doi_primario"] or normalize(r["doi_primario"]) not in pilot_ids), f"solape piloto: {identity}")
        x = source[int(r["linea_fisica"])]
        checks = {"identidad":"identidad", "id_openalex_solicitado":"id_openalex_solicitado",
            "id_openalex_respuesta":"id_openalex_respuesta","doi_solicitado":"doi_esperado",
            "doi_primario":"doi_respuesta_primario","lote":"lote",
            "archivo_json":"archivo_json","sha256_respuesta":"sha256_respuesta",
            "sha256_resumen_utf8":"sha256_resumen_utf8","categoria_previa":"categoria_motivo_semantica"}
        require(all(r[a] == x[b] for a,b in checks.items()), f"evidencia no coincide: {identity}")
        require(x["decision_semantica"] == r["decision_previa"] == "P" and x["resumen_presente"] == x["resumen_asignable_a_edicion"] == "si", f"estado fuente: {identity}")
        require(bool(r["objeto_concreto"].strip()) and bool(r["motivo_individual"].strip()), f"dictamen sin motivo: {identity}")
        name = r["archivo_json"]
        require(not Path(name).is_absolute() and ".." not in Path(name).parts, "ruta fuera de campaña")
        if name not in pages:
            data = (base / name).read_bytes()
            require(sha(data) == r["sha256_respuesta"], f"huella respuesta: {name}")
            pages[name] = json.loads(data)["results"]
        i = int(r["indice_resultado_0"])
        require(i >= 0 and i < len(pages[name]) and int(r["ordinal_1"]) == i+1 and r["puntero_json"] == f"$.results[{i}].abstract_inverted_index", f"localizador incorrecto: {identity}")
        w = pages[name][i]
        require(w["id"].rsplit("/",1)[-1] == r["id_openalex_respuesta"], f"ID JSON: {identity}")
        require(normalize(w.get("doi") or "") == normalize(r["doi_primario"]), f"DOI JSON: {identity}")
        require(sum(v["id"].rsplit("/",1)[-1] == r["id_openalex_respuesta"] for v in pages[name]) == 1, f"ID no único: {identity}")
        words = {}
        for word, positions in w["abstract_inverted_index"].items():
            for pos in positions:
                require(pos not in words, f"posición duplicada: {identity}")
                words[pos]=word
        abstract=" ".join(words[pos] for pos in sorted(words))
        require(abstract == x["resumen_reconstruido"] and sha(abstract.encode("utf-8")) == r["sha256_resumen_utf8"], f"resumen: {identity}")
    return {"filas":len(rows),"identidades_unicas":len({r["identidad"] for r in rows}),
            "doi_primarios_no_vacios":len(doi),"respuestas_sha256_verificadas":len(pages),
            "resumenes_json_reconstruidos_y_sha256":len(rows),"E1_propuestas":len(E1),
            "P_conservadas":len(rows)-len(E1),"piloto_base":BLOB_PILOTO,
            "E1_identidades":sorted(E1)}

def negative_tests(rows, base, source, ids):
    def duplicate(x): x[-1] = dict(x[0])
    def hashbad(x): x[0]["sha256_resumen_utf8"] = "0"*64
    def ordinalbad(x): x[0]["ordinal_1"] = str(int(x[0]["ordinal_1"])+1)
    def swap_dec(x):
        a=next(r for r in x if r["cohorte"]=="B" and r["propuesta"]=="E1")
        b=next(r for r in x if r["cohorte"]=="B" and r["propuesta"]=="P")
        a["propuesta"],b["propuesta"]=b["propuesta"],a["propuesta"]
    def wrong_id(x): x[0]["id_openalex_respuesta"]="W1"
    results={}
    for name,mutation in [("duplicado",duplicate),("huella_resumen",hashbad),("ordinal",ordinalbad),("intercambio_E1_P",swap_dec),("identidad_JSON",wrong_id)]:
        changed=copy.deepcopy(rows)
        mutation(changed)
        try:
            verify(changed,base,source,ids)
        except ValueError:
            results[name]="rechazado"
        else:
            raise ValueError(f"mutación aceptada: {name}")
    return results

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repo",required=True,type=Path,help="checkout candidato con el piloto aditivo y blobs de evidencia exactos")
    ap.add_argument("--negativos",action="store_true")
    args=ap.parse_args()
    rows=list(csv.DictReader(Path(__file__).with_name("dictamenes-176.csv").open(encoding="utf-8",newline="")))
    base,source,ids=evidence(args.repo)
    result=verify(rows,base,source,ids)
    if args.negativos: result["controles_negativos"]=negative_tests(rows,base,source,ids)
    print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
