#!/usr/bin/env python3
import argparse,csv,hashlib,io,json,pathlib,subprocess,re
BASE_TREE="467531505f442c3332283e3fbc2e63704ec1dcae"
BASE_COMMIT="d29ae03386133557f54fc5025a021b63a61334d7"
CANDIDATE_HEAD="881e4ff544b999d239bc3355c406f63380ae20fd"
PR471_HEAD="d74937254d54f1b7a97bd60eef6599cb9d9fff20"
REAL_PREDECESSOR="d29ae03386133557f54fc5025a021b63a61334d7"
REAL_PREDECESSOR_TREE="467531505f442c3332283e3fbc2e63704ec1dcae"
REAL_CANDIDATE="001f6726244e73204772cb11a9ca48808517f84b"
REAL_CANDIDATE_TREE="67ca98b029758fd1fea3fac5c54e0ee569ae6feb"
BIB="02-bibliografia/referencias.bib"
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
def exact_delta(before,after,key,expected,label):
 old={r[key]:r for r in before};new={r[key]:r for r in after}
 if len(old)!=len(before) or len(new)!=len(after):fail("IDs duplicados al medir delta real: "+label)
 if set(old)-set(new):fail("se eliminó una fila del predecesor real: "+label)
 if any(new[k]!=v for k,v in old.items()):fail("se alteró una fila del predecesor real: "+label)
 added=set(new)-set(old)
 if added!=set(expected):fail("delta real inesperado en "+label+": "+str(sorted(added)))
def bib_entries(text):
 headers=list(__import__('re').finditer(r"(?im)^@([A-Za-z]+)\s*\{(SRC-?0?4[5-7][0-9]),?\s*$",text))
 wanted=[f"SRC{n:04d}" for n in range(457,471)]
 found=[]
 for i,h in enumerate(headers):
  key=h.group(2)
  if key not in wanted: continue
  end=headers[i+1].start() if i+1<len(headers) else len(text)
  entry=text[h.start():end]
  depth=0; quoted=False; escaped=False; closed=False
  for ch in entry[entry.find("{"):]:
   if escaped: escaped=False; continue
   if ch=="\\": escaped=True; continue
   if ch=='"': quoted=not quoted; continue
   if not quoted and ch=='{': depth+=1
   elif not quoted and ch=='}':
    depth-=1
    if depth==0: closed=True; break
  if not re.match(r"(?im)^@[A-Za-z]+\s*\{"+__import__('re').escape(key)+r",\s*$",h.group(0)):
   fail("cabecera BibTeX mal formada "+key)
  if not closed: fail("llave BibTeX sin cierre "+key)
  found.append((key,entry))
 if [k for k,_ in found]!=wanted: fail("conjunto SRC0457-SRC0470 BibTeX incompleto o desordenado")
 return dict(found)
def validate(source_rows,pilot_rows,saldo_rows,proposals,bib_text):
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
 entries=bib_entries(bib_text)
 e=entries["SRC0462"]
 for field,value in (("journaltitle","Applied Ontology"),("volume","13"),("number","3"),("pages","181--200")):
  if not __import__('re').search(r"(?im)^\s*"+field+r"\s*=\s*\{\s*"+__import__('re').escape(value)+r"\s*\}",e): fail("campo BibTeX incorrecto en SRC0462: "+field)
 if "Comparative Philosophy" in e: fail("revista obsoleta en SRC0462 BibTeX")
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
 return {"base_tree":BASE_TREE,"base_commit":BASE_COMMIT,"published_pr471_head":PR471_HEAD,"published_pr472_head":CANDIDATE_HEAD,"pr471_published_head_in_published_pr472_ancestry":True,"reanchored_pr471_candidate_in_published_pr472_ancestry":False,"reanchored_pr471_candidate_in_local_chain":True,"candidate_bibliography_sha256":sha(bib_text.encode("utf-8")),"propuestas":14,"I_parciales":13,"E2":1,"P_preservadas":2,"etapa1_P":14,"pdfs_nuevos":0,"busquedas_nuevas":0,"proyeccion_acumulada":{"decisiones":860,"universo":2346,"I":301,"E1":501,"E2":43,"D":15,"P":1475,"A":11,"I_globales":332,"piloto":944,"catalogo":452}}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--repo",type=pathlib.Path,default=None);ap.add_argument("--pruebas",action="store_true");args=ap.parse_args();repo=(args.repo.resolve() if args.repo else pathlib.Path(subprocess.check_output(["git","-C",str(P),"rev-parse","--show-toplevel"],text=True).strip()).resolve())
 m=json.loads((P/"manifest.json").read_text(encoding="utf-8"))
 if m.get("base_tree")!=BASE_TREE:fail("árbol predecesor distinto")
 head=subprocess.check_output(["git","-C",str(repo),"rev-parse","HEAD"],text=True).strip()
 if subprocess.check_output(["git","-C",str(repo),"rev-parse",REAL_PREDECESSOR+"^{tree}"],text=True).strip()!=REAL_PREDECESSOR_TREE:fail("árbol del predecesor local real distinto")
 if subprocess.check_output(["git","-C",str(repo),"rev-parse",REAL_CANDIDATE+"^{tree}"],text=True).strip()!=REAL_CANDIDATE_TREE:fail("árbol del candidato local real distinto")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",REAL_PREDECESSOR,REAL_CANDIDATE]).returncode!=0:fail("el predecesor local real no es ancestro del merge #472")
 parents=subprocess.check_output(["git","-C",str(repo),"rev-list","--parents","-n","1",REAL_CANDIDATE],text=True).split()
 if parents[1:]!=[REAL_PREDECESSOR,CANDIDATE_HEAD]:fail("padres del merge #472 no coinciden con predecesor real y head publicado")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",REAL_CANDIDATE,head]).returncode!=0:fail("el merge local #472 no es ancestro de HEAD")
 expected_paths=m.get("real_candidate_reconciliation",{}).get("changed_paths",[])
 actual_paths=subprocess.check_output(["git","-C",str(repo),"diff","--name-only",REAL_PREDECESSOR,REAL_CANDIDATE],text=True).splitlines()
 if not expected_paths or sorted(expected_paths)!=actual_paths:fail("lista exacta de archivos #471→#472 distinta")
 if subprocess.check_output(["git","-C",str(repo),"rev-parse",BASE_COMMIT+"^{tree}"],text=True).strip()!=BASE_TREE:fail("el commit base real no produce el árbol declarado")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",BASE_COMMIT,CANDIDATE_HEAD]).returncode==0:fail("el candidato reencadenado #471 no debe ser ancestro de la rama publicada #472")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",PR471_HEAD,CANDIDATE_HEAD]).returncode!=0:fail("el head publicado #471 no es ancestro del head publicado #472")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",CANDIDATE_HEAD,REAL_CANDIDATE]).returncode!=0:fail("el head publicado #472 no es ancestro del merge local")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",BASE_COMMIT,REAL_CANDIDATE]).returncode!=0:fail("el candidato reencadenado #471 no es ancestro del merge local #472")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",PR471_HEAD,REAL_PREDECESSOR]).returncode!=0:fail("el head publicado #471 no es ancestro del predecesor reencadenado")
 if subprocess.run(["git","-C",str(repo),"merge-base","--is-ancestor",REAL_CANDIDATE,head]).returncode!=0:fail("el merge local #472 no es ancestro de HEAD")
 for path,i in m["base_files"].items():
  b=gitshow(repo,BASE_TREE+":"+path)
  if blob(b)!=i["git_blob"] or sha(b)!=i["sha256"]:fail("objeto base incorrecto "+path)
 for path,i in m["raw_files"].items():
  b=gitshow(repo,BASE_TREE+":"+path)
  if blob(b)!=i["git_blob"] or sha(b)!=i["sha256"]:fail("RAW base incorrecto "+path)
 source_rows=rows((repo/SOURCES).read_bytes());pilot_rows=rows((repo/PILOT).read_bytes());bib_text=(repo/BIB).read_text(encoding="utf-8")
 for path in (SOURCES,PILOT,BIB):
  if (repo/path).read_bytes()!=gitshow(repo,REAL_CANDIDATE+":"+path):fail("el master actual difiere del árbol del merge #472: "+path)
 real_source_rows=rows(gitshow(repo,REAL_PREDECESSOR+":"+SOURCES));real_pilot_rows=rows(gitshow(repo,REAL_PREDECESSOR+":"+PILOT))
 exact_delta(real_pilot_rows,pilot_rows,"id",EXPECTED,"piloto")
 exact_delta(real_source_rows,source_rows,"id",{v[0] for v in EXPECTED.values()},"catálogo")
 if sha(bib_text.encode("utf-8"))!=m["verification"].get("candidate_bibliography_sha256"):fail("SHA bibliográfico candidato distinto")
 base_sources=rows(gitshow(repo,BASE_TREE+":"+SOURCES));base_pilot=rows(gitshow(repo,BASE_TREE+":"+PILOT))
 if source_rows[:len(base_sources)]!=base_sources:fail("filas previas de catálogo alteradas")
 if pilot_rows[:len(base_pilot)]!=base_pilot:fail("filas previas de piloto alteradas")
 saldo_rows=rows(gitshow(repo,BASE_TREE+":"+SALDO));proposals=rows((P/"propuestas.csv").read_bytes())
 out=validate(source_rows,pilot_rows,saldo_rows,proposals,bib_text)
 out["verified_candidate_merge"]=REAL_CANDIDATE
 out["real_predecessor"]=REAL_PREDECESSOR
 out["real_predecessor_tree"]=REAL_PREDECESSOR_TREE
 out["real_candidate_merge"]=REAL_CANDIDATE
 out["real_candidate_tree"]=REAL_CANDIDATE_TREE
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
   p=[dict(x) for x in proposals];p[0]["etapa1"]="I";validate(source_rows,pilot_rows,saldo_rows,p,bib_text)
  def badmap():
   p=[dict(x) for x in proposals];p[0]["source_id"]="SRC-0470";validate(source_rows,pilot_rows,saldo_rows,p,bib_text)
  def missing():validate(source_rows,pilot_rows,saldo_rows,proposals[:-1],bib_text)
  def wrongvenue():
   s=[dict(x) for x in source_rows]
   next(x for x in s if x["id"]=="SRC-0462")["notes"]=next(x for x in s if x["id"]=="SRC-0462")["notes"].replace("Applied Ontology 13(3)","Comparative Philosophy 13(3)")
   validate(s,pilot_rows,saldo_rows,proposals,bib_text)
  def wrongdoi():
   s=[dict(x) for x in source_rows]
   next(x for x in s if x["id"]=="SRC-0471")["doi"]="10.31979/2151-6014(2025).160208"
   validate(s,pilot_rows,saldo_rows,proposals,bib_text)
  def badbibheader():bib_entries(bib_text.replace("@article{SRC0458,", "@article{SRC0458},", 1))
  def badbibclose():bib_entries(bib_text.replace("  url = {https://www.informatica.si/index.php/informatica/article/view/5845}\n}","  url = {https://www.informatica.si/index.php/informatica/article/view/5845}\n",1))
  def badbibvenue():validate(source_rows,pilot_rows,saldo_rows,proposals,bib_text.replace("journaltitle = {Applied Ontology}","journaltitle = {Comparative Philosophy}",1))
  def changed_old_pilot():
   q=[dict(x) for x in pilot_rows];q[0]["etapa1"]="I";exact_delta(real_pilot_rows,q,"id",EXPECTED,"piloto")
  def missing_old_source():exact_delta(real_source_rows,source_rows[1:],"id",{v[0] for v in EXPECTED.values()},"catálogo")
  def extra_pilot_identity():
   q=[dict(x) for x in pilot_rows];z=dict(q[-1]);z["id"]="W9999999999";q.append(z);exact_delta(real_pilot_rows,q,"id",EXPECTED,"piloto")
  for f in (badstage,badmap,missing,wrongdoi,wrongvenue,badbibheader,badbibclose,badbibvenue,changed_old_pilot,missing_old_source,extra_pilot_identity):reject(f);tests+=1
  out["controles_negativos_rechazados"]=tests
 print(json.dumps(out,ensure_ascii=False,sort_keys=True))
if __name__=="__main__":main()
