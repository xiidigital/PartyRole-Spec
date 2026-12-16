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


def exigir(condicion, mensaje):
    if not condicion:
        raise AssertionError(mensaje)


def evaluar(caso):
    exigir(
        caso["creador"] == caso["deudor"],
        "en este fixture el creador del compromiso debe ser su deudor",
    )
    exigir(
        caso["deudor"] != caso["acreedor"],
        "el deudor y el acreedor deben ser participantes distintos",
    )
    exigir(
        caso["acto_creacion"] in ACTOS_CREADORES_ADMITIDOS,
        "acto de creación no reconocido",
    )

    estados = ["activo_condicional"]
    if caso["antecedente_cumplido"]:
        estados.append("desacoplado")
        if caso["consecuente_cumplido"]:
            estados.append("satisfecho")
        elif caso["plazo_consecuente_vencido"]:
            estados.append("incumplido")
    elif caso["plazo_antecedente_vencido"]:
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
        {"casos": resultados, "aserciones": 4 * len(casos)},
        ensure_ascii=False,
        indent=2,
    )
)
