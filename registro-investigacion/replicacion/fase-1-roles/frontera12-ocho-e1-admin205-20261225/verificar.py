#!/usr/bin/env python3
"""Verifica frontera y delta administrativo; captura privada opcional, sin red."""
import argparse,csv,hashlib,io,json,zipfile,re
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));a.add_argument("--raw-privado",type=Path);args=a.parse_args();r=args.raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/frontera12-ocho-e1-admin205-20261225";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def doi(s):return (s or "").lower().removeprefix("https://doi.org/")
def anchor(x):
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"],x["path"];return b
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
oldp=b"".join(p.splitlines(keepends=True)[:-8]);assert blob(oldp)==m["oldPilot"] and blob(f)==m["fuentes"]
pr=rows(p);assert len(pr)==635 and len(rows(f))==240
assert Counter(z["etapa2"] or z["etapa1"] for z in pr)==Counter({"I":145,"E1":461,"E2":13,"D":3,"A":13})
inv=rows(anchor(m["anchors"]["inventory"]));byid={z["identidad"]:z for z in inv};wi={z["id_openalex"] for z in inv if z["id_openalex"]};di={doi(z["doi"]) for z in inv if z["doi"]}
assert len({z["id"] for z in pr})==635
fr=m["frontier"];assert len(fr)==12 and Counter(x["status"] for x in fr)==Counter({"E1":8,"P":4})
meta=m["metadata"];assert meta["http"]==200 and meta["set_exact"] is True and meta["returned"]==meta["declared_total"]==meta["expected"]==12
assert len([x for x in meta["records"] if x["abstract_present"]])==11
for x,y in zip(fr,meta["records"]):
    for k in ("w","doi","ordinal0","abstract_present","abstract_index_sha256"):assert x[k]==y[k]
    assert x["historical"] is False and x["w"] not in wi and doi(x["doi"]) not in di and x["exact_doi"]
    if x["status"]=="E1":assert x["abstract_present"] and x["analysis"]
for x in fr:
    if "custody" in x:
        c=x["custody"]; b=(r/c["file"]).read_bytes();assert len(b)==c["bytes"] and sha(b)==c["sha256"] and blob(b)==c["blob"]
        assert c["license"].startswith("CC BY 4.0") and x["status"]=="P"
assert {x["w"] for x in fr if "custody" in x}=={"W4415823877"}
if args.raw_privado:
    z=args.raw_privado
    if z.suffix.lower()==".zip":
        b=z.read_bytes();assert len(b)==meta["archive"]["bytes"] and sha(b)==meta["archive"]["sha256"]
        with zipfile.ZipFile(z) as zz:raw=zz.read(meta["archive"]["member"])
    else:raw=z.read_bytes()
    assert len(raw)==meta["bytes"] and sha(raw)==meta["raw_sha256"]
    arr=json.loads(raw)["results"];assert len(arr)==12
    for x in fr:
        y=arr[x["ordinal0"]];assert y["id"].rsplit("/",1)[-1]==x["w"] and doi(y["doi"])==doi(x["doi"])
        a=y.get("abstract_inverted_index");assert bool(a)==x["abstract_present"]
        if a:assert sha(json.dumps(a,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode())==x["abstract_index_sha256"]
for z,x in zip(pr[-8:],[x for x in fr if x["status"]=="E1"]):assert z["id"]==x["w"] and z["etapa1"]=="E1" and not z["etapa2"]
priorq={z["w"]:z for z in rows(anchor(m["anchors"]["prior_frontier"]))}
newq={z["w"]:z for z in rows((d/"frontera-61-actualizada.csv").read_bytes())}
assert len(priorq)==len(newq)==61 and set(priorq)==set(newq) and Counter(z["estado_cientifico"] for z in newq.values())==Counter({"P":53,"E1":8})
frmap={x["w"]:x for x in fr}
for w,z in priorq.items():
    y=newq[w]
    for k in ("w","doi","seed","origen"):assert y[k]==z[k]
    if w not in frmap:assert y==z
    else:assert y["estado_cientifico"]==frmap[w]["status"] and y["motivo"]==frmap[w]["analysis"]
oldreg=anchor(m["anchors"]["prior_registry"]);newreg=(d/"cierres-administrativos-205.csv").read_bytes();assert newreg.startswith(oldreg)
pre=rows(oldreg);post=rows(newreg);assert len(pre)==203 and len(post)==len({z["identidad"] for z in post})==205 and post[:203]==pre
closed=m["admin"]["gestiones"];ids={x["id"] for x in closed};assert len(ids)==2 and {x["identidad"] for x in post[203:]}==ids
rawdir=r/"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw"
for x in closed:
    z=byid[x["id"]];assert z["id_openalex"]==x["w"] and doi(z["doi"])==doi(x["doi"])
    b=(rawdir/x["raw"]).read_bytes();assert blob(b)==x["blob"];y=json.loads(b)["results"][x["idx"]];assert y["id"].rsplit("/",1)[-1]==x["w"] and doi(y.get("doi"))==doi(x["doi"])
oldb={z["identidad"]:z for z in rows(anchor(m["anchors"]["prior_balance"]))};newb={z["identidad"]:z for z in rows((d/"saldo-historico-1752.csv").read_bytes())}
assert len(oldb)==len(newb)==1752 and set(oldb)==set(newb)
for k,z in oldb.items():
    e=dict(z)
    if k in ids:assert z["categoria_documental"]=="MATRIZ";e["categoria_documental"]="ADMIN"
    assert newb[k]==e
assert Counter(z["categoria_documental"] for z in newb.values())==Counter(m["balance"])
assert m["history"]["definitivas"]+m["history"]["pendientes"]==2346
print("OK: 8 E1 externas/4 P de frontera; dos gestiones históricas ADMIN205; 635/240 filas, saldo 1752 intacto")
