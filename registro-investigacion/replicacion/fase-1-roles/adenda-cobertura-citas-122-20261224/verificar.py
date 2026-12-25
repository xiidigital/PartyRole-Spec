"""Verificación offline de cobertura de citas: trazas no equivalen a adjudicación."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata

R=Path("registro-investigacion/replicacion/fase-1-roles")
BASE="a036045cab1782ec3911da692e2622310029a046"
C109="4bb370ffece134e3f41a2782be86ae29fcbb1829"
PILOT="c00734783dbb7ffc678584397042ef3ada5c95a7"
OLDPILOT="f6e05139b3dc915a8b44165dd20a357813f99e81"
SOURCES="80d19973c126d4c9b467e3cf7ffdec021c060507"
ANCHORS={
"ronda-entrantes-dirigida-40W-20261224/alcance-autorizado.json":"d2ccab6ef15ecce7b3dc3d90ee57bb6e2cb62065",
"ronda-entrantes-dirigida-40W-20261224/manifiesto.json":"0236eb314f6e634a4150789559f9102e6f27383d",
"ronda-entrantes-dirigida-40W-20261224/resolucion-ECGI.json":"c54fd2e1236782df20dcd0a384d3fb09f11a6c59",
"adenda-recibos-r7-completa-20261224/manifiesto.json":"75498be4552b6a6e02ffa3a0eda1240365014413",
"adenda-recibos-r7-dos-I-20261224/manifiesto.json":"785d833a770fb65fc238499c5cc89320fee5995e",
"adenda-recibos-r8-dos-I-20261224/manifiesto.json":"15231ee40f221a7556ab5adb4859bf3fdc81924c"}
PAIRS=(("path","blob"),("path","sha"),("raw_path","raw_blob"),("table_path","table_blob"),("ficha","ficha_blob"),("note_path","note_blob"),("artifact_path","artifact_blob"),("derivative_path","derivative_blob"),("proof_path","proof_blob"))
def check(cond,msg):
    if not cond:raise ValueError(msg)
def gitblob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def blob(p):return gitblob(p.read_bytes())
def obj(p):return json.loads(p.read_text(encoding="utf-8"))
def rows(p):
    with p.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def refs(x):
    if isinstance(x,list):
        for item in x:yield from refs(item)
    elif isinstance(x,dict):
        for k,h in PAIRS:
            if isinstance(x.get(k),str) and re.fullmatch(r"[0-9a-f]{40}",str(x.get(h,""))):
                yield(x[k],x[h])
        for v in x.values():yield from refs(v)
def normtitle(s):
    return " ".join("".join(c if c.isalnum() else " " for c in unicodedata.normalize("NFC",s).casefold()).split())
def verify(repo,doc,old_pilot):
    m=obj(doc/"matriz-cobertura-122.json"); s=m["resumen"]; a=s["actual"]; rr=m["filas"]
    check(s["base"]==BASE and s["snapshot109"]["base"]==C109 and s["cutoff_indice"]=="2026-12-12","base y corte exactos")
    p=repo/"registro-investigacion/piloto.csv"; q=repo/"02-bibliografia/fuentes.csv"
    check(blob(p)==PILOT==s["pilot_blob"] and blob(q)==SOURCES==s["sources_blob"],"anclas piloto/fuentes")
    pp=rows(p); ff=rows(q)
    check(len(pp)==574 and len(ff)==217,"filas piloto/fuentes")
    ii=[(n,x["id"]) for n,x in enumerate(pp,2) if (x["etapa2"] or x["etapa1"])=="I"]
    check(len(rr)==len(ii)==122 and len({x["pilot_id"] for x in rr})==122 and [x["posicion"] for x in rr]==list(range(1,123)),"122 inclusiones únicas")
    check([(x["pilot_registro_logico"],x["pilot_id"]) for x in rr]==ii,"alineación piloto exacta")
    oldbytes=old_pilot.read_bytes() if old_pilot else subprocess.check_output(["git","-C",str(repo),"show",f"{C109}:registro-investigacion/piloto.csv"])
    check(gitblob(oldbytes)==OLDPILOT==s["snapshot109"]["pilot_blob"],"snapshot piloto109")
    import io
    oldids=[x["id"] for x in csv.DictReader(io.StringIO(oldbytes.decode("utf-8-sig"))) if (x["etapa2"] or x["etapa1"])=="I"]
    old=[x["snapshot109"] for x in rr if x["snapshot109"] is not None]
    check([x["id"] for x in old]==oldids and Counter(x["estado_saliente"] for x in old)=={"D":2,"B":31,"−":1,"A":59,"Ø":16}==s["snapshot109"]["conteos"],"snapshot109 y delta")
    check(sum(x["snapshot109"] is None for x in rr)==13,"delta 13")
    for x in rr:
        for y in x["fuente_maestra_exacta"]:
            z=ff[y["source_record"]-2]
            check(z["id"]==y["src"] and (not y.get("doi") or z["doi"].casefold()==y["doi"].casefold()),"fuente exacta")
    listed={(x["path"],x["blob"]) for x in obj(doc/"anclas-salientes.json")}
    needed=set(refs([x["evidencia_saliente_previa"] for x in rr]))
    check(needed<=listed,"prueba documental sin ancla")
    for f,h in listed:
        check(not f.startswith("/") and ".." not in Path(f).parts and blob(repo/f)==h,"ancla física "+f)
    for f,h in ANCHORS.items():check(blob(repo/R/f)==h,"ancla entrante "+f)
    # Reconstrucción exacta de las 121 series propias a partir de las listas y terminales archivados.
    rdir=R/"ronda-entrantes-dirigida-40W-20261224"
    scope=obj(repo/rdir/"alcance-autorizado.json"); man=obj(repo/rdir/"manifiesto.json")
    inn={}
    def add(id,w,ar,locator,term=True):
        check(id.casefold() not in inn,"doble recibo")
        inn[id.casefold()]=(w,str(ar),locator,term)
    for n,e in enumerate(scope["existing_receipts"]):
        if e["pilot_key"] not in scope["excluded_from_I"]:add(e["pilot_key"],e["wid"],rdir/"alcance-autorizado.json",f"$.existing_receipts[{n}]")
    by_w={e["wid"]:e["pilot_id"] for g in scope["groups"] for e in g["seeds"]}
    for n,e in enumerate(man["pages"]):
        if e["terminal"]:add(by_w[e["seed"]],e["seed"],rdir/"manifiesto.json",f"$.pages[{n}]; {e['path']}")
    f=R/"adenda-recibos-r7-completa-20261224/manifiesto.json"
    for n,e in enumerate(obj(repo/f)["pages"]):
        if e["terminal"]:add(by_w.get(e["seed"],e["seed"]),e["seed"],f,f"$.pages[{n}]; {e['path']}")
    for f in (R/"adenda-recibos-r7-dos-I-20261224/manifiesto.json",R/"adenda-recibos-r8-dos-I-20261224/manifiesto.json"):
        for n,e in enumerate(obj(repo/f)["receipts"]):
            check(e["terminal"],"recibo parcial")
            add(e["seed"],e["seed"],f,f"$.receipts[{n}]; {e['file']}")
    add("SRC-003",None,rdir/"resolucion-ECGI.json","$.result y $.resolution.sanitized",False)
    check(len(inn)==122 and len({v[0] for v in inn.values() if v[3]})==121,"terminales W exactas")
    for x in rr:
        e=x["entrada"]; w,f,l,t=inn[x["pilot_id"].casefold()]
        check((e["W"],e["path"],e["localizador"],e["estado_W"]=="TERMINAL")== (w,f,l,t) and e["blob"]==blob(repo/f),"recibo exacto por inclusión")
    check({x["pilot_id"] for x in rr if x["entrada"]["estado_W"]!="TERMINAL"}=={"SRC-003"},"única falta W")
    check({x["pilot_id"] for x in rr if x["entrada"]["estado_edicion"]!="INEQUIVOCA"}=={"SRC-003","W2056265290","W7152552949"},"tres límites edición")
    check(sum(x["entrada"].get("gestion_admin")=="CERRAR_ESPERA_DE_COBERTURA_CON_LIMITE_NO_REINTENTO" for x in rr)==3 and a["gestiones_cobertura_con_limite"]==3 and a["cierres_texto_nuevos"]==0,"límites administrativos separados")
    check(a["W_terminal"]==121 and a["edicion_inequivoca"]==119 and a["I"]==122,"denominadores")
    check(Counter(x["clase_saliente_pre_inventarios"] for x in rr)=={"B":40,"A":63,"−":2,"Ø":15,"AMB":2}==a["salientes_antes_inventarios"],"clasificación previa a inventarios")
    check([x["clase_saliente_pre_inventarios"] for x in rr[:3]]==["−","B","B"],"semillas #207")
    check(all(x["clase_saliente"] in {"B","A","−","Ø","AMB"} for x in rr),"clases exclusivas")
    category_map={"REFERENCIAS_SALIENTES_DOCUMENTADAS_ACOTADAS":"B","REVISION_ACOTADA_NEGATIVA":"−","SIN_EVIDENCIA_SALIENTE_DOCUMENTAL_DEMOSTRABLE":"A","SALIENTE_DOCUMENTADA_INDICE_INCIDENTAL":"A","SALIENTE_DOCUMENTADA_BIBLIOGRAFIA":"B","SIN_EVIDENCIA_SALIENTE_DEMOSTRABLE":"Ø","AMBIGUEDAD_EDICION_IDENTIDAD":"AMB","TRAZA_SALIENTE_INDICE_INCIDENTAL":"A","TRAZA_SALIENTE_DOCUMENTAL_ACOTADA":"B"}
    for x in rr:
        if x["posicion"]>3:
            proof=x["evidencia_saliente_previa"]
            check(x["clase_saliente_pre_inventarios"]==category_map[proof["category"]] and proof["pilot_id"]==x["pilot_id"],"clase por prueba")
        check(x["clase_saliente"]==("B" if x["inventario_impreso"] else x["clase_saliente_pre_inventarios"]),"inventario no implica otra clasificación")
        check(x["W_indice"]==x["entrada"]["W"],"W por inclusión")
        check(x["clase_saliente"] not in {"B","A","−"} or bool(list(refs(x["evidencia_saliente_previa"]))) or x["inventario_impreso"],"prueba saliente localizada")
        check(not x["evidencia_saliente_previa"].get("exhaustiva",False),"no exhaustividad previa")
    check(Counter(x["clase_saliente"] for x in rr)==a["salientes"],"conteos clases exclusivas")
    check(not any(x["adjudicacion_exhaustiva"] for x in rr) and a["exhaustividad_adjudicacion"]==0 and not a["ronda_sin_nueva_elegible_demostrada"] and a["nuevas_fuentes"]==a["nuevas_I"]==a["referencias_adjudicadas_nuevas"]==a["nuevas_consultas"]==0,"no falsa saturación/adjudicación")
    inventories={x["posicion"]:x["inventario_impreso"] for x in rr if x["inventario_impreso"]}
    for pos,i in inventories.items():
        check(rr[pos-1]["clase_saliente"]=="B" and i["estado"] in {"ENUMERADO_NO_ADJUDICADO","LOCALIZADAS_PERTINENTES_NO_ADJUDICADAS"},"inventario no adjudicado")
        j=obj(doc/i["archivo"])
        source=[x for x in j["sources"] if x.get("pilot_position",x.get("pos",x.get("position")))==pos]
        check(len(source)==1,"inventario fuente exacta")
        x=source[0]; ra=x["references"]
        check(len(ra)==i["entradas"] and len(ra)>0,"entradas inventario")
        h=x.get("git_blob",x.get("blob")); f=x.get("path")
        check(f is not None and h is not None and blob(repo/f)==h,"PDF público exacto")
        nums=[e["entry"] for e in ra]
        if i["estado"]=="ENUMERADO_NO_ADJUDICADO":check(nums==list(range(1,len(ra)+1)),"ordinal impreso de inventario")
        else:check(nums==sorted(set(nums)),"ordinal acotado no duplicado")
        check(not any(e.get("w_inferred") or e.get("doi_inferred") for e in ra),"identidades no inferidas")
    full=[x for x in inventories.values() if x["estado"]=="ENUMERADO_NO_ADJUDICADO"]
    partial=[x for x in inventories.values() if x["estado"]=="LOCALIZADAS_PERTINENTES_NO_ADJUDICADAS"]
    check(len(full)==a["inventarios_impresos"] and sum(x["entradas"] for x in full)==a["inventarios_entradas"] and len(partial)==a["cotejos_acotados"] and sum(x["entradas"] for x in partial)==a["referencias_acotadas"],"conteos inventarios separados")
    check(Counter(x["snapshot109"]["estado_saliente"]+"→"+x["clase_saliente_pre_inventarios"] for x in rr if x["snapshot109"])==s["transiciones_snapshot109"] and Counter(x["clase_saliente_pre_inventarios"] for x in rr if x["snapshot109"] is None)==s["delta13_pre_inventarios"],"transiciones y delta")
    check(sum(bool(x["fuente_maestra_exacta"]) for x in rr)==s["fuentes_maestras_exactas"]==53 and s["fuentes_maestras_sin_vinculo_exacto"]==69,"vinculación fuentes")
    inv=repo/R/"campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv"
    check(blob(inv)=="f281d75879a8c94e7334468c3f952f7e4f6a0953","ancla inventario1969")
    iv=rows(inv); check(len(iv)==1969,"inventario1969")
    z=obj(doc/"inventario-dos-ediciones.json")
    refs50=[e for x in z["sources"] for e in x["references"]]
    check(len(refs50)==50 and not any(e.get("doi_printed") or e.get("w_printed") for e in refs50),"50 sin DOI/W impreso")
    ti={normtitle(x["titulo"]) for x in iv}; tf={normtitle(x["title"]) for x in ff}
    check(not any(normtitle(e["title"]) in ti or normtitle(e["title"]) in tf for e in refs50),"0 títulos iguales 50")
    c50=obj(doc/"cruce-50-titulos.json"); check(c50["counts"]=={"references":50,"fuentes":217,"inventario":1969,"title_match_sources":0,"title_match_inventory":0,"exact_triple_matches":0,"new_decisions":0},"registro cruce título")
    
    # Validate reserved ordinals, exact match reports, and protection against invented identities.
    aa=obj(doc/"inventario-A-4-ediciones.json"); bb=obj(doc/"inventario-B-4-ediciones.json"); cc=obj(doc/"cruce-11-doi.json")
    ar=[e for x in aa["sources"] for e in x["references"]]; br=[e for x in bb["sources"] for e in x["references"]]
    check(Counter(x["status"] for x in ar)=={"AUTOR_TITULO_ANIO_LITERAL":84,"DOI_IMPRESO":67,"PENDIENTE_METADATOS_INSUFICIENTES":19,"PENDIENTE_SENSIBLE_OMITIDO":12},"A 182")
    check(Counter(x["estado"] for x in br)=={"METADATOS_MINIMOS_IMPRESOS":81,"DOI_IMPRESO":71,"RESERVA_TECNICA_SIN_DOI_NO_AMPLIAR":58,"RESERVA_SENSIBLE_NO_AMPLIAR":35,"IDENTIDAD_BIBLIOGRAFICA_NO_RESUELTA":1},"B 246")
    check(not any(x.get("doi") or x.get("autor_literal") or x.get("titulo_literal") for x in ar if x["status"]=="PENDIENTE_SENSIBLE_OMITIDO"),"A ordinal-only sin fuga")
    check(not any(x.get("doi") or x.get("autor") or x.get("titulo") or x.get("anio") for x in br if x["estado"].startswith("RESERVA")), "B reservas sin fuga")
    check(len({x["doi"] for x in br if x.get("doi")})==71 and sum(bool(x.get("doi")) for x in br)==71,"B DOI impresos")
    hits={(x["src"],x["ordinal"],x["doi"]) for x in br if isinstance(x.get("cruce_exacto"),dict) and any(x["cruce_exacto"].values())}
    check(hits=={("SRC-0224",27,"10.1109/access.2024.3456119"),("SRC-0225",9,"10.3233/ao-240032"),("SRC-0226",18,"10.1017/s0269888905000317"),("SRC-0226",60,"10.48550/arxiv.2603.22386")},"cuatro cruces DOI B")
    check(aa["cross_counts"]=={"catalog":0,"prior_doc":0,"prior_index":0,"any":0,"exact_triplet":0},"cruce A acotado")
    check(cc["counts"]["uniqueDOI"]==11 and cc["counts"]["existing_exact_DOI"]==1 and cc["counts"]["without_exact_DOI_match"]==10 and cc["counts"]["without_DOI_W"]==29,"cruce 11 DOI acotado")
    cp=obj(doc/"inventario-2-acotado.json"); check(cp["counts"]["selected"]==40 and cp["counts"]["prior_exact_five_edges"]==5 and cp["counts"]["selected_other_entries"]==35,"40 pertinentes no enumeración íntegra")
    # P2: vincular el insumo publicado, la captura anterior reconstruible y cada cruce por DOI/ordinal.
    binding=cc["input"]; ip=doc/"inventario-2-acotado.json"
    check(binding["archivo"]==ip.name and hashlib.sha256(ip.read_bytes()).hexdigest()==binding["sha256"],"huella exacta inventario publicado")
    previous=dict(cp); previous_sources=[]; expected_doi={}; expected_no={}
    def normdoi(value):
        return re.sub(r"^https?://(?:dx\.)?doi\.org/","",value.strip().casefold())
    for source in cp["sources"]:
        reconstructed={k:v for k,v in source.items() if k not in ("pilot_id","pilot_position","tipo_inventario","references")}
        reconstructed["refs"]=[]
        for e in source["references"]:
            check(e["entry"]==e["n"],"ordinal de transformación")
            reconstructed["refs"].append({k:v for k,v in e.items() if k!="entry"})
            key=(source["w"],e["entry"])
            check(key not in expected_doi and key not in expected_no,"ordinal acotado único")
            if e["doi"]:
                expected_doi[key]=(e["doi"],normdoi(e["doi"]),e["title"])
            else:
                check(not e.get("w_printed"),"sin identificador no inferido")
                expected_no[key]=(e["title"],e["authors"],e["year"])
        previous_sources.append(reconstructed)
    previous["sources"]=previous_sources
    previous_bytes=(json.dumps(previous,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
    check(hashlib.sha256(previous_bytes).hexdigest()==binding["sha256_captura_previa"],"huella captura previa reconstruida")
    check(len(expected_doi)==len(cc["results"])==11 and len(expected_no)==len(cc["noDOI"])==29,"partición exacta cruce inventario")
    actual_doi={(e["source"],e["ref"]):(e["doi"],e["key"],e["title"]) for e in cc["results"]}
    actual_no={(e["source"],e["ref"]):(e["title"],e["authors"],e["year"]) for e in cc["noDOI"]}
    check(actual_doi==expected_doi and len(actual_doi)==len(cc["results"]),"DOI y localizador exactos del cruce")
    check(actual_no==expected_no and len(actual_no)==len(cc["noDOI"]),"referencias sin DOI/W y localizador exactos")

    cr=obj(doc/"anclas-cruces.json")
    for x in cr:check(blob(repo/x["path"])==x["blob"],"ancla cruce exacta "+x["path"])
    check(len(full)==10 and a["inventarios_entradas"]==478 and len(partial)==2 and a["referencias_acotadas"]==40 and a["salientes"]=={"B":50,"A":54,"Ø":14,"−":2,"AMB":2},"cierre de consolidación exacta")
    # Five follow-up documents are strictly append-only; no changes to base instruments.
    for f,h in {"README.md":"e3cec906512253f928d4332d85603724cbad6a3c","STATUS.md":"433be963abf4829e48fc7ff16f6b2aa57f6a7f8b","incidencias/indice.md":"381850fbe503f717b64b7eb9d69da18e0c203d55","registro-investigacion/bitacora-sesiones.md":"cc1fe17041c350583d07898b87a427d3af1c659c","registro-investigacion/replicacion/fase-1-roles/README.md":"862ddac1048cc1416e9a021bf0e30020da5916e0"}.items():
        length={"README.md":36221,"STATUS.md":117384,"incidencias/indice.md":75052,"registro-investigacion/bitacora-sesiones.md":214100,"registro-investigacion/replicacion/fase-1-roles/README.md":47724}[f]
        base_prefix=(repo/f).read_bytes()[:length]
        check(gitblob(base_prefix)==h,"base seguimiento "+f)
        candidate=doc.parents[3]/f
        if candidate.exists():check(candidate.read_bytes().startswith(base_prefix),"prefijo seguimiento "+f)
    return {"PASS":True,"I":122,"W_terminal":121,"edicion_inequivoca":119,"fuentes":217,"snapshot109":109,"delta_I":13,"anclas_salientes":len(listed),"anclas_entrantes":len(ANCHORS),"anclas_cruce":len(cr),"clases":a["salientes"],"inventarios_impresos":len(full),"entradas_inventario":a["inventarios_entradas"],"cotejos_acotados":len(partial),"referencias_acotadas":a["referencias_acotadas"],"adjudicacion_exhaustiva":0,"vinculo_cruce_11_DOI":True,"sha256_inventario_2_acotado":binding["sha256"],"sha256_captura_previa_reconstruida":binding["sha256_captura_previa"]}
if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,required=True)
    parser.add_argument("--expediente",type=Path,required=True)
    parser.add_argument("--piloto-corte109",type=Path)
    args=parser.parse_args()
    print(json.dumps(verify(args.repo,args.expediente,args.piloto_corte109),sort_keys=True,ensure_ascii=False,indent=2))
