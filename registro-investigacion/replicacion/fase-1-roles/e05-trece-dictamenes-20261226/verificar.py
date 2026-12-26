#!/usr/bin/env python3
"""E-05: verificación sin red de decisiones, manifiesto y custodia pública."""
import argparse,csv,hashlib,io,json,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
P="registro-investigacion/piloto.csv"; C="02-bibliografia/fuentes.csv"
H="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/"
def blob(b): return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def rows(b): return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def key(r): return r["id_openalex"].strip() or "doi:"+r["doi"].strip().lower()
def definitive(r): return r["etapa1"] in {"D","E1"} or r["etapa2"] in {"I","E2"}
def main(base,cand,public=True):
    m=json.loads((HERE/"fuentes-textuales.json").read_text())
    def old(path): return (base/path).read_bytes() if base else subprocess.check_output(["git","show",m["base"]+":"+path])
    bp,bc=old(P),old(C)
    inv,frozen=old(H+"inventario-pd-1969.csv"),old(H+"piloto-base-379-snapshot.csv")
    assert blob(bp)==m["piloto_blob"] and blob(bc)==m["catalogo_blob"]
    assert blob(inv)==m["inventario_blob"] and blob(frozen)==m["frozen379_blob"]
    nr,cr=(cand/P).read_bytes(),(cand/C).read_bytes()
    ap=(HERE/"pilot-addendum.csv").read_bytes(); ac=(HERE/"catalog-addendum.csv").read_bytes()
    assert nr==bp+ap.split(b"\n",1)[1] and cr==bc+ac.split(b"\n",1)[1]
    pr,cat,oldp,oldc=rows(nr),rows(cr),rows(bp),rows(bc)
    assert len(pr)==len({x["id"] for x in pr})==776
    assert len(cat)==len({x["id"] for x in cat})==327
    assert sum(x["etapa2"]=="I" for x in pr)==232
    assert len(rows(ap))==16 and len(rows(ac))==9
    index={x["identidad"]:key(x) for x in rows(inv)}
    universe=set(index.values())|{x["id"] for x in rows(frozen)}
    assert len(universe)==2346
    added=rows(ap)
    oldkeys={index.get(x["id"],x["id"]) for x in oldp if definitive(x)}
    newkeys={index.get(x["id"],x["id"]) for x in added if definitive(x)}
    assert len(newkeys)==13 and newkeys<=universe and not newkeys&oldkeys
    assert sum(x["etapa2"]=="I" for x in added)==9
    ds={x["id"]:x["duplicado_de"] for x in added if x["etapa1"]=="D"}
    assert ds==dict(m["duplicados"])
    for src,dst in ds.items():
        assert index.get(src,src)!=index.get(dst,dst)
        assert any(x["id"]==dst and not definitive(x) for x in added)
    assert [x["id"] for x in added if x["etapa1"]=="E1"]==[m["E1"]["identidad"]]
    assert {x["id"] for x in added if x["etapa2"]=="I"}=={x["identidad"] for x in m["originales"]}
    assert {x["id"] for x in rows(ac)}=={x["fuente"] for x in m["originales"]}
    assert not ({x["id"] for x in rows(ac)} & {x["id"] for x in oldc})
    sb=old(H+"adjudicacion-semantica-1708.csv")
    assert blob(sb)==m["semantica_blob"]
    sr={x["identidad"]:x for x in rows(sb)}
    e=sr[m["E1"]["identidad"]]
    assert e["doi_respuesta_primario"]==m["E1"]["doi"] and e["resumen_asignable_a_edicion"]=="si"
    assert e["archivo_json"]==m["E1"]["raw"] and e["sha256_respuesta"]==m["E1"]["raw_sha256"]
    assert hashlib.sha256(e["resumen_reconstruido"].encode()).hexdigest()==m["E1"]["sha256_resumen"]
    for k in ["W2250713304","W2268617385"]:
        assert hashlib.sha256(sr[k]["resumen_reconstruido"].encode()).hexdigest()=="a3bc840b7a47887a2cb99fb7d2fb5e0bad7ed52274d89918b2dc0cf2e5872c95"
    for f in ["cotejo-crossref-aliases.json","cotejo-jacamo.json"]:
        assert json.loads((HERE/f).read_text())
    if public:
        for x in m["originales"]:
            if "ruta_publica" in x:
                b=(cand/x["ruta_publica"]).read_bytes()
                assert len(b)==x["bytes"] and hashlib.sha256(b).hexdigest()==x["sha256"]
                assert b.startswith(b"%PDF")
    assert sum(1 for x in m["originales"] if "ruta_publica" in x)==2
    assert m["proyeccion"]["definitivas"]==697+len(newkeys)==710
    assert m["proyeccion"]["pendientes"]==len(universe)-710==1636
    print("OK: 16 filas, 13 claves históricas nuevas, 9 I + 3 D + 1 E1; 3 P supervivientes; 2 originales CC BY 4.0.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--base",type=Path);p.add_argument("--candidate",type=Path)
    a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(["git","rev-parse","--show-toplevel"],text=True).strip()))
