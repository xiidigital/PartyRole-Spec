#!/usr/bin/env python3
"""Verifica prefijos, selección histórica, recibos y trazabilidad de identidad, sin red."""
import argparse,csv,hashlib,json
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/adenda-siete-I-y-recibos-298-20261224";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def rows(b):return list(csv.DictReader(b.decode("utf-8").splitlines()))
def doi(s):return (s or "").strip().lower().removeprefix("https://doi.org/")
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
oldp=b"".join(p.splitlines(keepends=True)[:-7]);oldf=b"".join(f.splitlines(keepends=True)[:-7]);assert blob(oldp)==m["oldPilot"] and blob(oldf)==m["oldSources"]
pr=rows(p);fr=rows(f);assert len(pr)==620 and len(fr)==235
assert Counter(x["etapa2"] or x["etapa1"] for x in pr)==Counter({"I":140,"E1":451,"E2":13,"D":3,"A":13})
assert len({x["id"] for x in pr})==len(pr) and len({x["id"] for x in fr})==len(fr)
assert len(m["selected"])==7 and len(m["pending"])==12 and m["history"]["total"]-m["history"]["after"]==1759
raw=r/"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw"
for x in m["selected"]+m["pending"]:
    b=(raw/x["raw"]).read_bytes(); assert blob(b)==(x.get("rawBlob") or x.get("raw_blob"))
    row=json.loads(b)["results"][x.get("idx",x.get("ordinal0"))];assert doi(row["doi"])==x["doi"].lower() and row["id"].rsplit("/",1)[-1]==x.get("w",x["id"])
for row,frow,x in zip(pr[-7:],fr[-7:],m["selected"]):
    assert row["id"]==x["id"] and row["etapa2"]=="I" and frow["id"]==x["src"] and doi(frow["doi"])==x["doi"].lower()
    assert (r/"02-bibliografia"/(x["src"]+".md")).is_file()
    if "file" in x:
        b=(r/x["file"]).read_bytes();assert len(b)==x["bytes"] and hashlib.sha256(b).hexdigest()==x["sha256"] and blob(b)==x["blob"]
        if "excerpt" in x:
            assert x["excerpt"]["printed_pages"]==[68,82,86,87,102,107,108,109] and x["excerpt"]["license_pages"]==[68,82,102]
    else:assert not list((r/"ref/pub").glob(x["src"]+"*"))
assert all(x["id"] not in {y["id"] for y in pr} and x["status"]=="P" for x in m["pending"])
expected={"W2114270507":("SRC-0238",4,23),"W7239505276":("SRC-0239",0,35),"W7239515272":("SRC-0240",0,36),"W7239705695":("SRC-0241",0,12)}
refs=[];pairs=[]
for w,(src,n,outn) in expected.items():
    meta=json.loads((d/f"{w}-metadata.json").read_text());q=json.loads((d/f"{w}-p1.json").read_text())
    assert meta["http_status"]==q["http_status"]==200 and meta["seed_id"]==q["seed_id"]==w and meta["pilot_id"]==q["pilot_id"]==src
    assert meta["metadata"]["id"]=="https://openalex.org/"+w and q["filter"]==f"cites:{w},to_publication_date:2026-12-12"
    assert q["auth"]=="sin credenciales" and q["page"]==1 and q["has_more"] is False and q["declared_total"]==q["returned_rows"]==len(q["results"])==n
    stored=q.pop("sanitized_page_sha256");assert stored==hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    assert all("api_key" not in v and "mailto" not in v for v in (meta["request_url_without_credentials"],q["request_url_without_credentials"]))
    o=meta["metadata"]["referenced_works"];assert len(o)==len(set(o))==meta["metadata"]["referenced_works_count"]==outn;refs.extend(o)
    pairs.extend((w,i+1,x["citing_openalex_id"],doi(x.get("doi"))) for i,x in enumerate(q["results"]))
assert len(pairs)==len(set(x[2] for x in pairs))==4 and len(refs)==106 and len(set(refs))==103
anchors=[oldp.decode(),oldf.decode()]
for x in m["anchors"]:
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"];anchors.append(b.decode())
cross=rows((d/"cruce-4.csv").read_bytes());assert len(cross)==4
for x,(w,i,citing,di) in zip(cross,pairs):
    assert (x["seed"],int(x["ordinal1"]),x["citing_w"],doi(x["doi"]))==(w,i,citing,di)
    assert all(citing not in a and (not di or di not in a.lower()) for a in anchors)
    assert x["estado"]=="SIN_COINCIDENCIA_EXACTA_EN_ANCLAS"
assert len(m["reserved_sources"])==2 and all(y["src"] not in {x["id"] for x in fr} and not (r/"02-bibliografia"/(y["src"]+".md")).exists() for y in m["reserved_sources"])
assert m["receipts"]["after_terminal"]==132 and m["receipts"]["inclusions_after"]==140
print("OK: 19 identidades exactas, prefijos y 7 I; 620 filas/235 fuentes; PDF CC BY íntegro y extracto CC BY comprobados; 4 recibos terminales y cruces; 1759 pendientes")
