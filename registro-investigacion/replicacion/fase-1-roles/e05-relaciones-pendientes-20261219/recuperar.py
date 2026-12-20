#!/usr/bin/env python3
"""Recupera y persiste páginas E-05 con campos permitidos y recibo saneado."""
import argparse, csv, datetime as dt, json, os, pathlib, sys, time, urllib.parse, urllib.request
from zoneinfo import ZoneInfo
BASE=pathlib.Path(__file__).parent
DATA=BASE/"datos"
QUERIES=["\"rol social\" ontología", "\"identity\" \"individuation\" ontology", "\"agent\" \"organizational ontology\"", "\"identidad\" \"modelado conceptual\"", "\"party relationship\" model", "\"party role\" model", "\"participation\" \"foundational ontology\"", "\"participación\" ontología"]
FIELDS=["proveedor","consulta_literal","pagina","ordinal","id_proveedor","doi","titulo","anio","autor_inicial","clasificacion","razon"]
TECH=("ontology","ontolog","conceptual model","conceptual modell","data model","information model","domain model","party","parties","actor","agent","role","participat","relationship","identity","individuation","enterprise model","entity model","schema","framework","formal model","semantic model","knowledge representation","representation model","organizational model","modelling","modeling","modèle","ontología","ontologia","modelo conceptual","modelado conceptual","modelo de datos","modelo de información","modelo de informacion","modelo de dominio","parte","partes","actor","agente","rol","participación","participacion","relación","relacion","identidad","individuación","individuacion","representación","representacion","esquema")
SOCIAL=("social role","social roles","role expectations","gender role","role identity","identity theory","social identity","cultural identity","role theory","role conflict","role strain")

def classify(title):
    t=(title or "").lower()
    if any(x in t for x in SOCIAL) and not any(x in t for x in ("ontology","model","modelling","modeling","formal","schema","ontolog","modelo","modelado")):
        return "AJENO_TITULO", "expectativas o teoría sociocultural sin mecanismo formal de representación identificable en el título"
    hits=[x for x in TECH if x in t]
    if len(hits)>=2 or (len(hits)>=1 and any(x in t for x in ("model","ontolog","schema","framework","representation","modelo","ontología","ontologia","esquema","representación","representacion"))):
        return "PERTINENTE_TITULO", "el título apunta a una estructura o mecanismo formal transferible para representar partes, roles, relaciones, identidad o participación"
    if hits:
        return "DUDOSO_TITULO", "el título menciona un concepto del alcance, pero no permite confirmar mecanismo formal transferible"
    return "AJENO_TITULO", "el título no muestra aporte técnico transferible sobre representación de parties, roles, relaciones, identidad o participación"

def req(url):
    req=urllib.request.Request(url,headers={"User-Agent":"PartyRole-Spec E-05/PR-12 research"})
    with urllib.request.urlopen(req,timeout=90) as r:
        return r.status, json.load(r)

def iso_now(): return dt.datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
def normdoi(v): return (v or "").lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
def oa_row(item):
    authors=item.get("authorships") or []
    author=(authors[0].get("author") or {}).get("display_name","") if authors else ""
    title=item.get("title") or ""
    cat,reason=classify(title)
    return {"id":item.get("id",""),"doi":normdoi(item.get("doi")),"title":title,"year":item.get("publication_year") or "","author":author,"class":cat,"reason":reason}
def cr_row(item):
    names=item.get("author") or []
    author=(names[0].get("given","")+" "+names[0].get("family","")).strip() if names else ""
    title=(item.get("title") or [""])[0]
    dates=item.get("published-print",{}).get("date-parts") or item.get("published-online",{}).get("date-parts") or item.get("issued",{}).get("date-parts") or []
    year=dates[0][0] if dates and dates[0] else ""
    cat,reason=classify(title)
    return {"id":item.get("DOI") or "","doi":normdoi(item.get("DOI")),"title":title,"year":year,"author":author,"class":cat,"reason":reason}

def run(provider, qi):
    literal=QUERIES[qi-1]; slug=f"{provider.lower()}-{qi:02d}"
    csvpath=DATA/(slug+".csv"); jpath=DATA/(slug+".json")
    receipt=json.loads(jpath.read_text()) if jpath.exists() else {"id":slug,"proveedor":provider,"consulta_literal":literal,"consulta_parametro":"title_and_abstract.search" if provider=="OpenAlex" else "query.title","filtro":"to_publication_date:2026-12-12" if provider=="OpenAlex" else "until-pub-date:2026-12-12","limite_por_pagina":100,"cursor_inicial":"*","orden":"relevancia del proveedor","fecha_hora_cdmx_inicio":iso_now(),"campos_conservados":["ordinal","id_proveedor","doi","titulo","anio","autor_inicial","clasificacion","razon"],"paginas":[],"estado":"en curso","condicion_parada":"pendiente"}
    if receipt["estado"]=="completa": print(slug,"ya completa"); return
    cursor="*"
    # Reanudar desde la página siguiente usando solo el cursor mantenido en memoria desde esta ejecución.
    if receipt["paginas"]:
        raise RuntimeError("Reanudación requiere cursor vivo; no publicar cursores opacos. Reejecute la celda completa con el recibo previo archivado aparte.")
    total=None; ordinal=0; data=[]; pg=1
    if csvpath.exists(): csvpath.unlink()
    while ordinal<500:
        params={"filter":"to_publication_date:2026-12-12","per_page":100,"cursor":cursor,"title_and_abstract.search":literal} if provider=="OpenAlex" else {"filter":"until-pub-date:2026-12-12","rows":100,"cursor":cursor,"query.title":literal,"sort":"score","order":"desc"}
        if provider=="OpenAlex": params["api_key"]=os.environ["OPENALEX_API_KEY"]
        url="https://api.openalex.org/works?"+urllib.parse.urlencode(params) if provider=="OpenAlex" else "https://api.crossref.org/works?"+urllib.parse.urlencode(params)
        started=iso_now()
        try: status,payload=req(url)
        except Exception as e:
            receipt.update({"estado":"error","error":type(e).__name__+": "+str(e),"fecha_hora_cdmx_error":iso_now()}); jpath.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n"); print(slug,"ERROR",type(e).__name__,str(e)); return
        if provider=="OpenAlex":
            meta=payload.get("meta",{}); batch=payload.get("results",[]); total=meta.get("count",0); nextcur=meta.get("next_cursor")
            raw=[oa_row(x) for x in batch]
        else:
            msg=payload.get("message",{}); batch=msg.get("items",[]); total=msg.get("total-results",0); nextcur=msg.get("next-cursor")
            raw=[cr_row(x) for x in batch]
        pcount={k:sum(x["class"]==k for x in raw) for k in ("PERTINENTE_TITULO","DUDOSO_TITULO","AJENO_TITULO")}
        page_rec={"pagina":pg,"fecha_hora_cdmx":started,"http_status":status,"total_declarado":total,"bruto":len(batch),"pertinente_titulo":pcount["PERTINENTE_TITULO"],"dudoso_titulo":pcount["DUDOSO_TITULO"],"ajeno_titulo":pcount["AJENO_TITULO"],"cursor_enviado":"*" if pg==1 else "opaco omitido","cursor_siguiente_disponible":bool(nextcur)}
        for x in raw:
            ordinal+=1; data.append({"proveedor":provider,"consulta_literal":literal,"pagina":pg,"ordinal":ordinal,"id_proveedor":x["id"],"doi":x["doi"],"titulo":x["title"],"anio":x["year"],"autor_inicial":x["author"],"clasificacion":x["class"],"razon":x["reason"]})
        with csvpath.open("w",encoding="utf-8-sig",newline="") as f:
            w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(data)
        receipt["paginas"].append(page_rec); receipt["filas"]=ordinal; receipt["fecha_hora_cdmx_ultima_pagina"]=iso_now(); receipt["error"]=None
        reason=None
        if len(batch)<100: reason="agotamiento real antes de página completa de 100 filas" if not nextcur else "página incompleta de 100; proveedor devolvió menos de 100 filas"
        elif pcount["PERTINENTE_TITULO"]<10: reason="primera página completa con menos de 10 % pertinente"
        elif ordinal>=500: reason="límite E-05 de 500 filas"
        elif not nextcur: reason="agotamiento real del cursor"
        if reason:
            receipt["estado"]="completa"; receipt["condicion_parada"]=reason; receipt["precision_ultima_pagina"]=round(pcount["PERTINENTE_TITULO"]/len(batch),4) if batch else None
        jpath.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(json.dumps({"celda":slug,"pagina":pg,"http":status,"total":total,"bruto":len(batch),"pertinente":pcount["PERTINENTE_TITULO"],"dudoso":pcount["DUDOSO_TITULO"],"ajeno":pcount["AJENO_TITULO"],"parada":reason},ensure_ascii=False))
        if reason: break
        if not nextcur: receipt["estado"]="completa";receipt["condicion_parada"]="agotamiento real del cursor";jpath.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+"\n",encoding="utf-8");break
        cursor=nextcur;pg+=1;time.sleep(0.25)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("proveedor",choices=["OpenAlex","Crossref"]);p.add_argument("query_index",type=int,choices=range(1,9));a=p.parse_args();DATA.mkdir(exist_ok=True);run(a.proveedor,a.query_index)
