#!/usr/bin/env python3
"""Cribar una página OpenAlex por ID estable, con decisiones sin texto completo."""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

CAMPOS = ["orden", "id_indice", "doi", "titulo", "anio", "autor_inicial"]
SALIDA = CAMPOS + ["clasificacion_titulo", "motivo_titulo"]
AJENO = "El título trata un tema distinto y no señala un rol o relación entre partes como objeto de análisis."


def main():
    p = argparse.ArgumentParser()
    p.add_argument("metadatos", type=Path)
    p.add_argument("decisiones", type=Path)
    p.add_argument("salida", type=Path)
    a = p.parse_args()
    rows = list(csv.DictReader(a.metadatos.open(encoding="utf-8-sig", newline="")))
    assert len(rows) == 100, f"Se esperaba página completa; se leyeron {len(rows)} registros"
    assert [int(r["orden"]) for r in rows] == list(range(1, 101))
    ids = [r["id_indice"] for r in rows]
    assert all(ids) and len(set(ids)) == len(ids), "ID OpenAlex vacío o repetido"
    rules = json.loads(a.decisiones.read_text(encoding="utf-8"))
    assert set(rules) <= set(ids), "Hay decisiones asignadas a IDs que no están en la exportación"
    a.salida.mkdir(parents=True, exist_ok=False)
    for r in rows:
        decision = rules.get(r["id_indice"], {})
        r["clasificacion_titulo"] = decision.get("clasificacion_titulo", "ajeno")
        r["motivo_titulo"] = decision.get("motivo_titulo", AJENO)
        assert r["clasificacion_titulo"] in {"pertinente", "dudoso", "ajeno"}
    dest = a.salida / "openalex-pagina-2.csv"
    with dest.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, SALIDA, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(json.dumps({"recuperados": len(rows), "clasificacion": dict(Counter(r["clasificacion_titulo"] for r in rows)), "archivo": str(dest)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
