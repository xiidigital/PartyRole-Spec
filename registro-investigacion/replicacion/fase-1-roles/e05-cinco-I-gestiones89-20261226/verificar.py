#!/usr/bin/env python3
"""Reproduce cinco I y el ledger de gestión sin red."""
import argparse,csv,io,json,hashlib,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv"; C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def blob(b): return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def main(base,candidate):
 m=json.loads((HERE/"fuentes-textuales.json").read_text())
 def old(path):return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
 bp,bc=old(P),old(C)
 assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
 a,b=(HERE/"pilot-addendum.csv").read_bytes(),(HERE/"catalog-addendum.csv").read_bytes()
 np,nc=(candidate/P).read_bytes(),(candidate/C).read_bytes()
 assert np==bp+a.split(b"\n",1)[1] and nc==bc+b.split(b"\n",1)[1]
 pr,cat=rows(np),rows(nc)
 assert len(pr)==len({x["id"] for x in pr})==781
 assert len(cat)==len({x["id"] for x in cat})==332
 assert sum(x["etapa2"]=="I" for x in pr)==237
 inv,frozen=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
 assert blob(inv)==m["inventario_blob"] and blob(frozen)==m["frozen379_blob"]
 idx={r["identidad"]:r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower() for r in rows(inv)}
 universe=set(idx.values())|{r["id"] for r in rows(frozen)}
 assert len(universe)==2346
 ids={r["id"] for r in rows(a)}
 assert len(ids)==5 and all(x["etapa2"]=="I" for x in rows(a))
 assert ids=={r["id"] for r in m["originales"]} and {idx.get(i,i) for i in ids}<=universe
 assert len({idx.get(i,i) for i in ids})==5
 assert not ids & {x["id"] for x in rows(bp)}
 assert not ({idx.get(i,i) for i in ids}&{idx.get(r["id"],r["id"]) for r in rows(bp) if r["etapa2"] in ("I","E2") or r["etapa1"] in ("D","E1")})
 assert {r["id"] for r in rows(b)}=={x["fuente"] for x in m["originales"]}
 g=rows((HERE/"gestiones-89.csv").read_bytes())
 assert len(g)==len({r["identidad"] for r in g})==89
 assert sum(r["dictamen_al_corte_384"]=="P" for r in g)==79
 assert sum(r["dictamen_al_corte_384"] in ("I","D","E1","E2") for r in g)==10
 assert {r["identidad"] for r in g if r["disposicion_posterior_propuesta"].startswith("I parcial")}==ids
 assert sum(r["disposicion_posterior_propuesta"]=="P conservada" for r in g)==74
 assert m["proyeccion"]["definitivas"]==710+len(ids)==715
 assert m["proyeccion"]["pendientes"]==len(universe)-715==1631
 print("OK: cinco I históricas, 89 gestiones diferenciadas (10 definitivas previas, 5 I, 74 P); prefijos exactos.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path)
 a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()))
