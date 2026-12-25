#!/usr/bin/env python3
"""Control declarativo de un expediente sintético; no razonador ni especificación."""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAMPOS_PROYECCION = ("portador", "etiqueta", "contexto")


def cadena(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f"cadena no vacía requerida: {campo}")
    return valor


def resumir(caso):
    descripciones = caso["descripciones"]
    if not isinstance(descripciones, list) or len(descripciones) != 2:
        raise ValueError("este fixture requiere dos descripciones")
    ids, definiciones, usos, faltantes, proyeccion = set(), {}, {}, [], []
    for d in descripciones:
        i = cadena(d["id"], "id")
        if i in ids:
            raise ValueError("id de descripción duplicado")
        ids.add(i)
        proyeccion.append({k: cadena(d[k], k) for k in CAMPOS_PROYECCION})
        if "vinculo" not in d or d["vinculo"] is None:
            faltantes.append(i)
            continue
        v = d["vinculo"]
        if not isinstance(v, dict):
            raise ValueError("vínculo mal formado")
        c = cadena(v.get("concepto"), "concepto")
        clase = v.get("clase")
        if clase == "define":
            if c in definiciones:
                raise ValueError("definición duplicada en el universo sintético")
            definiciones[c] = i
        elif clase == "reutiliza":
            usos[i] = c
        else:
            raise ValueError("clase de vínculo no admitida")
    if len({(p["portador"], p["etiqueta"]) for p in proyeccion}) != 1:
        raise ValueError("el fixture requiere portador y etiqueta constantes")
    if len({p["contexto"] for p in proyeccion}) != 2:
        raise ValueError("el fixture requiere dos contextos distintos")
    sin_definicion = sorted(i for i, c in usos.items() if c not in definiciones)
    no_resueltos = sorted(set(faltantes + sin_definicion))
    return {
        "proyeccion": sorted(proyeccion, key=lambda x: tuple(x[k] for k in CAMPOS_PROYECCION)),
        "referencias_contextuales": len(proyeccion),
        "conceptos_definidos_explicitos_observados": len(definiciones),
        "conceptos_resueltos": len(definiciones) if not no_resueltos else "ND",
        "descripciones_sin_vinculo_resuelto": no_resueltos,
    }


def verificar(data):
    if data.get("sintetico") is not True:
        raise ValueError("solo datos sintéticos")
    casos = {c["id"]: c for c in data["casos"]}
    if len(data["casos"]) != 3 or set(casos) != {"H1", "H2", "HN"}:
        raise ValueError("se requieren exactamente H1, H2 y HN")
    r = {k: resumir(v) for k, v in sorted(casos.items())}
    h1, h2, hn = r["H1"], r["H2"], r["HN"]
    controles = [
        ("C1-proyecciones-H1-H2-identicas", h1["proyeccion"] == h2["proyeccion"]),
        ("C2-conceptos-resueltos-2-vs-1", [h1["conceptos_resueltos"], h2["conceptos_resueltos"]] == [2, 1]),
        ("C3-dos-referencias-contextuales-en-los-dos", [h1["referencias_contextuales"], h2["referencias_contextuales"]] == [2, 2]),
        ("N1-vinculo-omitido-ND-sin-alterar-proyeccion",
         hn["conceptos_resueltos"] == "ND"
         and hn["descripciones_sin_vinculo_resuelto"] == ["D-B"]
         and hn["proyeccion"] == h1["proyeccion"]),
    ]
    # Mutaciones independientes; ninguna se guarda ni altera los casos base.
    mut = copy.deepcopy(casos["H2"])
    mut["descripciones"][1]["vinculo"]["concepto"] = "C-DESCONOCIDO"
    x = resumir(mut)
    controles.append(("N2-reutilizacion-sin-definicion-acreditada-ND",
                      x["conceptos_resueltos"] == "ND"
                      and x["descripciones_sin_vinculo_resuelto"] == ["D-B"]))
    mut = copy.deepcopy(casos["H2"])
    mut["descripciones"][1]["contexto"] = "ORG-C"
    controles.append(("N3-cambio-de-contexto-rompe-igualdad",
                      resumir(mut)["proyeccion"] != h1["proyeccion"]))

    def rechaza(c):
        try:
            resumir(c)
        except ValueError:
            return True
        return False

    mut = copy.deepcopy(casos["H1"])
    mut["descripciones"][1]["vinculo"]["concepto"] = "C-A"
    controles.append(("N4-definicion-duplicada-en-universo-local-rechazada", rechaza(mut)))
    mut = copy.deepcopy(casos["H2"])
    mut["descripciones"][1]["vinculo"]["clase"] = "supone"
    controles.append(("N5-clase-no-admitida-rechazada", rechaza(mut)))
    mut = copy.deepcopy(casos["H2"])
    mut["descripciones"][1]["id"] = "D-A"
    controles.append(("N6-id-documental-duplicado-rechazado", rechaza(mut)))
    mut = copy.deepcopy(casos["H2"])
    mut["descripciones"].reverse()
    controles.append(("C4-orden-de-filas-no-altera-resultado", resumir(mut) == h2))
    fallos = [n for n, ok in controles if not ok]
    resultado = {
        "casos": r,
        "controles": [{"id": n, "resultado": "PASS" if ok else "FAIL"} for n, ok in controles],
        "controles_superados": sum(ok for _, ok in controles),
        "total_controles": len(controles),
        "identidad_ontologica_inferida": False,
    }
    return resultado, fallos


def main():
    path = Path(sys.argv[1]) if len(sys.argv) == 2 else ROOT / "casos.json"
    if len(sys.argv) > 2:
        raise SystemExit("uso: python3 verificar.py [casos.json]")
    data = json.loads(path.read_text(encoding="utf-8"))
    resultado, fallos = verificar(data)
    print(json.dumps(resultado, ensure_ascii=False, indent=2, sort_keys=True))
    return int(bool(fallos))


if __name__ == "__main__":
    raise SystemExit(main())
