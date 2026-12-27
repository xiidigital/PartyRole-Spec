#!/usr/bin/env python3
"""Reproducción offline de dieciséis decisiones y 97 gestiones."""
import argparse,csv,io,json,hashlib,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv";C="02-bibliografia/fuentes.csv"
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
 assert len(pr)==len({x["id"] for x in pr})==804
 assert len(cat)==len({x["id"] for x in cat})==352
 assert sum(x["etapa2"]=="I" for x in pr)==255
 inv,frozen=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
 assert blob(inv)==m["inventario_blob"] and blob(frozen)==m["frozen379_blob"]
 idx={r["identidad"]:r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower() for r in rows(inv)}
 universe=set(idx.values())|{r["id"] for r in rows(frozen)}
 assert len(universe)==2346
 nr=rows(a);ids={r["id"] for r in nr};assert len(nr)==len(ids)==16
 assert sum(r["etapa2"]=="I" for r in nr)==14 and sum(r["etapa2"]=="E2" for r in nr)==1 and sum(r["etapa1"]=="E1" for r in nr)==1
 ks={idx.get(i,i) for i in ids};assert len(ks)==16 and ks<=universe
 assert not ks&{idx.get(r["id"],r["id"]) for r in rows(bp) if r["etapa2"] in ("I","E2") or r["etapa1"] in ("D","E1")}
 assert ids=={r["id"] for r in m["originales"]}
 assert {r["id"] for r in rows(b)}=={r["src"] for r in m["originales"] if r["src"]}
 g=rows((HERE/"gestiones-97.csv").read_bytes());assert len(g)==len({r["identidad"] for r in g})==97
 assert sum(r["disposicion_posterior"]=="P conservada" for r in g)==81
 assert {r["identidad"] for r in g if r["disposicion_posterior"]!="P conservada"}==ids
 assert len({i for pair in m["alias_reservas"] for i in pair})==6
 assert not {i for pair in m["alias_reservas"] for i in pair}&ids
 for name in ("cotejo-6-pendientes.json","crossref-springer-volumes-raw.json","crossref-springer-volumes-receipt.json"):
  assert json.loads((HERE/name).read_text())
 assert m["proyeccion"]["definitivas"]==721+len(ids)==737 and m["proyeccion"]["pendientes"]==len(universe)-737==1609
 pub=[r for r in m["originales"] if r.get("ruta_publica")]
 assert len(pub)==1 and pub[0]["id"]=="W7111187885"
 q=(cand/pub[0]["ruta_publica"]).read_bytes()
 assert q.startswith(b"%PDF") and len(q)==pub[0]["bytes"] and hashlib.sha256(q).hexdigest()==pub[0]["sha"]
 print("OK: dieciséis decisiones (14 I,1 E2,1 E1); 97 gestiones, 81 P y seis reservas bibliográficas separadas; original público exacto.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path)
 a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()))
