#!/usr/bin/env python3
"""Verificación offline: 11 decisiones, 65 gestiones, fuente gUFO existente y PDF derivado."""
import argparse,csv,io,json,hashlib,subprocess,unicodedata,re
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv";C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def main(base,cand,arxiv=None):
 m=json.loads((HERE/"fuentes-textuales.json").read_text())
 def old(path):return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
 bp,bc=old(P),old(C);assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
 a,b=(HERE/"pilot-addendum.csv").read_bytes(),(HERE/"catalog-addendum.csv").read_bytes()
 np,nc=(cand/P).read_bytes(),(cand/C).read_bytes()
 assert np==bp+a.split(b"\n",1)[1] and nc==bc+b.split(b"\n",1)[1]
 pr,cat=rows(np),rows(nc)
 assert len(pr)==len({x["id"] for x in pr})==827
 assert len(cat)==len({x["id"] for x in cat})==371
 assert sum(x["etapa2"]=="I" for x in pr)==271
 inv,fr=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
 assert blob(inv)==m["inventario_blob"] and blob(fr)==m["frozen379_blob"]
 idx={r["identidad"]:r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower() for r in rows(inv)}
 universe=set(idx.values())|{r["id"] for r in rows(fr)}
 assert len(universe)==2346
 new=rows(a);assert len(new)==12
 ids={r["id"] for r in new if r["etapa2"] in ("I","E2") or r["etapa1"]=="D"};ks={idx.get(i,i) for i in ids}
 assert len(ids)==len(ks)==11 and ks<=universe
 assert not ks&{idx.get(r["id"],r["id"]) for r in rows(bp) if r["etapa2"] in ("I","E2") or r["etapa1"] in ("E1","D")}
 assert sum(r["etapa2"]=="I" for r in new)==7 and sum(r["etapa2"]=="E2" for r in new)==3
 ds={r["id"]:r["duplicado_de"] for r in new if r["etapa1"]=="D"}
 assert ds=={m["D"]["alias"]:m["D"]["survivor"]}
 assert any(r["id"]==m["D"]["survivor"] and r["etapa1"]=="P" and not r["etapa2"] for r in new)
 existing=m["artefacto_existente"];t=old(existing["ruta"])
 assert len(t)==existing["bytes"] and sha(t)==existing["sha256"] and blob(t)==existing["git_blob"]
 assert sum(x["id"]==existing["fuente"] for x in rows(bc))==1 and existing["fuente"] not in {x["id"] for x in rows(b)}
 assert {r["id"] for r in rows(b)}=={x["src"] for x in m["originales"] if not x.get("existing")}
 assert {r["id"] for r in new if r["etapa2"] in ("I","E2")}=={x["id"] for x in m["originales"]}
 p=next(x["derivado"] for x in m["originales"] if x.get("derivado"))
 q=(cand/p["ruta"]).read_bytes();assert len(q)==p["bytes"] and sha(q)==p["sha256"] and q.startswith(b"%PDF")
 sem=old(H+"adjudicacion-semantica-1708.csv");assert blob(sem)==m["semantica_blob"]
 v=m["pippi"];s=next(x for x in rows(sem) if x["identidad"]==v["identidad"])
 assert s["archivo_json"]==v["raw"] and s["sha256_respuesta"]==v["raw_sha256"]
 assert v["doi_location"] in s["dois_locations_respuesta"] and sha(s["resumen_reconstruido"].encode())==v["sha256_resumen"]
 def norm(txt):
    txt=unicodedata.normalize("NFKC",txt).casefold()
    txt=re.sub(r"(?<=\w)-\s*\n\s*(?=\w)","",txt);return " ".join(re.findall(r"\w+",txt))
 w=norm(s["resumen_reconstruido"]);assert len(w.split())==v["tokens"] and sha(w.encode())==v["sha256_tokens"]
 if arxiv:
    o=next(x for x in m["originales"] if x["id"]==v["identidad"]);raw=arxiv.read_bytes()
    assert len(raw)==o["bytes"] and sha(raw)==o["sha"]
    t=subprocess.check_output(["pdftotext","-f","1","-l","1","-raw",str(arxiv),"-"],text=True).split("ABSTRACT",1)[1].split("ACM Reference Format",1)[0]
    assert norm(t)==w
 assert sha((HERE/"crossref-li-retrospective-raw.json").read_bytes())==m["reserva_li"]["sha256_raw"]
 assert all(json.loads((HERE/k).read_text()) for k in ["cotejo-li-bracis.json","sbc-bracis-33551-metadata-receipt.json","crossref-li-retrospective-receipt.json"])
 g=rows((HERE/"gestiones-65.csv").read_bytes());assert len(g)==len({r["identidad"] for r in g})==65
 assert {r["identidad"] for r in g if r["disposicion_posterior"].endswith(" propuesta")}==ids-{"W2293234634"}
 assert sum(r["disposicion_posterior"]=="P conservada" for r in g)==53
 assert sum(r["disposicion_posterior"].startswith("D histórica") for r in g)==2
 assert m["proyeccion"]["definitivas"]==748+len(ids)==759 and m["proyeccion"]["pendientes"]==len(universe)-759==1587
 print("OK: 11 claves (7 I, 3 E2, 1 D), superviviente P; 65 gestiones; gUFO existente, derivado IOP y puente Pippi verificados.")
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path);p.add_argument("--original-pippi",type=Path)
 a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()),a.original_pippi)
