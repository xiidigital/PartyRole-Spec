#!/usr/bin/env python3
"""Verifica recibo terminal, cruce exacto y frontera documental sin red."""
import argparse,csv,hashlib,io,json
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/recibo-0255-frontera61-20261225";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def doi(x):return (x or "").lower().removeprefix("https://doi.org/")
def anchored(x):
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"],x["path"];return b
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
assert blob(p)==m["pilot"] and blob(f)==m["sources"] and len(rows(p))==627 and len(rows(f))==240
anchors=[p.decode(),f.decode()]+[anchored(x).decode() for x in m["anchors"]]
w="W7135599665";meta=json.loads((d/f"{w}-metadata.json").read_text());q=json.loads((d/f"{w}-p1.json").read_text())
assert meta["http_status"]==q["http_status"]==200 and meta["seed_id"]==q["seed_id"]==w and meta["pilot_id"]==q["pilot_id"]=="SRC-0255"
assert meta["metadata"]["id"]=="https://openalex.org/"+w and meta["metadata"]["doi"] is None and meta["metadata"]["cited_by_count"]==9
assert q["filter"]==f"cites:{w},to_publication_date:2026-12-12" and q["auth"]=="sin credenciales" and q["page"]==1 and q["has_more"] is False
assert q["declared_total"]==q["returned_rows"]==len(q["results"])==8 and len({x["citing_openalex_id"] for x in q["results"]})==8
stored=q.pop("sanitized_page_sha256");assert stored==hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
assert all("api_key" not in v and "mailto" not in v for v in (meta["request_url_without_credentials"],q["request_url_without_credentials"]))
refs=meta["metadata"]["referenced_works"];assert len(refs)==len(set(refs))==meta["metadata"]["referenced_works_count"]==23
cr=rows((d/"cruce-8.csv").read_bytes());assert len(cr)==8
for i,(x,y) in enumerate(zip(cr,q["results"]),1):
    assert x["seed"]==w and int(x["ordinal1"])==i and x["citing_w"]==y["citing_openalex_id"] and doi(x["doi"])==doi(y["doi"])
    assert all(x["citing_w"] not in a and (not x["doi"] or doi(x["doi"]) not in a.lower()) for a in anchors)
    assert x["estado"]=="SIN_COINCIDENCIA_EXACTA_EN_ANCLAS"
# Los dos cruces anteriores ya separan coincidencias; no reinterpretarlas.
parts=[]
for idx,origin in ((4,"#300 cruce-32"),(5,"#301 cruce-26")):
    rr=rows(anchored(m["anchors"][idx]));parts.extend((z["citing_w"],doi(z["doi"]),z["seed"],origin) for z in rr if z["estado"]=="SIN_COINCIDENCIA_EXACTA_EN_ANCLAS")
parts.extend((z["citing_w"],doi(z["doi"]),z["seed"],"recibo-0255 cruce-8") for z in cr)
queue=rows((d/"frontera-61.csv").read_bytes());assert len(queue)==len({z["w"] for z in queue})==len(parts)==61
assert {(z["w"],doi(z["doi"]),z["seed"],z["origen"]) for z in queue}==set(parts)
assert all(z["estado_cientifico"]=="P" for z in queue)
assert sum(z["estado_documental"]=="GESTION_TERMINAL_SIN_TEXTO_O_EDICION" for z in queue)==10
assert sum(z["estado_documental"]=="SIN_ADJUDICAR" for z in queue)==51
assert m["receipt"]["after_terminal"]==144 and m["receipt"]["total_inclusions"]==145
assert m["history"]["definitivas"]+m["history"]["pendientes"]==2346
print("OK: 1 recibo terminal/8 pares; 61 W frontera disjunta, 10 gestiones externas; 144/145 inclusiones; piloto y fuentes intactos")
