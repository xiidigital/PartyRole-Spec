#!/usr/bin/env python3
"""Reconcilia el censo de recibos a partir de cortes versionados, sin red."""
import argparse, csv, hashlib, io, json, subprocess
from pathlib import Path
from collections import Counter

HERE=Path(__file__).resolve().parent

def rows(raw):
    records=list(csv.DictReader(io.StringIO(raw.decode("utf-8"),newline="")))
    for i,r in enumerate(records,2): r["_row"]=i
    return records

def git_blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def build(data):
    pilot=[x for x in rows(data["pilot"]) if x["etapa2"]=="I"]
    hist=rows(data["censo"])
    assert len(pilot)==len({x["id"] for x in pilot})==220
    assert len(hist)==len({x["id"] for x in hist})==198
    assert {x["id"] for x in hist} <= {x["id"] for x in pilot}
    assert Counter(x["status"] for x in hist)=={"TERMINAL":178,"SIN_RECIBO":19,"INTENTO_DESCONOCIDO":1}
    c={x["id"]:x for x in hist}
    run=json.loads(data["run"])
    r={x["seed_id"]:dict(x,idx=i) for i,x in enumerate(run["queries"])}
    nine=json.loads(data["nine"])
    n={x["w"]:dict(x,idx=i) for i,x in enumerate(nine["resultados"])}
    aliases={"SRC-S-0314":"W2505213716","SRC-S-0879":"W2111652537"}
    for k,w in aliases.items():
        assert k in c and c[k]["status"]=="SIN_RECIBO"
        assert k in data["aliases"].decode() and w in data["aliases"].decode()
    new_missing={"SRC-0179":"Delta7 sin W propio inequívoco","SRC-0190":"Delta7 sin W propio inequívoco","SRC-0332":"Manifestación autorial #376 sin W propio inequívoco"}
    assert "SRC-0179" in data["delta"].decode() and "SRC-0190" in data["delta"].decode()
    catalog={x["id"]:x for x in rows(data["catalogo"])}
    response={x["identidad"]:x for x in rows(data["response"])}
    assert "sin identidad W" in catalog["SRC-0332"]["notes"] or "Sin W exacto" in catalog["SRC-0332"]["notes"]
    related={
      "SRC-003":("W4236438084","Edición Cambridge 2019 relacionada; no corresponde a ECGI 2018, según reserva del censo."),
      "SRC-S-0198":("W2016310468","DOI primario exacto en response-ledger para edición relacionada; manuscrito no equivalente a VOR, catálogo SRC-0289."),
      "SRC-S-0881":("W1996579183","DOI primario exacto en response-ledger; catálogo SRC-0290 identifica manuscrito de 2006 y edición relacionada de 2007, equivalencia no acreditada."),
      "SRC-S-0282":("W101632592","Adenda alias #356 y piloto conservan la contradicción de versión; no transferir identidad.")}
    assert "W4236438084" in c["SRC-003"]["limit"]
    assert "W101632592" in data["aliases"].decode()
    for k,src in (("SRC-S-0198","SRC-0289"),("SRC-S-0881","SRC-0290")):
        assert response[k]["id_openalex_respuesta"]==related[k][0]
        assert response[k]["doi_match_kind"]=="PRIMARY_EXACT"
        assert response[k]["doi_respuesta"].lower()==catalog[src]["doi"].lower()
        # Corroboración bibliográfica de una obra relacionada, no de manifestación.
        assert "no se equipara" in catalog[src]["notes"] or "sin equivalencia" in catalog[src]["access_level"]
    out=[]
    for y in pilot:
        ident=y["id"]; x=c.get(ident); hist_state=""; ret=""; dec=""
        if x:
            w=aliases.get(ident,x["w"])
            st=("TERMINAL" if x["status"]=="TERMINAL" else "INTENTO_DESCONOCIDO" if x["status"]=="INTENTO_DESCONOCIDO" else "SIN_RECIBO_ACREDITADO")
            anchor="CENSO198_Y_ADENDA_ALIAS" if ident in aliases else "CENSO198"
            loc=f"registro {x['_row']}"
            hist_state=x["status"]
            nota="Terminal acreditado en censo histórico; no implica saturación" if st=="TERMINAL" else x["limit"] or "Sin terminal acreditado; no cero"
        elif ("W2108234081" if ident=="SRC-029" else ident) in r:
            z=r["W2108234081" if ident=="SRC-029" else ident]
            w=z["seed_id"]
            st="TERMINAL" if z["http_status"]==200 and not z["next_page_available"] and z["returned_rows"]==z["declared_total"] else "PARCIAL"
            anchor="ENTRANTES_CINCO"; loc=f"$.queries[{z['idx']}]"
            ret=z["returned_rows"];dec=z["declared_total"]
            nota="Terminal respecto total declarado y corte 12-XII-2026" if st=="TERMINAL" else "Primera página parcial; no se infieren los resultados restantes"
        elif ident in n:
            z=n[ident];w=ident
            st="HTTP_429" if z.get("http")==429 else "NO_EJECUTADA_TRAS_429"
            anchor="NUEVE_ESTADO";loc=f"$.resultados[{z['idx']}]"
            nota="Límite de peticiones; no reintentar ni interpretar como cero"
        else:
            assert ident in new_missing or ident.startswith("W")
            w="" if ident in new_missing else ident
            st="SIN_W_EXACTO" if ident in new_missing else "SIN_RECIBO_ACREDITADO"
            anchor=("NEMO376" if ident=="SRC-0332" else "DELTA7") if ident in new_missing else "SELECCION376_Y_CONTROLES_POSTERIORES"
            loc=f"piloto registro {y['_row']}"
            nota=new_missing.get(ident,"No se acredita un terminal propio en los cortes conciliados; no equivalencia a cero")
        wr,lr=related.get(ident,("",""))
        assert not (wr and w), ident
        out.append([ident,y["_row"],w,st,hist_state,anchor,loc,ret,dec,nota,wr,lr])
    assert Counter(x[3] for x in out)=={"TERMINAL":182,"SIN_RECIBO_ACREDITADO":24,"INTENTO_DESCONOCIDO":1,"SIN_W_EXACTO":3,"PARCIAL":1,"HTTP_429":1,"NO_EJECUTADA_TRAS_429":8}
    assert len({x[2] for x in out if x[3]=="TERMINAL"})==182
    assert sum(x[3]!="TERMINAL" and not x[2] for x in out)==14
    header=["identidad_piloto","registro_piloto","w_controlado","estado_recibo","estado_censo198","ancla","localizador","filas_observadas","total_declarado","motivo_y_limite","w_relacionado_no_transferible","limite_w_relacionado"]
    def field(v):
        s=str(v);return '"'+s.replace('"','""')+'"' if any(ch in s for ch in ',\r\n"') else s
    return "".join(",".join(map(field,row))+"\n" for row in [header,*out])

def verify(root,sources=None):
    m=json.loads((root/"manifest.json").read_text(encoding="utf-8"))
    data={}
    for k,s in m["fuentes"].items():
        raw=(sources/k).read_bytes() if sources else subprocess.check_output(["git","show",m["corte"]+":"+s["path"]])
        assert git_blob(raw)==s["blob"], k
        data[k]=raw
    assert (root/"recibos-220.csv").read_bytes()==build(data).encode("utf-8")
    print("OK: 220 I, 182 terminales, 38 sin terminal, 14 sin W propio inequívoco; CSV idéntico.")

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--sources",type=Path);ap.add_argument("--root",type=Path,default=HERE)
    a=ap.parse_args();verify(a.root,a.sources)
