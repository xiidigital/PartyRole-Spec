#!/usr/bin/env python3
"""Cotejo reproducible de antecedentes documentales; no modifica selección ni consulta red."""
import argparse,csv,hashlib,io,json,subprocess
from pathlib import Path
from collections import Counter

HERE=Path(__file__).resolve().parent
def rows(raw):
    rr=list(csv.DictReader(io.StringIO(raw.decode("utf-8"),newline="")))
    for i,r in enumerate(rr,2): r["_row"]=i
    return rr
def git_blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
def one(rr,key,value):
    hits=[r for r in rr if r[key]==value]
    assert len(hits)==1,(key,value,len(hits))
    return hits[0]
def make_csv(records):
    headers=list(records[0])
    def field(v):
        s=str(v)
        return '"'+s.replace('"','""')+'"' if any(c in s for c in ',\r\n"') else s
    return "".join(",".join(map(field,row))+"\n" for row in [headers,*([r[k] for k in headers] for r in records)])
def build(data):
    d={k:rows(v) for k,v in data.items()}
    pending={r["identidad"] for r in d["saldo"]}
    assert len(pending)==1653
    def group(code): return [r for r in d["disposition"] if r["clave"] in pending and r["accion_documental_no_dictamen"]==code]
    a137=[];a24=[];a13=[]
    for s in group("LOCALIZAR_ACTA_PREEXISTENTE_SIN_RECONSULTA"):
        ident=s["clave"];act=one(d["acta"],"grupo",ident);col=one(d["cola"],"grupo_identidad_exacta",ident)
        mat=[r for r in d["matriz"] if r["grupo_identidad_exacta"]==ident];assert mat,ident
        post=[r for r in d["posterior"] if ident in r["identidad"].split(" / ")];assert len(post)<=1
        assert act["decision_final"]=="P" and all(r["estado"]=="PROPUESTA_NO_FINAL" for r in mat)
        r={"identidad":ident,"registro_disposicion":s["_row"],"registro_acta":act["_row"],"decision_acta":act["decision_final"],
           "estado_acta":act["estado_adjudicacion"],"registro_cola":col["_row"],"estado_cola":col["estado_cola"],
           "registros_matriz":";".join(str(x["_row"]) for x in mat),"estado_matriz":";".join(x["estado"] for x in mat),
           "codigos_matriz":";".join(x["decision_segunda_lectura"] for x in mat),"registro_revision_posterior":post[0]["_row"] if post else "",
           "decision_revision_posterior":post[0]["decision_en_este_pr"] if post else "","accion_documental":"P_CONSERVADA_SIN_PASAJE_NUEVO_IDENTIFICADO"}
        a137.append(r)
    for s in group("LOCALIZAR_RESUMEN_ARCHIVADO_SIN_RECONSULTA"):
        ident=s["clave"]
        if ident.startswith("SRC"):
            m=one(d["res"],"grupo_identidad_exacta",ident);n=one(d["acta"],"grupo",ident)
            r={"identidad":ident,"registro_disposicion":s["_row"],"registro_resumen":m["_row"],"registro_adjudicacion":n["_row"],
               "registro_consulta13":"","id_proveedor":m["id_proveedor"],"campo":m["campo"],"sha256_resumen":m["sha256_resumen"],
               "nivel_documental":m["estado_documental"],"decision_historica":n["decision_final"],"accion":"P_CONSERVADA_SIN_NUEVA_EVIDENCIA"}
        else:
            z=one(d["dict"],"id_openalex",ident)
            r={"identidad":ident,"registro_disposicion":s["_row"],"registro_resumen":"","registro_adjudicacion":"","registro_consulta13":z["_row"],
               "id_proveedor":z["id_openalex"],"campo":"resumen_positivo_archivado","sha256_resumen":z["sha256_resumen_utf8"],
               "nivel_documental":"campo archivado; no texto íntegro","decision_historica":z["decision_e05"],"accion":"P_CONSERVADA_SIN_NUEVA_EVIDENCIA"}
        assert r["decision_historica"]=="P" and r["sha256_resumen"]
        a24.append(r)
    for s in group("VERIFICAR_CUSTODIA_LEGITIMA_PREEXISTENTE_NO_REPETIR"):
        ident=s["clave"];x=one(d["matriz171"],"id",ident)
        assert x["estado_custodia"]=="PDF_PRIVADO_VERIFICADO" and x["estado_propuesto"]=="P_CONSERVADA"
        a13.append({"identidad":ident,"registro_disposicion":s["_row"],"registro_matriz171":x["_row"],"doi":x["doi"],
                    "estado_cientifico_historico":x["estado_propuesto"],"estado_custodia_historica":x["estado_custodia"],
                    "localizador_manifiesto_historico":x["localizador_manifiesto"],"sha256_resumen_no_pdf":x["sha256_resumen"],
                    "estado_custodia_actual":"BYTES_NO_VERIFICADOS_EN_ESTA_PASADA","accion":"CONSERVAR_P_SIN_RECONSULTA;LOCALIZAR_COPIA_PREEXISTENTE_SI_ACCESIBLE"})
    assert (len(a137),len(a24),len(a13))==(137,24,13)
    assert len({r["identidad"] for r in a137+a24+a13})==174
    assert Counter(r["estado_acta"] for r in a137)=={"P_conservada":123,"retener_a_P":14}
    assert Counter(r["estado_cola"] for r in a137)=={"P_COTEJO_DE_MECANISMO":135,"D_INSUFICIENCIA_PENDIENTE":2}
    assert Counter(i for r in a137 for i in r["codigos_matriz"].split(";"))=={"P_REEVALUADO_TITULO":134,"D_PENDIENTE_TEXTO":3,"P_SIGUE_PENDIENTE":12}
    assert sum(r["decision_revision_posterior"]=="P (sin cambio)" for r in a137)==9
    assert Counter(r["campo"] for r in a24)=={"abstract_inverted_index":18,"abstract":2,"resumen_positivo_archivado":4}
    assert sum("no sustantiva" in r["nivel_documental"] for r in a24)==1
    return {"actas-137.csv":make_csv(a137),"resumenes-24.csv":make_csv(a24),"custodia-13.csv":make_csv(a13)}
def verify(root,sources=None):
    meta=json.loads((root/"manifest.json").read_text(encoding="utf-8"));data={}
    for k,s in meta["fuentes"].items():
        raw=(sources/k).read_bytes() if sources else subprocess.check_output(["git","show",meta["corte"]+":"+s["path"]])
        assert git_blob(raw)==s["blob"],k
        data[k]=raw
    for name,content in build(data).items():
        assert (root/name).read_bytes()==content.encode("utf-8"),name
    print("OK: 137 actas, 24 resúmenes, 13 custodias históricas; tres CSV idénticos.")
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--sources",type=Path);p.add_argument("--root",type=Path,default=HERE);a=p.parse_args();verify(a.root,a.sources)
