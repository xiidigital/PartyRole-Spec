#!/usr/bin/env python3
"""Resume un corte evaluativo sin alterar exportaciones ni disposiciones E-08."""
from __future__ import annotations

import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = ROOT / "registro-investigacion/replicacion/fase-1-roles"
PIN = {
    "disposiciones-resto-E08.csv": "7b68b74cf74343ddb21de6e26e366c003425268e6bb56b5c97c8d46a79bd06b2",
    "disposiciones-E08.json": "bb1446dbdc1d615acd3bbe84236bd257415728545a66e75dc68a17fdcb2f6729",
    "cruce-piloto-E08.csv": "3010cf3d0ac1816137149952046cab98a6fed46aa603843db62487601b826040",
}
CORE_DOIS = {
    "10.3233/apo-2007-031",
    "10.1007/s10506-007-9030-8",
    "10.4230/lipics.cosit.2017.6",
    "10.25046/aj030235",
}
ANTECEDENT_DOIS = {
    "10.1007/978-3-642-85978-6_18",
    "10.32326/2618-9267-2023-6-3-105-117",
}
AMBIGUOUS_PILOT_DOIS = {
    "10.1177/004839317700700202",  # Identidad exacta, solo metadatos; contenido no leído.
    "10.4324/9780429435393-7",  # Capítulo identificado, páginas/contenido no cotejados.
}
CSV_FIELDS = [
    "categoria_propuesta", "clave_obra", "doi", "id_openalex", "titulo",
    "filas_proveedor", "n_filas", "decision_historica_E05", "decision_S0268_historica",
    "estado_E08_sin_cambio", "nivel_evidencia_registrado", "edicion_o_version",
    "localizador_registrado", "mecanismo_y_RQ_registrados",
    "limite_de_uso_en_el_corte", "referencias_de_trazabilidad",
]
CLASS_FIELDS = [
    "categoria_propuesta", "capa_historica", "proveedor", "fila_proveedor", "clave_obra",
    "doi", "id_openalex", "titulo", "decision_historica_E05", "decision_S0268_historica",
    "estado_E08_sin_cambio", "metodo_cruce_piloto", "nivel_evidencia_registrado",
    "edicion_o_version", "localizador_registrado", "mecanismo_y_RQ_registrados",
    "limite_de_uso_en_el_corte", "referencias_de_trazabilidad",
]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def row_ref(row: dict[str, str]) -> str:
    return f"{row['indice']}/{row['fila']}"


def pilot_refs(row: dict[str, str]) -> str:
    refs = row.get("referencias_piloto", "").strip()
    follow = row.get("seguimiento_preexistente", "").strip()
    if follow:
        if "PR #139" in follow:
            follow += "; https://github.com/xiidigital/PartyRole-Spec/pull/139; https://github.com/xiidigital/PartyRole-Spec/issues/133"
        elif "PR #137" in follow:
            follow += "; https://github.com/xiidigital/PartyRole-Spec/pull/137; https://github.com/xiidigital/PartyRole-Spec/issues/135"
    return "; ".join(x for x in (refs, follow) if x)


def csv_bytes(rows: list[dict[str, str]]) -> bytes:
    import io
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=CSV_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def classification_bytes(rows: list[dict[str, str]]) -> bytes:
    import io
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=CLASS_FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def main(csv_out: Path | None = None, class_out: Path | None = None) -> dict:
    for name, expected in PIN.items():
        actual = sha(BASE / name)
        if actual != expected:
            raise SystemExit(f"Entrada cambió: {name}; esperado {expected}, observado {actual}")

    residual = csv_rows(BASE / "disposiciones-resto-E08.csv")
    cross = csv_rows(BASE / "cruce-piloto-E08.csv")
    s0268_doc = json.loads((BASE / "disposiciones-E08.json").read_text(encoding="utf-8"))
    s0268 = s0268_doc["fuentes_s0268"]
    if (len(residual), len(s0268), len(cross)) != (267, 33, 300):
        raise SystemExit(f"Denominadores inesperados: {len(residual)}, {len(s0268)}, {len(cross)}")

    provider_counts = Counter(r["proveedor"] for r in cross)
    e05_counts = Counter(r["decision_historica_E05"] for r in cross)
    if provider_counts != {"OpenAlex_p1": 100, "OpenAlex_p2": 100, "Crossref_p1": 100}:
        raise SystemExit(f"Recuento de filas por proveedor inesperado: {dict(provider_counts)}")
    if e05_counts != {"pertinente": 29, "dudoso": 110, "ajeno": 161}:
        raise SystemExit(f"Las etiquetas históricas E-05 no coinciden: {dict(e05_counts)}")

    cross_by_doi: dict[str, list[dict[str, str]]] = {}
    cross_by_ref: dict[tuple[str, str], dict[str, str]] = {}
    for row in cross:
        doi = row["doi"].strip().lower()
        if doi:
            cross_by_doi.setdefault(doi, []).append(row)
        cross_by_ref[(row["proveedor"], row["fila"])] = row
    residual_by_doi: dict[str, list[dict[str, str]]] = {}
    residual_by_ref: dict[tuple[str, str], dict[str, str]] = {}
    for row in residual:
        doi = row["doi"].strip().lower()
        if doi:
            residual_by_doi.setdefault(doi, []).append(row)
        residual_by_ref[(row["indice"], row["fila"])] = row

    selected: list[dict[str, str]] = []
    selected_keys: set[str] = set()

    def add_residual(category: str, group: list[dict[str, str]], caveat: str) -> None:
        if not group:
            raise SystemExit(f"Falta fila para {category}")
        first = group[0]
        cross_first = cross_by_ref.get((first["indice"], first["fila"]))
        if cross_first is None:
            raise SystemExit(f"No se encuentra fila de procedencia E-05 para {first['indice']}/{first['fila']}")
        key = first["doi"].strip().lower() or first["fila"]
        if key in selected_keys:
            raise SystemExit(f"Obra duplicada en el inventario evaluativo: {key}")
        selected_keys.add(key)
        if any(x["disposicion_E08"] != first["disposicion_E08"] for x in group):
            raise SystemExit(f"Estado E-08 desigual para {key}")
        selected.append({
            "categoria_propuesta": category,
            "clave_obra": f"doi:{key}" if first["doi"] else f"registro:{key}",
            "doi": first["doi"],
            "id_openalex": first["fila"] if first["indice"].startswith("OpenAlex") else "",
            "titulo": first["titulo"],
            "filas_proveedor": "; ".join(row_ref(x) for x in group),
            "n_filas": str(len(group)),
            "decision_historica_E05": first["decision_historica_E05"],
            "decision_S0268_historica": cross_first["decision_S0268"],
            "estado_E08_sin_cambio": first["disposicion_E08"],
            "nivel_evidencia_registrado": first["nivel_evidencia"],
            "edicion_o_version": cross_first["edition"],
            "localizador_registrado": first["localizador_lectura_piloto"],
            "mecanismo_y_RQ_registrados": first["mecanismo_y_RQ_lectura_piloto"],
            "limite_de_uso_en_el_corte": caveat,
            "referencias_de_trazabilidad": pilot_refs(first),
        })

    # Cuatro obras cuya lectura completa y mecanismo ya constan en el piloto.
    for doi in sorted(CORE_DOIS):
        group = residual_by_doi.get(doi, [])
        if not group or not all(x["nivel_lectura_piloto"] in {"lectura_completa_piloto", "lectura_completa_version_autor"} for x in group):
            raise SystemExit(f"La lectura completa documentada no valida: {doi}")
        if not all(x["mecanismo_y_RQ_lectura_piloto"] and x["pregunta"].startswith("RQ-") for x in group):
            raise SystemExit(f"Falta mecanismo/RQ en registro: {doi}")
        add_residual("soporte_tecnico_previo_no_adjudicado", group,
                     "Conjunto candidato para evaluar la regla; no modifica inclusión ni E-08.")

    # Antecedentes leídos solo en alcance parcial/dirigido; no se promueven al conjunto directo.
    for doi in sorted(ANTECEDENT_DOIS):
        group = residual_by_doi.get(doi, [])
        if not group:
            raise SystemExit(f"Antecedente piloto esperado ausente: {doi}")
        add_residual("antecedente_no_directo", group,
                     "Conservar el nivel parcial/metadatos del registro; no transferir lectura ni adjudicar E-08.")
    masolo = [r for r in residual if r["fila"] == "W7250647378"]
    if len(masolo) != 1 or masolo[0]["disposicion_E08"] != "lectura_dirigida_semilla_sin_adjudicacion_E08":
        raise SystemExit("La fila duplicada de SRC-0002 no coincide con su estado registrado")
    add_residual("antecedente_no_directo", masolo,
                 "Duplicado explícito de SRC-0002; lectura dirigida de semilla, no una obra nueva ni una adjudicación E-08.")

    # Dos antecedentes del piloto sin pasaje sustantivo cotejado permanecen en espera.
    ambiguous_pilot_rows = [r for r in cross if r["doi"].strip().lower() in AMBIGUOUS_PILOT_DOIS]
    if len(ambiguous_pilot_rows) != 3:
        raise SystemExit(f"Filas metadata/título del piloto inesperadas: {len(ambiguous_pilot_rows)}")
    if any(r["disposicion_capa"] in {"ambiguo_metadatos_solo", "ambiguo_en_espera", "ambiguo_sin_doi"} for r in ambiguous_pilot_rows):
        raise SystemExit("La incertidumbre del piloto se solapa con el saldo ambiguo ya contado")

    # Tres seguimientos preexistentes: dos fuentes #139 y el contraste #137.
    for category in ("candidato_preexistente_pendiente_reconciliacion", "contraste_preexistente_no_duplicar"):
        group_rows = [r for r in residual if r["disposicion_E08"] == category]
        for row in group_rows:
            add_residual("seguimiento_preexistente", [row],
                         "Se conserva el seguimiento existente; no se duplica ni se reabre su hilo.")

    # Registros S-0268: los estados originales de la enmienda se copian literalmente.
    json_groups = {
        "comparador_formal_candidato": ("comparador_formal_pendiente", "No activo: el estado y sus reservas de versión/permiso permanecen como en E-08."),
        "solo_contexto": ("contexto_no_directo", "Sirve como contraste contextual; no se promueve a sustento directo."),
        "excluido_directo": ("exclusion_con_contenido_registrado", "Decisión de contenido ya documentada; esta propuesta no vuelve a leer ni cambia el estado."),
    }
    for e08_status, (category, caveat) in json_groups.items():
        for idx, item in enumerate(s0268):
            e08 = item.get("e08", {})
            if e08.get("disposition") != e08_status:
                continue
            if e08.get("active_corpus") is not False:
                raise SystemExit(f"S-0268 {item.get('openalex_id')} no está marcado fuera del activo según el snapshot")
            key = (item.get("doi") or item.get("openalex_id") or "").strip().lower()
            if key in selected_keys:
                raise SystemExit(f"Obra S-0268 duplicada en selección: {key}")
            selected_keys.add(key)
            if category == "exclusion_con_contenido_registrado" and not ("texto completo" in e08.get("reason", "").lower() or "src-0178" in e08.get("reason", "").lower()):
                raise SystemExit(f"Exclusión sin justificación de contenido verificable: {item.get('openalex_id')}")
            selected.append({
                "categoria_propuesta": category,
                "clave_obra": f"doi:{key}" if item.get("doi") else f"openalex:{item.get('openalex_id')}",
                "doi": item.get("doi") or "",
                "id_openalex": item.get("openalex_id") or "",
                "titulo": item.get("titulo_openalex") or "",
                "filas_proveedor": f"OpenAlex_p1/{item.get('openalex_id')}",
                "n_filas": "1",
                "decision_historica_E05": item.get("decision_original_e05", ""),
                "decision_S0268_historica": item.get("decision_s0268", ""),
                "estado_E08_sin_cambio": e08_status,
                "nivel_evidencia_registrado": "solo el nivel que expresa la ficha E-08; no inferir texto completo",
                "edicion_o_version": "según ficha en main; sin elevar versión no registrada",
                "localizador_registrado": e08.get("question", ""),
                "mecanismo_y_RQ_registrados": e08.get("reason", ""),
                "limite_de_uso_en_el_corte": caveat,
                "referencias_de_trazabilidad": f"https://github.com/xiidigital/PartyRole-Spec/blob/ec0f4defc5d4ab12bf832d63f8583000c099e40a/registro-investigacion/replicacion/fase-1-roles/disposiciones-E08.json#/fuentes_s0268/{idx}",
            })

    # Verify selected supplier rows represent exactly 20 of the 300 records.
    selected_row_refs = set()
    for x in selected:
        selected_row_refs.update(x["filas_proveedor"].split("; "))
    if (len(selected), len(selected_row_refs)) != (15, 17):
        raise SystemExit(f"Selección no coincide con 15 obras/17 filas: {len(selected)}/{len(selected_row_refs)}")

    ambiguous = [r for r in cross if r["disposicion_capa"] in {"ambiguo_metadatos_solo", "ambiguo_en_espera", "ambiguo_sin_doi"}]
    ambiguous += ambiguous_pilot_rows
    follow_count = sum(r["disposicion_E08"] in {"candidato_preexistente_pendiente_reconciliacion", "contraste_preexistente_no_duplicar"} for r in residual)
    if len(ambiguous) != 283 or follow_count != 3:
        raise SystemExit("El saldo ambiguo/seguimientos no coincide con el corte")

    s0268_categories = Counter(x.get("e08", {}).get("disposition", "") for x in s0268)
    if s0268_categories != Counter({"ambiguo_en_espera": 26, "ambiguo_sin_doi": 2, "comparador_formal_candidato": 2, "excluido_directo": 2, "solo_contexto": 1}):
        raise SystemExit(f"Cambió la disposición S-0268: {dict(s0268_categories)}")
    if any(x.get("e08", {}).get("active_corpus") for x in s0268):
        raise SystemExit("Se encontró un registro S-0268 activo; no adjudicar en este corte")
    if len(residual) + len(s0268) != len(cross):
        raise SystemExit("Las capas no forman exactamente el corte de 300 filas")

    exact_residual = [r for r in cross if r["capa"] == "267_residuales" and r["match"] == "antecedente_piloto_exacto"]
    exact_s0268 = [r for r in cross if r["capa"] == "S0268_33" and r["match"] == "antecedente_piloto_exacto"]
    if len(exact_residual) != 12 or len(exact_s0268) != 1 or exact_s0268[0]["fila"] != "W4381888725":
        raise SystemExit("El control 12+1 de antecedentes piloto exactos cambió")
    for source_id, expected_state, expected_locator in [
        ("W4381888725", "ambiguo_en_espera", "pp. 12–16, 40–44 y 119–122"),
    ]:
        item = next((x for x in s0268 if x.get("openalex_id") == source_id), None)
        if item is None or item.get("e08", {}).get("disposition") != expected_state:
            raise SystemExit(f"Witt 2023 {source_id} perdió estado E-08")
        match = next(x for x in exact_s0268 if x["fila"] == source_id)
        if match.get("pilot_record") != "W4381888725" or expected_locator not in match.get("locator", ""):
            raise SystemExit("Witt 2023 perdió el cruce exacto o sus localizadores piloto")
    for source_id in ("W3012288473", "W4402326894"):
        item = next((x for x in s0268 if x.get("openalex_id") == source_id), None)
        if item and item.get("e08", {}).get("disposition") != "ambiguo_en_espera":
            raise SystemExit(f"El Witt/título sin cruce {source_id} heredó estado ajeno")

    # Clasificación propuesta fila por fila. Las decisiones históricas se copian,
    # mientras la nueva categoría se obtiene por ID/DOI exacto y estado registrado.
    s0268_by_id = {item.get("openalex_id"): (i, item) for i, item in enumerate(s0268)}
    class_rows: list[dict[str, str]] = []
    follow_statuses = {"candidato_preexistente_pendiente_reconciliacion", "contraste_preexistente_no_duplicar"}
    for source in cross:
        doi = source["doi"].strip().lower()
        ref = (source["proveedor"], source["fila"])
        residual_item = residual_by_ref.get(ref)
        s0268_pair = s0268_by_id.get(source["fila"]) if source["capa"] == "S0268_33" else None
        if residual_item:
            status = residual_item["disposicion_E08"]
            if doi in CORE_DOIS:
                category = "soporte_tecnico_previo_no_adjudicado"
                caveat = "Candidato de soporte técnico por cruce exacto; la lectura previa no adjudica E-08 ni valida un esquema común."
            elif doi in AMBIGUOUS_PILOT_DOIS:
                category = "ambiguo_antecedente_sin_contenido_cotejado"
                caveat = "Identidad bibliográfica registrada, pero no hay pasaje sustantivo cotejado; mantener en espera, sin exclusión por título."
            elif doi in ANTECEDENT_DOIS or source["fila"] == "W7250647378":
                category = "antecedente_no_directo"
                caveat = "Lectura parcial/dirigida o duplicado de semilla; no transferir alcance ni adjudicar E-08."
            elif status in follow_statuses:
                category = "seguimiento_preexistente"
                caveat = "Mantener el seguimiento ya registrado; no duplicar ni reabrir su hilo."
            else:
                category = "ambiguo_en_espera"
                caveat = "Sin lectura suficiente para decidir el mecanismo; permanece fuera del conjunto directo."
            level = residual_item["nivel_evidencia"]
            edition = source["edition"]
            locator = residual_item["localizador_lectura_piloto"]
            mechanism = residual_item["mecanismo_y_RQ_lectura_piloto"]
            refs = source["refs"] or pilot_refs(residual_item)
            method = f"{source['match']}; {source['basis']}"
        elif s0268_pair:
            idx, item = s0268_pair
            e08 = item.get("e08", {})
            status = e08.get("disposition", "")
            category_map = {
                "comparador_formal_candidato": ("comparador_formal_pendiente", "Contraste formal candidato; versión/permisos y revisión pendientes, no activo."),
                "solo_contexto": ("contexto_no_directo", "Contraste contextual ya registrado; no demuestra asignación Party–Role directa."),
                "excluido_directo": ("exclusion_con_contenido_registrado", "Exclusión apoyada en contenido documentado; conservar registro e historial, no relectura en este corte."),
            }
            category, caveat = category_map.get(status, ("ambiguo_en_espera", "Mantener en espera con la disposición E-08 original; no inferir por título."))
            level = source["level"] or "según la ficha E-08; no inferir nivel de lectura adicional"
            edition = source["edition"]
            locator = source["locator"] or e08.get("question", "")
            mechanism = source["mechanism"] or e08.get("reason", "")
            if source["rq"]:
                mechanism += f" ({source['rq']})"
            refs = source["refs"] or f"https://github.com/xiidigital/PartyRole-Spec/blob/ec0f4defc5d4ab12bf832d63f8583000c099e40a/registro-investigacion/replicacion/fase-1-roles/disposiciones-E08.json#/fuentes_s0268/{idx}"
            method = f"fila S-0268; {source['match']}; {source['basis']}"
        else:
            raise SystemExit(f"Fila sin correspondencia en la capa histórica: {ref}")
        work_key = f"doi:{doi}" if doi else f"registro_no_resuelto:{source['proveedor']}:{source['fila']}"
        class_rows.append({
            "categoria_propuesta": category,
            "capa_historica": source["capa"],
            "proveedor": source["proveedor"],
            "fila_proveedor": source["fila"],
            "clave_obra": work_key,
            "doi": source["doi"],
            "id_openalex": source["openalex_id_o_fila"] if source["proveedor"].startswith("OpenAlex_") and source["openalex_id_o_fila"].startswith("W") else "",
            "titulo": source["titulo"],
            "decision_historica_E05": source["decision_historica_E05"],
            "decision_S0268_historica": source["decision_S0268"],
            "estado_E08_sin_cambio": status,
            "metodo_cruce_piloto": method,
            "nivel_evidencia_registrado": level,
            "edicion_o_version": edition,
            "localizador_registrado": locator,
            "mecanismo_y_RQ_registrados": mechanism,
            "limite_de_uso_en_el_corte": caveat,
            "referencias_de_trazabilidad": refs,
        })
    class_counts = Counter(r["categoria_propuesta"] for r in class_rows)
    expected_class_counts = Counter({
        "soporte_tecnico_previo_no_adjudicado": 5,
        "antecedente_no_directo": 4,
        "ambiguo_antecedente_sin_contenido_cotejado": 3,
        "seguimiento_preexistente": 3,
        "comparador_formal_pendiente": 2,
        "contexto_no_directo": 1,
        "exclusion_con_contenido_registrado": 2,
        "ambiguo_en_espera": 280,
    })
    if len(class_rows) != 300 or class_counts != expected_class_counts:
        raise SystemExit(f"La partición propuesta no suma 300 filas: {dict(class_counts)}")
    classified_by_id = {r["id_openalex"]: r for r in class_rows if r["id_openalex"]}
    witt2023 = classified_by_id.get("W4381888725")
    if not witt2023 or witt2023["estado_E08_sin_cambio"] != "ambiguo_en_espera" or "antecedente_piloto_exacto" not in witt2023["metodo_cruce_piloto"] or "pp. 12–16, 40–44 y 119–122" not in witt2023["localizador_registrado"]:
        raise SystemExit("Witt 2023 no retuvo en la salida su cruce, localizador o estado histórico")
    witt2020 = classified_by_id.get("W3012288473")
    title_collision = classified_by_id.get("W4402326894")
    if not witt2020 or "lectura" in witt2020["nivel_evidencia_registrado"].lower() and "sin_lectura" not in witt2020["nivel_evidencia_registrado"].lower():
        raise SystemExit("Witt 2020 recibió un nivel de lectura no registrado")
    if not title_collision or "titulo_exacto_sin_id_doi_ambiguo; titulo_exacto_sin_id_doi" not in title_collision["metodo_cruce_piloto"]:
        raise SystemExit(f"La coincidencia de título heredó una identidad o lectura no probada: {title_collision!r}")
    class_rows.sort(key=lambda r: (r["capa_historica"], r["proveedor"], r["fila_proveedor"]))
    generated_class = classification_bytes(class_rows)
    class_path = HERE / "clasificacion-300-filas.csv"
    if class_out is not None:
        class_out.write_bytes(generated_class)
    elif not class_path.exists() or class_path.read_bytes() != generated_class:
        raise SystemExit("clasificacion-300-filas.csv no coincide con la generación reproducible")

    # CSV es una vista breve de registros seleccionados, no una copia de las 300 filas.
    selected.sort(key=lambda x: (x["categoria_propuesta"], x["doi"], x["id_openalex"], x["clave_obra"]))
    generated_csv = csv_bytes(selected)
    csv_path = HERE / "fuentes-corte.csv"
    if csv_out is not None:
        csv_out.write_bytes(generated_csv)
    elif not csv_path.exists() or csv_path.read_bytes() != generated_csv:
        raise SystemExit("fuentes-corte.csv no coincide con la generación reproducible")

    doi_counts = Counter(r["doi"].strip().lower() for r in cross if r["doi"].strip())
    ambiguous_doi = [r["doi"].strip().lower() for r in ambiguous if r["doi"].strip()]
    by_rq = {
        "RQ-03": ["Loebe", "Calafiore", "Asuquo y Usip"],
        "RQ-04": ["Calafiore"],
        "RQ-05": ["Boella y van der Torre", "Asuquo y Usip"],
        "RQ-06": ["Loebe", "Asuquo y Usip"],
    }
    return {
        "propuesta": "corte finito evaluativo; no ratifica E-08 ni cambia E-05",
        "base_main": "ec0f4defc5d4ab12bf832d63f8583000c099e40a",
        "entradas": {name: {"ruta": str(BASE / name).replace(str(ROOT) + "/", ""), "sha256": PIN[name]} for name in PIN},
        "recuperacion": {
            "filas_proveedor": len(cross),
            "por_proveedor": dict(sorted(provider_counts.items())),
            "doi_registros": sum(bool(r["doi"]) for r in cross),
            "doi_distintos": len(doi_counts),
            "filas_sin_doi_identidad_no_resuelta": sum(not r["doi"] for r in cross),
            "filas_extra_por_duplicado_doi": sum(n - 1 for n in doi_counts.values()),
            "etiquetas_historicas_E05_inalteradas": dict(sorted(e05_counts.items())),
        },
        "corte_propuesto_sin_cambiar_estado_E08": {
            "particion_propuesta_300_filas": dict(sorted(class_counts.items())),
            "fuentes_en_inventario_resumido_no_ambiguas": len(selected),
            "filas_proveedor_en_inventario_resumido": len(selected_row_refs),
            "soporte_tecnico_previo": {"obras": 4, "filas_proveedor": 5, "uso": "conjunto mínimo para evaluar mecanismo; sigue sin adjudicación E-08"},
            "antecedentes_no_directos": {"obras": 3, "filas_proveedor": 4},
            "identidad_piloto_sin_contenido_cotejado_ambigua": {
                "obras_con_doi": 2,
                "filas_proveedor": 3,
                "nota": "Fales aparece en dos proveedores con el mismo DOI; Witt solo tiene título/localizador de piloto. No se excluyen por título ni se cuentan como soporte; estados E-08 intactos.",
            },
            "comparadores_formales_pendientes": {"obras": 2, "filas_proveedor": 2},
            "contexto_no_directo": {"obras": 1, "filas_proveedor": 1},
            "exclusiones_con_contenido_registrado": {"obras": 2, "filas_proveedor": 2},
            "seguimientos_preexistentes": {"filas_proveedor": 3, "obras": "sin volver a deduplicar fuera de claves ya registradas"},
            "ambiguos_en_espera": {
                "filas_proveedor": len(ambiguous),
                "doi_registros": len(ambiguous_doi),
                "doi_distintos": len(set(ambiguous_doi)),
                "filas_sin_doi": sum(not r["doi"] for r in ambiguous),
                "nota": "incluye el saldo E-08 ambiguo más 3 filas de dos antecedentes piloto sin contenido cotejado; no se convierte título en exclusión ni se afirma exhaustividad",
            },
            "set_minimo_para_evaluar_la_regla": {"obras": 7, "filas_proveedor": 8, "composicion": "4 soportes técnicos + 2 exclusiones documentadas + 1 contexto"},
        },
        "cobertura_registrada_del_set_tecnico": by_rq,
        "limite_RQ": "RQ-04 queda representada por un único trabajo en el set mínimo. El conjunto no prueba un vínculo causal de asignación con acto real ni reemplaza #3, #8 o #29.",
        "fase_1": {
            "puede_cerrarse": False,
            "pendientes": [
                "decidir E-08; esta propuesta no la ratifica",
                "conservar la parada E-05: 200/270 registros OpenAlex; 70 declarados no recorridos; Crossref parado tras 7/100",
                "resolver dependencias abiertas de #3/F-0001, #8 y #29 según sus criterios, sin nuevas consultas",
                "revisar los dos comparadores formales y los tres seguimientos existentes; mantener 280 filas ambiguas fuera del corpus directo",
            ],
        },
        "invariantes": {
            "no_consultas": True,
            "no_modifica_exportaciones_ni_hashes_E05": True,
            "no_cambia_disposiciones_E08": True,
            "no_incluye_fuentes_privadas": True,
            "no_infiere_inclusion_por_titulo_ni_falta_de_DOI": True,
        },
    }


def main_cli() -> None:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export-csv", type=Path, help="escribe la vista corta derivada a una ruta nueva")
    parser.add_argument("--export-clasificacion", type=Path, help="escribe las 300 filas clasificadas a una ruta nueva")
    args = parser.parse_args()
    result = main(csv_out=args.export_csv, class_out=args.export_clasificacion)
    if args.export_csv or args.export_clasificacion:
        return
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main_cli()
