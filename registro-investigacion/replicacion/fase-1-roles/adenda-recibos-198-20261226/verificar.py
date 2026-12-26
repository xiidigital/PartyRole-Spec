#!/usr/bin/env python3
from pathlib import Path
import argparse, csv, hashlib, json, re, subprocess
ROOT = Path(__file__).resolve().parent
def fail(message):
    raise ValueError(message)
def need(cond, message):
    if not cond:
        fail(message)
def rows(text):
    return list(csv.DictReader(text.splitlines(keepends=True)))
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def read_git(repo, rev, path):
    return subprocess.check_output(["git","-C",str(repo),"show",f"{rev}:{path}"])
def core(censo):
    need(len(censo)==198 and len({x['id'] for x in censo})==198,"censo 198")
    term=[x for x in censo if x["status"]=="TERMINAL"]
    need(len(term)==178 and len({x["w"] for x in term})==178,"178 terminales W únicos")
    rest=[x for x in censo if x["status"]!="TERMINAL"]
    need(len(rest)==20 and all(x["results"]=="" for x in rest),"20 reservas sin ceros")
    need(sum(bool(x["w"]) for x in rest)==7 and sum(not x["w"] for x in rest)==13,"reservas W exactos")
    old=[x for x in censo if x["base"]=="CORTE122"]
    new=[x for x in censo if x["base"]=="DELTA76" and x["status"]=="TERMINAL"]
    need(len(old)==122 and sum(x["status"]=="TERMINAL" for x in old)==121,"corte previo")
    need(len(new)==57 and sum(int(x["results"]) for x in new)==414 and sum(x["results"]=="0" for x in new)==23,"delta 57/414/23")
    need(sum(x["status"]=="INTENTO_DESCONOCIDO" for x in rest)==1,"intento desconocido")
    return old,new
def verify(repo,censo,summary):
    rev=summary["base"]
    data=read_git(repo,rev,"registro-investigacion/piloto.csv")
    need(blob(data)==summary["piloto_blob"],"blob piloto")
    pilot=[x for x in rows(data.decode("utf-8-sig")) if x["etapa2"]=="I"]
    need({x["id"] for x in pilot}=={x["id"] for x in censo},"cobertura de los I")
    data=read_git(repo,rev,"02-bibliografia/fuentes.csv")
    need(blob(data)==summary["fuentes_blob"],"blob fuentes")
    catalog={x["id"]:x for x in rows(data.decode("utf-8-sig"))}
    aliases={"SRC-S-0262":("W1615678625","SRC-0283"),"SRC-059":("W1972567977","SRC-0286")}
    by_id={x["id"]:x for x in censo}
    for identity,(w,source) in aliases.items():
        x=by_id[identity]
        need(x["status"]=="SIN_RECIBO" and x["w"]==w and x["source"]==source,"alias reserva "+identity)
        note=catalog[source]["notes"]
        need(identity in note and w in note,"alias reserva en catálogo "+identity)
    old,new=core(censo)
    path="registro-investigacion/replicacion/fase-1-roles/adenda-cobertura-citas-122-20261224/matriz-cobertura-122.json"
    old_d={x["pilot_id"]:x for x in json.loads(read_git(repo,rev,path))["filas"]}
    need(set(old_d)=={x["id"] for x in old},"corte122 comparado")
    for x in old:
        v=old_d[x["id"]]["entrada"]
        need((v["W"] or "")==x["w"] and v["estado_edicion"]==x["edition"] and v["path"]==x["path"] and v["blob"]==x["blob"] and (v["estado_W"]=="TERMINAL")== (x["status"]=="TERMINAL"),"ancla previa "+x["id"])
    for x in new:
        raw=read_git(repo,rev,x["path"])
        need(blob(raw)==x["blob"],"blob respuesta "+x["id"])
        p=json.loads(raw)
        if "meta" in p:
            m=p["meta"]
            filters={z["column_id"]:z["value"] for z in m["x_query"]["oqo"]["filter_rows"]}
            need(filters.get("referenced_works")==x["w"] and filters.get("to_publication_date")=="2026-12-12","filtro "+x["id"])
            declared=m["count"]
            need("next_cursor" in m and m["next_cursor"] is None,"terminal "+x["id"])
            ws=[z["id"].rsplit("/",1)[-1] for z in p["results"]]
        else:
            need(p["seed_id"]==x["w"] and p["filter"]=="cites:"+x["w"]+",to_publication_date:2026-12-12" and p["http_status"]==200 and p["has_more"] is False,"recibo propio "+x["id"])
            declared=p["declared_total"]
            need(p["returned_rows"]==declared,"filas "+x["id"])
            ws=[z["citing_openalex_id"] for z in p["results"]]
        need(declared==len(ws)==len(set(ws))==int(x["results"]) and all(re.fullmatch(r"W\d+",w) for w in ws),"resultados "+x["id"])
        if x["id"]!=x["w"]:
            note=catalog[x["source"]]["notes"]
            need(x["id"] in note and x["w"] in note,"alias en catálogo "+x["id"])
    return {"I":198,"terminales_W":178,"pendientes":20,"reservas_con_W_identificado":7,"reservas_sin_W_exacto":13,"alias_reserva_verificados":2,"delta_respuestas_verificadas":57,"delta_pares":414,"delta_ceros_explicitos":23,"cambios_seleccion":0}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--raiz",type=Path)
    args=parser.parse_args()
    censo=rows((ROOT/"censo-recibos-198.csv").read_text())
    summary=json.loads((ROOT/"resumen.json").read_text())
    core(censo)
    for change in ("duplicado","cero_reserva","borrar_W","cambiar_par"):
        copy=[dict(x) for x in censo]
        if change=="duplicado": copy[0]["id"]=copy[1]["id"]
        elif change=="cero_reserva": next(x for x in copy if x["status"]!="TERMINAL")["results"]="0"
        elif change=="borrar_W": next(x for x in copy if x["status"]=="TERMINAL")["w"]=next(x for x in copy[1:] if x["status"]=="TERMINAL")["w"]
        else: next(x for x in copy if x["base"]=="DELTA76" and x["status"]=="TERMINAL")["results"]="392"
        try: core(copy)
        except ValueError: pass
        else: fail("negativo no detectado: "+change)
    print(json.dumps(verify(args.raiz,censo,summary) if args.raiz else {"censo":198,"terminales":178,"reservas":20,"delta":57,"negativos":4,"alcance":"estructura; git pendiente"},ensure_ascii=False,sort_keys=True))
if __name__=="__main__": main()
