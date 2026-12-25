#!/usr/bin/env python3
"""Comprueba conservación del prefijo de los registros, nuevas filas, rutas y PDFs licenciados."""
import argparse,csv,hashlib,json
from collections import Counter
from pathlib import Path
a=argparse.ArgumentParser();a.add_argument("--raiz",type=Path,default=Path("."));r=a.parse_args().raiz
here=r/"registro-investigacion/replicacion/fase-1-roles/adenda-cuatro-I-y-dos-recibos-20261224";data=json.loads((here/"matriz.json").read_text())
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
p=(r/"registro-investigacion/piloto.csv").read_bytes();f=(r/"02-bibliografia/fuentes.csv").read_bytes()
def prefix(b,sha):
    lines=b.splitlines(keepends=True);old=b"".join(lines[:-4]);assert blob(old)==sha
prefix(p,"3d60043c3fcf4d1db008dabec1af0cef215f882c")
prefix(f,"363bb10923a2318852f8109eb6f25654699b3abe")
def rows(b):return list(csv.DictReader(b.decode("utf-8").splitlines()))
pr=rows(p);fr=rows(f)
assert len(pr)==613 and len(fr)==228
c=Counter(row["etapa2"] or row["etapa1"] for row in pr)
assert c==Counter({"I":133,"E1":451,"E2":13,"D":3,"A":13}),c
assert len({row["id"] for row in pr})==len(pr)
assert len({row["id"] for row in fr})==len(fr)
for row,s,meta in zip(pr[-4:],fr[-4:],data["selected"]):
    assert row["id"]==meta["id"] and row["etapa2"]=="I" and s["id"]==meta["src"] and s["doi"]==meta["doi"]
    assert (r/"02-bibliografia"/(s["id"]+".md")).is_file()
    if "file" in meta:
        b=(r/meta["file"]).read_bytes()
        assert len(b)==meta["bytes"] and hashlib.sha256(b).hexdigest()==meta["sha256"] and blob(b)==meta["blob"]
    else:
        assert not list((r/"ref/pub").glob(meta["src"]+"*"))
assert data["before"]+len(data["selected"])==data["after"]==580
assert data["historical"]-data["after"]==1766 and data["receipts"]["after"]==128
print("OK: prefijos exactos; 4 I nuevas; 613 filas / 228 fuentes; 3 PDF CC BY exactos; 1766 históricas pendientes")
