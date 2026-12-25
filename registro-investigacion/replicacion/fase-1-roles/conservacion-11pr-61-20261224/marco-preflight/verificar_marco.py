#!/usr/bin/env python3
"""Preflight del MARCO documental, no validador final de los payloads.
Sin red ni Git. No reabre fuentes, no coteja licencia/bytes nuevos ni cierra P1.
"""
import argparse, collections, copy, csv, hashlib, io, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parent
TARGET={
  "inventario-origen.tsv": "9f9d390ff8f353b816f02d8783daa914b823e7db38892b2ad9edb625fce8a259",
  "mapa-clasificacion-base.tsv": "4544c734bff4863e97ddd7194c2146018c514c80553eef9f501dff94dcbb99b9",
  "union-identidades-auditoria.tsv": "ec13a0038c9841cb684ae3e0f76ad85c146e5baa438050d1afc58cf8f746d64f",
  "heads.json": "e92b15c7f53b305aece38c3d648853259d0ef79300871d1fc8c27632777fc76c",
  "objetos.json": "b11b4f8de705b9d0049c55528b0c0bc5d41b74720ae7e435e1dd4a578b222277",
  "comunes.json": "3b64d30263b3f14978d5444ca66452eaf48d25dae34f0df40646da8ee851ecd0",
  "comunes-traza.json": "fb267a3ce8bf2c534db8f76b2fd85f0771a47d66e7fa5fc928e8552fdf18d36f",
  "mapa-provisional.json": "e7c9704eacb08b1e9ec83974fba5a7fc611edefc75b3cc7edd1d1416c0051253",
  "union-identidades.json": "4e8a7abf337980f895a856bee93a2dc7050086c2c73feff5dbc9342a02e009fa"
}
PRS={148,152,175,186,194,195,196,200,204,218,229}
CATS={"EXACTO_CANDIDATO":40,"DERIVADO":10,"VERIFICADOR_ADAPTAR":3,"REFERENCIA":4,"RESCATE":4}
COMMONS={"STATUS.md","incidencias/indice.md","registro-investigacion/bitacora-sesiones.md","ref/README.md","02-bibliografia/fuentes.csv","02-bibliografia/registro-fuentes.md"}
BLOB=re.compile(r"^[0-9a-f]{40}$")
HEX256=re.compile(r"^[0-9a-f]{64}$")
def req(ok, msg):
    if not ok: raise ValueError(msg)
def read(path):
    q=(ROOT/path).resolve(); req(q.is_relative_to(ROOT),"ruta fuera del marco")
    return q.read_bytes()
def tsv(b): return list(csv.DictReader(io.StringIO(b.decode("utf-8")),delimiter="\t"))
def sha(b): return hashlib.sha256(b).hexdigest()
def is_rel(s):
    return isinstance(s,str) and s and "\\" not in s and not pathlib.PurePosixPath(s).is_absolute() and all(x not in ("", ".", "..") for x in s.split("/"))
def group(rows,key):
    a=collections.defaultdict(list)
    for x in rows:a[key(x)].append(x)
    return a
def unique(rows,key,msg):
    g=group(rows,key);req(all(len(v)==1 for v in g.values()),msg);return {k:v[0] for k,v in g.items()}
def verify(inv,base,heads,objects,commons,trace,maps,union,union_tsv):
    I=unique(inv,lambda x:(int(x["PR"]),x["RUTA"]),"inventario duplicado")
    C=unique(base,lambda x:(int(x["PR"]),x["RUTA_ORIGEN"]),"clasificación duplicada")
    M=unique(maps,lambda x:(x["pr"],x["origin_path"]),"mapa duplicado")
    req(len(I)==61 and set(I)==set(C)==set(M),"61 rutas exactas")
    H=unique(heads,lambda x:x["pr"],"head duplicado")
    req(set(H)==PRS and len(H)==11 and {k[0] for k in I}==PRS,"11 heads")
    for x in H.values():
        req(BLOB.fullmatch(x["head"]) and x["custody_review_pending"] is True,"P1 de custodia abierto")
        req(bool(x["review_findings"]) and all(y["severity"]=="P1" and y["state"]=="OPEN" for y in x["review_findings"]),"P1 identificado")
    byblob=collections.defaultdict(set); dests=set()
    for k,v in I.items():
        c=C[k];m=M[k]; p=k[1]; b=v["BLOB_RAMA"]
        req(is_rel(p) and BLOB.fullmatch(b) and v["ESTADO_MAIN"]=="404","origen auditado")
        req(c["BLOB_PUBLICO"]==b==m["origin_blob"] and c["HEAD"]==m["head"]==H[k[0]]["head"],"equivalencia origen/head")
        req(c["CATEGORIA_PROVISIONAL"]==m["category_provisional"] and c["CLASE_ORIGEN"]==m["origin_class"],"categoría provisional exacta")
        req(c["P1"]=="P1_ABIERTO" and c["ADJUDICACION"]=="NO_NUEVA_DECISION" and m["p1"]=="ABIERTO" and m["new_decision"] is False,"P1 y selección intactos")
        req(m["source_url"]==f"https://github.com/xiidigital/PartyRole-Spec/blob/{m['head']}/{p}","URL pública por head")
        byblob[b].add(k)
        state=m["payload_state"]; cat=m["category_provisional"]
        if cat=="RESCATE":
            req(state=="RESCATE_SEPARADO_SIN_PAYLOAD_MARCO" and "destination_provisional" not in m,"rescate separado no duplicado")
        elif state=="PAYLOAD_NOTAS_VALIDADO_OFFLINE":
            req(m["pr"] in {175,152,148},"grupo local 12")
            if cat=="REFERENCIA":
                req(m["destination_provisional"] is None,"referencia no es copia")
                d=m["reference_card_provisional"]; db=m["reference_card_blob"]; dh=m["reference_card_sha256"]; n=m["reference_card_bytes"]
                req(db!=b,"tarjeta no original")
            else:
                req(m["identity_reviewed_locally"] is True,"identidad revisión local")
                d=m["destination_provisional"]; db=m["destination_blob_provisional"]; dh=m["destination_sha256_provisional"]; n=m["destination_bytes_provisional"]
                req((db==b)==(cat=="EXACTO_CANDIDATO"),"copia exacta vs derivación")
            req(is_rel(d) and d.startswith("registro-investigacion/replicacion/conservacion-historica-11pr-20261224/") and d not in dests,"destino local único")
            req(BLOB.fullmatch(db) and HEX256.fullmatch(dh) and n>0,"huellas de preflight local")
            dests.add(d)
        else:
            req(state=="PENDIENTE_INTEGRADOR" and "destination_provisional" not in m,"payload no confirmado")
    req(collections.Counter(x["category_provisional"] for x in maps)==CATS,"40/10/3/4/4")
    req(collections.Counter(x["payload_state"] for x in maps)=={"PAYLOAD_NOTAS_VALIDADO_OFFLINE":12,"PENDIENTE_INTEGRADOR":45,"RESCATE_SEPARADO_SIN_PAYLOAD_MARCO":4},"12/45/4")
    O=unique(objects,lambda x:x["origin_blob"],"objeto duplicado")
    req(len(byblob)==57 and set(O)==set(byblob),"57 blobs")
    for b,x in O.items():
        r=[(q["pr"],q["path"]) for q in x["origins"]]
        req(len(r)==len(set(r)) and set(r)==byblob[b],"grupo de rutas del blob")
        cls={(q["pr"],q["path"],q["category"]) for q in x["clasificacion_por_ruta"]}
        req(len(cls)==len(x["clasificacion_por_ruta"]) and cls=={(k[0],k[1],M[k]["category_provisional"]) for k in byblob[b]},"clasificación por ruta")
    CC=unique(commons,lambda x:x["path"],"maestro duplicado")
    req(set(CC)==COMMONS and len(CC)==6,"seis maestros")
    for c in CC.values():
        req(c["mode"]=="INTACTO" and c["base_blob"]==c["candidate_blob"] and BLOB.fullmatch(c["base_blob"]) and c["adenda_reviewed"] is False,"maestros intactos")
    req({x["pr"] for x in trace["per_pr"]}==PRS and len(trace["per_pr"])==11,"traza de 11 PR")
    req([trace[k] for k in ("occurrences","distinct_paths","added_lines","nonblank_added_lines","distinct_added_texts","removed_lines","literal_match_in_main")]==[27,6,159,74,61,2,0],"27 modificaciones y 74 líneas comunes")
    U=unique(union,lambda x:x["w"],"W duplicada")
    UT=unique(union_tsv,lambda x:x["W"],"W duplicada en auditoría")
    req(len(U)==290 and set(U)==set(UT),"290 W exactas")
    for w,x in U.items():
        t=UT[w];actual=t["ESTADO_PILOTO"];st="SIN_FILA" if actual=="SIN_FILA" else "A_EXISTENTE" if actual=="A" else "DEFINITIVA_EXISTENTE"
        req(x["status"]==st and x["decision_literal"]==(None if st=="SIN_FILA" else actual) and x["pilot_id"]==(None if st=="SIN_FILA" else w) and x["new_decision"] is False,"estado literal existente")
        req(x["doi"]==(t["DOI"] or None),"DOI exacto")
        pairs=[(q["pr"],q["path"]) for q in x["origins"]]
        req(len(pairs)==len(set(pairs)) and all(z in I for z in pairs),"procedencia de unión")
        orig=[str(q["pr"])+(f":{q['ordinal']}" if q["ordinal"] is not None else "") for q in x["origins"]]
        req(orig==t["ORIGENES_PR_ORDINAL"].split(","),"orígenes/ordinales exactos")
    req(collections.Counter(x["status"] for x in union)=={"SIN_FILA":260,"A_EXISTENTE":3,"DEFINITIVA_EXISTENTE":27},"27/3/260")
    req(collections.Counter(x["decision_literal"] for x in union)=={None:260,"I":22,"E1":4,"A":3,"D":1},"decisiones literales")
    req(sum(len(x["origins"]) for x in union)==293 and len({x["doi"] for x in union if x["doi"]})==205,"293 ocurrencias y 205 DOI")
    return {"rutas":61,"blobs":57,"heads":11,"maestros":6,"modificaciones":27,"lineas_no_vacias":74,"union":290,"existentes_definitivas":27,"existentes_A":3,"sin_piloto":260,"payload_notas_validado_local":12,"pendiente_integrador":45,"rescate_separado":4,"P1_resueltos":0}
def negatives(args):
    cases=[
        ("ruta",lambda i,b,h,o,c,t,m,u,ut:m[0].update(origin_path="../no")),
        ("blob",lambda i,b,h,o,c,t,m,u,ut:m[0].update(origin_blob="0"*40)),
        ("head",lambda i,b,h,o,c,t,m,u,ut:m[0].update(head="0"*40)),
        ("duplicado",lambda i,b,h,o,c,t,m,u,ut:m.append(copy.deepcopy(m[0]))),
        ("categoría",lambda i,b,h,o,c,t,m,u,ut:m[0].update(category_provisional="DERIVADO")),
        ("grupo_blob",lambda i,b,h,o,c,t,m,u,ut:o[0]["origins"].clear()),
        ("rescate",lambda i,b,h,o,c,t,m,u,ut:next(x for x in m if x["category_provisional"]=="RESCATE").update(destination_provisional="registro-investigacion/no")),
        ("maestro",lambda i,b,h,o,c,t,m,u,ut:c[0].update(mode="ADENDA")),
        ("líneas",lambda i,b,h,o,c,t,m,u,ut:t.update(nonblank_added_lines=75)),
        ("W duplicada",lambda i,b,h,o,c,t,m,u,ut:u.append(copy.deepcopy(u[0]))),
        ("nueva decisión",lambda i,b,h,o,c,t,m,u,ut:u[0].update(new_decision=True)),
        ("origen",lambda i,b,h,o,c,t,m,u,ut:u[0]["origins"][0].update(ordinal=0))
    ];out=[]
    for name,mut in cases:
        a=copy.deepcopy(args);mut(*a)
        try:verify(*a)
        except (ValueError,KeyError,TypeError):out.append(name)
        else:raise AssertionError("Negativo aceptado: "+name)
    return out
def main():
    p=argparse.ArgumentParser();p.add_argument("--self-test",action="store_true");opts=p.parse_args()
    for name,digest in TARGET.items():req(sha(read(name))==digest,"ancla congelada: "+name)
    args=(tsv(read("inventario-origen.tsv")),tsv(read("mapa-clasificacion-base.tsv")),json.loads(read("heads.json")),json.loads(read("objetos.json")),json.loads(read("comunes.json")),json.loads(read("comunes-traza.json")),json.loads(read("mapa-provisional.json")),json.loads(read("union-identidades.json")),tsv(read("union-identidades-auditoria.tsv")))
    result=verify(*args)
    if opts.self_test:result["negativos"]=negatives(args)
    result["alcance"]="preflight marco solamente, no valida nuevos payloads ni fuentes/base de checkout"
    print(json.dumps(result,sort_keys=True,indent=2,ensure_ascii=False))
if __name__=="__main__": main()
