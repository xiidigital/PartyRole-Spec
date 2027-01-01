#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,pathlib,subprocess
BASE_TREE="31e42d31137659ed69ba8b4b0c417bbde2837cb6"
P=pathlib.Path(__file__).resolve().parent
SALDO="registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv"
SOURCES="02-bibliografia/fuentes.csv"
PILOT="registro-investigacion/piloto.csv"
EXPECTED={"W7148305360":("SRC-0471","I"),"W1816593978":("SRC-0458","I"),"W4309648030":("SRC-0459","I"),"W2271630994":("SRC-0460","I"),"W7235830506":("SRC-0461","I"),"W2810426850":("SRC-0462","I"),"W2928296830":("SRC-0463","I"),"W136459803":("SRC-0464","I"),"W2298390610":("SRC-0465","I"),"W2939138998":("SRC-0466","I"),"W4396628904":("SRC-0467","I"),"W27809497":("SRC-0468","I"),"SRC-S-1083":("SRC-0469","I"),"W2726351085":("SRC-0470","E2")}
EXCLUDED={"W41333509","W7143260395"}
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def gitshow(repo,spec):return subprocess.check_output(["git","-C",str(repo),"show",spec])
def fail(msg):raise AssertionError(msg)
def validate(source_rows,pilot_rows,saldo_rows,proposals):
 sm={r["id"]:r for r in source_rows}
 pm={}
 for r in pilot_rows:
  if r["id"] in pm:fail("ID duplicado en piloto: "+r["id"])
  pm[r["id"]]=r
 if len(sm)!=len(source_rows):fail("ID duplicado en catálogo")
 if len(source_rows)!=452:fail("conteo de fuentes incorrecto")
 if len(pilot_rows)!=944:fail("conteo de piloto incorrecto")
 if len(proposals)!=14 or len({r["identidad"] for r in proposals})!=14:fail("propuestas incompletas o duplicadas")
 for ident,(src,decision) in EXPECTED.items():
  p=pm.get(ident)
  if not p:fail("falta fila de piloto "+ident)
  if p["etapa1"]!="P" or p["etapa2"]!=decision:fail("etapas incorrectas "+ident)
  if p["duplicado_de"]:fail("duplicado no permitido "+ident)
  if src not in sm:fail("falta fuente "+src)
  expected_status="E2 de etapa 2 propuesta" if decision=="E2" else "I parcial de etapa 2 propuesta"
  if sm[src]["status"]!=expected_status:fail("estado fuente incorrecto "+src)
  pr=next((x for x in proposals if x["identidad"]==ident),None)
  if not pr or pr["source_id"]!=src or pr["etapa1"]!="P" or pr["etapa2"]!=decision:fail("propuesta distinta "+ident)
  if "No se incorpora" not in sm[src]["access_level"] and "No se redistribuye" not in sm[src]["access_level"] and "no se redistribuye" not in sm[src]["access_level"]:
   fail("límite de derechos/custodia ausente "+src)
 for ident in EXCLUDED:
  if ident in pm or ident in {x["identidad"] for x in proposals}:fail("caso P incluido "+ident)
 if len(saldo_rows)!=1534 or len({r["clave"] for r in saldo_rows})!=1534:fail("saldo base no es 1534 filas únicas")
 saldo={r["clave"]:r for r in saldo_rows}
 for ident in set(EXPECTED)|EXCLUDED:
  if ident not in saldo or saldo[ident]["estado_414"]!="P":fail("no estaba P en saldo "+ident)
 if sum(1 for r in source_rows if r["id"] in {v[0] for v in EXPECTED.values()})!=14:fail("SRC nuevos incorrectos")
 w281=sm["SRC-0462"]
 if "Applied Ontology 13(3), pp. 181–200" not in w281["notes"] or "Comparative Philosophy 13(3)" in w281["notes"]:fail("revista incorrecta en SRC-0462")
 p281=next((x for x in proposals if x["identidad"]=="W2810426850"),None)
 if not p281 or "Applied Ontology 13(3), pp. 181–200" not in p281["manifestacion"]:fail("revista incorrecta en propuesta W281")
 w=sm["SRC-0471"]
 if w["doi"]!="10.55917/2151-6014.1808" or "10.31979/2151-6014(2025).160208" not in w["notes"]:fail("DOI recomendado/impreso no se conservan por separado")
 if "no se afirma equivalencia binaria" not in w["notes"].lower():fail("límite de equivalencia de W714 ausente")
 if not any(x["identidad"]=="W7148305360" and "10.55917/2151-6014.1808" in x["doi"] and "10.31979/2151-6014(2025).160208" in x["manifestacion"] for x in proposals):fail("crosswalk bibliográfico de W714 incompleto")
 j=next(x for x in proposals if x["identidad"]=="W2726351085")
 if not all(s in j["localizador"] for s in ("figs. 7–8","reglas 10–16","§V")):fail("anclas de segunda lectura JADEL incompletas")
 return {"base_tree":BASE_TREE,"propuestas":14,"I_parciales":13,"E2":1,"P_preservadas":2,"etapa1_P":14,"pdfs_nuevos":0,"busquedas_nuevas":0,"proyeccion_acumulada":{"decisiones":860,"universo":2346,"I":301,"E1":501,"E2":43,"D":15,"P":1475,"A":11,"I_globales":332,"piloto":944,"catalogo":452}}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--repo",type=pathlib.Path,default=None);ap.add_argument("--pruebas",action="store_true");args=ap.parse_args();repo=(args.repo.resolve() if args.repo else pathlib.Path(subprocess.check_output(["git","-C",str(P),"rev-parse","--show-toplevel"],text=True).strip()).resolve())
 m=json.loads((P/"manifest.json").read_text(encoding="utf-8"))
 if m.get("base_tree")!=BASE_TREE:fail("árbol predecesor distinto")
 for path,i in m["base_files"].items():
  b=gitshow(repo,BASE_TREE+":"+path)
  if blob(b)!=i["git_blob"] or sha(b)!=i["sha256"]:fail("objeto base incorrecto "+path)
 for path,i in m["raw_files"].items():
  b=gitshow(repo,BASE_TREE+":"+path)
  if blob(b)!=i["git_blob"] or sha(b)!=i["sha256"]:fail("RAW base incorrecto "+path)
 source_rows=rows((repo/SOURCES).read_bytes());pilot_rows=rows((repo/PILOT).read_bytes())
 base_sources=rows(gitshow(repo,BASE_TREE+":"+SOURCES));base_pilot=rows(gitshow(repo,BASE_TREE+":"+PILOT))
 if source_rows[:len(base_sources)]!=base_sources:fail("filas previas de catálogo alteradas")
 if pilot_rows[:len(base_pilot)]!=base_pilot:fail("filas previas de piloto alteradas")
 saldo_rows=rows(gitshow(repo,BASE_TREE+":"+SALDO));proposals=rows((P/"propuestas.csv").read_bytes())
 out=validate(source_rows,pilot_rows,saldo_rows,proposals)
 w281_work=m["identity_crosswalks"].get("W2810426850",{}).get("identified_published_work","")
 if w281_work!="Applied Ontology 13(3), pp. 181–200":fail("revista incorrecta en crosswalk W281")
 for r in m["raw_record_bindings"]:
  data=json.loads(gitshow(repo,BASE_TREE+":"+r["path"]));rec=data["results"][r["index_zero_based"]]
  if rec.get("title")!=r["title"] or (rec.get("doi") or "")!=r["doi"]:fail("identidad RAW discordante")
  if str(rec.get("id","")).rsplit("/",1)[-1]!=r["openalex_id"]:fail("ID RAW discordante")
 if args.pruebas:
  tests=0
  def reject(f):
   try:f()
   except AssertionError:return
   fail("mutación negativa aceptada")
  def badstage():
   p=[dict(x) for x in proposals];p[0]["etapa1"]="I";validate(source_rows,pilot_rows,saldo_rows,p)
  def badmap():
   p=[dict(x) for x in proposals];p[0]["source_id"]="SRC-0470";validate(source_rows,pilot_rows,saldo_rows,p)
  def missing():validate(source_rows,pilot_rows,saldo_rows,proposals[:-1])
  def wrongvenue():
   s=[dict(x) for x in source_rows]
   next(x for x in s if x["id"]=="SRC-0462")["notes"]=next(x for x in s if x["id"]=="SRC-0462")["notes"].replace("Applied Ontology 13(3)","Comparative Philosophy 13(3)")
   validate(s,pilot_rows,saldo_rows,proposals)
  def wrongdoi():
   s=[dict(x) for x in source_rows]
   next(x for x in s if x["id"]=="SRC-0471")["doi"]="10.31979/2151-6014(2025).160208"
   validate(s,pilot_rows,saldo_rows,proposals)
  for f in (badstage,badmap,missing,wrongdoi,wrongvenue):reject(f);tests+=1
  out["controles_negativos_rechazados"]=tests
 print(json.dumps(out,ensure_ascii=False,sort_keys=True))
if __name__=="__main__":main()
