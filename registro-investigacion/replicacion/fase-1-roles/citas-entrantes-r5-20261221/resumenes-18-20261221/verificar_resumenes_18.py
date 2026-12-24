#!/usr/bin/env python3
"""Verifica el cotejo aditivo de exactamente 18 resúmenes R5; no escribe archivos."""
from __future__ import annotations

import csv
from pathlib import Path

EXPECTED = {
    "W1751493610", "W2792930145", "W7208725494", "W80044280",
    "W2008588182", "W2066516484", "W115226266", "W2075514678",
    "W1591703124", "W2257198024", "W4243668134", "W54407795",
    "W2222225726", "W1598846611", "W2110775909", "W3011860000",
    "W4416361313", "W4406052262",
}
DIRECT = {"W54407795", "W1598846611", "W3011860000", "W4406052262"}
ALLOWED = {"mecanismo_directo", "solo_contexto", "fuera_de_alcance", "sin_acceso"}
CSV_PATH = Path(__file__).with_name("resumenes-18.csv")


def validate(rows: list[dict[str, str]]) -> None:
    ids = [row.get("id", "") for row in rows]
    if len(rows) != 18:
        raise ValueError(f"se esperaban 18 filas; hay {len(rows)}")
    if len(set(ids)) != 18:
        raise ValueError("hay ID duplicado o vacío")
    if set(ids) != EXPECTED:
        raise ValueError(f"el conjunto de IDs no es el autorizado: {sorted(set(ids) ^ EXPECTED)}")

    by_id = {row["id"]: row for row in rows}
    for row in rows:
        for key in ("titulo_registro", "autor_inicial_registro", "anio_registro",
                    "url_o_localizador", "resultado_acceso", "identidad_y_edicion",
                    "parafrasis_resumen", "clase_abstracto", "pertinencia_tecnica", "limite"):
            if not row.get(key, "").strip():
                raise ValueError(f"{row['id']}: campo vacío {key}")
        if row["clase_abstracto"] not in ALLOWED:
            raise ValueError(f"{row['id']}: clase inválida {row['clase_abstracto']}")

    public = {row["id"] for row in rows if row["resultado_acceso"] == "resumen_publico"}
    direct = {row["id"] for row in rows if row["clase_abstracto"] == "mecanismo_directo"}
    no_access = {row["id"] for row in rows if row["clase_abstracto"] == "sin_acceso"}
    if public != DIRECT or direct != DIRECT:
        raise ValueError("los cuatro resúmenes/juicios directos no coinciden con el conjunto fijado")
    if no_access != EXPECTED - DIRECT:
        raise ValueError("los casos sin resumen no coinciden con los otros 14 IDs")
    if any(row["clase_abstracto"] in {"solo_contexto", "fuera_de_alcance"} for row in rows):
        raise ValueError("no se esperaba convertir un caso inaccesible en contexto o exclusión")
    if "discrepancia" not in by_id["W4406052262"]["identidad_y_edicion"].lower():
        raise ValueError("se perdió la discrepancia de fecha de W4406052262")


def load() -> list[dict[str, str]]:
    with CSV_PATH.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    rows = load()
    validate(rows)
    for label, mutate in (
        ("omisión", lambda xs: xs[:-1]),
        ("duplicación", lambda xs: xs + [xs[0].copy()]),
        ("etiqueta", lambda xs: [
            ({**r, "clase_abstracto": "solo_contexto"} if r["id"] == "W54407795" else r.copy())
            for r in xs
        ]),
    ):
        try:
            validate(mutate(rows))
        except ValueError:
            pass
        else:
            raise SystemExit(f"falló el negativo de {label}")
    print("OK: 18 IDs exactos; 4 resúmenes públicos con mecanismo directo; 14 sin resumen; 0 solo contexto; 0 fuera de alcance; negativos de omisión, duplicación y etiqueta detectados.")


if __name__ == "__main__":
    main()
