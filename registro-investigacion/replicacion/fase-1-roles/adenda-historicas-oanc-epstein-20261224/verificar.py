#!/usr/bin/env python3
"""Verificación reproducible de 12 claves históricas; sólo archivos públicos del expediente."""
import argparse,copy,csv,hashlib,io,json
from collections import Counter
from pathlib import Path
def req(ok,why):
    if not ok: raise AssertionError(why)
def records(data):
    return list(csv.reader(io.StringIO(data.decode("utf-8-sig"), newline="")))
def verify_anchors(base, rows):
    root=Path("registro-investigacion/replicacion/fase-1-roles")
    campaign=root/"campana-metadata-e05-pd-1969-local-20261223"
    cache={}
    def exact(path,sha):
        key=(path,sha)
        if key not in cache:
            b=(base/path).read_bytes()
            digest=hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
            req(digest==sha, f"blob antecedente: {path}")
            cache[key]=b
        return cache[key]
    def wid(s): return (s or "").rstrip("/").rsplit("/",1)[-1]
    def doi(s): return (s or "").strip().casefold().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
    nraw,nmat=0,0
    for r in rows:
        raw=json.loads(exact(campaign/r["raw_metadata"],r["raw_blob"]))["results"]
        i=r["ordinal0"]
        req(isinstance(i,int) and 0<=i<len(raw),f"ordinal raw: {r['identidad']}")
        row=raw[i]
        req(wid(row.get("id"))==r["w"] and doi(row.get("doi"))==doi(r.get("doi")),f"W/DOI raw: {r['identidad']}")
        nraw+=1
        if r.get("matriz"):
            data=exact(root/r["matriz"],r["matriz_blob"])
            records0=list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"),newline="")))
            k=r["matriz_fila"]-2
            req(0<=k<len(records0),f"fila antecedente: {r['identidad']}")
            row=records0[k]
            req(row["identidad"]==r["identidad"] and wid(row["id_openalex_respuesta"])==r["w"] and doi(row.get("doi_primario"))==doi(r.get("doi")),f"identidad/W/DOI antecedente: {r['identidad']}")
            nmat+=1
    req(nraw==12 and nmat==8,"12 raw/8 antecedentes")
    return nraw,nmat
def check_negative_anchors(base, rows):
    cases=[("SRC-S-0011","ordinal0",80), ("SRC-S-0043","ordinal0",75), ("SRC-S-1070","raw_blob","0"*40), ("SRC-S-1070","matriz_fila",6), ("SRC-S-0278","doi","10.0/incorrecto")]
    for identity,key,value in cases:
        bad=copy.deepcopy(rows)
        row=next(r for r in bad if r["identidad"]==identity)
        row[key]=value
        try:
            verify_anchors(base,bad)
        except AssertionError:
            continue
        raise AssertionError(f"negativo aceptado: {identity} {key}")
    return len(cases)
def check(base,candidate):
    pp=Path("registro-investigacion/piloto.csv"); sp=Path("02-bibliografia/fuentes.csv")
    mp=Path("registro-investigacion/replicacion/fase-1-roles/adenda-historicas-oanc-epstein-20261224/matriz-12.json")
    a0,b0=(base/pp).read_bytes(),(base/sp).read_bytes()
    a1,b1=(candidate/pp).read_bytes(),(candidate/sp).read_bytes()
    req(a1.startswith(a0) and b1.startswith(b0),"prefijos exactos")
    ar0,br0,ar1,br1=map(records,[a0,b0,a1,b1]); a,b=ar1[1:],br1[1:]
    req(len(ar0)==576 and len(br0)==218,"base 575/217")
    req(len(a)==581 and len(b)==221,"candidato 581/221")
    req(all(len(x)==9 for x in a) and all(len(x)==12 for x in b),"campos")
    req(len({x[2] for x in a})==len(a) and len({x[0] for x in b})==len(b),"IDs únicos")
    pn,sn=a[-6:],b[-4:]
    req([x[2] for x in pn]==["SRC-S-1070","SRC-S-1032","SRC-S-0001","W4380486257","SRC-S-0011","SRC-S-0043"],"canónicas")
    req(all(x[3]=="P" and x[5]==("I" if i<4 else "E1") and x[6]==x[7]=="" for i,x in enumerate(pn)),"etapas y P")
    req([x[0] for x in sn]==["SRC-0231","SRC-0232","SRC-0233","SRC-0234"],"SRC consecutivos")
    mat=json.loads((candidate/mp).read_text()); rows=mat["registros"]
    verify_anchors(base,rows)
    nneg=check_negative_anchors(base,rows)
    inc=[r for r in rows if r["propuesta"]=="I_PARCIAL_COMPARATIVA_ETAPA2"]; excl=[r for r in rows if r["propuesta"]=="E1_ETAPA2"]
    req(len(rows)==12 and len({r["identidad"] for r in rows})==12 and len(inc)==4 and len(excl)==2,"12/4I/2E1")
    for p,s,r in zip(pn,sn,inc):
        req(p[2]==r["identidad"] and r["w"] in p[4] and r["doi"] in p[4] and s[0]==r["src"] and s[5]==r["doi"],"cruce I")
        req((candidate/("02-bibliografia/"+r["src"]+".md")).is_file(),"ficha I")
    for p,r in zip(pn[4:],excl):
        req(p[2]==r["identidad"] and r["w"] in p[4] and r["doi"] in p[4] and "src" not in r and "E1" in r["QA"] and "E2" in r["QA"],"E1 precedencia explícita")
    f=[r for r in rows if r.get("cierre_admin_ficha")]; cl=[r for r in rows if r["cierre_admin_inaccesible"]]
    req(len(f)==1 and f[0]["http"]==403 and not f[0]["cierre_admin_inaccesible"],"ficha separada")
    req(len(cl)==3 and sorted(r["http"] for r in cl)==[403,403,503] and all(r["bytes_pdf"]==0 and r["pasa_etapa1"]=="P" and "src" not in r for r in cl),"cierres PDF")
    req(len([r for r in rows if r["propuesta"]=="P_COMPARADOR_RESUELTO_SIN_ALTA"])==2,"comparadores P")
    old=a0.decode().casefold()+b0.decode().casefold()
    req(all(not any(k.casefold() in old for k in (r["identidad"],r["w"],r.get("doi")) if k) for r in rows),"sin solape base")
    req(Counter(r[5] or r[3] for r in a)=={"I":126,"E1":426,"E2":13,"D":3,"A":13},"estados")
    pr=mat["balance"]["proyeccion"]
    req(pr["historicas_definitivas"]==564 and pr["pendientes_historicas"]==1782 and pr["universo_historico"]==2346 and 564+1782==2346,"universo")
    for p in (candidate/mp.parent).glob("*"):
        if p.suffix in (".md",".json"): req("/tmp/" not in p.read_text(),"privacidad")
    print(f"OK: 581/221; 126 I, 426 E1, 568 definitivas, 564 históricas/1782 P; 3 PDF y 1 ficha, sin exclusión por acceso; 12 raw y 8 filas antecedentes exactos; {nneg} negativos de ancla rechazados.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--base",required=True,type=Path);p.add_argument("--candidato",required=True,type=Path);a=p.parse_args();check(a.base,a.candidato)
