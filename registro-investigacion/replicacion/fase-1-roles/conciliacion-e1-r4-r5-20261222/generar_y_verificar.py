#!/usr/bin/env python3
"""Genera y verifica la conciliación finita de E1 R4/R5; no consulta red."""
from __future__ import annotations

import csv
import io
import json
import re
import subprocess
import unicodedata
from collections import Counter
from pathlib import Path

BASE_SHA = "972e4dc55ff833672e90890c32ce9b83bddc5788"
OUT = Path(__file__).with_name("matriz-e1-r4-r5.csv")
R4 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-aditivo-resumen-r4.csv"
R5 = "registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221/adjudicacion-e1-titular-e05-r5.csv"
PILOTO = "registro-investigacion/piloto.csv"
R4P = "registro-investigacion/replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv"

FIELDS = [
    "cohorte", "id_openalex", "doi", "titulo", "autor_inicial", "anio",
    "localizador_origen", "fuente_y_evidencia", "razon_e1_exacta",
    "fundamento_e05", "estado_fuente", "en_piloto_main_972e4dc",
    "en_35_seleccion_r4p", "nota_identidad",
]


def read(path: str) -> list[dict[str, str]]:
    """Read the source blob from the immutable main base, never the checkout."""
    result = subprocess.run(
        ["git", "show", f"{BASE_SHA}:{path}"],
        check=True, capture_output=True, text=True, encoding="utf-8",
    )
    return list(csv.DictReader(io.StringIO(result.stdout)))


def build() -> list[dict[str, str]]:
    r4 = [x for x in read(R4) if x["cribado_aditivo"] == "E1"]
    r5_all = read(R5)
    r5 = [x for x in r5_all if x["dictamen_aditivo_e05"] == "E1_ETAPA1_ADJUDICADA_E05"]
    pilot = {x["id"] for x in read(PILOTO)}
    r4p = {x["id_openalex"] for x in read(R4P)}
    assert len(r4) == 23, f"R4 E1 esperado=23, actual={len(r4)}"
    assert len(r5) == 60, f"R5 E1 esperado=60, actual={len(r5)}"
    ids4 = {x["openalex_id"] for x in r4}
    ids5 = {x["id"] for x in r5}
    assert len(ids4) == 23 and len(ids5) == 60
    assert not (ids4 & ids5), f"IDs exactos repetidos R4/R5: {sorted(ids4 & ids5)}"
    assert not ((ids4 | ids5) & pilot), "E1 cotejado coincide con piloto.csv de main"
    assert not ((ids4 | ids5) & r4p), "E1 cotejado coincide con una de las 35 filas R4-P"
    all_rows = [(x["openalex_id"], x["doi"], x["title"], x["author_initial"], x["publication_year"]) for x in r4]
    all_rows += [(x["id"], x["doi_confirmado_en_registro"], x["titulo_exacto"], x["autor_inicial"], x["anio"]) for x in r5]
    doi_keys: dict[str, list[str]] = {}
    fallback_keys: dict[tuple[str, str, str], list[str]] = {}
    def norm_title(s: str) -> str:
        ascii_s = unicodedata.normalize("NFKD", s.lower()).encode("ascii", "ignore").decode()
        return re.sub(r"[^a-z0-9]", "", ascii_s)
    for work_id, doi, title, author, year in all_rows:
        normalized_doi = doi.lower().strip().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
        if normalized_doi:
            doi_keys.setdefault(normalized_doi, []).append(work_id)
        else:
            fallback_keys.setdefault((norm_title(title), norm_title(author), year), []).append(work_id)
    assert not {k: v for k, v in doi_keys.items() if len(v) > 1}, "DOI duplicado"
    assert not {k: v for k, v in fallback_keys.items() if len(v) > 1}, "clave título/autor/año duplicada sin DOI"

    rows: list[dict[str, str]] = []
    for x in r4:
        rows.append({
            "cohorte": "R4_E1_HISTORICO",
            "id_openalex": x["openalex_id"],
            "doi": x["doi"],
            "titulo": x["title"],
            "autor_inicial": x["author_initial"],
            "anio": x["publication_year"],
            "localizador_origen": x["apariciones_r4"],
            "fuente_y_evidencia": f"cribado-aditivo-resumen-r4.csv; base={x['base_evidencia']}; resumen_sha256={x['resumen_sha256']}",
            "razon_e1_exacta": x["motivo"],
            "fundamento_e05": "E1 de etapa 1 ya registrada: objeto explícito ajeno y sin mecanismo Party–Role transferible en el título/resumen cotejado.",
            "estado_fuente": "E1 histórica R4; no se reevalúa",
            "en_piloto_main_972e4dc": "no",
            "en_35_seleccion_r4p": "no",
            "nota_identidad": "ID único en la capa R4; no se fusiona por familia.",
        })
    for x in r5:
        rows.append({
            "cohorte": "R5_E1_PROPUESTO_E05",
            "id_openalex": x["id"],
            "doi": x["doi_confirmado_en_registro"],
            "titulo": x["titulo_exacto"],
            "autor_inicial": x["autor_inicial"],
            "anio": x["anio"],
            "localizador_origen": x["localizador_r5"],
            "fuente_y_evidencia": x["evidencia_admitida"],
            "razon_e1_exacta": x["causa_y_razonamiento"],
            "fundamento_e05": x["consecuencia"],
            "estado_fuente": "E1 etapa 1 adjudicada de forma aditiva; propuesta para formalizar",
            "en_piloto_main_972e4dc": "no",
            "en_35_seleccion_r4p": "no",
            "nota_identidad": "ID único entre los 60 E1 R5; sin fusión por título/familia.",
        })
    rows.sort(key=lambda x: (x["cohorte"], x["id_openalex"]))
    return rows


def encode(rows: list[dict[str, str]]) -> str:
    s = io.StringIO(newline="")
    w = csv.DictWriter(s, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return s.getvalue()


def verify(text: str, expected: list[dict[str, str]]) -> dict[str, object]:
    actual = list(csv.DictReader(io.StringIO(text)))
    assert list(csv.DictReader(io.StringIO(text)).fieldnames or []) == FIELDS
    assert actual == expected, "conjunto, orden o razones no coinciden con las fuentes fijadas"
    ids = [x["id_openalex"] for x in actual]
    assert len(ids) == len(set(ids)) == 83
    counts = Counter(x["cohorte"] for x in actual)
    assert counts == Counter({"R4_E1_HISTORICO": 23, "R5_E1_PROPUESTO_E05": 60})
    assert all(x["razon_e1_exacta"] and x["localizador_origen"] for x in actual)
    return {"filas": 83, "R4_E1_historico": 23, "R5_E1_propuesto": 60,
            "interseccion_ids_R4_R5": 0, "interseccion_con_piloto_main": 0,
            "interseccion_con_35_R4P": 0, "duplicados_DOI_o_fallback": 0}


def main() -> None:
    rows = build()
    expected = encode(rows)
    if not OUT.exists():
        OUT.write_text(expected, encoding="utf-8", newline="")
    actual = OUT.read_text(encoding="utf-8")
    summary = verify(actual, rows)
    assert summary == verify(expected, rows)
    # Mutaciones negativas: cardinalidad igual con ID cambiado y razón alterada.
    assert _fails(actual.replace(rows[0]["id_openalex"], "W0000000000", 1), rows)
    assert _fails(actual.replace(rows[0]["razon_e1_exacta"], "motivo alterado", 1), rows)
    assert _fails("\n".join(actual.splitlines()[:-1]) + "\n", rows)
    print(json.dumps({"resultado": summary, "repeticion": True,
                      "negativo_id": True, "negativo_razon": True,
                      "negativo_omision": True}, ensure_ascii=False))


def _fails(text: str, rows: list[dict[str, str]]) -> bool:
    try:
        verify(text, rows)
        return False
    except (AssertionError, KeyError):
        return True


if __name__ == "__main__":
    main()
