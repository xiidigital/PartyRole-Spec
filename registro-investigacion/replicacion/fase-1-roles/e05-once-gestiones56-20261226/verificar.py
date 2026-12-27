#!/usr/bin/env python3
import argparse,csv,io,json,hashlib,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv"; C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def main(base,cand):
 m=json.loads((HERE/"fuentes-textuales.json").read_text())
 def old(path):return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
 bp,bc=old(P),old(C)
 assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
 a,b=(HERE/"pilot-addendum.csv").read_bytes(),(HERE/"catalog-addendum.csv").read_bytes()
 np,nc=(cand/P).read_bytes(),(cand/C).read_bytes()
 assert np==bp+a.split(b"\n",1)[1] and nc==bc+b.split(b"\n",1)[1]
 pr,cat=rows(np),rows(nc)
 assert len(pr)==len({x["id"] for x in pr})==815
 assert len(cat)==len({x["id"] for x in cat})==362
 assert sum(x["etapa2"]=="I" for x in pr)==264
 inv,f=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
 assert blob(inv)==m["inventario_blob"] and blob(f)==m["frozen379_blob"]
 idx={r["identidad"]:r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower() for r in rows(inv)}
 universe=set(idx.values())|{r["id"] for r in rows(f)}
 assert len(universe)==2346
 nr=rows(a); ids={r["id"] for r in nr}; ks={idx.get(i,i) for i in ids}
 assert len(nr)==len(ids)==len(ks)==11 and ks<=universe
 assert not ks&{idx.get(r["id"],r["id"]) for r in rows(bp) if r["etapa2"] in ("I","E2") or r["etapa1"] in ("E1","D")}
 assert sum(r["etapa2"]=="I" for r in nr)==9 and sum(r["etapa2"]=="E2" for r in nr)==1 and sum(r["etapa1"]=="E1" for r in nr)==1
 assert {r["id"] for r in rows(b)}=={r["src"] for r in m["dictamenes"] if r["src"]}
 sem=old(H+"adjudicacion-semantica-1708.csv");assert blob(sem)==m["semantica_blob"]
 e=next(x for x in rows(sem) if x["identidad"]==m["E1"]["identidad"])
 assert e["doi_respuesta_primario"]==m["E1"]["doi"] and e["resumen_asignable_a_edicion"]=="si" and e["sha256_respuesta"]==m["E1"]["raw_sha256"]
 assert hashlib.sha256(e["resumen_reconstruido"].encode()).hexdigest()==m["E1"]["resumen_sha256"]
 g=rows((HERE/"gestiones-56.csv").read_bytes())
 assert len(g)==len({r["identidad"] for r in g})==56
 assert {r["identidad"] for r in g if r["disposicion_posterior"]!="P conservada"}==ids-{"W1496126757"}
 assert sum(r["disposicion_posterior"]=="P conservada" for r in g)==46
 assert m["proyeccion"]["definitivas"]==737+len(ids)==748 and m["proyeccion"]["pendientes"]==len(universe)-748==1598
 print("OK: once decisiones históricas, 9 I/1 E1/1 E2; 56 gestiones, 46 P; resumen y prefijos exactos.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path)
 a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()))
