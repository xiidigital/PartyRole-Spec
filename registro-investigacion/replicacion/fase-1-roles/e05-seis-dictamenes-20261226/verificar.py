#!/usr/bin/env python3
"""Verificación sin red de seis decisiones y 36 gestiones."""
import argparse,csv,io,json,hashlib,subprocess,re,unicodedata
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv";C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def main(base,candidate,ceur=None):
 m=json.loads((HERE/"fuentes-textuales.json").read_text())
 def old(path):return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
 bp,bc=old(P),old(C)
 assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
 a,b=(HERE/"pilot-addendum.csv").read_bytes(),(HERE/"catalog-addendum.csv").read_bytes()
 np,nc=(candidate/P).read_bytes(),(candidate/C).read_bytes()
 assert np==bp+a.split(b"\n",1)[1] and nc==bc+b.split(b"\n",1)[1]
 pr,cat=rows(np),rows(nc)
 assert len(pr)==len({x["id"] for x in pr})==788
 assert len(cat)==len({x["id"] for x in cat})==337
 assert sum(x["etapa2"]=="I" for x in pr)==241
 inv,frozen=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
 assert blob(inv)==m["inventario_blob"] and blob(frozen)==m["frozen379_blob"]
 idx={r["identidad"]:r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower() for r in rows(inv)}
 universe=set(idx.values())|{r["id"] for r in rows(frozen)}
 assert len(universe)==2346
 new=rows(a);assert len(new)==7
 ids={r["id"] for r in new if r["etapa2"] in ("I","E2") or r["etapa1"]=="D"}
 ks={idx.get(x,x) for x in ids}
 assert len(ks)==6 and ks<=universe
 assert not ks&{idx.get(r["id"],r["id"]) for r in rows(bp) if r["etapa2"] in ("I","E2") or r["etapa1"] in ("D","E1")}
 assert sum(r["etapa2"]=="I" for r in new)==4 and sum(r["etapa2"]=="E2" for r in new)==1
 ds={r["id"]:r["duplicado_de"] for r in new if r["etapa1"]=="D"}
 assert ds=={m["duplicado"]["alias"]:m["duplicado"]["survivor"]}
 assert any(r["id"]==m["duplicado"]["survivor"] and r["etapa1"]=="P" and not r["etapa2"] for r in new)
 assert {r["id"] for r in rows(b)}=={r["src"] for r in m["originales"]}
 assert len(m["originales"])==5
 raw=(HERE/"crossref-acm-alias-raw.json").read_bytes()
 assert len(raw)==m["crossref_actual"]["bytes"] and sha(raw)==m["crossref_actual"]["raw_sha256"]
 dep=json.loads(raw)["message"]["items"];assert {x["DOI"] for x in dep}=={"10.1145/544757.544766","10.1145/544741.544766"}
 assert len({tuple((y.get("family"),y.get("given")) for y in x["author"]) for x in dep})==1
 assert all(x["published"]["date-parts"][0][0]==2002 for x in dep)
 sem=old(H+"adjudicacion-semantica-1708.csv");assert blob(sem)==m["semantica_blob"]
 w=next(x for x in rows(sem) if x["identidad"]=="W1512088750")
 v=m["vinculo_CEUR"];assert w["archivo_json"]==v["archivo"] and w["sha256_respuesta"]==v["raw_sha256"]
 assert sha(w["resumen_reconstruido"].encode())==v["sha256_resumen"]
 def tokens(s):
  s=unicodedata.normalize("NFKC",s).lower()
  for a,b in v["sustituciones_OCR"]:s=s.replace(a,b)
  return " ".join(re.findall(r"[\w]+",s))
 t=tokens(w["resumen_reconstruido"])
 assert len(t.split())==v["tokens"] and sha(t.encode())==v["sha256_tokens"]
 if ceur:
  pdf=ceur.read_bytes();o=next(r for r in m["originales"] if r["id"]=="W1512088750")
  assert len(pdf)==o["bytes"] and sha(pdf)==o["sha"]
  text=subprocess.check_output(["pdftotext","-f","1","-l","1","-raw",str(ceur),"-"],text=True)
  section=text[text.index("One of the main issues"):].split("1Published in:")[0]
  assert tokens(section)==t
 g=rows((HERE/"gestiones-36.csv").read_bytes())
 assert len(g)==len({r["identidad"] for r in g})==36
 assert sum(r["disposicion_posterior"]=="P conservada" for r in g)==31
 assert m["proyeccion"]["definitivas"]==715+len(ids)==721 and m["proyeccion"]["pendientes"]==len(universe)-721==1625
 print("OK: seis claves históricas, 4 I/1 E2/1 D; 36 gestiones, P preservadas; puente textual CEUR y raw Crossref verificados.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path);p.add_argument("--original-ceur",type=Path)
 a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()),a.original_ceur)
