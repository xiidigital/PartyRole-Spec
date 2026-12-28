#!/usr/bin/env python3
"""Reconcilia localmente el saldo E-05 de 1.534 y una cola prioritaria de 17.
No consulta red ni decide elegibilidad; usa exclusivamente dos CSV públicos versionados.
"""
from __future__ import annotations
import argparse, collections, csv, hashlib, io, json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJ = Path("registro-investigacion/replicacion/fase-1-roles/e05-saldo419-posibles-20261227/saldo/proyeccion-1549-SOLO-SI-419.csv")
A4 = Path("registro-investigacion/replicacion/fase-1-roles/cribado-r6-local-20261222/fuente-cruce-a4.csv")
PILOTO=Path("registro-investigacion/piloto.csv")
COMMIT = "b72763b859732bf101dd08814ceac7f7ab4ad418"
GEST_COMMIT = "dd201f0471e2e9e425e53577ef01d9c7d16b4c2b"
EXPECTED = {
    PROJ.name: "4ee753396fff994c519b41a9954cbbe5cc910116",
    A4.name: "a4b0540ba5631a3a21deda0f43f6cf9bf94a01fc",
    PILOTO.name: "f9c804daeac2960e74ca3801b01f3ea75f228faf",
}
# 11 integrated fixed-cohort decisions (#435/#436), then #440/#441, then #445.
REMOVED = [
    "W2268617385", "SRC-007", "W3138187926", "W2912402120",
    "W2793890341", "W2572491855", "W2048180810", "W1480865297",
    "W2696953578", "W2303689427", "SRC-S-1071",
    "W7124211771", "W83426704",
    "W2908020756", "W3013986085",
]
# High-signal bibliographic candidates only. This is a reading/route queue,
# not an E-05 decision. Titles, DOI and year come verbatim from sourceA4.
PRIORITY = [
    ("W2153713290", "El título nombra explícitamente roles y organizaciones."),
    ("W2096297338", "El título promete modelado y análisis formal de organizaciones."),
    ("W2475870567", "El título promete formalizar organizaciones multiagente en sistemas de información."),
    ("W2129707835", "El título propone un marco genérico de organización de agentes."),
    ("W2171403887", "El título apunta a organizaciones multiagente jerárquicas adaptativas."),
    ("W4389000967", "El título propone sintetizar organizaciones desde descripciones de ingeniería."),
    ("W7124172599", "El título identifica una aproximación de programación basada en organización (OrgMAP)."),
    ("W39172999", "El título relaciona programación a gran escala y metáfora organizacional."),
    ("W2145548735", "El título trata modelado de organizaciones de red emergentes."),
    ("W7124152923", "El título identifica un modelo de referencia para organización en red."),
    ("W2282664606", "El título propone un marco para organizaciones multiagente."),
    ("W3096693863", "El título anuncia semántica formal multinivel de sociedades de agentes."),
    ("W2216910355", "El título vincula metarrazonamiento multiagente y diseño organizacional."),
    ("W1512603003", "El título aborda metas institucionales de sociedades multiagente."),
    ("W2487975772", "El título examina organizaciones de agentes; pertinencia exacta pendiente."),
    ("W1992113815", "El título propone organización de grupos en sociedad de agentes."),
    ("W2053762485", "El título trata adaptación multidimensional en organizaciones MAS."),
]
# Exclude the previously audited custody-13 block and titles about robotic
# operation, weapons, wargames, surveillance, traffic or emergency control.
CUSTODY13 = {
    "W1596333033", "W1987769722", "W202553942", "W2076701290",
    "W2114513455", "W2133901799", "W2138677310", "W2294035167",
    "W2945450199", "W3134765885", "W3175943338", "W4403797100",
    "W4416131323",
}
BANNED = ("robot", "unmanned", "drone", "military", "weapon", "wargame",
          "surveillance", "traffic", "evacuation", "clinical", "vehicle",
          "satellite", "security", "control", "forces")

def read_csv(data):
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))

def csv_bytes(rows, fields):
    f=io.StringIO(newline="");w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n",extrasaction="ignore");w.writeheader();w.writerows(rows);return f.getvalue().encode("utf-8")

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def main():
    ap=argparse.ArgumentParser();g=ap.add_mutually_exclusive_group(required=True);g.add_argument("--repo",type=Path);g.add_argument("--inputs",type=Path);ap.add_argument("--generar",type=Path,help="Directorio nuevo de salida; por defecto sólo verifica.");a=ap.parse_args()
    data={}
    for path in (PROJ,A4,PILOTO):
        raw=(a.inputs/path.name).read_bytes() if a.inputs else subprocess.check_output(["git","-C",str(a.repo),"show",COMMIT+":"+str(path)])
        got=git_blob_sha(raw);assert got==EXPECTED[path.name],(path.name,got,EXPECTED[path.name]);data[path.name]=raw
    base=read_csv(data[PROJ.name]);source=read_csv(data[A4.name])
    assert len(base) == 1549
    keys = [r["clave"] for r in base]
    assert len(keys) == len(set(keys)) == 1549
    source_by = {}
    for row in source:
        source_by.setdefault(row["citing_openalex_id"], []).append(row)
    removal_counts = {k: keys.count(k) for k in REMOVED}
    assert all(n == 1 for n in removal_counts.values()), removal_counts
    removed_rows = {k: next(r for r in base if r["clave"] == k) for k in REMOVED}
    assert all(r["estado_414"] == "P" for r in removed_rows.values())
    piloto=read_csv(data[PILOTO.name]); assert len(piloto)==892
    assert sum(r["etapa2"]=="I" for r in piloto)==308
    for k in REMOVED:
        m=[r for r in piloto if r["id"]==k];assert len(m)==1 and m[0]["etapa1"]=="P" and m[0]["etapa2"]==("E1" if k in {"W1480865297","W83426704"} else "I"),k
    current = [r for r in base if r["clave"] not in set(REMOVED)]
    assert len(current) == len({r["clave"] for r in current}) == 1534
    states = {}
    reasons = {}
    for r in current:
        states[r["estado_414"]] = states.get(r["estado_414"], 0) + 1
        reasons[r["motivo_cientifico_actual"]] = reasons.get(r["motivo_cientifico_actual"], 0) + 1
    assert states == {"P": 1523, "A": 11}, states
    assert reasons == {
        "P_EVIDENCIA_TEXTUAL_INSUFICIENTE": 660,
        "P_SIN_CAUSAL_CIENTIFICA_ADICIONAL_DOCUMENTADA": 393,
        "P_RESERVA_EDICION": 29,
        "P_SIN_RESUMEN_ASIGNABLE": 297,
        "P_D_HISTORICA_INSUFICIENTE_NO_FORMAL": 41,
        "P_LECTURA_NO_CERTIFICADA": 29,
        "P_CUSTODIA_PREVIA_SIN_NUEVO_DICTAMEN": 29,
        "P_RESERVA_ALCANCE": 44,
        "A_PREEXISTENTE": 11,
        "P_RESERVA_MANIFESTACION_RELACIONADA": 1,
    }, reasons
    assert collections.Counter(r["cierre_acceso_actual"] for r in current)=={
        "NO_CIERRE_ACCESO":1138,
        "CERRADA_RUTA_O_GESTION_SIN_NUEVA_VIA_ACREDITADA":354,
        "CIERRE_DOCUMENTAL_HISTORICO_OTRO_LIMITE":25,
        "NO_NUEVO_CIERRE_A":11,
        "CERRADA_RUTA_LITERAL_HTTP_TERMINAL_NUEVA":6}
    # Overlay the already integrated documentary/administrative ledgers. These are
    # references to exact records, not a claim of current availability or eligibility.
    ledgers=json.loads((ROOT/"insumos-gestiones.json").read_text())
    assert len(ledgers)==22 and len({x["ruta"] for x in ledgers})==22
    keys={r["clave"] for r in current}; matches=collections.defaultdict(list); antecedentes=[]
    for index,doc in enumerate(ledgers):
        path=doc["ruta"]
        raw=(a.inputs/"gestiones"/f"{index}.csv").read_bytes() if a.inputs else subprocess.check_output(["git","-C",str(a.repo),"show",GEST_COMMIT+":"+path])
        assert git_blob_sha(raw)==doc["blob"],path
        reader=csv.DictReader(io.StringIO(raw.decode("utf-8"),newline=""))
        identity_fields=[k for k in ("identidad","identidad_openalex","clave","W","w","w_objetivo","identidad_piloto","identidad_historica") if k in (reader.fieldnames or [])]
        assert identity_fields,path
        for record_no,row in enumerate(reader,1):
            keys_here={row.get(k,"") for k in identity_fields}&keys
            for k in sorted(keys_here):
                estado="ANTECEDENTE_VERSIONADO"
                if path.endswith("e05-dock-i-20261226/gestiones-cinco.csv") and "no reintento" in row.get("disposicion_gestion","").casefold():
                    estado="CIERRE_RUTA_ESPECIFICA_HTTP_"+row.get("http","ND")+"_NO_REINTENTO"
                if path.endswith("e05-dieciseis-gestiones97-20261226/gestiones-97.csv") and any(v in row.get("motivo_observado","").casefold() for v in ("copia privada","privado.")):
                    estado="CUSTODIA_PRIVADA_HISTORICA_REGISTRADA"
                if path.endswith("consolidado-100-rutas-77-admin385-20261226/recibos-ruta-77.csv"):
                    estado="RECIBO_RUTA_HTTP_"+row.get("estado_http","ND")+"_HISTORICO"
                rec={"clave":k,"ruta":path,"blob":doc["blob"],"registro_csv":record_no,"campos_identidad":";".join(f for f in identity_fields if row.get(f)==k),"disposicion_cotejo":estado}
                antecedentes.append(rec);matches[k].append(rec)
    antecedentes.sort(key=lambda r:(r["clave"],r["ruta"],r["registro_csv"]))
    assert any(x["ruta"].endswith("e05-dock-i-20261226/gestiones-cinco.csv") for x in matches["W2145548735"])
    assert all(any(x["ruta"].endswith("e05-dieciseis-gestiones97-20261226/gestiones-97.csv") for x in matches[k]) for k in ("W1512603003","W4389000967"))
    afields=["clave","ruta","blob","registro_csv","campos_identidad","disposicion_cotejo"]
    antecedente_bytes=csv_bytes(antecedentes,afields)
    assert any(x["disposicion_cotejo"]=="CIERRE_RUTA_ESPECIFICA_HTTP_403_NO_REINTENTO" for x in matches["W2145548735"])
    assert all(any(x["disposicion_cotejo"]=="CUSTODIA_PRIVADA_HISTORICA_REGISTRADA" for x in matches[k]) for k in ("W1512603003","W4389000967"))
    # Historical labels are explicitly historical; any matched ledger requires
    # documentary reconciliation, not automatic reopening. No unmatched row
    # is interpreted as evidence that no administrative treatment exists.
    for r in current:
        k=r["clave"];r["manejo_admin_heredado_419"]=r["manejo_admin_actual"];r["cierre_acceso_heredado_419"]=r["cierre_acceso_actual"]
        r["registros_gestion_cotejados"]=len(matches[k]);r["disposiciones_gestion_cotejadas"]=";".join(sorted({x["disposicion_cotejo"] for x in matches[k]}))
        r["restriccion_operativa"]="NO_REABRIR_O_CONSULTAR_SIN_CONCILIAR_ANTECEDENTES" if matches[k] else "SIN_COINCIDENCIA_EN_SUBCONJUNTO_NO_AUTORIZA_CONSULTA"
    fields=["clave","estado_414","motivo_cientifico_actual","manejo_admin_heredado_419","cierre_acceso_heredado_419","estado_auditoria_base","registros_gestion_cotejados","disposiciones_gestion_cotejadas","restriccion_operativa"]
    saldo=csv_bytes(current,fields)
    by_key = {r["clave"]: r for r in current}
    qrows = []
    qseen = set()
    dois = set()
    for rank, (key, rationale) in enumerate(PRIORITY, 1):
        assert key not in CUSTODY13 and key not in qseen
        qseen.add(key)
        r = by_key[key]
        assert r["estado_414"] == "P"
        assert r["motivo_cientifico_actual"] in {
            "P_EVIDENCIA_TEXTUAL_INSUFICIENTE", "P_SIN_RESUMEN_ASIGNABLE"}
        assert r["cierre_acceso_actual"] == "NO_CIERRE_ACCESO"
        assert r["manejo_admin_actual"] == "SIN_NUEVO_MANEJO_ACREDITADO"
        assert r["estado_auditoria_base"] == "SIN_PDF_OA_EN_UBICACIONES"
        candidates = source_by.get(key, [])
        assert len(candidates) == 1, (key, len(candidates))
        m = candidates[0]
        assert m["citing_title"] and m["citing_doi"] and m["citing_publication_year"]
        title = m["citing_title"].casefold()
        assert not any(t in title for t in BANNED), (key, m["citing_title"])
        doi = m["citing_doi"].removeprefix("https://doi.org/").lower()
        assert doi not in dois, (key, doi)
        dois.add(doi)
        assert "pendiente de cribado" in m["disposition"]
        qrows.append({
            "prioridad": rank, "clave": key, "doi": doi,
            "titulo": m["citing_title"], "anio": m["citing_publication_year"],
            "estado_cientifico": r["estado_414"],
            "motivo_p": r["motivo_cientifico_actual"],
            "cierre_acceso_heredado_419": r["cierre_acceso_actual"],
            "estado_auditoria": r["estado_auditoria_base"],
            "manejo_admin_heredado_419": r["manejo_admin_actual"],
            "registros_gestion_cotejados":len(matches[key]),
            "disposiciones_gestion_cotejadas":r["disposiciones_gestion_cotejadas"],
            "restriccion_operativa":r["restriccion_operativa"],
            "motivo_prioridad": rationale,
            "limite": "Priorización inicial retrospectiva, no cola operativa. Revisar antecedentes y acreditar ruta nueva; no autoriza consulta ni dictamen.",
            "fuente_metadata": "cribado-r6-local-20261222/fuente-cruce-a4.csv",
            "fuente_saldo": "e05-saldo419-posibles-20261227/saldo/proyeccion-1549-SOLO-SI-419.csv",
        })
    queue=csv_bytes(qrows,list(qrows[0]))
    if a.generar:
        target=a.generar.resolve();target.mkdir(mode=0o700,parents=False,exist_ok=False)
        (target/"saldo-1534.csv").write_bytes(saldo);(target/"prioridad-17.csv").write_bytes(queue);(target/"antecedentes-gestiones.csv").write_bytes(antecedente_bytes)
    else:
        assert (ROOT/"saldo-1534.csv").read_bytes()==saldo
        assert (ROOT/"prioridad-17.csv").read_bytes()==queue
        assert (ROOT/"antecedentes-gestiones.csv").read_bytes()==antecedente_bytes
    print(f"OK corte #445 main {COMMIT}; 1549 - 15 = {len(current)} únicas; "
          f"{states}; cola {len(qrows)}; no provider calls.")
    print(f"Gestiones: {len(antecedentes)} referencias, {sum(bool(v) for v in matches.values())} claves; 17 iniciales con antecedentes: {sum(bool(matches[k]) for k,_ in PRIORITY)}")

if __name__ == "__main__":
    main()

