#!/usr/bin/env python3
"""Construye la disposición de S-0268 por OpenAlex work ID, nunca por fila."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).parent
BASE = ROOT.parent / "fase-1-roles"

PRIORITY = {
    "W7168253532": "DataCite describe una ontología fundacional computable y declara una partición que incluye roles sociales; candidato directo para inspección del artefacto, no incluido aún.",
    "W7203450224": "DataCite describe un marco de ontología social dinámica que trata explícitamente roles sociales, instituciones y categorías; candidato a lectura dirigida, no incluido aún.",
    "W7208523500": "DOI.org resuelve un estudio sobre el rol social de la itinerancia; candidato solo a contraste contextual, no a modelo formal de roles de partes.",
    "W4405824083": "El título y el registro DOI tratan explícitamente roles sociales y estereotipos de género; posible contraste de rol social, no modelo de PartyRole.",
    "W4405883415": "El título trata cambio de concepciones de rol en la UE; candidato para lectura contextual de rol en ciencia política, no evidencia directa de un modelo ontológico.",
    "W2148828907": "El título sitúa vínculos organizativos en sistemas multiagente; candidato a comprobar representación de participantes/roles en texto completo.",
    "W4408815493": "El título analiza estatus de hablante y oyente desde perspectiva ontológica; candidato a comprobar si estatus se modela como rol relacional.",
}
OUTSIDE = {
    "W2026002453": "El objeto del ‘social role’ es la clasificación de bibliotecas, no un rol desempeñado por una parte/agente.",
    "W2615603399": "‘Thematic roles’ refiere a roles temáticos de semántica lingüística, distinto del sentido social/organizativo buscado.",
    "W2768146385": "‘Thematic roles’ en una ontología de eventos históricos no designa roles de partes o agentes sociales.",
    "W4381888725": "Crossref confirma que el DOI es un libro sobre ontología de normas sociales; no identifica roles como unidad de análisis.",
    "W4402326894": "El DOI corresponde a un trabajo sobre ontología de normas sociales; el título/registro no identifica un modelo o unidad de rol.",
    "W4399106158": "Crossref identifica una reseña de un libro sobre normas sociales; no una fuente sobre modelos de roles.",
}


def main():
    rows = list(csv.DictReader((BASE / "openalex-metadatos.csv").open(encoding="utf-8", newline="")))
    original = json.loads((BASE / "decisiones.json").read_text(encoding="utf-8"))["openalex"]["dudoso"]
    positions = {int(pos) for group in original for pos in group.split(",")}
    cross = json.loads((ROOT / "crossref-dois-pagina-1.json").read_text(encoding="utf-8"))
    other = json.loads((ROOT / "otros-registros-doi-pagina-1.json").read_text(encoding="utf-8"))
    cross_by_doi = {x["doi"].lower(): x for x in cross["respuestas"]}
    other_by_doi = {x["doi"].lower(): x for x in other["consultas"]}
    items = []
    for row in rows:
        if int(row["orden"]) not in positions:
            continue
        doi = row["doi"].strip().lower()
        cx = cross_by_doi.get(doi) if doi else None
        alt = other_by_doi.get(doi) if doi else None
        registry, metadata, identity = None, {}, "sin_doi"
        if cx and cx.get("http") == 200:
            registry, metadata, identity = "Crossref", cx.get("metadatos", {}), "Crossref_200"
        elif alt and alt["datacite"]["http"] == 200:
            registry, metadata, identity = "DataCite", alt["datacite"].get("metadatos", {}), "DataCite_200"
        elif alt and alt.get("doi_org", {}).get("http") == 200:
            registry, metadata, identity = "DOI.org/Japan Link Center", alt["doi_org"].get("metadatos", {}), "DOI_org_200"
        elif doi:
            identity = "Crossref_404_sin_registro_alternativo"
        title = metadata.get("title")
        if isinstance(title, list):
            title = title[0] if title else ""
        if not title and isinstance(metadata.get("titles"), list):
            title = metadata["titles"][0].get("title", "") if metadata["titles"] else ""
        if row["id_indice"] in PRIORITY:
            category, reason = "priorizar_lectura_dirigida", PRIORITY[row["id_indice"]]
        elif row["id_indice"] in OUTSIDE:
            category, reason = "fuera_del_alcance_directo", OUTSIDE[row["id_indice"]]
        elif not doi:
            category = "dudoso_sin_doi"
            reason = "La exportación de página 1 no tiene DOI; no asignar obra por coincidencia de título. Conservar para resolución por identificador estable o lectura adicional."
        else:
            category = "dudoso_conservado"
            reason = "La identidad bibliográfica queda cotejada, pero los metadatos disponibles no bastan para decidir si la obra conceptualiza una unidad de rol pertinente; mantener en cola sin excluirla."
        items.append({
            "openalex_id": row["id_indice"], "orden_original": int(row["orden"]), "doi": row["doi"] or None,
            "titulo_openalex": row["titulo"], "decision_original_e05": "dudoso", "cruce": identity,
            "registro_consultado": registry, "titulo_registro": title or None,
            "tipo_registro": metadata.get("type") or metadata.get("types", {}).get("citeproc"),
            "decision_s0268": category, "razon": reason,
            "cambio_corte_original": "ninguno; la decisión E-05 por título permanece intacta",
        })
    if len(items) != 33:
        raise SystemExit(f"Se esperaban 33 dudosos, se encontraron {len(items)}")
    result = {
        "id": "S-0268",
        "pregunta": "¿Los DOI exactos de los dudosos de OpenAlex página 1 identifican una obra que permita resolver o priorizar la duda de alcance?",
        "alcance": "Cribado dirigido posterior por DOI exacto; no reemplaza títulos, criterios ni recuentos de E-05.",
        "conteos": {"filas_dudosas": len(items), "con_doi": sum(bool(x["doi"]) for x in items), "doi_unicos": len({x["doi"] for x in items if x["doi"]}),
                    "Crossref_200": sum(x["cruce"] == "Crossref_200" for x in items), "DataCite_200": sum(x["cruce"] == "DataCite_200" for x in items),
                    "DOI_org_200": sum(x["cruce"] == "DOI_org_200" for x in items), "sin_resolver_otro_registro": sum(x["cruce"] == "Crossref_404_sin_registro_alternativo" for x in items),
                    "sin_doi": sum(x["cruce"] == "sin_doi" for x in items), "priorizar_lectura_dirigida": sum(x["decision_s0268"] == "priorizar_lectura_dirigida" for x in items),
                    "fuera_del_alcance_directo": sum(x["decision_s0268"] == "fuera_del_alcance_directo" for x in items), "dudoso_conservado": sum(x["decision_s0268"] == "dudoso_conservado" for x in items),
                    "dudoso_sin_doi": sum(x["decision_s0268"] == "dudoso_sin_doi" for x in items)},
        "regla": "Cada fila se vincula por OpenAlex work ID y DOI, nunca por posición trasladada. ‘Priorizar’ solo indica lectura dirigida futura; no incorpora la obra. ‘Fuera de alcance directo’ se limita a este tema, no al corpus global. La clasificación E-05 original sigue dudosa para todas las filas.",
        "filas": items,
    }
    (ROOT / "decisiones-S-0268.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result["conteos"], ensure_ascii=False))


if __name__ == "__main__":
    main()
