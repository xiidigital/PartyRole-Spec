#!/usr/bin/env python3
"""Verifica anclas, partición disjunta, cierres administrativos y cuatro recibos sin red."""
import argparse,csv,hashlib,io,json
from collections import Counter,defaultdict
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
d=r/"registro-investigacion/replicacion/fase-1-roles/balance-admin-179-y-recibos-300-20261225";m=json.loads((d/"matriz.json").read_text())
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"))))
def norm(s):
    if not isinstance(s,str):return ""
    s=s.strip().lower()
    for prefix in ("https://doi.org/","http://doi.org/","https://openalex.org/","http://openalex.org/"):
        if s.startswith(prefix):return s[len(prefix):]
    return s
def anchored(x):
    b=(r/x["path"]).read_bytes();assert blob(b)==x["sha"],x["path"];return b
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
oldp=b"".join(p.splitlines(keepends=True)[:-1]);oldf=b"".join(f.splitlines(keepends=True)[:-1]);assert blob(oldp)==m["oldPilot"] and blob(oldf)==m["oldSources"]
pr=rows(p);fr=rows(f);assert (len(pr),len(fr))==(627,240)
assert Counter(x["etapa2"] or x["etapa1"] for x in pr)==Counter({"I":145,"E1":453,"E2":13,"D":3,"A":13})
assert len({x["id"] for x in pr})==len(pr) and len({x["id"] for x in fr})==len(fr)
x=m["selection"];assert pr[-1]["id"]==x["id"]=="W7135599665" and pr[-1]["etapa2"]=="I" and fr[-1]["id"]==x["src"]
raw=r/"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw"/x["raw"];b=raw.read_bytes();assert blob(b)==x["rawBlob"] and json.loads(b)["results"][x["idx"]]["id"]=="https://openalex.org/"+x["id"]
b=(r/x["file"]).read_bytes();assert len(b)==x["bytes"] and hashlib.sha256(b).hexdigest()==x["sha256"] and blob(b)==x["blob"]
anchors=[oldp.decode(),oldf.decode()]+[anchored(x).decode() for x in m["anchors"]]
inv=rows(anchored(m["anchors"][0]));assert len(inv)==1969
byid={x["identidad"]:x for x in inv};index=defaultdict(set)
for z in inv:
    for value in (z["identidad"],z["id_openalex"],z["doi"]):
        if norm(value):index[norm(value)].add(z["identidad"])
fields=("identidad","id","w","W","clave","DOI","doi","doi_esperado","doi_primario","doi_solicitado","id_openalex","id_openalex_respuesta","id_openalex_solicitado")
def canonical(row):
    matches=set()
    for k in fields:matches.update(index.get(norm(row.get(k)),set()))
    if len(matches)==1:return next(iter(matches))
    explicit=next((row.get(k) for k in ("identidad","id","clave") if row.get(k) in byid),None)
    assert explicit in matches, row.get("id");return explicit
def matrix_rows(path,content):
    if path.endswith(".csv"):return rows(content)
    j=json.loads(content)
    if isinstance(j,list):return j
    if "filas" in j:return j["filas"]
    if "registros" in j:return j["registros"]
    out=[]
    for k in ("selected","access","pending","I","P"):
        v=j.get(k)
        if isinstance(v,list):out.extend(v)
        elif isinstance(v,dict):out.append(v)
    return out
hits=set();n=0
assert len(m["prior_matrices"])==35
for src in m["prior_matrices"]:
    for row in matrix_rows(src["path"],anchored(src)):
        hits.add(canonical(row));n+=1
assert n==1832 and len(hits)==1214
other=json.loads(anchored(m["additional_matrix"]))["gestiones"];assert len(other)==83
for row in other:hits.add(canonical(row))
sem={x["identidad"]:x for x in rows(anchored(m["semantic"]))};assert len(sem)==1708
admin=rows((d/"cierres-administrativos-179.csv").read_bytes())
assert len(admin)==len({x["identidad"] for x in admin})==179
assert Counter(x["tipo_limite"] for x in admin)==Counter(m["admin"]["types"])
ad={x["identidad"] for x in admin}
for x in admin:
    z=byid[x["identidad"]];assert norm(x["doi"])==norm(z["doi"]) or not x["doi"] or not z["doi"]
    assert x["motivo"] and x["evidencia"] and x["localizador"] and x["estado_cientifico"]=="P"
    assert x["accion"]=="NO_RECONSULTAR_SIN_NUEVA_EVIDENCIA_EXACTA"
pid={x["id"] for x in pr};A={x["id"] for x in pr if x["etapa2"]=="A"}
pending={x["identidad"] for x in inv if x["identidad"] not in pid}|A
assert len(A)==13 and len(pending)==1752 and ad<=pending and not ad&A
def category(k):
    if k in A:return "A"
    if k in ad:return "ADMIN"
    if k in hits:return "MATRIZ"
    if k in sem:return "ASIGNABLE_SIN_MATRIZ" if sem[k]["resumen_asignable_a_edicion"]=="si" else "NO_ASIGNABLE"
    return "OTRAS"
bal=rows((d/"saldo-historico-1752.csv").read_bytes());assert len(bal)==len({x["identidad"] for x in bal})==1752
assert {x["identidad"] for x in bal}==pending
for y in bal:assert y["categoria_documental"]==category(y["identidad"])
assert Counter(y["categoria_documental"] for y in bal)==Counter(m["balance"])
assert m["historic"]["total"]-m["historic"]["after"]==1752
expected={"W4391645829":("SRC-0251",12,27),"W7239580970":("SRC-0252",0,32),"W7239631131":("SRC-0253",1,22),"W4379801496":("SRC-0254",13,35)}
refs=[];pairs={}
for w,(src,n,outn) in expected.items():
    meta=json.loads((d/f"{w}-metadata.json").read_text());q=json.loads((d/f"{w}-p1.json").read_text())
    assert meta["http_status"]==q["http_status"]==200 and meta["seed_id"]==q["seed_id"]==w and meta["pilot_id"]==q["pilot_id"]==src
    assert meta["metadata"]["id"]=="https://openalex.org/"+w and q["filter"]==f"cites:{w},to_publication_date:2026-12-12"
    assert q["auth"]=="sin credenciales" and q["page"]==1 and q["has_more"] is False and q["declared_total"]==q["returned_rows"]==len(q["results"])==n
    stored=q.pop("sanitized_page_sha256");assert stored==hashlib.sha256(json.dumps(q,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    assert all("api_key" not in v and "mailto" not in v for v in (meta["request_url_without_credentials"],q["request_url_without_credentials"]))
    o=meta["metadata"]["referenced_works"];assert len(o)==len(set(o))==meta["metadata"]["referenced_works_count"]==outn;refs.extend(o)
    for i,z in enumerate(q["results"],1):pairs[(w,i)]=(z["citing_openalex_id"],norm(z.get("doi")))
assert len(pairs)==len(set(x[0] for x in pairs.values()))==26 and len(refs)==116 and len(set(refs))==111
cross=rows((d/"cruce-26.csv").read_bytes());assert len(cross)==26
labels=["piloto","fuentes","inventario1969","frontera55","cruce66","cruce4","cruce32"]
for y in cross:
    citing,di=pairs[(y["seed"],int(y["ordinal1"]))];assert (y["citing_w"],norm(y["doi"]))==(citing,di)
    found={label for label,a in zip(labels,anchors) if citing in a or (di and di in a.lower())}
    assert set(filter(None,y["anclas_coincidentes"].split(";")))==found
    if citing=="W4390048758":assert found=={"piloto"} and y["estado"]=="COINCIDENCIA_PILOTO_PREVIO"
    elif citing=="W7135599665":assert found=={"inventario1969"} and y["estado"]=="HISTORICA_I_PROPUESTA_EN_ESTA_ADENDA"
    else:assert not found and y["estado"]=="SIN_COINCIDENCIA_EXACTA_EN_ANCLAS"
assert m["receipts"]["after_terminal"]==143 and m["receipts"]["inclusions_after"]==145
print("OK: 35 matrices/1832 apariciones/1214 claves; 179 cierres administrativos, 1752 pendientes disjuntas; 1 I, 4 recibos terminales, 26 cruces; 627/240 filas")
