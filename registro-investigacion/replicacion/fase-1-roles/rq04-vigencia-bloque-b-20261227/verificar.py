"""Verificación local del contraste. No abre originales privados ni usa la red."""
import argparse, csv, hashlib, io, os, subprocess
from pathlib import Path

D = Path(__file__).resolve().parent
def check(ok, msg):
    if not ok:
        raise ValueError(msg)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def rows(b):
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"))))
def local(name):
    return (D / name).read_bytes()
def check_panel(panel, anchors, pilot):
    check(len(panel) == 66, "cantidad")
    check(sha("".join(x["piloto"]+"\n" for x in panel).encode()) ==
          "5997a7de8c44364be2eb20f98faa7495c201fc92698121d8ab26986ec7d79a1a", "orden asignado")
    check(len({x["fuente"] for x in panel}) == 66, "alias")
    for i,x in enumerate(panel,1):
        k = x["piloto"]
        q, p = anchors[k], pilot[k]
        check(q["SRC"] == x["fuente"] and x["grupo"] == q["grupo"], "fuente")
        check(x["orden"] == str(i) and q["dictamen_y_limite"] ==
              "registro-investigacion/piloto.csv#L"+x["linea_piloto"], "ancla")
        check("RQ-04" in q["RQ_ficha_o_dictamen"] and "RQ-04" not in q["RQ_localizada"], "uso previo")
        check(p["etapa2"] == "I" and sha(p["motivo_etapa2"].encode()) ==
              x["sha256_motivo_etapa2"] == q["sha256_motivo_etapa2"], "dictamen")
        check(x["uso"] == {12:"limites",32:"control",47:"lapso"}.get(i,"sin_delta"),"selección")
def check_delta(delta):
    check(len(delta)==3 and {x["fuente"] for x in delta}=={"SRC-0251","SRC-0211","SRC-0234"}, "conjunto")
    for x in delta:
        expected = {"SRC-0251":("lapso","S S S L ND ND"),
                    "SRC-0211":("limites","S S S L ND L"),
                    "SRC-0234":("control","S L ND L ND ND")}[x["fuente"]]
        check((x["funcion"]," ".join(x[c].split()[0] for c in "TOVDRG"))==expected, "pruebas")
def main():
    a=argparse.ArgumentParser()
    a.add_argument("repo",type=Path)
    a.add_argument("--claves",type=Path)
    args=a.parse_args()
    expected={line[66:]:line[:64] for line in local("SHA256SUMS").decode().splitlines()}
    check(set(expected)=={"bloque.csv","candidatos.csv","README.md","verificar.py","insumos.csv"},"manifiesto")
    for name,h in expected.items():
        check(sha(local(name))==h,name)
    check(sha(local("insumos.csv"))=="dab4f120909a4230e32223246cbb67268671f4b0c2a5de590b42a04cc28db9ae","base")
    data={}
    for x in rows(local("insumos.csv")):
        path=x["ruta"]
        name=Path(path).name
        b=args.claves.read_bytes() if name=="claves.csv" and args.claves else subprocess.check_output(
            ["git","-C",str(args.repo),"show",x["commit"]+":"+path],
            env=dict(os.environ,GIT_NO_LAZY_FETCH="1"))
        check(sha(b)==x["sha256"] and hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()==x["blob"],path)
        data[name]=b
    previous={x["fuente"] for x in rows(data["evidencia.csv"])}
    idx=rows(data["claves.csv"])
    eligible=[x for x in idx if "RQ-04" in x["RQ_ficha_o_dictamen"] and "RQ-04" not in x["RQ_localizada"] and x["SRC"] not in previous]
    panel=rows(local("bloque.csv"))
    check(len(eligible)==132 and [x["piloto"] for x in eligible[66:]]==[x["piloto"] for x in panel],"bloque B")
    pilot={x["id"]:x for x in rows(data["piloto.csv"]) if x["etapa2"]=="I"}
    anchors={x["piloto"]:x for x in idx}
    check_panel(panel,anchors,pilot)
    catalog={x["id"]:x for x in rows(data["fuentes.csv"])}
    for x in panel:
        k=x["fuente"]
        check(x["piloto"] in data["piloto.csv"].decode().splitlines()[int(x["linea_piloto"])-1],"línea física")
        for col in ("title","doi","url"):
            value=catalog[k][col].strip().casefold()
            matches={j for j,t in catalog.items() if value and t[col].strip().casefold()==value and j!=k}
            check(not matches or (k,col,matches)==("SRC-0327","title",{"SRC-0310"}),"coincidencia de catálogo")
    base={x["prueba"]:x["fuentes_S"] for x in rows(data["sensibilidad.csv"]) if x["escenario"]=="AHMC"}
    check([base[c] for c in "VDRG"]==["0297 0406 0416","-","-","-"],"referencia")
    delta=rows(local("candidatos.csv"))
    check_delta(delta)
    check("un rol por miembro" in data["SRC-0234.md"].decode() and "alta y terminación del vínculo contractual local" in data["datos.json"].decode()
          and "rol contextual de grupo con lapso" in data["matriz.json"].decode(),"lecturas")
    # Mutaciones sobre copias en memoria, independientes del checksum de salida.
    def trial(fn,*args):
        try:
            fn(*args)
        except ValueError:
            return
        raise ValueError("mutación aceptada")
    trial(check_panel,panel[1:],anchors,pilot)
    trial(check_panel,panel[::-1],anchors,pilot)
    for field,val in [("fuente","SRC-0001"),("sha256_motivo_etapa2","0"*64),("linea_piloto","0")]:
        trial(check_panel,[dict(panel[0],**{field:val})]+panel[1:],anchors,pilot)
    k=panel[0]["piloto"]
    trial(check_panel,panel,{**anchors,k:dict(anchors[k],RQ_localizada="RQ-04")},pilot)
    for field in "DRG":
        trial(check_delta,[dict(delta[0],**{field:"S"})]+delta[1:])
    trial(check_delta,[dict(x,funcion="lapso") if x["fuente"]=="SRC-0211" else x for x in delta])
    print("OK 12 insumos, bloque B 66/66, 2 aportes V y 1 control, 10 negativos")
if __name__=="__main__":
    main()
