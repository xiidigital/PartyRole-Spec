#!/usr/bin/env python3
import argparse,csv,hashlib,unicodedata,re
from pathlib import Path
from collections import Counter
ap=argparse.ArgumentParser()
ap.add_argument("base",type=Path)
ap.add_argument("--original",type=Path)
args=ap.parse_args()
def blob(p):
 b=p.read_bytes()
 return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def load(p):
 with p.open(encoding="utf-8",newline="") as f: return list(csv.DictReader(f))
def normal(s):
 s="".join(c for c in unicodedata.normalize("NFKD",s) if not unicodedata.category(c).startswith("M")).lower()
 return re.sub(r"[^a-z0-9]+"," ",s).strip()
def sim(a,b):
 x=set(a.split());y=set(b.split())
 return len(x&y)/len(x|y) if x|y else 0
prefix="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
sources={"registro-investigacion/piloto.csv":("3b71ceaaf3f72377bdfae2947defab404a846f8d",776),"02-bibliografia/fuentes.csv":("a8ed186dafad6dcd5cea146f4a5324876a0fa764",327),prefix+"inventario-pd-1969.csv":("f281d75879a8c94e7334468c3f952f7e4f6a0953",1969),prefix+"piloto-base-379-snapshot.csv":("4b1f4e06e9bf4c76b010d68db78035dd2f310d50",379)}
loaded=[]
for path,(sha,n) in sources.items():
 p=args.base/path
 assert blob(p)==sha,path
 a=load(p);assert len(a)==n,path
 loaded.append(a)
refs=load(Path(__file__).with_name("referencias-rit67.csv"))
assert len(refs)==67
assert [int(r["ordinal_levantamiento"]) for r in refs]==list(range(1,68))
assert Counter(map(lambda x:int(x["pagina_fisica"]),refs))=={31:9,32:11,33:9,34:10,35:8,36:9,37:10,38:1}
assert all(r["pagina_fisica"]==r["pagina_impresa"] for r in refs)
titles=[normal(x["title"]) for x in loaded[1]]+[normal(x["titulo"]) for x in loaded[2]]
pilot=[normal(" ".join(x.values())) for x in loaded[0]]
for r in refs:
 t=normal(r["titulo"])
 assert t and t not in titles and not any(sim(t,x)>=.48 for x in titles)
 assert not any(t in x for x in pilot)
 assert r["estado_cruce"]=="SIN_IDENTIDAD_ACREDITADA" and not any(r[k] for k in ("id_catalogo","id_piloto","id_inventario"))
assert [r["ordinal_levantamiento"] for r in refs if r["identificador_impreso"]]==["39"]
if args.original:
 b=args.original.read_bytes()
 assert len(b)==273136 and hashlib.sha256(b).hexdigest()=="fb26d3504a01551b2e19da72a3d619d3e9ee6245be37bc5ddb9e9d1ef6654695"
print("OK: 67 localizadores, 0 enlaces de identidad acreditados, 67 sin identidad exacta; no recibos ni dictámenes nuevos.")
