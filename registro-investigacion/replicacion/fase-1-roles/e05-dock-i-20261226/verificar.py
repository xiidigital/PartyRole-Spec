#!/usr/bin/env python3
"""Control de la incorporación y sus recibos documentales, sin red."""
import argparse,csv,hashlib,io,json,subprocess
from pathlib import Path
from collections import Counter

HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv";C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def blob(b): return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def rows(b): return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def check(base,candidate,ep,original=None):
    m=json.loads((ep/"fuentes-textuales.json").read_text(encoding="utf-8"))
    def old(path):
        return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
    bp,bc=old(P),old(C)
    assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
    np,nc=(candidate/P).read_bytes(),(candidate/C).read_bytes()
    ap=(ep/"pilot-addendum.csv").read_bytes();ac=(ep/"catalog-addendum.csv").read_bytes()
    assert np==bp+ap.split(b"\n",1)[1] and nc==bc+ac.split(b"\n",1)[1]
    pp,cc=rows(np),rows(nc)
    assert len(pp)==len({x["id"] for x in pp})==758
    assert len(cc)==len({x["id"] for x in cc})==316
    assert sum(x["etapa2"]=="I" for x in pp)==221
    assert [(x["id"],x["etapa1"],x["etapa2"]) for x in pp[-3:]]==[("W4251558372","P","I"),("W2402149256","P",""),("W2341156570","D","")]
    assert pp[-1]["duplicado_de"]==pp[-2]["id"] and pp[-2]["duplicado_de"]==""
    assert [(x["id"],x["doi"].lower()) for x in cc[-1:]]==[("SRC-0333","10.17758/r1515013")]
    assert not any(x["doi"].lower()=="10.17758/r1515013" for x in rows(bc))
    assert not any(x["id"]=="W4251558372" for x in rows(bp))
    h,f=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
    assert blob(h)==m["inventario_blob"] and blob(f)==m["frozen379_blob"]
    hr,fr=rows(h),rows(f)
    keys={x["id_openalex"].strip() or "doi:"+x["doi"].strip().lower() for x in hr}|{x["id"] for x in fr}
    assert len(keys)==2346 and {"W4251558372","W2341156570","W2402149256"}<=keys
    a=m["aliases"][0];raw=old(a["raw"]);assert blob(raw)==a["blob"]
    works=json.loads(raw)["results"];d=works[a["duplicado_resultado"]];s=works[a["retenido_resultado"]]
    assert d["id"].endswith("/"+a["duplicado"]) and s["id"].endswith("/"+a["retenido"])
    assert d["primary_location"]["landing_page_url"]==a["pdf_oficial"]
    assert any((l.get("raw_source_name") or "").replace("http://","https://")==a["pdf_oficial"] for l in s["locations"])
    assert [x["author"]["display_name"] for x in s["authorships"]]==a["autores"]
    assert not any(x["id"] in (a["duplicado"],a["retenido"]) for x in rows(bp))
    assert any(x["identidad"]=="W4251558372" and x["id_openalex"]=="W4251558372" for x in hr)
    r=rows((ep/"salientes-localizadores.csv").read_bytes())
    assert len(r)==25 and all(x["origen_w"]=="W4251558372" for x in r)
    assert [int(x["ordinal"]) for x in r]==list(range(1,26))
    assert Counter(x["pagina_pdf_inicio"] for x in r)=={"7":1,"8":15,"9":9}
    g=rows((ep/"gestiones-cinco.csv").read_bytes())
    assert len(g)==len({x["identidad"] for x in g})==5
    assert Counter(x["http"] for x in g)=={"403":3,"503":1,"200":1}
    assert all(x["identidad"] in keys and len(x["sha256_respuesta"])==64 and any(s in x["disposicion_gestion"] for s in ("no PDF","no materializado","sin PDF")) for x in g)
    if original:
        b=original.read_bytes();s=m["fuentes"][0]
        assert len(b)==s["bytes"] and hashlib.sha256(b).hexdigest()==s["sha256"]
    print("OK: una I histórica, una D histórica, un superviviente P, 25 referencias, cinco gestiones separadas; piloto y catálogo conservan prefijos.")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path);p.add_argument("--original",type=Path)
    a=p.parse_args()
    check(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()),HERE,a.original)
