#!/usr/bin/env python3
"""Reproduce la conciliación sin consultas de red ni cambios en el repositorio."""
import csv
import io
import json
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFINITIVE = {"E1", "E2", "I", "D"}

def definitive(row):
    return bool(row and (row["etapa2"] in DEFINITIVE or row["etapa1"] in {"E1", "D"}))

def index(records, key):
    result = {r[key]: r for r in records}
    assert len(result) == len(records), key
    return result

def make_csv(header, rows):
    out = io.StringIO(newline="")
    # Coincide con los CSV del expediente (LF; campos con coma, CR, LF o comillas entrecomillados).
    def field(value):
        value = "" if value is None else str(value)
        return '"' + value.replace('"', '""') + '"' if any(ch in value for ch in ',\r\n"') else value
    for row in [header, *rows]:
        out.write(",".join(map(field, row)) + "\n")
    return out.getvalue()

def build(data):
    maps = {name: index(records, "id" if name == "pilot" else "clave" if name == "disp" else "identidad")
            for name, records in data.items()}
    residual, retired = [], []
    for s in data["saldo"]:
        ident = s["identidad"]
        v = maps["inv"].get(ident, {})
        p = maps["pilot"].get(ident, {})
        kind = "literal"
        if not definitive(p):
            aliases = [x for x in (v.get("id_openalex"), v.get("doi")) if x and x != ident
                       and definitive(maps["pilot"].get(x))]
            assert len(aliases) <= 1, ident
            if aliases:
                p = maps["pilot"][aliases[0]]
                kind = "inventario_W" if aliases[0].startswith("W") else "inventario_DOI"
        if definitive(p):
            retired.append([ident, p["id"], kind, s["categoria_documental"], p["_row"],
                            v.get("_row", ""), p["etapa2"] or p["etapa1"]])
            continue
        h = maps["disp"][ident]
        m = maps["sem"].get(ident, {})
        a1 = maps["admin322"].get(ident, {})
        a2 = maps["admin56"].get(ident, {})
        a3 = maps["admin7"].get(ident, {})
        assert sum(map(bool, (a1, a2, a3))) <= 1, ident
        adm = "ADMIN322" if a1 else "GESTIONES56" if a2 else "CIERRES7" if a3 else ""
        reason = a1.get("tipo_limite", a2.get("tipo_limite", "HTTP_" + a3["http_observado"] if a3 else ""))
        action = ("CONSERVAR_CIERRE_DE_RUTA_SIN_RECONSULTA_SIN_NUEVA_EVIDENCIA_EXACTA"
                  if adm else h["accion_documental_no_dictamen"])
        residual.append([ident, s["categoria_documental"], s["_row"], p.get("id", ""), p.get("_row", ""),
                         p.get("etapa1", ""), p.get("etapa2", ""), p.get("pendiente", ""),
                         "FILA_SIN_DICTAMEN_DEFINITIVO" if p else "SIN_FILA_DEFINITIVA_EN_PILOTO",
                         h["_row"], h["nivel_evidencia"], h["accion_documental_no_dictamen"],
                         h["marca_inventario_historica"], m.get("_row", ""), m.get("decision_semantica", ""),
                         m.get("categoria_motivo_semantica", ""), v.get("_row", ""), v.get("tipo_impedimento", ""),
                         adm, (a1 or a2 or a3).get("_row", ""), reason, action])
    assert len(retired) == len({r[1] for r in retired}) == 96
    assert len(residual) == len({r[0] for r in residual}) == 1653
    assert not {r[0] for r in retired} & {r[0] for r in residual}
    assert Counter(r[1] for r in residual) == {"MATRIZ":814,"OTRAS":152,"NO_ASIGNABLE":306,"ADMIN":322,"ASIGNABLE_SIN_MATRIZ":48,"A":11}
    assert Counter(r[6] for r in retired) == {"I":61,"E1":25,"E2":10}
    assert Counter(r[2] for r in retired) == {"literal":90,"inventario_W":4,"inventario_DOI":2}
    assert Counter(r[18] for r in residual) == {"ADMIN322":322,"GESTIONES56":56,"CIERRES7":7,"":1268}
    assert sum(bool(r[13]) for r in residual) == 1407
    assert sum(bool(r[16]) for r in residual) == 1642
    assert sum(bool(r[4]) for r in residual) == 11
    return {
        "saldo-1653.csv": make_csv(
            ["identidad","categoria_documental_historica","registro_saldo1749","id_piloto","registro_piloto",
             "etapa1_piloto","etapa2_piloto","pendiente_piloto","estado_al_corte","registro_disposicion1791",
             "nivel_evidencia_historico","accion_documental_historica","marca_inventario_historica",
             "registro_semantica1708","decision_semantica_historica","categoria_motivo_semantica_historica",
             "registro_inventario1969","tipo_impedimento_inventario","ledger_cierre_gestion","registro_cierre",
             "tipo_limite_cierre","siguiente_accion_documental_conservada"], residual),
        "conciliacion-96.csv": make_csv(
            ["identidad_historica","identidad_piloto","tipo_enlace","categoria_historica",
             "registro_piloto","registro_inventario","dictamen_piloto"], retired)
    }

def verify():
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    data = {}
    for name, source in manifest["fuentes"].items():
        spec = manifest["corte"] + ":" + source["path"]
        sha = subprocess.check_output(["git", "rev-parse", spec], text=True).strip()
        assert sha == source["blob"], (name, sha)
        raw = subprocess.check_output(["git", "show", spec])
        records = list(csv.DictReader(io.StringIO(raw.decode("utf-8"), newline="")))
        assert len(records) == source["records"], name
        for i, row in enumerate(records, 2):
            row["_row"] = i
        data[name] = records
    for name, content in build(data).items():
        assert (HERE / name).read_bytes() == content.encode("utf-8"), name
    print("OK: 96 enlaces, 1653 claves, 385 gestiones, archivos idénticos.")

if __name__ == "__main__":
    verify()
