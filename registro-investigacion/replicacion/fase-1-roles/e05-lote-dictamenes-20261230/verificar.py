#!/usr/bin/env python3
from pathlib import Path
import argparse,csv,hashlib,io,json,subprocess,sys
BASE="9c4561851dc7d63e8f118b2226a20239808d0069"
PKG=Path("registro-investigacion/replicacion/fase-1-roles/e05-lote-dictamenes-20261230")
PILOT=Path("registro-investigacion/piloto.csv")
SOURCES=Path("02-bibliografia/fuentes.csv")
SALDO=Path("registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv")
SEM=Path("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv")
PDF=Path("ref/pub/SRC-0454_havur-cabanillas-polleres-2022.pdf")
BIB=Path("02-bibliografia/referencias.bib")
SEARCH_LOG=Path("registro-investigacion/bitacora-busquedas.csv")
EXPECTED_SEARCH_IDS={
 "W4281395301":"S-3631",
 "W7170086280":"S-3632",
 "W4391957742":"S-3633",
}
_BASE_SEARCH_IDS_CHECKED=False
PDF_SHA="6f34b11e0087c5b9185d2b22454443d5538cf5ae531b793d4339466961074c44"
class Invalid(Exception):pass
def req(ok,msg):
 if not ok:raise Invalid(msg)
def show(repo,path):return subprocess.check_output(["git","show",f"{BASE}:{path.as_posix()}"],cwd=repo)
def rows(data):return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"),newline="")))
def file_rows(path):return rows(path.read_bytes())
def sha(data):return hashlib.sha256(data).hexdigest()
def validate_search_rows(search_rows):
 ids=[r["search_id"] for r in search_rows]
 req(len(ids)==len(set(ids)),"ID de búsqueda duplicado")
 for identity,search_id in EXPECTED_SEARCH_IDS.items():
  matches=[r for r in search_rows if identity in r["query"]]
  req(len(matches)==1 and matches[0]["search_id"]==search_id,"ID de búsqueda #469 incorrecto: "+identity)
 return True
def validate_search_log(repo):
 global _BASE_SEARCH_IDS_CHECKED
 search_rows=rows((repo/SEARCH_LOG).read_bytes())
 validate_search_rows(search_rows)
 if not _BASE_SEARCH_IDS_CHECKED:
  base_search_rows=rows(show(repo,SEARCH_LOG))
  base_ids={row["search_id"] for row in base_search_rows}
  req(not (set(EXPECTED_SEARCH_IDS.values()) & base_ids),"algún ID de búsqueda #469 ya existía en la bitácora base")
  _BASE_SEARCH_IDS_CHECKED=True
 return search_rows
def validate(repo,p,s):
 req(subprocess.check_output(["git","merge-base","HEAD",BASE],cwd=repo,text=True).strip()==BASE,"base no es ancestro")
 bp=show(repo,PILOT);bs=show(repo,SOURCES);basep=rows(bp);bases=rows(bs)
 req((repo/PILOT).read_bytes().startswith(bp),"piloto no append-only")
 req((repo/SOURCES).read_bytes().startswith(bs),"catálogo no append-only")
 req(len(p)==len(basep)+4 and len(s)==len(bases)+1,"conteo de adenda incorrecto")
 req(p[:len(basep)]==basep and s[:len(bases)]==bases,"se alteró fila histórica")
 added=p[len(basep):];news=s[len(bases):]
 req([r["id"] for r in added]==["W4307627311","W2346845295","W2401907043","W4281395301"],"filas nuevas no coinciden")
 by={r["id"]:r for r in p};req(len(by)==len(p),"ID piloto duplicado")
 for k,d in {"W4307627311":"W7239505276","W2346845295":"W7124211771","W2401907043":"W7124211771"}.items():
  r=by[k];t=by.get(d)
  req(r["etapa1"]=="D" and r["etapa2"]=="" and r["duplicado_de"]==d and not r["motivo_etapa2"],"D inválida o destino no directo: "+k)
  req(t is not None and t["etapa1"]=="P" and t["etapa2"]=="I" and not t["duplicado_de"],"destino retenido inválido: "+k)
 r=by["W4281395301"]
 req(r["etapa1"]=="P" and r["etapa2"]=="I" and not r["duplicado_de"],"W428 no conserva P e I parcial")
 req(all(x in r["motivo_etapa2"] for x in ["§2.2 p. 3","§2.3 p. 4","§2.4 p. 5","§3.3 p. 7","upperBound(350)","496"]),"localizadores/límite W428 incompletos")
 saldo={x["clave"] for x in rows(show(repo,SALDO))}
 req(all(x in saldo for x in ["W4307627311","W2346845295","W2401907043","W4281395301"]),"candidata fuera del saldo")
 req((repo/SALDO).read_bytes()==show(repo,SALDO),"saldo base alterado")
 search_rows=validate_search_log(repo)
 req((repo/SEM).read_bytes()==show(repo,SEM),"adjudicación semántica alterada")
 req(len(news)==1 and news[0]["id"]=="SRC-0454","alta de fuente no única")
 req(news[0]["doi"]=="10.1016/j.eswa.2022.117599" and news[0]["status"]=="I parcial etapa 2","identidad/estado de fuente incorrectos")
 req(not any(x["id"]=="SRC-0454" for x in bases),"SRC-0454 existente en base")
 pdf=(repo/PDF).read_bytes();req(len(pdf)==1555981 and sha(pdf)==PDF_SHA,"PDF distinto del original verificado")
 bib=(repo/BIB).read_text(encoding="utf-8")
 req("@article{SRC0454," in bib and "10.1016/j.eswa.2022.117599" in bib,"BibTeX faltante")
 ev=json.loads((repo/PKG/"evidencia.json").read_text(encoding="utf-8"))
 for name,info in ev["historical_raw_records"].items():
  data=show(repo,Path(name));req(sha(data)==info["sha256"],"SHA raw distinta")
  blob=subprocess.check_output(["git","rev-parse",f"{BASE}:{name}"],cwd=repo,text=True).strip()
  head_blob=subprocess.check_output(["git","rev-parse",f"HEAD:{name}"],cwd=repo,text=True).strip()
  req(blob==info["git_blob"] and head_blob==blob,"raw no coincide con base en el candidato Git")
 for path in [Path("STATUS.md"),Path("incidencias/indice.md"),Path("registro-investigacion/bitacora-busquedas.csv"),BIB]:
  req((repo/path).read_bytes().startswith(show(repo,path)),str(path)+" no append-only")
 req(file_rows(repo/PKG/"adenda-piloto.csv")==added,"adenda piloto difiere")
 req(file_rows(repo/PKG/"adenda-fuentes.csv")==news,"adenda fuentes difiere")
 result=json.loads((repo/PKG/"resultado.json").read_text(encoding="utf-8"))
 req(result["status"]=="propuesta_local_no_integrada" and result["base_commit"]==BASE,"resultado/base inválidos")
 req(result["projection_after_predecessor"]["fixed_decisions"]==820,"proyección acumulada inválida")
 return len(p),len(s)
def neg(fn,p,s,repo,label):
 a=[dict(x) for x in p];b=[dict(x) for x in s];fn(a,b)
 try:validate(repo,a,b)
 except Invalid:return {"caso":label,"resultado":"rechazado"}
 raise Invalid("negativo aceptado: "+label)
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--repo",default=".");ap.add_argument("--pruebas",action="store_true");a=ap.parse_args()
 repo=Path(a.repo).resolve();p=file_rows(repo/PILOT);s=file_rows(repo/SOURCES);n,m=validate(repo,p,s);tests=[]
 if a.pruebas:
  tests=[neg(lambda x,y:x[-4].update(duplicado_de="SRC-0239"),p,s,repo,"D sin destino directo"),
   neg(lambda x,y:x[-3].update(duplicado_de="W2401907043"),p,s,repo,"D con destino distinto"),
   neg(lambda x,y:x[-2].update(etapa1="P",etapa2="I"),p,s,repo,"D convertido en I"),
   neg(lambda x,y:x[-1].update(etapa1="D",etapa2="I"),p,s,repo,"W428 cambia etapa 1"),
   neg(lambda x,y:y[-1].update(doi="10.1016/j.eswa.2022.117598"),p,s,repo,"DOI distinto")]
  bad_search=[dict(r) for r in rows((repo/SEARCH_LOG).read_bytes())]
  next(r for r in bad_search if "W4391957742" in r["query"])["search_id"]="S-3631"
  try: validate_search_rows(bad_search)
  except Invalid: tests.append({"caso":"ID de búsqueda reutilizado dentro del lote #469","resultado":"rechazado"})
  else: raise Invalid("mutación negativa de ID de búsqueda aceptada")
 print(json.dumps({"estado":"verificado","base_commit":BASE,"filas_piloto":n,"fuentes":m,"negativos":tests},ensure_ascii=False,sort_keys=True))
if __name__=="__main__":
 try:main()
 except (Invalid,subprocess.CalledProcessError,OSError,KeyError,ValueError) as e:
  print("ERROR: "+str(e),file=sys.stderr);sys.exit(1)
