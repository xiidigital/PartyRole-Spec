import json
import sys

ACTOS_CREADORES_ADMITIDOS = {
    "oferta_de_diagnostico",
    "acuerdo_de_diagnostico",
}
NO_INFERIDO = [
    "nombramiento",
    "autoridad",
    "responsabilidad_juridica",
]
ASERCIONES = 0


def exigir(condicion, mensaje):
    global ASERCIONES
    ASERCIONES += 1
    if not condicion:
        raise AssertionError(mensaje)


def evaluar(caso):
    exigir(
        caso["creador"] == caso["deudor"],
        "en este fixture el creador es el deudor del compromiso",
    )
    exigir(
        caso["deudor"] != caso["acreedor"],
        "deudor y acreedor deben ser participantes distintos",
    )
    exigir(
        caso["acto_creacion"] in ACTOS_CREADORES_ADMITIDOS,
        "acto de creación no reconocido",
    )
    exigir(
        not (
            caso["antecedente_en_ventana"]
            and caso["antecedente_fallido_por_plazo"]
        ),
        "el antecedente no puede clasificarse como oportuno y fallido por plazo",
    )
    exigir(
        not (
            caso["consecuente_en_ventana"]
            and caso["consecuente_observado_tarde"]
        ),
        "el mismo consecuente no puede ser oportuno y tardío",
    )
    exigir(
        not caso["consecuente_observado_tarde"]
        or caso["consecuente_fallido_por_plazo"],
        "una observación tardía no hace verdadero el consecuente en su ventana",
    )

    estados = ["activo_condicional"]
    if caso["antecedente_en_ventana"]:
        estados.append("desacoplado")
    if caso["consecuente_en_ventana"]:
        estados.append("satisfecho")
    elif caso["antecedente_en_ventana"] and caso["consecuente_fallido_por_plazo"]:
        estados.append("incumplido")
    elif caso["antecedente_fallido_por_plazo"]:
        estados.append("expirado_antes_de_activarse")

    exigir(
        estados == caso["estados_esperados"],
        "la trayectoria no coincide con el resultado esperado",
    )
    return {
        "id": caso["id"],
        "estados": estados,
        "deudor": caso["deudor"],
        "acreedor": caso["acreedor"],
        "creador": caso["creador"],
        "acto_creacion": caso["acto_creacion"],
        "inferencias_excluidas": NO_INFERIDO,
    }


casos = json.load(sys.stdin)
resultados = [evaluar(caso) for caso in casos]
print(
    json.dumps(
        {
            "casos": resultados,
            "aserciones": ASERCIONES,
            "marcas_temporales": "preclasificadas_no_calculadas",
        },
        ensure_ascii=False,
        indent=2,
    )
)
