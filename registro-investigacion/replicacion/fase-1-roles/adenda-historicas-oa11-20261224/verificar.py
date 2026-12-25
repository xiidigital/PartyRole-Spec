"""Verifica la adenda sin red ni escritura de sus entradas."""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path

def check(condition, desc):
    if not condition:
        raise ValueError(desc)

def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def verify(base, candidate):
    path = Path("registro-investigacion/replicacion/fase-1-roles/adenda-historicas-oa11-20261224")
    doc = candidate / path
    matrix = json.loads((doc / "matriz-11.json").read_text(encoding="utf-8"))
    records = matrix["registros"]
    extra = json.loads((doc / "matriz-40.json").read_text(encoding="utf-8"))
    rr = extra["registros"]
    check(matrix["base"] == extra["base_adenda"] == "439471fc7d18948c01f004eefa222f3550482d67", "base exacta")
    check(len(rr) == 40 and len({r["w"] for r in rr}) == 40 and not ({r["w"] for r in rr} & {r["w"] for r in records}), "disyunción y 40 únicas")
    check(len({r["identidad"] for r in rr+records}) == 51 and len({r["doi"].lower() for r in rr+records if r["doi"]}) == sum(bool(r["doi"]) for r in rr+records), "disyunción DOI/identidad")
    check(extra["conteos"] == {"grupo":661,"titulos_preseleccion":661,"resumenes_integros_revisados":40,"E1_ratificada":1,"P_revisadas":39,"P_no_releidas":621,"nueva_fuente":0,"nueva_I":0}, "alcance 40 de 661")
    check({r["w"] for r in rr if r["resultado_revision"]=="E1_RATIFICADA_PROPUESTA_ADENDA"} == {"W4389238056"} and sum(r["resultado_revision"]=="P_CONSERVADA" for r in rr)==39, "segunda E1 única")
    check(next(r for r in rr if r["w"]=="W4410159612")["resultado_revision"]=="P_CONSERVADA", "W4410159612 P")
    for rel,h in {"README.md":"2f76ee102f600bef8c6683a1c8283e04ffe038a7","STATUS.md":"c65086ef7bcaf4ee83f816a7668da10d81f57087","incidencias/indice.md":"976baf93e17299ff6255a800b93887916113fb91","registro-investigacion/bitacora-sesiones.md":"fd3c1cf8ab3ec362251d27317bc1a18b951b4a0e","registro-investigacion/replicacion/fase-1-roles/README.md":"f96e5b930379eeffd83b65b6dec2785212d4d606"}.items():
        check(blob(base/rel)==h and (candidate/rel).read_bytes().startswith((base/rel).read_bytes()), "prefijo seguimiento "+rel)
    check([r["posicion"] for r in records] == list(range(1, 12)), "posiciones")
    check(all(len({r[k].lower() for r in records}) == 11 for k in ("w", "doi", "identidad")), "unicidad")
    check(collections.Counter(r["http"] for r in records) == {403: 3, 503: 5, 200: 3}, "HTTP")
    check(collections.Counter(r["gestion"] for r in records) == {"INTENTO_TEXTUAL_TERMINADO_HTTP403": 3, "INTENTO_TEXTUAL_TERMINADO_HTTP503": 5, "FICHA_EXACTA_SIN_INTENTO_TEXTUAL": 1, "TEXTO_RECUPERADO": 2}, "gestiones")
    check(sum(r["mime"] is not None and r["mime"].startswith("text/html") and r["http"] != 200 for r in records) == 6, "MIME medidos")
    check({r["w"] for r in records if r["propuesta"] == "E1"} == {"W4411095839"}, "única E1")
    check(sum(r["propuesta"] == "P" for r in records) == 10, "diez P")
    check({r["w"] for r in records if r["licencia"] == "CC BY 4.0 explícita"} == {"W4309569911", "W4411095839", "W4285794235"}, "licencias manifestaciones")
    check({r["w"] for r in records if r["sha256_pdf"]} == {"W4309569911", "W4411095839"}, "PDF exactos")
    inventory = base / "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv"
    check(blob(inventory) == matrix["anclas"]["inventario"]["blob"], "ancla inventario")
    inv = rows(inventory)
    check(len(inv) == 1969, "inventario")
    for r in records:
        check(r["estado_previo"] == "P", "previo")
        mp = base / r["matriz"]
        check(blob(mp) == r["blob_matriz"], "blob matriz precedente")
        match = [x for x in rows(mp) if x["id_openalex_respuesta"] == r["w"]]
        check(len(match) == 1, "identidad matriz")
        x = match[0]
        check(x["identidad"] == r["identidad"] and x["doi_primario"].lower() == r["doi"].lower() and int(x["ordinal_registro_csv_mas_cabecera"]) == r["ordinal_matriz"] and x["archivo_json"] == r["raw_previo"] and int(x["indice_resultado_0"]) == r["ordinal_resultado_0"] and x["sha256_respuesta"] == r["sha256_raw_previo"] and x["propuesta"] == x["decision_previa"] == "P", "localizadores")
        matched = [x for x in inv if x["id_openalex"] == r["w"] or x["identidad"] == r["identidad"] or x["doi"].lower() == r["doi"].lower()]
        check(len(matched) == 1 and matched[0]["decision_actual"] == "P" and matched[0]["fuente_fila"] == r["antecedente"], "histórico exacto")
    for r in rr:
        check(r["decision_previa"]=="P", "previo lectura focalizada")
        mp=base/r["matriz_previa"]
        check(blob(mp)==r["blob_matriz"], "blob matriz focalizada")
        matches=[x for x in rows(mp) if r["w"] in {x.get("id_openalex_respuesta"),x.get("id_openalex"),x.get("id")} or r["identidad"] in {x.get("identidad"),x.get("id")}]
        check(len(matches)==1, "identidad focalizada")
        x=matches[0]
        check(x.get("sha256_resumen_utf8",x.get("sha256_resumen"))==r["sha256_resumen"] and x.get("propuesta",x.get("estado_propuesto")) in {"P","P_CONSERVADA"}, "resumen anterior focalizado")
        if x.get("sha256_respuesta"): check(x["sha256_respuesta"]==r["sha256_respuesta"], "huella de respuesta focalizada")
        found=[x for x in inv if x["identidad"]==r["identidad"] or x["id_openalex"]==r["w"] or (r["doi"] and x["doi"].lower()==r["doi"].lower())]
        check(len(found)==1 and found[0]["decision_actual"]=="P", "P focalizada histórica")
    pilot = base / "registro-investigacion/piloto.csv"
    newpilot = candidate / "registro-investigacion/piloto.csv"
    sources = base / "02-bibliografia/fuentes.csv"
    check(blob(pilot) == matrix["anclas"]["piloto"]["blob"], "ancla piloto")
    check(blob(sources) == matrix["anclas"]["fuentes"]["blob"], "ancla fuentes")
    check(not (candidate / "02-bibliografia/fuentes.csv").exists() or (candidate / "02-bibliografia/fuentes.csv").read_bytes() == sources.read_bytes(), "fuentes intactas")
    old, new = rows(pilot), rows(newpilot)
    check(len(old) == 572 and len(new) == 574 and newpilot.read_bytes().startswith(pilot.read_bytes()), "prefijo exacto")
    check(len(rows(sources)) == 217, "fuentes 217")
    check(not any(any(x["id"].lower() in {r["w"].lower(), r["identidad"].lower(), r["doi"].lower()} for r in records+rr) for x in old), "sin duplicar histórico")
    check(new[-2]["id"] == "W4411095839" and new[-2]["etapa1"] == "P" and new[-2]["etapa2"] == "E1" and "p.172" in new[-2]["motivo_etapa2"], "fila etapa 2")
    check(new[-1]["id"]=="W4389238056" and new[-1]["etapa1"]=="E1" and not new[-1]["etapa2"] and "1298" in new[-1]["motivo"], "fila etapa 1")
    check(len({x["id"] for x in new[-2:]})==2 and not any(x["id"] in {y["id"] for y in old} for x in new[-2:]),"doble fila")
    check(not any(r["doi"] and r["doi"].lower()==x["doi"].lower() for r in records+rr for x in rows(sources)), "DOI no duplicado en fuentes")
    cats = collections.Counter(x["etapa2"] or x["etapa1"] for x in new)
    check(dict(cats) == {"I":122,"E1":423,"E2":13,"D":3,"A":13}, "categorías exactas")
    check(matrix["balance"]["proyeccion_definitivas_globales"] == sum(cats[k] for k in ("I","E1","E2","D")) == 561 and matrix["balance"]["universo_historico"] == 2346 and matrix["balance"]["proyeccion_historicas"] == 557 and matrix["balance"]["proyeccion_pendientes_historicas"] == 1789 and 557+1789 == 2346, "saldo histórico")
    for key in ("evidencia-W4309569911.md","evidencia-W4411095839.md"):
        text = (doc/key).read_text(encoding="utf-8")
        check(not any(s in text for s in ("/workspace/", "@", "ORCID")) and "CC BY 4.0" in text, "derivado seguro")
    check(not any(x.suffix.lower() == ".pdf" for x in doc.rglob("*")), "sin originales")
    return {"estado":"PASS","gestiones":11,"http403":3,"http503":5,"pdf":2,"ficha":1,"E1_proyectada":2,"P":10,"piloto_filas":len(new),"categorias":dict(sorted(cats.items())),"prefijo_identico":True,"fuentes_intactas":217,"historico":{"universo":2346,"definitivas_proyectadas":557,"pendientes_proyectadas":1789},"matrices_exactas":4,"inventario_coincidencias":51,"lectura_focalizada":40,"P_focalizada":39,"no_releidos":621,"matrices_focalizadas":14,"seguimientos_prefijo_identico":5}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", type=Path, required=True)
    parser.add_argument("--candidato", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(verify(args.base,args.candidato),ensure_ascii=False,sort_keys=True,indent=2))
