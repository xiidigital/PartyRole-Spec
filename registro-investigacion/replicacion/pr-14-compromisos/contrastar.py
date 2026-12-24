#!/usr/bin/env python3
"""Comprueba la dirección de relaciones en una proyección del ejemplo de SRC-0175."""
import argparse
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("casos", type=Path)
    p.add_argument("salida", type=Path)
    args = p.parse_args()
    data = json.loads(args.casos.read_text(encoding="utf-8"))
    roles = {r["id"]: r for r in data["roles"]}
    assert len(roles) == len(data["roles"])

    # El mismo agente puede tener instancias distintas por tipo/sesión.
    assert roles["i"]["agente"] == roles["i2"]["agente"]
    assert (roles["i"]["tipo"], roles["i"]["sesion"]) != (roles["i2"]["tipo"], roles["i2"]["sesion"])

    request = data["solicitud"]
    assert request["debtor"] == "j" and request["creditor"] == "i"
    assert roles[request["debtor"]]["agente"] == "B"
    assert roles[request["creditor"]]["agente"] == "A"
    assert (request["estado_inicial"], request["estado_tras_rechazo"]) == ("unset", "canceled")

    commitments = data["propuesta"]["compromisos"]
    assert len(commitments) == 2
    pairs = [(c["debtor"], c["creditor"]) for c in commitments]
    assert pairs == [("i", "j"), ("j", "i")]
    assert commitments[0]["contenido"] != commitments[1]["contenido"]
    assert all(c["debtor"] in roles and c["creditor"] in roles for c in commitments)

    result = {
        "fuente": data["fuente"],
        "alcance": "control estructural; no ejecuta Role-SL ni los cambios epistémicos",
        "aserciones": 11,
        "resultado": "correcto",
        "solicitud": {"debtor": request["debtor"], "creditor": request["creditor"], "tras_rechazo": request["estado_tras_rechazo"]},
        "propuesta": {"compromisos_dirigidos": len(commitments), "pares_debtor_creditor": pairs},
        "instancias_por_agente": {"A": ["i", "i2"], "B": ["j"]},
    }
    args.salida.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
