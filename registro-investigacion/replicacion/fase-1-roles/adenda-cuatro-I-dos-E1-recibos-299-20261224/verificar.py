#!/usr/bin/env python3
"""Verificación sin red de prefijos, adjudicaciones, gestiones y recibos."""
import argparse,csv,hashlib,io,json
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/adenda-cuatro-I-dos-E1-recibos-299-20261224";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def doi(s):return (s or "").strip().lower().removeprefix("https://doi.org/")
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
oldp=b"".join(p.splitlines(keepends=True)[:-6]);oldf=b"".join(f.splitlines(keepends=True)[:-4]);assert blob(oldp)==m["oldPilot"] and blob(oldf)==m["oldSources"]
pr=rows(p);fr=rows(f);assert (len(pr),len(fr))==(626,239)
assert Counter(x["etapa2"] or x["etapa1"] for x in pr)==Counter({"I":144,"E1":453,"E2":13,"D":3,"A":13})
assert len({x["id"] for x in pr})==len(pr) and len({x["id"] for x in fr})==len(fr)
selected=m["selected"];excluded=m["excluded"];assert len(selected)==4 and len(excluded)==2 and m["historical"]["total"]-m["historical"]["after"]==1753
root=r/"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw"
for x in selected+excluded:
    path=(root/x["raw"]) if "/" not in x["raw"] else r/x["raw"]
    b=path.read_bytes();assert blob(b)==x["rawBlob"];raw=json.loads(b)["results"][x["idx"]]
    assert raw["id"].rsplit("/",1)[-1]==x.get("w",x["id"]) and doi(raw.get("doi"))==x["doi"].lower()
    if "file" in x:
        b=(r/x["file"]).read_bytes();assert len(b)==x["bytes"] and hashlib.sha256(b).hexdigest()==x["sha256"] and blob(b)==x["blob"]
for row,source,x in zip(pr[-6:-2],fr[-4:],selected):
    assert row["id"]==x["id"] and row["etapa2"]=="I" and source["id"]==x["src"] and doi(source["doi"])==x["doi"].lower()
    assert (r/"02-bibliografia"/(x["src"]+".md")).is_file()
for row,x in zip(pr[-2:],excluded):
    assert row["id"]==x["id"]
    if x["stage"]==1:assert row["etapa1"]=="E1" and not row["etapa2"]
    else:assert row["etapa1"]=="P" and row["etapa2"]=="E1" and bool(row["motivo_etapa2"])
anchors=[oldp.decode(),oldf.decode()]
for x in m["anchors"]:
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"];anchors.append(b.decode())
inv={x["identidad"]:x for x in rows((r/m["anchors"][0]["path"]).read_bytes())};gs=m["gestiones"]
assert len(gs)==len({x["id"] for x in gs})==83 and Counter(x["status"] for x in gs)==Counter({"I":7,"E1":2,"P":74})
for g in gs:
    z=inv[g["id"]];assert doi(z["doi"])==doi(g["doi"])
    if z["id_openalex"]:assert z["id_openalex"]==g["w"]
    if g["status"]=="P":assert g["id"] not in {x["id"] for x in pr}
expected={"W7233544000":("SRC-0243",0,18),"W2256641276":("SRC-0245",4,36),"W7239825939":("SRC-0246",0,55),"W2261790196":("SRC-0247",18,74),"W2397171753":("SRC-0248",7,268),"W2398186315":("SRC-0249",0,24),"W3129065358":("SRC-0250",3,60)}
refs=[];pairs={}
for w,(src,n,outn) in expected.items():
    meta=json.loads((d/f"{w}-metadata.json").read_text());q=json.loads((d/f"{w}-p1.json").read_text())
    assert meta["http_status"]==q["http_status"]==200 and meta["seed_id"]==q["seed_id"]==w and meta["pilot_id"]==q["pilot_id"]==src
    assert meta["metadata"]["id"]=="https://openalex.org/"+w and q["filter"]==f"cites:{w},to_publication_date:2026-12-12"
    assert q["auth"]=="sin credenciales" and q["page"]==1 and q["has_more"] is False and q["declared_total"]==q["returned_rows"]==len(q["results"])==n
    stored=q.pop("sanitized_page_sha256");assert stored==hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    assert all("api_key" not in v and "mailto" not in v for v in (meta["request_url_without_credentials"],q["request_url_without_credentials"]))
    o=meta["metadata"]["referenced_works"];assert len(o)==len(set(o))==meta["metadata"]["referenced_works_count"]==outn;refs.extend(o)
    for i,x in enumerate(q["results"],1):pairs[(w,i)]=(x["citing_openalex_id"],doi(x.get("doi")))
assert len(pairs)==len(set(x[0] for x in pairs.values()))==32 and len(refs)==535 and len(set(refs))==529
cross=rows((d/"cruce-32.csv").read_bytes());assert len(cross)==32
labels=["piloto","fuentes","inventario1969","frontera55","cruce66","cruce4"];matches=0
for x in cross:
    w=x["seed"];i=int(x["ordinal1"]);citing,di=pairs[(w,i)];assert (x["citing_w"],doi(x["doi"]))==(citing,di)
    found={label for label,a in zip(labels,anchors) if citing in a or (di and di in a.lower())}
    assert set(filter(None,x["anclas_coincidentes"].split(";")))==found
    if found:assert found=={"inventario1969"} and x["estado"]=="COINCIDENCIA_EXACTA_HISTORICA";matches+=1
    else:assert x["estado"]=="SIN_COINCIDENCIA_EXACTA_EN_ANCLAS"
assert matches==3 and m["receipts"]["after_terminal"]==139 and m["receipts"]["inclusions_after"]==144
print("OK: 6 decisiones, 4 fuentes, 74 P preservadas; 626/239 filas; PDFs CC BY exactos, 7 recibos y cruce 32; 1753 pendientes")
