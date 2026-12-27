#!/usr/bin/env python3
"""Verifica el expediente desde árboles y blobs Git, sin materializar LFS."""
from __future__ import annotations
import argparse, csv, hashlib, io, json, subprocess
from pathlib import Path

BASE="49813c779a87869b146a6439b17ee56db4311681"
FOLDER="registro-investigacion/replicacion/fase-1-roles/e05-diez-cotejos-textuales-20261227"
PILOT="registro-investigacion/piloto.csv"
SOURCES="02-bibliografia/fuentes.csv"
COHORT="registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv"
INVENTORY="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv"
ALIAS="registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv"
EXPECTED_PATHS={
 "02-bibliografia/fuentes.csv","STATUS.md","registro-investigacion/bitacora-sesiones.md",
 "incidencias/indice.md",PILOT,
 f"{FOLDER}/README.md",f"{FOLDER}/decisiones.csv",f"{FOLDER}/manifest.json",
 f"{FOLDER}/controles.csv",f"{FOLDER}/verificar.py",f"{FOLDER}/SHA256SUMS.txt",
}
EXPECTED={
 "SRC-007":("SRC-0421","I","W1997077913","99b117f095fd65db7de653dded11117dc9cc7052270d6973400c06d7e82f04f7"),
 "W3138187926":("SRC-0422","I","W3138187926","0787f76bd706b8e258b42b314fa76d509537e25f2af9034204bc76f37a146518"),
 "W2912402120":("SRC-0423","I","W2912402120","114856590db3817c5c6077e51188c915d636be85ac09d24d5daae9618b1ade79"),
 "W2793890341":("SRC-0424","I","W2793890341","07e02cc2e51fc48174292db57397b7b01fc51b2cc1dcd38f6ca44ea9fb3b11a3"),
 "W2572491855":("SRC-0425","I","W2572491855","728bf8990f3fdbcc8c37325f9e7e5f38d338d36955e588dbee22547614c850bd"),
 "W2048180810":("SRC-0426","I","W2048180810","ef8af0f571a3c6246a5b4bf82883b0445f6fc37ab51835da7fcddcd6e1160cf8"),
 "W1480865297":("SRC-0427","E1","W1480865297","3950839ef14c7ee3d1452423da89d5146aa7682b55fa1c89515e2de37b796190"),
 "W2696953578":("SRC-0428","I","W2696953578","8d05d298751561d998b53402ec3a48621a04cb5af7dd78393bf45a65f54c43ba"),
 "W2303689427":("SRC-0429","I","W2303689427","e314a9cb2ba05d24add3f3f3726f3ef134479a9ee803be41d981d24959721c88"),
 "SRC-S-1071":("SRC-0430","I","W4213418540","b7409f9c580df3c18dca8ca781671d72afc18866ea77a321a0c478d81595bd91"),
}
EXPECTED_BASE_HASHES={
 "SRC-S-0707":"8b563b199323e804490ba034e216ffa965cd8021cd974f787af86889d17ac801"
}
def git(repo:Path,*args:str)->bytes:
 return subprocess.check_output(["git","-C",str(repo),*args])
def tree(repo:Path,rev:str):
 out={}
 raw=git(repo,"ls-tree","-r","-z","--full-tree",rev)
 for rec in raw.split(b"\0"):
  if not rec:continue
  meta,path=rec.split(b"\t",1)
  mode,kind,oid=meta.decode("ascii").split()
  out[path.decode("utf-8")]=(mode,kind,oid)
 return out
def blob(repo:Path,entries,rel:str)->bytes:
 e=entries.get(rel)
 if not e or e[1]!="blob":raise SystemExit("FAIL: blob versionado ausente "+rel)
 return git(repo,"cat-file","blob",e[2])
def sha(b:bytes)->str:return hashlib.sha256(b).hexdigest()
def rows(b:bytes):
 parsed=list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"))))
 if any(None in r for r in parsed):raise SystemExit("FAIL: CSV con campos fuera del encabezado")
 return parsed
def check(ok:bool,msg:str):
 if not ok:raise SystemExit("FAIL: "+msg)
 print("OK: "+msg)
def negative(name:str,accepted:bool):
 check(not accepted,"control negativo rechaza "+name)

ap=argparse.ArgumentParser()
ap.add_argument("--repo",default=".",help="repositorio con el commit base")
ap.add_argument("--tree",default=".",help="repositorio con el HEAD candidato")
a=ap.parse_args()
repo,work=Path(a.repo).resolve(),Path(a.tree).resolve()
base=tree(repo,BASE)
head=git(work,"rev-parse","--verify","HEAD^{commit}").decode().strip()
cand=tree(work,"HEAD")
check(bool(head),"HEAD candidato es un commit")
manifest=json.loads(blob(work,cand,FOLDER+"/manifest.json").decode("utf-8"))
check(manifest["base_commit"]==BASE,"base fijada exactamente en #435")
check(manifest["base_tree"]==git(repo,"rev-parse",BASE+"^{tree}").decode().strip(),"árbol base coincide con #435")
changed={p for p in set(base)|set(cand) if base.get(p)!=cand.get(p)}
check(changed==EXPECTED_PATHS,"solo cambian las 11 rutas declaradas")
for p,digest in manifest["base_inputs"].items():
 check(sha(blob(repo,base,p))==digest,"hash del insumo congelado "+p)
check(sha(blob(repo,base,COHORT))==sha(blob(work,cand,COHORT)),"cohorte congelada permanece idéntica")

base_p=rows(blob(repo,base,PILOT)); now_p=rows(blob(work,cand,PILOT))
base_s=rows(blob(repo,base,SOURCES)); now_s=rows(blob(work,cand,SOURCES))
check(len(base_p)==875 and len(now_p)==885,"piloto pasa de 875 a 885 filas")
check(len(base_s)==403 and len(now_s)==413,"catálogo pasa de 403 a 413 filas")
check(now_p[:len(base_p)]==base_p,"prefijo anterior del piloto idéntico")
check(now_s[:len(base_s)]==base_s,"prefijo anterior del catálogo idéntico")
newp=now_p[len(base_p):]; news=now_s[len(base_s):]
check(len(newp)==10 and len(news)==10,"diez filas nuevas en cada maestro")
check(len({r["id"] for r in now_p})==len(now_p),"identidades de piloto únicas")
check(len({r["id"] for r in now_s})==len(now_s),"IDs del catálogo únicos")
check({r["id"] for r in news}=={v[0] for v in EXPECTED.values()},"IDs de fuente SRC-0421 a SRC-0430 exactos")
def normalize_doi(value:str)->str:
 return value.strip().lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
base_dois={normalize_doi(r["doi"]) for r in base_s if r["doi"]}
new_dois=[normalize_doi(r["doi"]) for r in news if r["doi"]]
check(len(new_dois)==len(set(new_dois)) and not (set(new_dois)&base_dois),"DOI nuevos únicos y sin fila previa")
check({r["id"] for r in newp}==set(EXPECTED),"diez claves de piloto exactas y sin W duplicados")
for r in newp:
 check(r["etapa1"]=="P" and r["etapa2"]==EXPECTED[r["id"]][1],"estado de etapa para "+r["id"])
 check(r["responsable"]=="César Benjamín","responsable atribuido a cuenta del usuario para "+r["id"])
check(sum(r["etapa2"]=="I" for r in now_p)==302,"302 I de etapa 2")
check(sum(r["etapa2"]=="E1" for r in now_p)==47,"47 E1 de etapa 2")
check(all(r["etapa2"]=="I" for r in newp if r["id"]!="W1480865297"),"nueve inclusiones parciales")
check(len([r for r in newp if r["etapa2"]=="E1"])==1,"una E1 de etapa 2")

dec=rows(blob(work,cand,FOLDER+"/decisiones.csv"))
check(len(dec)==10 and {r["identidad_historica"] for r in dec}==set(EXPECTED),"tabla pública contiene diez decisiones exactas")
source_by={r["id"]:r for r in news}
for r in dec:
 exp=EXPECTED[r["identidad_historica"]]
 check(r["fuente"]==exp[0] and r["dictamen_etapa2"]==("E1" if exp[1]=="E1" else "I parcial"),"ficha y decisión alineadas "+r["identidad_historica"])
 check(r["sha256_pdf"]==exp[3],"fingerprint PDF exacto "+r["identidad_historica"])
 check(r["lecturas_independientes"]==("3" if r["identidad_historica"]=="SRC-007" else "2"),"lecturas independientes documentadas "+r["identidad_historica"])
 source=source_by[r["fuente"]]
 check(source["title"]==r["título"] and source["doi"]==r["doi"],"ficha y catálogo coinciden "+r["fuente"])
 check(exp[3] in source["notes"],"hash PDF en registro de fuente "+r["fuente"])


# Validate historical fixed identities and avoid substituting metadata IDs for cohort keys.
co=rows(blob(repo,base,COHORT)); co_by={r["identidad"]:r for r in co}
check(len(co)==2346 and len(co_by)==2346,"base fija contiene 2.346 identidades únicas")
check(all(k in co_by and co_by[k]["estado"]=="P" for k in EXPECTED),"las diez claves históricas estaban en P")
iv=rows(blob(repo,base,INVENTORY))
check(any(r["identidad"]=="SRC-007" and r["id_openalex"]=="W1997077913" for r in iv),"ancla histórica SRC-007 ↔ W1997077913")
aliases=rows(blob(repo,base,ALIAS))
check(any(r["identidad"]=="SRC-S-1071" and r["id_openalex_respuesta"]=="W4213418540" for r in aliases),"ancla histórica SRC-S-1071 ↔ W4213418540")
check("SRC-007" in EXPECTED and "SRC-0007" not in EXPECTED,"SRC-007 no se confunde con SRC-0007")
check("W1997077913" not in {r["id"] for r in now_p} and "W4213418540" not in {r["id"] for r in now_p},"no se duplican identificadores de índice como claves")
# Neighbour and carry-forward statuses are unchanged.
for ident,stage1,stage2 in [("W2250713304","D",""),("SRC-S-0707","P","")]:
 old=[r for r in base_p if r["id"]==ident]; new=[r for r in now_p if r["id"]==ident]
 check(old==new,"fila vecina sin cambios "+ident)
check(any(r["identidad"]=="SRC-S-0707" and r["estado"]=="P" for r in co),"Dranseika sigue P en el saldo")
check(not any(r["id"]=="SRC-S-0707" for r in now_s),"Dranseika no crea fila de catálogo")
# W712 remains P in the fixed cohort; no pilot row is introduced.
check(any(r["identidad"]=="W7124158316" and r["estado"]=="P" for r in co),"W7124158316 permanece P")
check(not any(r["id"]=="W7124158316" for r in now_p),"W7124158316 no recibe fila nueva")

# Manifest count constraints and no unverified receipt update.
counts=manifest["counts"]
check(counts["fixed_definitive"]==["798/2346","808/2346"] and counts["fixed_pending_P_A"]==[1548,1538],"saldo fijo +10, P/A −10")
check(counts["stage2_I"]==[293,302] and counts["stage2_E1"]==[46,47],"deltas I y E1 exactos")
status_text=blob(work,cand,"STATUS.md").decode("utf-8")
check("808 decisiones definitivas" in status_text and "1.538 P/A" in status_text and "302 I" in status_text,"STATUS informa el saldo candidato sin declararlo integrado")
base_status=blob(repo,base,"STATUS.md").decode("utf-8")
check("797 a 798 decisiones definitivas" in base_status and "1.548 P/A" in base_status,"ancla de saldo de #435")
control_rows=rows(blob(work,cand,FOLDER+"/controles.csv"))
check(len(control_rows)==16 and len({r["id"] for r in control_rows})==16,"16 controles documentados y únicos")
check(manifest["citation_snapshot"]["new_receipts"]==0 and manifest["citation_snapshot"]["coverage_recalculated"] is False,"sin recibos nuevos ni recálculo de cobertura")
check(manifest["carried_forward_only"]["identidad"]=="SRC-S-0707" and manifest["carried_forward_only"]["sha256_pdf"]==EXPECTED_BASE_HASHES["SRC-S-0707"],"Dranseika solo conserva huella, no adjudicación")
# Check no changed citations, binary files, storage IDs, or long copied source passages.
check(not any("cita" in p.lower() for p in changed),"ningún archivo de recibos/citas cambia")
check(all(not p.lower().endswith((".pdf",".zip",".docx")) for p in changed),"ningún binario o archivo de custodia agregado")
public=git(work,"diff","--no-ext-diff","--unified=0",BASE,"HEAD")
low=public.lower()
for forbidden in [b"lib"+b"file_",b"file_"+b"000000",b"backing "+b"file",b"zip "+b"sha",b"library "+b"id",b"custodian "+b"provider"]:
 check(forbidden not in low,"sin identificador o huella de almacenamiento privado")
check((b"abstract_"+b"inverted_index") not in low and (b"openalex-"+b"id-") not in low,"sin raw bibliográfico ni campos internos")
# Reject synthetic bad cases by applying the same predicates to mutated data.
expected_ids=set(EXPECTED)
def valid_ids(ids):return set(ids)==expected_ids and len(ids)==len(expected_ids)
negative("W1997077913 como fila adicional",valid_ids(list(expected_ids)+["W1997077913"]))
negative("fila duplicada",valid_ids(list(expected_ids)+["SRC-007"]))
negative("cambio de estado de etapa 1",all(r["etapa1"]=="P" for r in newp+[{"etapa1":"I"}]))
def valid_preprint_doi(doi):return doi==""
pre=[r for r in news if r["id"]=="SRC-0424"]
check(len(pre)==1 and valid_preprint_doi(pre[0]["doi"]),"DOI de publicación no transferido al preprint")
valid_paths=lambda paths:all(not p.lower().endswith((".pdf",".zip")) for p in paths)
negative("archivo PDF agregado",valid_paths((set(cand)-set(base))|{"custodia/original.pdf"}))
valid_public=lambda data:(b"lib"+b"file_") not in data.lower()
negative("ID de paquete privado",valid_public(b"lib"+b"file_internal_example"))
valid_receipts=lambda n:n==0
negative("recibo no verificado",valid_receipts(1))
# Public checksum list validates all listed package files.
sumdata=blob(work,cand,FOLDER+"/SHA256SUMS.txt").decode("utf-8")
for line in sumdata.splitlines():
 digest,rel=line.split("  ",1)
 check(sha(blob(work,cand,FOLDER+"/"+rel))==digest,"checksum público "+rel)
print("PASS: diez decisiones verificadas; ningún binario, recibo nuevo o cambio de denominador")
