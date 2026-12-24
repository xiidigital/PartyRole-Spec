#!/usr/bin/env python3
"""Verificador PUBLICABLE de una adenda ya preparada. Solo lectura, stdlib.
Desde raíz: python <expediente>/verificar.py --self-test
Desde raíz candidata: python <expediente>/verificar.py
"""
import argparse,csv,hashlib,io,json,pathlib,posixpath,re,unicodedata
from collections import Counter
PH=["fecha","responsable","id","etapa1","motivo","etapa2","pendiente","duplicado_de","motivo_etapa2"]
FH=["id","authors","year","title","source_type","doi","url","accessed_on","access_level","status","related_rq","notes"]
WS={"W4397028772","W7111828212","W7134024130","W7160988562"}
ST={"I","E1","E2","D","A","P","L"}
def ck(x,msg):
    if not x: raise ValueError(msg)
def sh(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def norm(s):return "".join(c for c in unicodedata.normalize("NFKD",s or "").casefold() if c.isalnum())
def doi(s):
    x=(s or "").lower().strip()
    for p in ("https://doi.org/","http://doi.org/","doi:"):
        if x.startswith(p):x=x[len(p):].strip()
    return x
def csvrows(b,h):
    ck(b.endswith(b"\n") and not b.startswith(b"\xef\xbb\xbf"),"CSV newline/BOM")
    r=list(csv.reader(io.StringIO(b.decode("utf-8"),newline=""),strict=True))
    ck(r and r[0]==h,"cabecera")
    ck(all(len(x)==len(h) for x in r[1:]),"anchura/fila vacía")
    a=[dict(zip(h,x)) for x in r[1:]];ck(all(x["id"].strip() for x in a),"ID vacío")
    ck(len({x["id"].casefold() for x in a})==len(a),"ID duplicado")
    return a
def count(p):
    ss=[x["etapa2"] or x["etapa1"] for x in p];ck(set(ss)<=ST,"estado")
    c=Counter(ss);return {s:c[s] for s in sorted(ST)}
def verify_docs(read,m,exp):
    rds=read(exp+"/README.md").decode()
    ck(f"python {exp}/verificar.py --self-test" in rds and f"python {exp}/verificar.py" in rds,"README sin comando exacto")
    for r in m["records"]:
        src=r["src_propuesto"];path="02-bibliografia/"+src+".md"
        links=re.findall(r"\]\(([^)]+)\)",rds)
        ck(any(posixpath.normpath(exp+"/"+link)==path for link in links) and r["id_openalex"] in rds,f"README sin enlace ficha {src}")
        f=read(path).decode();ck(r["titulo"] in f and r["id_openalex"] in f and r["url_primaria"] in f and "CC BY 4.0" in f,"ficha falta trazabilidad")
        ck(all(x in f for x in r["localizadores"]), "localizadores ficha")
        cu=r["custodia"]
        if cu["binario_en_candidato_publico"]:
            b=read(cu["ref_pub"])
            ck(cu["ref_pub"].startswith("ref/pub/"+src+"_") and b.startswith(b"%PDF"),"ruta/bytes PDF")
            ck(len(b)==cu["bytes"] and sh(b)==cu["sha256"],"SHA/tamaño copia publicada")
            ck(cu["ref_pub"] in f and cu["sha256"] in f and cu["atribucion"] in f,"atribución/huella ausente")
        else:
            ck("sha256" not in cu and "bytes" not in cu and "ref_pub" not in cu,"fuga huella privada")
            ck(not re.search((r"/" + r"workspace/|/" + r"home/agent/|https?://localhost"),f),"fuga ruta privada")
    return True
def verify(read,m,exp):
    ck(m["status"]=="candidato local no publicado", "estado manifiesto")
    recs=m["records"];ck(len(recs)==4 and {r["id_openalex"] for r in recs}==WS,"lote")
    b=m["baseline"];a=m["candidate"]
    p=read("registro-investigacion/piloto.csv");f=read("02-bibliografia/fuentes.csv")
    p0=p[:b["pilot_bytes"]];f0=f[:b["sources_bytes"]]
    ck(sh(p0)==b["pilot_sha256"] and sh(f0)==b["sources_sha256"],"prefijo histórico alterado")
    ck(sh(p)==a["pilot_sha256"] and sh(f)==a["sources_sha256"],"huellas CSV completas")
    pp=csvrows(p,PH);ff=csvrows(f,FH);prevp=csvrows(p0,PH);prevf=csvrows(f0,FH)
    ck(len(pp)==len(prevp)+4==a["pilot_rows"] and len(ff)==len(prevf)+4==a["source_rows"],"delta filas")
    ck(count(prevp)==b["counts"] and count(pp)==a["counts"],"conteos")
    c=b["counts"].copy();c["I"]+=4;ck(c==a["counts"],"delta I")
    ck({x["id"] for x in pp[-4:]}==WS,"altas piloto W")
    ck({x["id"] for x in ff[-4:]}=={r["src_propuesto"] for r in recs},"altas fuentes SRC")
    ck(all(x["etapa1"]=="P" and x["etapa2"]=="I" and not x["duplicado_de"] for x in pp[-4:]),"etapas")
    lookup={x["id"]:x for x in ff[-4:]}
    for r in recs:
        x=lookup[r["src_propuesto"]]
        ck(x["title"]==r["titulo"] and doi(x["doi"])==doi(r["doi_normalizado"]) and r["id_openalex"] in x["notes"],"identidad fuentes")
        z=r["raw"];bp=read(z["raw_path"])
        ck(blob(bp)==z["blob"],"raw blob")
        ix=z["result_index_0based"];arr=json.loads(bp)["results"]
        ck(type(ix) is int and 0<=ix<len(arr),"índice raw")
        w=arr[ix]
        ck(w["id"].rstrip("/").split("/")[-1]==r["id_openalex"] and doi(w.get("doi"))==doi(r["doi_normalizado"]) and norm(w.get("title") or w.get("display_name"))==norm(r["titulo"]),"raw identidad")
        ck([y.get("author",{}).get("display_name") for y in w.get("authorships",[])]==z["raw_authors"] and w.get("publication_date")==z["raw_publication_date"],"raw autores/año")
    ck(a["definitivas"]==sum(a["counts"][x] for x in ("I","E1","E2","D")) and a["pendientes"]==a["identidades_trazadas"]-a["definitivas"],"denominador")
    verify_docs(read,m,exp)
    return {"base":m["base"],"delta_I":4,"delta_fuentes":4,"prefijos":True,"raw":4,"fichas":4,"no_copia_privada":True,"counts":a["counts"]}
def neg(fn):
    try:fn()
    except (ValueError,KeyError):return
    raise AssertionError("negativo no falló")
def selftest():
    # Fixture de documentos en memoria, sin Git ni archivos privados. No es una construcción real.
    exp="registro-investigacion/replicacion/fase-1-roles/fixture"
    rs=[];files={}
    files[exp+"/README.md"]=("\n".join([f"python {exp}/verificar.py --self-test",f"python {exp}/verificar.py"]+[f"[Ficha](../../../../02-bibliografia/SRC-{i:04d}.md) W{i}" for i in range(1,5)])).encode()
    for i in range(1,5):
        r={"src_propuesto":f"SRC-{i:04d}","id_openalex":f"W{i}","titulo":"Título","url_primaria":"https://x.org/source","localizadores":["p.2"],"custodia":{"binario_en_candidato_publico":False}}
        rs.append(r);files["02-bibliografia/"+r["src_propuesto"]+".md"]=f"W{i} Título https://x.org/source CC BY 4.0 p.2".encode()
    verify_docs(files.__getitem__,{"records":rs},exp)
    old=files[exp+"/README.md"];files[exp+"/README.md"]=b"sin enlaces";neg(lambda:verify_docs(files.__getitem__,{"records":rs},exp));files[exp+"/README.md"]=old
    rs[0]["custodia"]["sha256"]="privada";neg(lambda:verify_docs(files.__getitem__,{"records":rs},exp));del rs[0]["custodia"]["sha256"]
    path="02-bibliografia/SRC-0001.md";orig=files[path];files[path]=b"sin licencia";neg(lambda:verify_docs(files.__getitem__,{"records":rs},exp));files[path]=orig
    neg(lambda:csvrows(b"\xef\xbb\xbfx\n",["x"]));neg(lambda:csvrows(b"id\nx\n\n",["id"]))
    print(json.dumps({"self_test":"OK","fixture":"README comando/fichas/localizadores/licencia; negativos enlace, huella privada, ficha, BOM/fila vacía"},ensure_ascii=False))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--root",default=".");p.add_argument("--self-test",action="store_true");a=p.parse_args()
    if a.self_test:selftest()
    else:
        root=pathlib.Path(a.root).resolve();exp=pathlib.Path(__file__).resolve().parent.relative_to(root).as_posix()
        read=lambda x:(root/x).read_bytes()
        print(json.dumps(verify(read,json.loads(read(exp+"/manifiesto.json")),exp),ensure_ascii=False,sort_keys=True))
