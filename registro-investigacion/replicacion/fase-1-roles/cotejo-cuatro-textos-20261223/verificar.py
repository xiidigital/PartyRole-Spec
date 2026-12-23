"""Verificación no mutante de cuatro lecturas registradas en #256/#257/#259/#260."""
import csv, hashlib, io, json
from collections import Counter
from pathlib import Path

BASE_SHA="80f7e42a91d562e7e35523a146d221e2e70a989890a326bad753a5f8253553ca"
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
CAMP=HERE.parent/"campana-metadata-e05-pd-1969-local-20261223"/"adjudicacion-propuesta-1708.csv"
FIELDS=["fecha","responsable","id","etapa1","motivo","etapa2","pendiente","duplicado_de","motivo_etapa2"]
EXPECTED={256:("W2130256646","10.1109/wi-iat.2011.205","I"),257:("W2131480331","10.1109/icsmc.2008.4811349","I"),259:("W7165746909","10.3233/faia260776","I"),260:("W2519125769","10.1007/s10506-016-9185-2","P")}
def sha(b): return hashlib.sha256(b).hexdigest()
def csv_rows(b): return list(csv.DictReader(io.StringIO(b.decode("utf-8"),newline="")))
def build(base, decisions):
    assert sha(base)==BASE_SHA, "base histórica distinta"
    original=csv_rows(base); assert len(original)==505
    assert Counter(x["etapa2"] or x["etapa1"] for x in original)==Counter(E1=406,I=76,A=13,E2=7,D=3)
    assert len(decisions)==4 and len({x["issue"] for x in decisions})==4
    ids={x["id"] for x in original}
    with CAMP.open(encoding="utf-8",newline="") as f:
        reader=csv.DictReader(f)
        matches={}
        for row in reader:
            if row["identidad"] in {x["id"] for x in decisions}:
                assert row["identidad"] not in matches
                matches[row["identidad"]]=(reader.line_num,row)
    assert len(matches)==4
    buf=io.StringIO(newline=""); w=csv.DictWriter(buf,fieldnames=FIELDS,lineterminator="\n")
    for d in decisions:
        assert (d["id"],d["doi"],d["decision"])==EXPECTED[d["issue"]], "identidad/DOI/decisión incorrecta"
        assert d["id"] not in ids
        line,row=matches[d["id"]]
        assert line==d["linea"] and row["lote"]==d["lote"]
        assert (row["doi_esperado"].lower(),row["doi_respuesta_primario"].lower())==(d["doi"],d["doi"])
        assert row["decision_propuesta"]=="P" and row["titulo_capturado"]==d["titulo"]
        assert d["localizadores"] and d["url"].startswith("https://") and d["comentario"]
        if d["decision"]=="I":
            w.writerow(dict(fecha="2026-12-23",responsable="César Benjamín",id=d["id"],etapa1="P",motivo=f"E-05: lectura dirigida; procedencia y localizadores en la ficha #"+str(d["issue"]),etapa2="I",pendiente="",duplicado_de="",motivo_etapa2=f"Propuesta I por cotejo de texto completo: {d['hallazgo']} Localizadores: {d['localizadores']}. Límite: {d['limite']} DOI {d['doi']}; comentario {d['comentario']}."))
    proposed=base+buf.getvalue().encode("utf-8")
    new=csv_rows(proposed)
    assert proposed.startswith(base)
    assert len(new)==508 and len({x["id"] for x in new})==508
    assert Counter(x["etapa2"] or x["etapa1"] for x in new)==Counter(E1=406,I=79,A=13,E2=7,D=3)
    return proposed

def main():
    import argparse
    import copy
    ap=argparse.ArgumentParser();ap.add_argument("--build",action="store_true");args=ap.parse_args()
    base=(ROOT/"registro-investigacion"/"piloto.csv").read_bytes()[:275968]
    decisions=json.loads((HERE/"decisiones.json").read_text())
    proposed=build(base,decisions)
    if args.build: (HERE/"adenda-propuesta.csv").write_bytes(proposed[len(base):])
    assert base+(HERE/"adenda-propuesta.csv").read_bytes()==proposed
    neg=copy.deepcopy(decisions);neg[0]["doi"]="10.1109/incorrecto"
    try: build(base,neg)
    except AssertionError: pass
    else: raise AssertionError("el DOI negativo no se rechazó")
    neg=copy.deepcopy(decisions);neg[3]["decision"]="I"
    try: build(base,neg)
    except AssertionError: pass
    else: raise AssertionError("P promovida sin revisión")
    print(json.dumps({"base_filas":505,"base_sha256":sha(base),"propuesta_filas":508,"propuesta_sha256":sha(proposed),"identidades_cotejadas":4,"I_propuestas":3,"P_conservada":1,"definitivas_proyectadas":495,"saldo_proyectado":1851,"negativos_rechazados":2,"network_calls":0},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
