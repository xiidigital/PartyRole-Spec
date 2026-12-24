#!/usr/bin/env python3
"""Offline verifier for offline 218+127 / two E1 adenda after final confirmed prior E1 list (P2). Pure read-only."""
import argparse, collections, csv, hashlib, io, json, pathlib, re

AP=argparse.ArgumentParser()
AP.add_argument("--base", required=True, type=pathlib.Path)
AP.add_argument("--expected-base-blob", required=True)
AP.add_argument("--matrix218", required=True,nargs=6,type=pathlib.Path)
AP.add_argument("--matrix127", required=True,nargs=4,type=pathlib.Path)
AP.add_argument("--prior120", required=True,nargs=2,type=pathlib.Path)
AP.add_argument("--prior131", required=True,nargs=3,type=pathlib.Path)
AP.add_argument("--prior-ratified-ids", required=True,type=pathlib.Path,help="Canonical IDs ratified after #272; one exact ID per LF line; no comments")
AP.add_argument("--expected-prior-ratified-sha256", required=True,help="SHA256 of independently confirmed and received final nine-or-fewer list")
AP.add_argument("--adenda", required=True,type=pathlib.Path)
AP.add_argument("--adenda127", required=True,type=pathlib.Path)
AP.add_argument("--campaign", required=True,type=pathlib.Path)
a=AP.parse_args()

def require(ok, msg):
    if not ok: raise SystemExit(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode("ascii")+b"\0"+b).hexdigest()
def csvrows(s): return list(csv.DictReader(io.StringIO(s, newline="")))
def csvtext(p):
    s=p.read_text(encoding="utf-8")
    if s.startswith("#"):
        require(s.count("```csv\n")==1,"CSV note fence invalid: "+str(p))
        s=s.split("```csv\n",1)[1].split("```",1)[0]
    return s
def doi(d):
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)","",d or "",flags=re.I).strip().lower()
def wid(w):
    return (w or "").split("/")[-1]
def key(s): return doi(s.strip()).casefold()
base=a.base.read_bytes()
require(re.fullmatch(r"[0-9a-f]{40}",a.expected_base_blob) is not None,"exact expected base blob required")
require(blob(base)==a.expected_base_blob,"base blob mismatch: "+blob(base))
require(base.endswith(b"\n"),"base must end with newline; never normalize existing bytes")
base_text=base.decode("utf-8")
header=next(csv.reader(io.StringIO(base_text,newline="")))
base_rows=csvrows(base_text)
expected_header=["fecha","responsable","id","etapa1","motivo","etapa2","pendiente","duplicado_de","motivo_etapa2"]
require(header==expected_header,"base header mismatch")
require(all(None not in x and all(v is not None for v in x.values()) for x in base_rows),"malformed base")
old_keys=[key(x["id"]) for x in base_rows]
require(len(set(old_keys))==len(old_keys),"duplicate pilot IDs (do not merge automatically)")
base_set=set(old_keys)
parts=[csvrows(csvtext(p)) for p in a.matrix218]
require([len(x) for x in parts]==[40,40,40,40,40,18],"matrix218 sizes")
parts127=[csvrows(csvtext(p)) for p in a.matrix127]
require([len(x) for x in parts127]==[32,32,32,31],"matrix127 sizes")
m218=[r for part in parts for r in part]
m127=[r for part in parts127 for r in part]
require(collections.Counter(r["propuesta"] for r in m218)=={"E1":1,"P":217},"matrix218 counts")
require(collections.Counter(r["propuesta"] for r in m127)=={"E1":1,"P":126},"matrix127 counts")
e218={"W2997863742"}
d218={"W7128395248","W7148801524","W7239508244"}
e127={"W4288716088"}
e=e218|e127
d127={"SRC-S-1129","W3136796399","W4252840631","W434719937","W3184636072"}
require({r["identidad"] for r in m218 if r["propuesta"]=="E1"}==e218,"matrix218 E1 exact set")
require({r["identidad"] for r in m127 if r["propuesta"]=="E1"}==e127,"matrix127 E1 exact set")
mr={r["identidad"]:r for r in m218+m127}
require(len(mr)==345,"345 canonical identity duplicate")
require(all(mr[x]["propuesta"]=="P" and "P2" in mr[x]["motivo_individual"] for x in d127),"matrix127 independent disagreements missing")
require(all(mr[x]["propuesta"]=="P" and "P2" in mr[x]["motivo"] for x in d218),"matrix218 P2 disagreements missing")
def norm(r):
    return {"identidad":r["identidad"],"id_openalex":r["id_openalex_respuesta"],"doi_primario":r["doi_primario"],"doi_esperado":r.get("doi_solicitado",r.get("doi_esperado")),"fila_fisica":r.get("linea_fisica_inicio",""),"archivo_json":r["archivo_json"],"indice_json":r["indice_resultado_0"],"sha256_respuesta":r["sha256_respuesta"],"sha256_resumen_utf8":r["sha256_resumen_utf8"],"titulo":r["titulo"],"estado_historico":r["decision_previa"],"propuesta":r["propuesta"],"motivo_revision":r.get("motivo",r.get("motivo_individual"))}
matrix=[norm(r) for r in m218+m127];m={r["identidad"]:r for r in matrix}
require(all(r["estado_historico"]=="P" for r in matrix),"historical status changed")
p120=[r for p in a.prior120 for r in csvrows(csvtext(p))]
p131=[r for p in a.prior131 for r in csvrows(csvtext(p))]
require(len(p120)==120 and len(p131)==131,"prior block sizes")
require(len({r["identidad"] for r in p120+p131})==251,"prior canonical duplicate")
prior_candidates={"W2000753814","W2071647554","W2157451148","W2234660643","W2299131875","W2325860717","W2338242991","SRC-S-0254","W4411143959","W4416563770"}
known_retired={"W2071647554","W2325860717"}
# Confirmed final P2 list comes from root after real merge; never infer its count from prior proposal.
lb=a.prior_ratified_ids.read_bytes()
require(re.fullmatch(r"[0-9a-f]{64}",a.expected_prior_ratified_sha256) is not None and sha(lb)==a.expected_prior_ratified_sha256,"final ratified list SHA mismatch")
lines=lb.decode("utf-8").splitlines()
require(all(s and s==s.strip() for s in lines),"noncanonical list lines")
prior_e=set(lines)
expected_final={"W2000753814","W2157451148","SRC-S-0254","W4416563770"}
require(len(lines)==len(prior_e) and prior_e==expected_final and not prior_e&known_retired,"final ratified list must match four P2-approved canonical IDs")
rejected=prior_candidates-prior_e
p_e={r["identidad"] for r in p120+p131 if r["propuesta"]=="E1"}
require(prior_e<=p_e<=prior_candidates,"prior matrices proposed E1 set incompatible with confirmed final list")
def aliases(r):return {key(v) for v in [r.get("identidad"),r.get("id_openalex"),r.get("id_openalex_respuesta"),r.get("id_openalex_solicitado"),r.get("doi_primario"),r.get("doi_esperado"),r.get("doi_solicitado"),r.get("id_grupo")] if v}
groups=[p120,p131,m218,m127];sets=[set().union(*(aliases(r) for r in group)) for group in groups]
require(all(not sets[i]&sets[j] for i in range(4) for j in range(i+1,4)),"block identity/W/DOI/alias overlap")
prior_proven=0
for z in p120+p131:
    if z["identidad"] not in prior_candidates: continue
    hits=[row for row in base_rows if key(row["id"]) in aliases(z)]
    if z["identidad"] in rejected:
        require(len(hits)<=1 and all(h["etapa1"]=="P" and h["etapa2"]=="" for h in hits),"nonratified prior ID must remain P: "+z["identidad"])
        continue
    require(len(hits)==1 and hits[0]["etapa1"]=="E1" and hits[0]["etapa2"]=="","ratified prior E1 not yet present or ambiguous: "+z["identidad"])
    prior_proven+=1
require(prior_proven==len(prior_e),"prior 251 exact ratified list not integrated")
source={}
with (a.campaign/"adjudicacion-semantica-1708.csv").open(encoding="utf-8",newline="") as f:
    rr=csv.DictReader(f); prev=rr.line_num
    for ordinal,r in enumerate(rr,2):
        first=prev+1; prev=rr.line_num
        if r["identidad"] in m:
            require(r["identidad"] not in source,"duplicate campaign identity")
            source[r["identidad"]]=(first,r)
            z=mr[r["identidad"]]
            require(str(ordinal)==z["ordinal_registro_csv_mas_cabecera"] and (not z.get("linea_fisica_inicio") or str(first)==z["linea_fisica_inicio"]) and r["id_grupo"]==z["id_grupo"] and r["id_openalex_solicitado"]==z["id_openalex_solicitado"],"canonical / ordinal / physical locator changed "+r["identidad"])
            if not z.get("linea_fisica_inicio"):m[r["identidad"]]["fila_fisica"]=str(first)
require(set(source)==set(m),"campaign ID coverage mismatch")
cache={}
title_variants={}
for x,r in m.items():
    line,s=source[x]
    require(str(line)==r["fila_fisica"] and s["decision_semantica"]=="P","physical row / historical P mismatch "+x)
    require(s["archivo_json"]==r["archivo_json"] and s["sha256_respuesta"]==r["sha256_respuesta"] and s["sha256_resumen_utf8"]==r["sha256_resumen_utf8"],"campaign locator/digest mismatch "+x)
    require(s["doi_esperado"]==r["doi_esperado"] and doi(s["doi_respuesta_primario"])==doi(r["doi_primario"]) and s["id_openalex_respuesta"]==r["id_openalex"],"campaign DOI/W mismatch "+x)
    rel=pathlib.PurePosixPath(r["archivo_json"])
    require(not rel.is_absolute() and ".." not in rel.parts and rel.parts[:2]==("responses","raw"),"noncampaign path")
    if rel not in cache:
        b=(a.campaign/rel).read_bytes()
        cache[rel]=(sha(b),json.loads(b))
    digest,j=cache[rel]
    require(digest==r["sha256_respuesta"],"raw hash mismatch "+x)
    n=int(r["indice_json"])
    require(0<=n<len(j["results"]),"raw index out of range")
    item=j["results"][n]
    require(wid(item["id"])==r["id_openalex"] and doi(item.get("doi"))==doi(r["doi_primario"]),"raw W/DOI mismatch "+x)
    require(item["title"]==s["titulo_respuesta"],"raw title differs from campaign response "+x)
    if item["title"]!=r["titulo"]:
        require(x in {"SRC-S-1064","SRC-S-1098","W4391591831"} and r["propuesta"]=="P" and r["titulo"]==s["titulo_capturado"],"unexpected matrix title variant "+x)
        title_variants[x]={"captured":r["titulo"],"raw":item["title"],"status":"P"}

    inv=item.get("abstract_inverted_index")
    require(isinstance(inv,dict) and bool(inv),"missing abstract "+x)
    pairs=sorted((i,w) for w,positions in inv.items() for i in positions)
    if x in {z["identidad"] for z in m127}:
        require([i for i,w in pairs]==list(range(len(pairs))),"noncontiguous abstract "+x)
    ab=" ".join(w for i,w in pairs)
    require(sha(ab.encode("utf-8"))==r["sha256_resumen_utf8"] and ab==s["resumen_reconstruido"],"reconstructed abstract mismatch "+x)
require(set(title_variants)=={"SRC-S-1064","SRC-S-1098","W4391591831"},"expected captured/raw title variants mismatch")
ad_text=csvtext(a.adenda); ad127_text=csvtext(a.adenda127)
require(next(csv.reader(io.StringIO(ad_text,newline="")))==expected_header and next(csv.reader(io.StringIO(ad127_text,newline="")))==expected_header,"append header mismatch")
ad218=csvrows(ad_text);ad127=csvrows(ad127_text)
require(len(ad218)==1 and {r["id"] for r in ad218}==e218,"adenda218 exact set")
require(len(ad127)==1 and {r["id"] for r in ad127}==e127,"adenda127 exact set")
ad=ad218+ad127
require(len(ad)==2 and len({r["id"] for r in ad})==2,"adenda disjunction")
for r in ad:
    x=r["id"]
    require(r["etapa1"]=="E1" and all(r[k]=="" for k in ["etapa2","pendiente","duplicado_de","motivo_etapa2"]),"wrong stage / nonempty fields "+x)
    require(r["motivo"].strip() and None not in r and all(v is not None for v in r.values()),"malformed E1 row "+x)
    aliases={key(v) for v in [x,m[x]["id_openalex"],m[x]["doi_primario"],m[x]["doi_esperado"]] if v}
    require(not aliases.intersection(base_set),"E1 identity/DOI already in exact base "+x)
# Create proposed appended bytes in memory only. Match historical record line ending, preserve prefix literally.
newline="\r\n" if base.endswith(b"\r\n") else "\n"
buf=io.StringIO(newline="")
w=csv.DictWriter(buf,fieldnames=expected_header,lineterminator=newline,quoting=csv.QUOTE_MINIMAL)
w.writerows(ad)
tail=buf.getvalue().encode("utf-8")
result=base+tail
after=csvrows(result.decode("utf-8"))
require(result[:len(base)]==base and after[:len(base_rows)]==base_rows and after[len(base_rows):]==ad,"byte prefix / append invariant")
require(len(after)==len(base_rows)+2,"append length")
count=lambda rr, k: dict(collections.Counter(x[k] for x in rr))
require(count(base_rows,"etapa2").get("I",0)==count(after,"etapa2").get("I",0),"I count changed")
print(json.dumps({"base_blob":blob(base),"base_sha256":sha(base),"base_bytes":len(base),"base_rows":len(base_rows),"base_etapa1":count(base_rows,"etapa1"),"base_etapa2":count(base_rows,"etapa2"),"matrix218":218,"matrix127":127,"validated_raw":345,"matrix_E1":2,"matrix_P":343,"prior_251_integrated_E1":prior_proven,"cross_block_alias_overlap":0,"prior_P2_preserved":sorted(rejected),"prior_ratified_list_sha256":sha(lb),"title_variants_P":title_variants,"append_rows":len(ad),"after_rows":len(after),"after_etapa1":count(after,"etapa1"),"after_etapa2":count(after,"etapa2"),"after_blob_in_memory":blob(result),"after_sha256_in_memory":sha(result),"append_sha256":sha(tail),"prefix_byte_exact":True,"written":False},ensure_ascii=False,indent=2))
