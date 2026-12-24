#!/usr/bin/env python3
"""Contraejemplos sintéticos: no es una ejecución de OWL ni una implementación."""
import json
from itertools import product

def main():
    filas = []
    for titular, asistente in [(True, False), (False, True)]:
        filas.append({"contraste": "puentes_disjuntos", "titular": titular,
                      "asistente": asistente, "conjuncion": titular and asistente,
                      "disyuncion": titular or asistente})
    for puede, consta in product([False, True], repeat=2):
        filas.append({"contraste": "facultad_y_registro", "facultad_en_el_caso": puede,
                      "consta_acto": consta})
    for a, b in [("A", "B"), ("B", "A")]:
        filas.append({"contraste": "relacion_simetrica", "argumentos": [a, b],
                      "proyeccion_ordenada": [a, b], "proyeccion_simetrica": sorted([a, b])})
    assert all(not f["conjuncion"] and f["disyuncion"] for f in filas[:2])
    assert any(f["facultad_en_el_caso"] and not f["consta_acto"] for f in filas[2:6])
    assert any(not f["facultad_en_el_caso"] and f["consta_acto"] for f in filas[2:6])
    assert filas[6]["argumentos"] != filas[7]["argumentos"]
    assert filas[6]["proyeccion_simetrica"] == filas[7]["proyeccion_simetrica"]
    print(json.dumps(filas,ensure_ascii=False,indent=2,sort_keys=True))

if __name__ == "__main__":
    main()
