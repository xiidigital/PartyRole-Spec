#!/usr/bin/env python3
"""Comprueba DataCite, delta administrativo y distinción D histórica/protocolaria."""
import argparse,csv,hashlib,io,json,re
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/datacite-cam-y-d41-20261225";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def doi(s):return (s or "").lower().removeprefix("https://doi.org/")
def anchored(x):
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"];return b
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
assert blob(p)==m["pilot"] and blob(f)==m["fuentes"] and len(rows(p))==627 and len(rows(f))==240
pid={x["id"] for x in rows(p)};inv={x["identidad"]:x for x in rows(anchored(m["inventory"]))}
x=m["doi_receipt"];rec=json.loads((d/"recibo-datacite.json").read_text());assert rec["http"]==200 and rec["exact"] is True and doi(rec["doi"])==doi(x["doi"])=="10.17863/cam.101505"
assert rec["description_types"]==["Abstract"] and re.fullmatch("[a-f0-9]{64}",rec["abstract_sha256"]) and re.fullmatch("[a-f0-9]{64}",rec["raw_sha256"])
assert "All rights reserved" in {v["rights"] for v in rec["rightsList"]} and "open.access" in {v["rights"] for v in rec["rightsList"]}
raw=(r/x["raw"]).read_bytes();assert blob(raw)==x["rawBlob"];oa=json.loads(raw)["results"][x["idx"]]
assert oa["id"]=="https://openalex.org/"+x["id"] and doi(oa["doi"])==x["doi"] and not oa.get("abstract_inverted_index")
assert x["id"] not in pid and x["scientific"]=="P" and x["admin_closed"]
oldreg=anchored(m["prior_registry"]);newreg=(d/"cierres-administrativos-203.csv").read_bytes();assert newreg.startswith(oldreg)
pre=rows(oldreg);post=rows(newreg);assert len(pre)==202 and len(post)==len({z["identidad"] for z in post})==203 and post[:202]==pre and post[-1]["identidad"]==x["id"] and post[-1]["estado_cientifico"]=="P"
oldbal={z["identidad"]:z for z in rows(anchored(m["prior_balance"]))};newbal={z["identidad"]:z for z in rows((d/"saldo-historico-1752.csv").read_bytes())}
assert len(oldbal)==len(newbal)==1752 and set(oldbal)==set(newbal)
assert oldbal[x["id"]]["categoria_documental"]=="NO_ASIGNABLE"
for k,z in oldbal.items():
    expected=dict(z)
    if k==x["id"]:expected["categoria_documental"]="ADMIN"
    assert expected==newbal[k]
assert Counter(z["categoria_documental"] for z in newbal.values())==Counter(m["balance"])
con={z["grupo"]:z for z in rows(anchored(m["consolidado"]))};original={k for k,z in inv.items() if z["categoria"]=="D_PRESERVADO_NO_CONSULTAR"}
ds=rows((d/"conciliacion-D41.csv").read_bytes());assert len(ds)==len({z["identidad"] for z in ds})==41 and {z["identidad"] for z in ds}==original
assert Counter(z["estado_adjudicacion"] for z in ds)==Counter({"D_conservada":37,"retener_a_D":4})
for z in ds:
    k=z["identidad"];c=con[k];assert z["estado_base"]==c["estado_base"]=="D_INSUFICIENCIA_PENDIENTE"
    assert z["decision_final_historica"]==c["decision_final"]=="D" and z["estado_adjudicacion"]==c["estado_adjudicacion"]
    assert z["coincidencia_piloto_id"]==c["coincidencia_piloto_id"]=="no" and z["coincidencia_piloto_doi"]==c["coincidencia_piloto_doi"]=="no"
    assert not z["duplicado_de"] and k not in pid and newbal[k]["categoria_documental"]=="OTRAS"
    assert not z["w"] or z["w"] not in p.decode()+f.decode()
    assert not z["doi"] or doi(z["doi"]) not in (p.decode()+f.decode()).lower()
assert {z["identidad"] for z in ds if z["estado_adjudicacion"]=="retener_a_D"}=={"SRC-041","SRC-S-0283","SRC-S-0344","SRC-S-1051"}
print("OK: DataCite DOI exacto/resumen; ADMIN203; D41 insuficiencia histórica, cero duplicados formalizables; saldo 1752 intacto")
