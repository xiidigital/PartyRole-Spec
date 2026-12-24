#!/usr/bin/env python3
"""Offline verifier for two offline blocks 120+131 / ten E1 adendas. Pure read-only."""
import argparse, collections, csv, hashlib, io, json, pathlib, re

AP=argparse.ArgumentParser()
AP.add_argument("--base", required=True, type=pathlib.Path)
AP.add_argument("--expected-base-blob", required=True)
AP.add_argument("--matrix1", required=True,type=pathlib.Path)
AP.add_argument("--matrix2", required=True,type=pathlib.Path)
AP.add_argument("--matrix131", required=True,nargs=3,type=pathlib.Path)
AP.add_argument("--adenda", required=True,type=pathlib.Path)
AP.add_argument("--adenda131", required=True,type=pathlib.Path)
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
matrix1=csvrows(csvtext(a.matrix1));matrix2=csvrows(csvtext(a.matrix2))
require(len(matrix1)==60 and len(matrix2)==60,"matrix120 parts must be 60 each")
matrix120=matrix1+matrix2
parts131=[csvrows(csvtext(p)) for p in a.matrix131]
require([len(x) for x in parts131]==[45,45,41],"matrix131 parts must be 45/45/41")
matrix131raw=[r for part in parts131 for r in part]
e120={"W2000753814","W2071647554","W2157451148","W2234660643","W2299131875","W2325860717","W2338242991"}
e131={"SRC-S-0254","W4411143959","W4416563770"}
d120={"W2042063428","W2104589278","W2134606428"}
d131={"W4391957742"}
require(collections.Counter(r["propuesta"] for r in matrix120)=={"E1":7,"P":113},"matrix120 counts")
require(collections.Counter(r["propuesta"] for r in matrix131raw)=={"E1":3,"P":128},"matrix131 counts")
require({r["identidad"] for r in matrix120 if r["propuesta"]=="E1"}==e120,"matrix120 E1 exact set")
require({r["identidad"] for r in matrix131raw if r["propuesta"]=="E1"}==e131,"matrix131 E1 exact set")
m120={r["identidad"]:r for r in matrix120}
m131raw={r["identidad"]:r for r in matrix131raw}
require(len(m120)==120 and len(m131raw)==131 and not set(m120)&set(m131raw),"duplicate or overlapping identities")
require(all(m120[x]["propuesta"]=="P" and "discrepancia" in m120[x]["motivo_revision"] for x in d120),"matrix120 disagreement lost")
require(all(m131raw[x]["propuesta"]=="P" and "discrepancia" in m131raw[x]["motivo"] for x in d131),"matrix131 disagreement lost")
# Canonical campaign identity can be SRC-S-*; preserve distinct W/DOI aliases for equivalence checks.
canon=m131raw["SRC-S-0254"]
require(canon["id_grupo"]=="SRC-S-0254" and canon["id_openalex_respuesta"]=="W3169639103" and canon["id_openalex_solicitado"]=="W3169639103" and doi(canon["doi_primario"])=="10.14483/23448350.17644","canonical grouped identity changed")
matrix131=[{"identidad":r["identidad"],"id_openalex":r["id_openalex_respuesta"],"doi_primario":r["doi_primario"],"doi_esperado":r["doi_solicitado"],"fila_fisica":r["linea_fisica_inicio"],"archivo_json":r["archivo_json"],"indice_json":r["indice_resultado_0"],"sha256_respuesta":r["sha256_respuesta"],"sha256_resumen_utf8":r["sha256_resumen_utf8"],"titulo":r["titulo"],"estado_historico":r["decision_previa"],"propuesta":r["propuesta"],"motivo_revision":r["motivo"]} for r in matrix131raw]
matrix=matrix120+matrix131;m={r["identidad"]:r for r in matrix}
def aliases(r):
    return {key(v) for v in (r["identidad"],r["id_openalex"],r["doi_primario"],r["doi_esperado"]) if v}
a120=set().union(*(aliases(r) for r in matrix120));a131=set().union(*(aliases(r) for r in matrix131))
require(not a120&a131,"cross-block alias intersection")
require(all(r["estado_historico"]=="P" for r in matrix),"historical status changed")
source={}
with (a.campaign/"adjudicacion-semantica-1708.csv").open(encoding="utf-8",newline="") as f:
    rr=csv.DictReader(f); prev=rr.line_num
    for ordinal,r in enumerate(rr,2):
        first=prev+1; prev=rr.line_num
        if r["identidad"] in m:
            require(r["identidad"] not in source,"duplicate campaign identity")
            source[r["identidad"]]=(rr.line_num if r["identidad"] in m120 else first,r)
            if r["identidad"] in m131raw:
                z=m131raw[r["identidad"]]
                require(str(ordinal)==z["ordinal_registro_csv_mas_cabecera"] and str(first)==z["linea_fisica_inicio"] and r["id_grupo"]==z["id_grupo"] and r["id_openalex_solicitado"]==z["id_openalex_solicitado"],"matrix131 canonical / ordinal / physical locator changed "+r["identidad"])
require(set(source)==set(m),"campaign ID coverage mismatch")
cache={}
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
    require(wid(item["id"])==r["id_openalex"] and doi(item.get("doi"))==doi(r["doi_primario"]) and item["title"]==r["titulo"],"raw subject mismatch "+x)
    inv=item.get("abstract_inverted_index")
    require(isinstance(inv,dict) and bool(inv),"missing abstract "+x)
    pairs=sorted((i,w) for w,positions in inv.items() for i in positions)
    ab=" ".join(w for i,w in pairs)
    require(sha(ab.encode("utf-8"))==r["sha256_resumen_utf8"] and ab==s["resumen_reconstruido"],"reconstructed abstract mismatch "+x)
ad_text=csvtext(a.adenda)
ad131_text=csvtext(a.adenda131)
require(next(csv.reader(io.StringIO(ad_text,newline="")))==expected_header and next(csv.reader(io.StringIO(ad131_text,newline="")))==expected_header,"append header mismatch")
ad120=csvrows(ad_text);ad131=csvrows(ad131_text)
require(len(ad120)==7 and {r["id"] for r in ad120}==e120,"adenda120 set mismatch")
require(len(ad131)==3 and {r["id"] for r in ad131}==e131,"adenda131 set mismatch")
ad=ad120+ad131
require(len(ad)==10 and len({r["id"] for r in ad})==10,"adenda exact count")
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
require(len(after)==len(base_rows)+10,"append length")
count=lambda rr, k: dict(collections.Counter(x[k] for x in rr))
require(count(base_rows,"etapa2").get("I",0)==count(after,"etapa2").get("I",0),"I count changed")
print(json.dumps({"base_blob":blob(base),"base_sha256":sha(base),"base_bytes":len(base),"base_rows":len(base_rows),"base_etapa1":count(base_rows,"etapa1"),"base_etapa2":count(base_rows,"etapa2"),"matrix120":120,"matrix131":131,"validated_raw":251,"matrix_E1":10,"matrix_P":241,"disagreements":sorted(d120|d131),"cross_block_alias_overlap":0,"append_rows":len(ad),"after_rows":len(after),"after_etapa1":count(after,"etapa1"),"after_etapa2":count(after,"etapa2"),"after_blob_in_memory":blob(result),"after_sha256_in_memory":sha(result),"append_sha256":sha(tail),"prefix_byte_exact":True,"written":False},ensure_ascii=False,indent=2))
