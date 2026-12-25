#!/usr/bin/env python3
"""Cotejo sin red de I histórica, frontera externa, admin y raw privado opcional."""
import argparse,csv,hashlib,io,json,zipfile
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));a.add_argument("--raw-privado",type=Path);args=a.parse_args();r=args.raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/bfo-historica-frontera12b-admin206-20261225";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def doi(s):return (s or "").lower().removeprefix("https://doi.org/")
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def anchor(x):
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"],x["path"];return b
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
oldp=b"".join(p.splitlines(keepends=True)[:-6]);oldf=b"".join(f.splitlines(keepends=True)[:-1]);assert blob(oldp)==m["oldPilot"] and blob(oldf)==m["oldSources"]
pr=rows(p);fr=rows(f);assert (len(pr),len(fr))==(641,241)
assert Counter(z["etapa2"] or z["etapa1"] for z in pr)==Counter({"I":146,"E1":466,"E2":13,"D":3,"A":13})
assert len({z["id"] for z in pr})==641 and len({z["id"] for z in fr})==241
inv=rows(anchor(m["anchors"]["inventory"]));byid={z["identidad"]:z for z in inv};wi={z["id_openalex"] for z in inv if z["id_openalex"]};di={doi(z["doi"]) for z in inv if z["doi"]}
rawdir=r/"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw"
x=m["selected"];g=m["admin"]["gestion"]
for k in (x,g):
    z=byid[k["id"]];assert z["id_openalex"]==k["id"] and doi(z["doi"])==doi(k["doi"])
    b=(rawdir/k["raw"]).read_bytes();assert blob(b)==k.get("rawBlob",k.get("blob"));y=json.loads(b)["results"][k["idx"]];assert y["id"].rsplit("/",1)[-1]==k["id"] and doi(y.get("doi"))==doi(k["doi"])
assert pr[-6]["id"]==x["id"]=="W7239627625" and pr[-6]["etapa2"]=="I" and fr[-1]["id"]==x["src"]=="SRC-0256"
b=(r/x["file"]).read_bytes();assert len(b)==x["bytes"] and sha(b)==x["sha256"] and blob(b)==x["blob"] and x["license"].startswith("PDF editorial exacto")
front=m["frontier"];assert len(front)==12 and Counter(y["status"] for y in front)==Counter({"E1":5,"P":7})
meta=m["metadata"];assert meta["http"]==200 and meta["set_exact"] is True and meta["returned"]==meta["declared_total"]==meta["expected"]==12
assert len([y for y in meta["records"] if y["abstract_present"]])==11 and sum(y["substantive"] for y in front)==10
for y,z in zip(front,meta["records"]):
    for k in ("w","doi","ordinal0","abstract_present","abstract_index_sha256"):assert y[k]==z[k]
    assert y["historical"] is False and y["exact_doi"] and y["w"] not in wi and (not y["doi"] or doi(y["doi"]) not in di)
    if y["status"]=="E1":assert y["substantive"] and y["analysis"]
if args.raw_privado:
    z=args.raw_privado
    if z.suffix.lower()==".zip":
        b=z.read_bytes();assert len(b)==meta["archive"]["bytes"] and sha(b)==meta["archive"]["sha256"]
        with zipfile.ZipFile(z) as zz:raw=zz.read(meta["archive"]["member"])
    else:raw=z.read_bytes()
    assert len(raw)==meta["bytes"] and sha(raw)==meta["raw_sha256"]
    arr=json.loads(raw)["results"];assert len(arr)==12
    for z in front:
        y=arr[z["ordinal0"]];assert y["id"].rsplit("/",1)[-1]==z["w"] and doi(y["doi"])==doi(z["doi"])
        a=y.get("abstract_inverted_index");assert bool(a)==z["abstract_present"]
        if a:assert sha(json.dumps(a,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode())==z["abstract_index_sha256"]
for y,z in zip(pr[-5:],[z for z in front if z["status"]=="E1"]):assert y["id"]==z["w"] and y["etapa1"]=="E1" and not y["etapa2"]
priorq={z["w"]:z for z in rows(anchor(m["anchors"]["prior_frontier"]))};newq={z["w"]:z for z in rows((d/"frontera-61-actualizada.csv").read_bytes())}
assert len(priorq)==len(newq)==61 and set(priorq)==set(newq) and Counter(z["estado_cientifico"] for z in newq.values())==Counter({"E1":13,"P":48})
fm={z["w"]:z for z in front}
for w,z in priorq.items():
    y=newq[w]
    for k in ("w","doi","seed","origen"):assert y[k]==z[k]
    if w not in fm:assert y==z
    else:assert y["estado_cientifico"]==fm[w]["status"] and y["motivo"]==fm[w]["analysis"]
assert sum(y["estado_documental"]=="GESTION_TERMINAL_SIN_TEXTO_O_EDICION" for y in newq.values())==11
oldreg=anchor(m["anchors"]["prior_registry"]);newreg=(d/"cierres-administrativos-206.csv").read_bytes();assert newreg.startswith(oldreg)
a=rows(oldreg);b=rows(newreg);assert len(a)==205 and len(b)==len({z["identidad"] for z in b})==206 and b[:205]==a and b[-1]["identidad"]==g["id"] and b[-1]["estado_cientifico"]=="P"
oldb={z["identidad"]:z for z in rows(anchor(m["anchors"]["prior_balance"]))};newb={z["identidad"]:z for z in rows((d/"saldo-historico-1751.csv").read_bytes())}
assert len(oldb)==1752 and len(newb)==1751 and set(newb)==set(oldb)-{x["id"]}
assert oldb[x["id"]]["categoria_documental"]==oldb[g["id"]]["categoria_documental"]=="MATRIZ"
for k,y in newb.items():
    expected=dict(oldb[k])
    if k==g["id"]:expected["categoria_documental"]="ADMIN"
    assert y==expected
assert Counter(y["categoria_documental"] for y in newb.values())==Counter(m["balance"])
assert m["history"]["after"]+m["history"]["pendientes"]==2346
print("OK: 1 I histórica/5 E1 externas, 7 P; ADMIN206, 1751 históricas pendientes; 641/241 filas")
