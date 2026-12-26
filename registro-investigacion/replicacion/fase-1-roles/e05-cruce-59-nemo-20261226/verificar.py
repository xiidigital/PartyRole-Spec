#!/usr/bin/env python3
"""Verifica la matriz bibliográfica contra fuentes versionadas sin red."""
import argparse
import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path
from collections import Counter

HERE = Path(__file__).resolve().parent

def rows(raw):
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8"), newline="")))

def git_blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def validate(root, sources=None):
    manifest = json.loads((root/"manifest.json").read_text(encoding="utf-8"))
    data = {}
    for k, s in manifest["fuentes"].items():
        if sources is None:
            raw = subprocess.check_output(["git", "show", manifest["corte"]+":"+s["path"]])
        else:
            raw = (sources/(k+".csv")).read_bytes()
        assert git_blob(raw) == s["blob"], k
        data[k] = rows(raw)
    raw_matrix = (root/"referencias-59.csv").read_bytes()
    assert hashlib.sha256(raw_matrix).hexdigest() == manifest["artefacto_59"]["sha256"]
    matrix = rows(raw_matrix)
    assert len(matrix) == len({(r["origen"], r["ordinal"]) for r in matrix}) == 59
    assert [(r["origen"],r["ordinal"],r["pagina_pdf"]) for r in matrix] == [(r["origen"],r["ordinal"],r["pagina_pdf_inicio"]) for r in data["localizadores"]]
    assert Counter(r["origen"] for r in matrix) == {"W2749216932":25,"SRC-0332":34}
    assert Counter(r["estado_enlace"] for r in matrix) == {"OBRA_COTEJADA_MANIFESTACION_NO_ACREDITADA":3,"ASOCIACION_PROBABLE_RESERVADA":1,"NO_RESUELTO_A_CATALOGO_COHORTE":55}
    links = {(r["origen"],r["ordinal"]):r for r in matrix if r["destino_canonico"]}
    assert set(links) == {("W2749216932","7"),("SRC-0332","11"),("SRC-0332","20"),("SRC-0332","31")}
    assert all(not any(r[k] for k in ("destino_canonico","alias_catalogo","w_destino","doi_destino","etapa2_destino")) for r in matrix if r["estado_enlace"]=="NO_RESUELTO_A_CATALOGO_COHORTE")
    p = {r["id"]:r for r in data["pilot"]}
    c = {r["id"]:r for r in data["catalogo"]}
    i = {r["identidad"]:r for r in data["inv"]}
    for key in links:
        r = links[key]
        assert r["etapa2_destino"] == p[r["destino_canonico"]]["etapa2"] == "I"
    a, b = links["W2749216932","7"], links["SRC-0332","11"]
    assert a["estado_enlace"] == "ASOCIACION_PROBABLE_RESERVADA"
    for r in (a,b):
        assert (r["destino_canonico"],r["alias_catalogo"],r["w_destino"]) == ("SRC-029","SRC-0314","W2108234081")
    assert "Modeling" in a["referencia_bibliografica"] and "Models" in b["referencia_bibliografica"]
    assert c["SRC-0314"]["title"].endswith("Models")
    assert "SRC-029/W2108234081" in c["SRC-0314"]["notes"]
    assert i["SRC-029"]["id_openalex"] == "W2108234081"
    r=links["SRC-0332","20"]
    assert (r["destino_canonico"],r["w_destino"]) == ("SRC-0002","W7250647378")
    assert p["W7250647378"]["etapa1"]=="D" and p["W7250647378"]["duplicado_de"]=="SRC-0002"
    r=links["SRC-0332","31"]
    assert (r["destino_canonico"],r["w_destino"]) == ("SRC-0001","W2038429440")
    assert r["doi_destino"] == c["SRC-0001"]["doi"]
    assert any(r["doi_destino"].lower()==x["destino_doi"].lower() and "W2038429440" in x["destino_ids"] for x in data["previo"])
    print("OK: 59 localizadores, 3 vínculos de obra, 1 asociación probable y 55 reservas.")

if __name__ == "__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--sources",type=Path,help="copias locales exactas de los cinco blobs (opcional; se verifican huellas)")
    ap.add_argument("--root",type=Path,default=HERE)
    args=ap.parse_args()
    validate(args.root,args.sources)
