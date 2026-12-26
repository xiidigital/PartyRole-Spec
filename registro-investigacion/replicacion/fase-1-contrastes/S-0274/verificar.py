#!/usr/bin/env python3
"""Control offline de una nota histórica, no de los documentos municipales."""
import copy
import hashlib
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[3]
OBJETO = (
    "registro-investigacion/replicacion/fase-1-roles/"
    "conservacion-11pr-61-20261224/objetos/exactos/"
    "364c22df800c724cbd7140b977962363a22af243.md"
)
BLOB = "364c22df800c724cbd7140b977962363a22af243"
SHA = "60f1ac46709014d419f706b4b467869e29f5b15396027dea44bc7aa7e66888ba"

def exigir(cond, mensaje):
    if not cond:
        raise ValueError(mensaje)

def indices(filas):
    por_id = {f["id"]: f for f in filas}
    exigir(len(por_id) == len(filas), "Identidades duplicadas")
    return por_id

def cumplir(instruccion, constancias):
    """Solo una constancia atribuible, específica y vinculada cambia su estado."""
    return "ACREDITADO" if any(
        c.get("tipo") == "CONSTANCIA_CUMPLIMIENTO"
        and c.get("instruccion") == instruccion["id"]
        and c.get("objeto") == instruccion["objeto"]
        and c.get("acto_origen") == instruccion["acto_origen"]
        and bool(c.get("fecha")) and bool(c.get("responsable"))
        and bool(c.get("localizador"))
        for c in constancias
    ) else "NO_ACREDITADO"

def validar(m, nota):
    exigir(m["expediente"] == "S-0274" and m["issue"] == 151
           and m["estado"] == "ABIERTO_CUSTODIA_Y_CUMPLIMIENTO", "Alcance alterado")
    p = m["procedencia"]
    exigir(p["ruta"] == OBJETO and p["pr_conservacion"] == 286
           and p["pr_historico"] == 152 and p["blob_git"] == BLOB
           and p["head_historico"] == "5eb86e9e1891e554491acef1c9e776455b4d3f95"
           and p["sha256"] == SHA and p["bytes"] == 15141, "Ancla histórica alterada")
    exigir(len(nota) == p["bytes"] and hashlib.sha256(nota).hexdigest() == SHA
           and hashlib.sha1(b"blob " + str(len(nota)).encode() + b"\0" + nota).hexdigest() == BLOB,
           "Objeto histórico no coincide")
    exigir(p["nivel"] == "NOTA_ANALITICA_VERSIONADA_NO_ORIGINAL"
           and p["originales_conservados"] == 0
           and p["estado_custodia"] == "NO_ACREDITADA", "Nota no es original")
    periodos = indices(m["periodos"])
    esperado = {
        "PERIODO-ALCALDIA-2016": ("Mayor", None, "2017-04-03", "PERIODO_ALCALDIA_CITADO"),
        "NOMBRAMIENTO-ALCALDIA": ("Mayor", None, None, "RESTO_ANIO_OFICIAL_SIN_FECHA_TERMINAL_ACREDITADA"),
        "NOMBRAMIENTO-SUPERINTENDENT": ("Superintendent of Buildings", "2017-02-01", None,
                                      "RESTO_ANIO_OFICIAL_SIN_FECHA_TERMINAL_ACREDITADA"),
    }
    exigir(set(periodos) == set(esperado), "Periodos faltantes o adicionales")
    for k, f in periodos.items():
        exigir(tuple(f[c] for c in ("cargo", "fecha_efecto", "fecha_terminal", "alcance")) == esperado[k],
               f"Fecha o alcance transferidos indebidamente: {k}")
        exigir(bool(f["localizador"]), "Falta localizador del periodo")
    observaciones = indices(m["observaciones"])
    tipos = {"A01": "NOMBRAMIENTO", "A02": "ACEPTACION_Y_JURAMENTO",
             "A03": "DECISION_DE_NOMBRAMIENTO", "A04": "DESIGNACION_COLECTIVA",
             "A05": "AUTOINFORME", "A06": "IDENTIFICACION_NOMBRE_CARGO"}
    exigir(set(observaciones) == set(tipos), "Actos faltantes o añadidos")
    for k, t in tipos.items():
        exigir(observaciones[k]["tipo"] == t and bool(observaciones[k]["localizador"]),
               f"Tipo o localizador incorrecto: {k}")
    exigir(observaciones["A04"]["actor_documentado"] == "Board of Trustees"
           and observaciones["A04"]["estado"] == "DOCUMENTADO_EN_COTEJO_HISTORICO"
           and observaciones["A05"]["estado"] == "DECLARACION_DE_AUTOR_NO_CUMPLIMIENTO"
           and observaciones["A06"]["estado"] == "CORROBORA_FORMA_NOMINAL_NO_VIGENCIA_JURIDICA",
           "Promoción indebida de evidencia")
    for k in ("A01", "A02", "A03"):
        exigir(observaciones[k]["estado"] == "DOCUMENTADO_EN_COTEJO_HISTORICO",
               "Estado histórico de nombramiento/aceptación alterado")
    instrucciones = indices(m["instrucciones"])
    exigir(set(instrucciones) == {"I01", "I02"}, "Dos instrucciones distintas requeridas")
    asignacion = {"I01": ("Village Clerk", "LISTA_PATRIMONIAL"),
                  "I02": ("Superintendent of Buildings", "EXPEDIENTE_DE_LA_PROPIEDAD")}
    exigir(m["constancias_cumplimiento"] == [], "No constan cumplimientos reales en este corte")
    for k, f in instrucciones.items():
        exigir((f["destinatario"], f["objeto"]) == asignacion[k]
               and f["acto_origen"] == "A04"
               and f["orden"] == "DOCUMENTADA_EN_COTEJO_HISTORICO"
               and f["ejecutor_atribuido"] is None and bool(f["constancia_requerida"])
               and f["estado_cumplimiento"] == cumplir(f, m["constancias_cumplimiento"]),
               f"Orden convertida en cumplimiento o ejecución individual: {k}")
    exigir(set(m["limites"]) == {"vigencia_juridica", "vacancia", "ejecucion_individual",
                                "ausencia_de_ejecucion"}
           and set(m["limites"].values()) == {"NO_ACREDITADA"},
           "Ausencia de evidencia convertida en conclusión")
    exigir(m["seguimiento"]["p1_custodia"] == 4945571638
           and m["seguimiento"]["p1_seguimiento"] == 4945571647
           and m["seguimiento"]["pr_152_integrado"] is False
           and m["seguimiento"]["issue_151_cerrado"] is False, "Falso cierre o fusión")
    return instrucciones

def main():
    m = json.loads((AQUI / "matriz.json").read_text(encoding="utf-8"))
    nota = (RAIZ / OBJETO).read_bytes()
    i = validar(m, nota)
    # Contrafactual sintético aislado; no se añade a la matriz real.
    c = {"tipo": "CONSTANCIA_CUMPLIMIENTO", "instruccion": "I01", "objeto": "LISTA_PATRIMONIAL",
         "acto_origen": "A04", "fecha": "FECHA_FICTICIA", "responsable": "ACTOR_FICTICIO",
         "localizador": "CONSTANCIA_FICTICIA"}
    exigir(cumplir(i["I01"], [c]) == "ACREDITADO" and cumplir(i["I02"], [c]) == "NO_ACREDITADO",
           "Una constancia no cubre dos instrucciones")
    c2 = dict(c, instruccion="I02", objeto="EXPEDIENTE_DE_LA_PROPIEDAD")
    exigir(cumplir(i["I02"], [c2]) == "ACREDITADO" and cumplir(i["I01"], [c2]) == "NO_ACREDITADO",
           "No hay reciprocidad de constancias")
    for campo, valor in (("tipo", "AUTOINFORME"), ("tipo", "ORDEN"), ("responsable", None),
                         ("fecha", None), ("localizador", None), ("acto_origen", "OTRO_ACTO"),
                         ("objeto", "OTRO_OBJETO")):
        exigir(cumplir(i["I01"], [dict(c, **{campo: valor})]) == "NO_ACREDITADO",
               "Constancia sintética inválida fue admitida: " + campo)
    mutaciones = [
        ("fecha de alcalde a Superintendent", lambda x: x["periodos"][2].update(fecha_terminal="2017-04-03")),
        ("fecha de periodo a alcalde nombrado", lambda x: x["periodos"][1].update(fecha_terminal="2017-04-03")),
        ("promoción de orden a cumplimiento", lambda x: x["instrucciones"][0].update(estado_cumplimiento="ACREDITADO")),
        ("atribución individual", lambda x: x["instrucciones"][1].update(ejecutor_atribuido="ACTOR_NO_ACREDITADO")),
        ("autoinforme convertido en cumplimiento", lambda x: x["observaciones"][4].update(tipo="CONSTANCIA_CUMPLIMIENTO")),
        ("ausencia de ejecución afirmada", lambda x: x["limites"].update(ausencia_de_ejecucion="ACREDITADA")),
        ("vacancia afirmada", lambda x: x["limites"].update(vacancia="ACREDITADA")),
        ("nota convertida en original", lambda x: x["procedencia"].update(originales_conservados=6)),
        ("mezcla de destinatarios", lambda x: x["instrucciones"][1].update(destinatario="Village Clerk")),
        ("falso cierre", lambda x: x["seguimiento"].update(issue_151_cerrado=True)),
        ("duplicado de instrucción", lambda x: x["instrucciones"].append(copy.deepcopy(x["instrucciones"][0]))),
        ("constancia añadida al historial", lambda x: x["constancias_cumplimiento"].append(c)),
    ]
    for nombre, mutar in mutaciones:
        alterado = copy.deepcopy(m)
        mutar(alterado)
        try:
            validar(alterado, nota)
        except ValueError:
            continue
        raise RuntimeError("No se rechazó: " + nombre)
    try:
        validar(m, nota + b"alteracion")
    except ValueError:
        pass
    else:
        raise RuntimeError("No se rechazó alteración de la nota")
    print(json.dumps({"expediente": "S-0274", "nota_integridad": "OK",
                      "instrucciones": 2, "cumplimientos_acreditados": 0,
                      "controles_contrafactuales": 2, "controles_constancia_invalida": 7,
                      "negativos_matriz_y_nota": len(mutaciones) + 1,
                      "custodia_originales": "NO_ACREDITADA", "issue": "ABIERTO"},
                     ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
