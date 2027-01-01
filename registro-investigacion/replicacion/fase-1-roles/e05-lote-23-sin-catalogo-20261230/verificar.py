#!/usr/bin/env python3
from pathlib import Path
import argparse, csv, hashlib, io, json, subprocess, sys

BASE="4b7b476e8dd83e91f3fc44494dfcc4d750ae0825"
PKG=Path("registro-investigacion/replicacion/fase-1-roles/e05-lote-23-sin-catalogo-20261230")
EVIDENCE=PKG/"evidencia.json"
MANIFEST=PKG/"manifest.json"
PILOT=Path("registro-investigacion/piloto.csv")
SOURCES=Path("02-bibliografia/fuentes.csv")
SALDO=Path("registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv")
SEM=Path("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv")
ADMIN=Path("registro-investigacion/replicacion/fase-1-roles/e05-conciliacion-administrativa-saldo1531-20261228/conciliacion-35.csv")
INVENTORY=Path("registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv")
FINAL=Path("registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicacion-final.csv")
E1_LIST="""W2595673661 W3188894553 W4409252639 W2620278130 W2940974854 W3183286777 SRC-S-0337 W7151098113 W7165694711""".split()
E2_LIST="""SRC-S-0221 W7104260336 W2576996225 W2783808148 W4236560444 W2490701341 W2611746604 SRC-S-1097 W4411624218 W4394705660 SRC-S-1121 W7163873616""".split()
E1=set(E1_LIST)
E2=set(E2_LIST)
D={"W7124158316":"W2268617385","W7124141022":"W2214661414"}
DEFERRED=set("""W1816593978 W7150830168 W4309648030 W2271630994 W7235830506 W4380086090 W2810426850 W2928296830 W4406802503 W7148305360 W136459803 W2298390610 W2939138998 W4396628904 W27809497 SRC-S-1083""".split())
CANDIDATES=E1|E2|set(D)|DEFERRED
OTHER44={"W2288284502","W4307627311","W2346845295","W2401907043","W4281395301"}
STATUS_BLOCK="""### E-05 · Lote sin alta de catálogo de #131 · 30-12-2026

[Expediente](registro-investigacion/replicacion/fase-1-roles/e05-lote-23-sin-catalogo-20261230/README.md): se preparan 23 disposiciones para 39 claves P del saldo fijo: 9 E1 textuales de etapa 2, 12 E2 de etapa 2 y 2 D de etapa 1. Dieciséis I parciales quedan separadas y P por puertas de versión, acceso, licencia o reserva. W2214661414 permanece P y se agrega como fila retenida para el destino directo de W7124141022; no añade decisión. No se modifica catálogo, adjudicación semántica ni saldo. SRC-S-0358, SRC-S-1103 y SRC-S-1108 siguen P. Sobre el predecesor acumulado #469, la proyección condicional es 843/2.346 decisiones, 1.503 P/A, 316 I globales, 927 filas de piloto y 435 fuentes. No está integrado; revisión formal pendiente."""
class Invalid(Exception): pass
def req(ok,msg):
    if not ok: raise Invalid(msg)
def show(repo,path):
    return subprocess.check_output(["git","show",f"{BASE}:{path.as_posix()}"],cwd=repo)
def show_head(repo,path):
    return subprocess.check_output(["git","show",f"HEAD:{path.as_posix()}"],cwd=repo)
def parse(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"),newline="")))
def read_rows(path):
    return parse(path.read_bytes())
def sha(data):
    return hashlib.sha256(data).hexdigest()
def validate_base_provenance(repo,evidence=None,manifest=None):
    if evidence is None: evidence=json.loads((repo/EVIDENCE).read_text(encoding="utf-8"))
    if manifest is None: manifest=json.loads((repo/MANIFEST).read_text(encoding="utf-8"))
    req(evidence.get("base_commit")==BASE,"evidencia.json no fija el predecesor #469 real")
    req(manifest.get("base_commit")==BASE,"manifest.json no fija el predecesor #469 real")
    hashes=evidence.get("base_file_hashes")
    req(isinstance(hashes,dict) and hashes==manifest.get("base_file_hashes"),"hashes de base no coinciden entre evidencia y manifest")
    req(bool(hashes),"faltan hashes de archivos de base")
    for name,info in hashes.items():
        data=show(repo,Path(name))
        blob=subprocess.check_output(["git","rev-parse",f"{BASE}:{name}"],cwd=repo,text=True).strip()
        req(info.get("bytes")==len(data) and info.get("git_blob")==blob and info.get("sha256")==sha(data),"evidencia de base no coincide con el objeto real: "+name)
    return True
def doi_norm(value):
    return (value or "").lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/").strip()
def validate(repo,pilot_rows=None,source_data=None,strict_artifact=True):
    req(subprocess.check_output(["git","merge-base","HEAD",BASE],cwd=repo,text=True).strip()==BASE,"la propuesta no parte de la base exacta")
    validate_base_provenance(repo)
    base_pilot= parse(show(repo,PILOT))
    base_sources=show(repo,SOURCES)
    base_saldo=show(repo,SALDO)
    base_sem=show(repo,SEM)
    base_admin=parse(show(repo,ADMIN))
    current_pilot=read_rows(repo/PILOT) if pilot_rows is None else pilot_rows
    current_sources=(repo/SOURCES).read_bytes() if source_data is None else source_data
    req(current_pilot[:len(base_pilot)]==base_pilot,"se modificaron filas históricas del piloto")
    added=current_pilot[len(base_pilot):]
    expected_ids=E1_LIST+E2_LIST+list(D)+["W2214661414"]
    req([r["id"] for r in added]==expected_ids,"filas añadidas no corresponden al lote exacto")
    req(len(current_pilot)==len(base_pilot)+24,"deben añadirse 24 filas (23 disposiciones y un destino P)")
    req(len({r["id"] for r in current_pilot})==len(current_pilot),"ID piloto duplicado")
    if strict_artifact:
        req(read_rows(repo/PKG/"adenda-piloto.csv")==added,"la adenda no coincide con las filas anexadas")
    rows_by={r["id"]:r for r in current_pilot}
    for ident in E1:
        r=rows_by[ident]
        req(r["etapa1"]=="P" and r["etapa2"]=="E1" and not r["duplicado_de"],"E1 no preserva P en etapa 1: "+ident)
    for ident in E2:
        r=rows_by[ident]
        req(r["etapa1"]=="P" and r["etapa2"]=="E2" and not r["duplicado_de"],"E2 no preserva P en etapa 1: "+ident)
    for ident,target in D.items():
        r=rows_by[ident]
        req(r["etapa1"]=="D" and r["etapa2"]=="" and r["duplicado_de"]==target and not r["motivo_etapa2"],"D sin destino directo: "+ident)
        t=rows_by.get(target)
        req(t is not None and t["etapa1"]=="P" and not t["duplicado_de"],"destino no es fila retenida P: "+target)
    w226=rows_by.get("W2268617385")
    req(w226 is not None and w226["etapa1"]=="P" and w226["etapa2"]=="I","destino W2268617385 no está retenido")
    support=rows_by["W2214661414"]
    req(support["etapa1"]=="P" and support["etapa2"]=="" and not support["duplicado_de"],"fila de soporte W221 no conserva P")
    saldo={x["clave"]:x for x in parse(base_saldo)}
    req(all(k in saldo and saldo[k]["estado_414"]=="P" for k in CANDIDATES),"alguna clave propuesta no está P en saldo")
    req(all(k in saldo and saldo[k]["estado_414"]=="P" for k in OTHER44),"una clave #468/#469 no está P en saldo base")
    req(saldo.get("W2214661414",{}).get("estado_414")=="P","destino W221 no está P en saldo")
    all44=CANDIDATES|OTHER44
    base_ids={r["id"] for r in base_pilot}
    req(not (CANDIDATES & base_ids),"una clave de las 39 ya estaba en el predecesor")
    req(OTHER44 <= base_ids,"no están las cinco identidades de #468/#469 en el predecesor")
    req(not (all44 & {r["clave"] for r in base_admin}),"solapamiento de las 44 con conciliación administrativa #459")
    req(len(CANDIDATES)==39 and len(CANDIDATES|OTHER44)==44,"el anti-join de 44 identidades no es exacto")
    req("SRC-S-0358" not in CANDIDATES and saldo["SRC-S-0358"]["estado_414"]=="P","SRC-S-0358 debe permanecer P")
    req("SRC-S-1103" not in CANDIDATES and "SRC-S-1108" not in CANDIDATES,"reservas Routledge incorporadas al lote")
    req(saldo["SRC-S-1103"]["estado_414"]=="P" and saldo["SRC-S-1108"]["estado_414"]=="P","las dos reservas Routledge deben permanecer P")
    req(not (DEFERRED & {r["id"] for r in current_pilot}),"una I diferida obtuvo fila de piloto")
    req(read_rows(repo/PKG/"i-pendientes.csv") and {r["id"] for r in read_rows(repo/PKG/"i-pendientes.csv")}==DEFERRED,"lista de I diferidas incompleta")
    req(current_sources==base_sources,"se modificó o añadió una fuente del catálogo")
    req((repo/SALDO).read_bytes()==base_saldo,"se alteró el saldo")
    req((repo/SEM).read_bytes()==base_sem,"se alteró la adjudicación semántica")
    # Historical SRC-S-0337 is preserved, but the current fixed balance is P and this package does not link it as D.
    final_rows=parse(show(repo,FINAL))
    historical=next((r for r in final_rows if r.get("grupo")=="SRC-S-0337"),None)
    req(historical is not None and historical["estado_base"]=="D_INSUFICIENCIA_PENDIENTE" and historical["decision_final"]=="D","antecedente de SRC-S-0337 no se conserva")
    req(saldo["SRC-S-0337"]["estado_414"]=="P" and rows_by["SRC-S-0337"]["etapa1"]=="P" and rows_by["SRC-S-0337"]["etapa2"]=="E1","SRC-S-0337 no se funda en el texto nuevo")
    evidence=json.loads((repo/PKG/"evidencia.json").read_text(encoding="utf-8"))
    for path,info in evidence["raw_files"].items():
        data=show(repo,Path(path))
        blob=subprocess.check_output(["git","rev-parse",f"{BASE}:{path}"],cwd=repo,text=True).strip()
        head_blob=subprocess.check_output(["git","rev-parse",f"HEAD:{path}"],cwd=repo,text=True).strip()
        req(len(data)==info["bytes"] and sha(data)==info["sha256"] and blob==info["git_blob"] and head_blob==blob,"raw base/candidato Git difiere: "+path)
    for rec in evidence["raw_record_matches"]:
        obj=json.loads(show_head(repo,Path(rec["path"])).decode("utf-8-sig"))
        item=obj["results"][rec["index_zero_based"]]
        wid=item.get("id","").rsplit("/",1)[-1]
        req(wid==rec["record_id"],"puntero raw no coincide: "+rec["record_id"])
        req(doi_norm(item.get("doi"))==doi_norm(rec["doi"]),"DOI raw distinto: "+rec["record_id"])
    inv=parse(show(repo,INVENTORY))
    inv_by={r["identidad"]:r for r in inv}
    req(inv_by["SRC-S-0221"]["id_openalex"]=="W7216943433" and inv_by["SRC-S-0221"]["doi"]=="","SRC-S-0221 alias/DOI no conservado")
    req(inv_by["SRC-S-1097"]["doi"]=="10.4324/9780203607473" and inv_by["SRC-S-1121"]["doi"]=="10.1515/auk-2008-0205","identidad DOI de inventario diferente")
    # Append-only status/index/session records; status adds one current proposal block and changes only its date line.
    base_status=show(repo,Path("STATUS.md")).decode("utf-8")
    current_status=(repo/"STATUS.md").read_text(encoding="utf-8")
    normalized=current_status
    req(normalized.count(STATUS_BLOCK)==1,"bloque de estado #470 ausente o duplicado")
    normalized=normalized.replace("\n"+STATUS_BLOCK+"\n","",1)
    req(normalized==base_status,"STATUS contiene cambios fuera de la adenda")
    for path in [Path("incidencias/indice.md"),Path("registro-investigacion/bitacora-sesiones.md")]:
        req((repo/path).read_bytes().startswith(show(repo,path)),"bitácora o índice no es aditivo: "+str(path))
    result=json.loads((repo/PKG/"resultado.json").read_text(encoding="utf-8"))
    req(result.get("base_commit")==BASE,"resultado.json no fija el predecesor real")
    proj=result["projection_after_predecessor"]
    req(result["status"]=="propuesta_no_integrada" and proj["fixed_decisions"]==843 and proj["I"]==285 and proj["E1"]==501 and proj["E2"]==42 and proj["D"]==15 and proj["pending"]["total"]==1503 and proj["pilot_rows"]==927 and proj["catalog_sources"]==435,"proyección incorrecta")
    req(evidence["source_id_policy"]["catalog_rows_added"]==0 and evidence["integrated"] is False,"se añadió fuente o se afirmó integración")
    return {"base":BASE,"candidate_keys":len(CANDIDATES),"dispositions":{"E1":len(E1),"E2":len(E2),"D":len(D),"total":len(E1)+len(E2)+len(D)},"deferred_I":len(DEFERRED),"supporting_P_rows":1,"pilot_rows":len(current_pilot),"catalog_sources":len(parse(current_sources))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repo",default=".")
    ap.add_argument("--pruebas",action="store_true")
    a=ap.parse_args()
    repo=Path(a.repo).resolve()
    result=validate(repo)
    negatives=[]
    if a.pruebas:
        bad_evidence=json.loads((repo/EVIDENCE).read_text(encoding="utf-8")); bad_evidence["base_commit"]="dd1e2425f2cccb6c340ccb42d7537c17cc0c7165"
        try: validate_base_provenance(repo,evidence=bad_evidence)
        except Invalid: negatives.append({"caso":"evidencia.json con base histórica distinta","resultado":"rechazado"})
        else: raise Invalid("el control negativo de base fue aceptado")
        def expect_reject(label,mutator,source_data=None):
            rows=read_rows(repo/PILOT)
            mutator(rows)
            try:
                validate(repo,rows,source_data=source_data,strict_artifact=False)
            except Invalid:
                negatives.append({"caso":label,"resultado":"rechazado"})
                return
            raise Invalid("el control negativo fue aceptado: "+label)
        def target_wrong(rows):
            next(r for r in rows if r["id"]=="W7124141022")["duplicado_de"]="W7124158316"
        def target_missing(rows):
            rows[:] = [r for r in rows if r["id"]!="W2214661414"]
        def add_0358(rows):
            rows.append({"fecha":"2026-12-30","responsable":"César Benjamín","id":"SRC-S-0358","etapa1":"P","motivo":"","etapa2":"E2","pendiente":"","duplicado_de":"","motivo_etapa2":"mutación negativa"})
        def alias_duplicate(rows):
            rows[-1]["id"]="W7216943433"
        expect_reject("W7124141022 pierde el destino directo W2214661414",target_wrong)
        expect_reject("se elimina la fila P retenida W2214661414",target_missing)
        expect_reject("SRC-S-0358 se fuerza a E2",add_0358)
        expect_reject("el alias W7216943433 se trata como clave nueva",alias_duplicate)
        bad_sources=(repo/SOURCES).read_bytes()+b"\nSRC-9999,,,,,,,,,,,"
        expect_reject("se añade una fuente de catálogo",lambda rows:None,source_data=bad_sources)
    print(json.dumps({"estado":"verificado","base":BASE,**result,"negativos":negatives},ensure_ascii=False,sort_keys=True))
if __name__=="__main__":
    try:
        main()
    except (Invalid,subprocess.CalledProcessError,OSError,KeyError,ValueError) as e:
        print("ERROR: "+str(e),file=sys.stderr)
        sys.exit(1)
