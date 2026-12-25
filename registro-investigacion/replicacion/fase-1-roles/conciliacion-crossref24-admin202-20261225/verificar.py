#!/usr/bin/env python3
"""Verifica 24 DOI exactos y delta administrativo sin red ni modificar selección."""
import argparse,csv,hashlib,io,json,re
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/conciliacion-crossref24-admin202-20261225";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def doi(s):return (s or "").lower().removeprefix("https://doi.org/")
def anchored(x):
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"],x["path"];return b
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
assert blob(p)==m["pilot"] and blob(f)==m["fuentes"] and len(rows(p))==627 and len(rows(f))==240
oldreg=anchored(m["prior_registry"]);newreg=(d/"cierres-administrativos-202.csv").read_bytes();assert newreg.startswith(oldreg)
pre=rows(oldreg);post=rows(newreg);assert len(pre)==179 and len(post)==len({x["identidad"] for x in post})==202 and post[:179]==pre
oldbal={x["identidad"]:x for x in rows(anchored(m["prior_balance"]))};newbal={x["identidad"]:x for x in rows((d/"saldo-historico-1752.csv").read_bytes())}
assert len(oldbal)==len(newbal)==1752 and set(oldbal)==set(newbal)
inv={x["identidad"]:x for x in rows(anchored(m["inventory"]))}
raws={Path(x["path"]).name:json.loads(anchored(x)) for x in m["raw_anchors"]};assert len(raws)==13
recs=json.loads((d/"recibos-crossref-24.json").read_text());assert len(recs)==len({x["id"] for x in recs})==24
meta={x["id"]:x for x in recs};gs=m["gestiones"];assert len(gs)==len({x["id"] for x in gs})==24
assert len([x for x in recs if x["abstract_present"]])==2
admin=set();pid={x["id"] for x in rows(p)}
for g in gs:
    k=g["id"];z=inv[k];cr=meta[k];oa=raws[g["file"]]["results"][g["idx"]]
    assert k not in pid and oldbal[k]["categoria_documental"]=="NO_ASIGNABLE" and g["scientific"]=="P"
    assert doi(z["doi"])==doi(g["doi"])==doi(cr["doi"])==doi(oa["doi"]) and oa["id"]=="https://openalex.org/"+g["w"]
    assert not oa.get("abstract_inverted_index") and cr["http"]==200 and cr["status"]=="DOI_EXACTO"
    assert cr["url"].startswith("https://api.crossref.org/works/") and "api_key" not in cr["url"] and "mailto" not in cr["url"]
    assert re.fullmatch("[a-f0-9]{64}",cr["raw_sha256"])
    assert g["metadata_raw_sha256"]==cr["raw_sha256"] and g["abstract_present"]==cr["abstract_present"]
    if cr["abstract_present"]:assert re.fullmatch("[a-f0-9]{64}",cr["abstract_sha256"]) and g["abstract_sha256"]==cr["abstract_sha256"]
    else:assert cr["abstract_sha256"] is None
    if g["admin_closed"]:assert g["landing_result"]!="RESULTADO_NO_ACREDITADO";admin.add(k)
    else:assert k=="W2749216932" and g["landing_result"]=="RESULTADO_NO_ACREDITADO"
assert len(admin)==23
assert {x["identidad"] for x in post[179:]}==admin
assert all(x["estado_cientifico"]=="P" and x["motivo"] and x["evidencia"] for x in post[179:])
for k,x in oldbal.items():
    y=newbal[k];expected=dict(x)
    if k in admin:expected["categoria_documental"]="ADMIN"
    assert expected==y
assert Counter(x["categoria_documental"] for x in newbal.values())==Counter(m["balance"])
csv_g=rows((d/"gestiones-24.csv").read_bytes());assert len(csv_g)==24 and {x["identidad"] for x in csv_g}==set(meta)
assert {x["identidad"] for x in csv_g if x["cierre_admin"]=="SI"}==admin
assert m["historia"]["definitivas"]+m["historia"]["pendientes"]==2346
print("OK: 24 DOI/13 raw exactos; 2 resúmenes; 23 gestiones cerradas/1 resultado no acreditado; ADMIN 202; saldo científico intacto")
