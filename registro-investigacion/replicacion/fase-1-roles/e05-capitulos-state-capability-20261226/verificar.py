#!/usr/bin/env python3
"""Verificación reproducible de dos decisiones capitulares, sin red."""
import argparse,csv,io,json,hashlib,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv";C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def check(base,candidate,ep,original=None):
    m=json.loads((ep/"fuentes-textuales.json").read_text(encoding="utf-8"))
    def old(path):return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
    bp,bc=old(P),old(C)
    assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
    np,nc=(candidate/P).read_bytes(),(candidate/C).read_bytes()
    ap,ac=(ep/"pilot-addendum.csv").read_bytes(),(ep/"catalog-addendum.csv").read_bytes()
    assert np==bp+ap.split(b"\n",1)[1] and nc==bc+ac.split(b"\n",1)[1]
    pp,cc=rows(np),rows(nc)
    assert len(pp)==len({x["id"] for x in pp})==760
    assert len(cc)==len({x["id"] for x in cc})==318
    assert sum(x["etapa2"]=="I" for x in pp)==223
    assert [(r["id"],r["etapa1"],r["etapa2"]) for r in pp[-2:]]==[("W2588328111","P","I"),("W2588414102","P","I")]
    assert [(r["id"],r["doi"]) for r in cc[-2:]]==[("SRC-0334","10.1093/acprof:oso/9780198747482.003.0005"),("SRC-0335","10.1093/acprof:oso/9780198747482.003.0006")]
    oldp,oldc=rows(bp),rows(bc)
    assert any(r["id"]=="W2514588022" and r["etapa2"]=="I" for r in oldp)
    assert any(r["id"]=="SRC-0200" and r["doi"]==m["original"]["doi_libro"] for r in oldc)
    h,f=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
    assert blob(h)==m["inventario_blob"] and blob(f)==m["frozen379_blob"]
    hr,fr=rows(h),rows(f)
    keys={r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower() for r in hr}|{r["id"] for r in fr}
    assert len(keys)==2346
    assert [r["resultado"] for r in m["capitulos"]]==["P","P","I parcial","I parcial"]
    for r in m["capitulos"]:
        ident=r["identidad"];assert ident in keys
        assert any(i["identidad"]==ident and i["doi"].lower()==r["doi"].lower() for i in hr) or any(i["identidad"]==ident and i["id_openalex"]==ident for i in hr)
        assert not any(x["id"]==ident for x in oldp)
        assert not any(x["doi"].lower()==r["doi"].lower() for x in oldc)
    assert m["capitulos"][3]["pp_impresas"]=="97–118" and m["capitulos"][3]["pdf"]=="116–137"
    if original:
        b=original.read_bytes();s=m["original"];assert len(b)==s["bytes"] and hashlib.sha256(b).hexdigest()==s["sha256"]
    print("OK: dos I capitulares históricas, dos P conservadas, libro matriz intacto, prefijos exactos.")
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path);p.add_argument("--original",type=Path)
    a=p.parse_args();check(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()),HERE,a.original)
