import csv,hashlib,io,json,argparse
from pathlib import Path
from collections import Counter
BASE="06e4774aa4265ee359f1d99504d27e30d4b980a8"
PILOT="b60a524e769f31431e9137a556f9959aae076aea"
SEM="7999906fc1e023f3b74896f4283880a66cc30673"
def require(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def csvbytes(head,rows):
    out=io.StringIO(newline=""); w=csv.writer(out,lineterminator="\r\n"); w.writerow(head);w.writerows(rows)
    return out.getvalue().encode("utf-8")
def norm(s): return s.strip().lower().removeprefix("https://doi.org/").removeprefix("doi:")
def totals(rows):return dict(sorted(Counter(x["etapa2"] or x["etapa1"] for x in rows).items()))
def verify(base,addition,expected,semrows):
    require(blob(base)==PILOT,"base")
    old=list(csv.DictReader(io.StringIO(base.decode(),newline="")))
    require(len(old)==len({x["id"] for x in old})==521,"filas base")
    require(totals(old)=={"A":13,"D":3,"E1":415,"E2":7,"I":83},"balance base")
    n=list(csv.DictReader(io.StringIO(addition.decode(),newline="")))
    require(len(n)==4 and len({x["id"] for x in n})==4 and {x["id"] for x in n}==expected,"conjunto de cuatro")
    require(all(x["etapa1"]=="P" and x["etapa2"]=="I" and x["motivo_etapa2"] and not any(x[k] for k in ("pendiente","duplicado_de")) for x in n),"etapas")
    require(not (set(x["id"] for x in old)&expected),"duplicado piloto")
    require(all(semrows[x["id"]][1]["decision_semantica"]=="P" for x in n),"estado histórico P")
    candidate=base+addition.split(b"\n",1)[1]
    require(candidate[:len(base)]==base and base.endswith(b"\n"),"prefijo")
    parsed=list(csv.DictReader(io.StringIO(candidate.decode(),newline="")))
    require(parsed==old+n and len(parsed)==525,"adenda íntegra")
    require(totals(parsed)=={"A":13,"D":3,"E1":415,"E2":7,"I":87},"balance candidato")
    return {"filas_base":521,"filas_si_se_integra":525,"definitivas_si_se_integra":512,"pendientes_si_se_integra":1834,"categorias":totals(parsed),"prefijo_intacto":True,"blob_candidato_en_memoria":blob(candidate),"sha256_prefijo":sha(base),"sha256_adenda":sha(addition)}

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--repo",required=True,type=Path);ap.add_argument("--negativos",action="store_true");args=ap.parse_args()
    here=Path(__file__).resolve().parent
    current=(args.repo/"registro-investigacion/piloto.csv").read_bytes()
    addition=(here/"adenda-piloto-propuesta.csv").read_bytes()
    appended=addition.split(b"\n",1)[1]
    if blob(current)==PILOT:
        base=current
    else:
        require(current.endswith(appended),"piloto candidato no tiene adenda exacta")
        base=current[:-len(appended)]
    sem=(args.repo/"registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv").read_bytes()
    require(blob(sem)==SEM,"blob semántico")
    matrix=list(csv.DictReader((here/"dictamenes-12.csv").open(encoding="utf-8",newline="")))
    expected={"W4410404941","W2497874741","W1911903701","W201563358"}
    require(len(matrix)==len({r["id"] for r in matrix})==12 and {r["id"] for r in matrix if r["propuesta"]=="I"}==expected,"matriz")
    require(all(r["etapa1_previa"]=="P" and r["propuesta"]=="P" for r in matrix if r["id"] not in expected),"ocho P")
    rd=csv.DictReader(io.StringIO(sem.decode(),newline="")); exact={}
    ids={r["id"] for r in matrix}
    for r in rd:
        if r["identidad"] in ids:
            require(r["identidad"] not in exact,"identidad duplicada")
            exact[r["identidad"]]=(rd.line_num,r)
    require(set(exact)==ids,"identidades fuente")
    for row in matrix:
        line,r=exact[row["id"]]
        require(line==int(row["linea_fisica"]) and r["decision_semantica"]=="P" and r["id_openalex_respuesta"]==row["id"],"identidad/fila")
        require(norm(r["doi_respuesta_primario"])==norm(row["doi"]) and r["archivo_json"]==row["archivo_json"],"DOI/JSON")
        require(r["resumen_asignable_a_edicion"]=="si" and sha(r["resumen_reconstruido"].encode())==row["sha256_resumen_utf8"]==r["sha256_resumen_utf8"],"resumen")
    a=(here/"adenda-piloto-propuesta.csv").read_bytes()
    result=verify(base,a,expected,exact)
    if args.negativos:
        for label,b,c in [("prefijo_alterado",b"X"+base[1:],a),("quinta_fila",base,a+a.split(b"\n",1)[1].split(b"\n",1)[0]+b"\n"),("etapa1_alterada",base,a.replace(b",P,",b",E1,",1)),("sin_adenda",base,a.split(b"\n",1)[0]+b"\n")]:
            try:verify(b,c,expected,exact)
            except ValueError: result.setdefault("negativos",{})[label]="rechazado"
            else: raise ValueError("negativo aceptado "+label)
    result["resumenes_exactos_verificados"]=12
    print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=="__main__":
    main()
