#!/usr/bin/env python3
"""Screen every saved E-05 page by title and build exact DOI crosswalk."""
import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
QUERIES = {
    "role_conceptual_modelling": '"role" "conceptual modelling"',
    "role_conceptual_modeling": '"role" "conceptual modeling"',
}
OPENALEX_PERTINENT_IDS = {
    "https://openalex.org/W2038429440",  # representation of roles in conceptual modeling
    "https://openalex.org/W1481767371",  # conceptual modelling patterns for roles
    "https://openalex.org/W1542280303",  # notion of role in conceptual modeling
    "https://openalex.org/W4322019054",  # arXiv version/title variant of notion of role
    "https://openalex.org/W2092081862",  # conceptual modeling pattern for roles
    "https://openalex.org/W2060583607",  # role in object-oriented conceptual modeling
    "https://openalex.org/W3003391406",  # foundational view on roles in conceptual modeling
    "https://openalex.org/W1524639892",  # roles as entity types
    "https://openalex.org/W1555172398",  # dynamic object roles
    "https://openalex.org/W1548678194",  # semantics of relationships by role
    "https://openalex.org/W2401138479",  # role-centered conceptual modeling
    "https://openalex.org/W2652434462",  # representation of roles in conceptual modeling
    "https://openalex.org/W2092377214",  # information system roles/responsibilities conceptual model
    "https://openalex.org/W313758618",  # semantic role relativity in conceptual modelling
    "https://openalex.org/W2539392871",  # roles in RM-ODP from conceptual modelling
    "https://openalex.org/W2139495959",  # role/request conceptual modelling method
}
CROSSREF_PERTINENT_DOIS = {
    "10.1007/11617808_6",  # conceptual modelling patterns for roles
    "10.1007/bfb0026788",  # notion of role in conceptual modeling
    "10.1016/0169-023x(95)00044-s",  # specialization and role in OO modeling
    "10.3233/978-1-61499-676-7-161",  # case of role modeling in OntoUML
    "10.1109/wetice.2014.29",  # object-role process modeling
}
AMBIGUOUS_SIGNAL = re.compile(
    r"\b(role|roles|role-based|role-centered|role-centred|object-role|party|parties|"
    r"agent|agents|actor|actors|participant|participants|identity|identity|"
    r"ontology|ontological|ontologies|organizational|organisational|organization|"
    r"organisation|relationship|relationships|relational|membership|assignment|"
    r"context|entity|entities|position|capacity|delegation|authority)\b",
    re.IGNORECASE,
)
FUNCTION_OF_MODEL = re.compile(r"\b(roles? of conceptual models?|role of conceptual modelling|role of conceptual modeling)\b", re.I)


def norm(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", " ", value.lower()).strip()


def get_title_ids(provider: str, row: dict) -> tuple[str, str, str]:
    if provider == "openalex":
        title = row.get("display_name", "") or ""
        source_id = row.get("id", "") or ""
        doi = row.get("doi", "") or ""
        return title, source_id, doi
    title = " / ".join(row.get("title") or [])
    doi = row.get("DOI", "") or ""
    return title, doi, doi


def author_year(provider: str, row: dict) -> tuple[str, str]:
    if provider == "openalex":
        authors = row.get("authorships") or []
        first = (authors[0].get("author") or {}).get("display_name", "") if authors else ""
        year = str(row.get("publication_year") or "")
        return first, year
    authors = row.get("author") or []
    first = ""
    if authors:
        a = authors[0]
        first = " ".join(x for x in (a.get("given", ""), a.get("family", "")) if x)
    year = ""
    for name in ("published-print", "published-online"):
        parts = (row.get(name) or {}).get("date-parts") or []
        if parts and parts[0]:
            year = str(parts[0][0])
            break
    return first, year


def decide(provider: str, row: dict, title: str, doi: str) -> tuple[str, str, str, str]:
    source_id = row.get("id", "") if provider == "openalex" else row.get("DOI", "")
    if (provider == "openalex" and source_id in OPENALEX_PERTINENT_IDS) or (
        provider == "crossref" and doi.lower() in CROSSREF_PERTINENT_DOIS
    ):
        return (
            "PERTINENTE_TITULO",
            "El título nombra un constructo o patrón de modelado de roles dentro de modelado conceptual/ontológico; candidato para revisión de mecanismo y alcance.",
            "Tipo/relación/representación de roles o patrón de modelado visible en el título.",
            "RQ-03; RQ-04; RQ-06 (candidatas, no respuestas)",
        )
    if FUNCTION_OF_MODEL.search(title):
        return (
            "AJENO_TITULO",
            "‘Role’ refiere a la función del modelo conceptual, no a parties y roles; cribado de título solamente, no exclusión final.",
            "No se identifica mecanismo de rol de una parte.",
            "",
        )
    if AMBIGUOUS_SIGNAL.search(title):
        return (
            "DUDOSO_EN_ESPERA",
            "El título presenta un concepto potencialmente relacionado, pero no acredita por sí mismo un mecanismo transferible; se mantiene sin exclusión final.",
            "No validado hasta cotejar resumen/texto y localizador.",
            "RQ por determinar tras lectura autorizada",
        )
    return (
        "AJENO_TITULO",
        "El título no muestra mecanismo de parties y roles; cribado de título únicamente, no decisión final de corpus.",
        "No identificable por título.",
        "",
    )


def main() -> None:
    execution = json.loads((ROOT / "execution_manifest.json").read_text(encoding="utf-8"))
    entries = {(e["provider"], e["query_id"], int(e["page"])): e for e in execution["queries"] if e.get("http_status") == 200}
    decisions = []
    pages = []
    dedup = defaultdict(list)
    for (provider, query_id, page_number), entry in sorted(entries.items()):
        raw = json.loads((ROOT / entry["response_file"]).read_text(encoding="utf-8"))
        if provider == "openalex":
            items = raw.get("results", [])
            total = raw.get("meta", {}).get("count")
            next_available = bool(entry.get("next_page_available"))
        else:
            message = raw.get("message", {})
            items = message.get("items", [])
            total = message.get("total-results")
            next_available = bool(entry.get("next_page_available"))
        count = Counter()
        for pos, row in enumerate(items, 1):
            title, source_id, doi_raw = get_title_ids(provider, row)
            doi = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", doi_raw.lower().strip())
            author, year = author_year(provider, row)
            category, reason, mechanism, rq = decide(provider, row, title, doi)
            count[category] += 1
            decisions.append({
                "proveedor": provider,
                "cadena_id": query_id,
                "cadena_literal": QUERIES[query_id],
                "pagina": page_number,
                "posicion": pos,
                "id_proveedor": source_id,
                "doi_normalizado": doi,
                "titulo": title,
                "autor_inicial_literal": author,
                "anio": year,
                "localizador": f"{provider}/{query_id}/p{page_number}#{pos}",
                "decision_titulo_E05": category,
                "motivo_titulo": reason,
                "mecanismo_visible": mechanism,
                "RQ_candidatas": rq,
                "texto_completo_cotejado": "no",
                "decision_final_corpus": "pendiente; E-08 no ratificada",
            })
            if doi:
                key, key_type = "doi:" + doi, "DOI"
            elif title and author and year:
                key, key_type = "tay:" + norm(title) + "|" + norm(author) + "|" + year, "titulo_autor_inicial_anio"
            else:
                key, key_type = f"sin-clave:{provider}:{query_id}:p{page_number}:{pos}", "sin-clave-completa"
            dedup[key].append((provider, query_id, page_number, pos, source_id, doi, title, author, year, key_type))
        pages.append({
            "proveedor": provider,
            "cadena_id": query_id,
            "cadena_literal": QUERIES[query_id],
            "pagina": page_number,
            "http": entry["http_status"],
            "filas": len(items),
            "total_declarado": total,
            "pagina_siguiente_disponible": next_available,
            "pertinentes_titulo": count["PERTINENTE_TITULO"],
            "dudosos": count["DUDOSO_EN_ESPERA"],
            "ajenos_por_titulo": count["AJENO_TITULO"],
            "decision_parada": "parar por <10% en página completa" if len(items) == 100 and count["PERTINENTE_TITULO"] < 10 else "continuar; página >=10% pertinente" if count["PERTINENTE_TITULO"] / max(1, len(items)) >= 0.10 and next_available else "total declarado completo" if total == len(items) and not next_available else "pendiente de valorar",
        })

    decision_fields = list(decisions[0])
    with (ROOT / "decisiones_titulo.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=decision_fields, lineterminator="\n")
        w.writeheader(); w.writerows(decisions)
    page_fields = list(pages[0])
    with (ROOT / "resumen_paginas.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=page_fields, lineterminator="\n")
        w.writeheader(); w.writerows(pages)
    crosswalk = []
    for key, rows in sorted(dedup.items()):
        for provider, query_id, page, pos, source_id, doi, title, author, year, key_type in rows:
            crosswalk.append({
                "clave_dedup": key,
                "tipo_clave": key_type,
                "cantidad_registros": len(rows),
                "duplicado_exactamente_identificado": "sí" if len(rows) > 1 else "no",
                "proveedor": provider,
                "cadena_id": query_id,
                "pagina": page,
                "posicion": pos,
                "id_proveedor": source_id,
                "doi_normalizado": doi,
                "titulo": title,
                "autor_inicial_literal": author,
                "anio": year,
            })
    with (ROOT / "deduplicacion_trazable.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(crosswalk[0]), lineterminator="\n")
        w.writeheader(); w.writerows(crosswalk)
    doi_rows = [r for r in decisions if r["doi_normalizado"]]
    summary = {
        "base_main": "12155fd4f7fa385188fa05d01e09eb8a8ab04c5c",
        "cutoff": "2026-12-12",
        "protocol": "E-05; title-stage only; E-06/E-08 unchanged and unratified",
        "rows": len(decisions),
        "pages": pages,
        "doi_bearing_rows": len(doi_rows),
        "distinct_exact_dois": len({r["doi_normalizado"] for r in doi_rows}),
        "no_doi_rows": len(decisions) - len(doi_rows),
        "distinct_dedup_keys": len(dedup),
        "duplicate_key_groups": sum(len(v) > 1 for v in dedup.values()),
        "extra_rows_by_exact_key": sum(len(v) - 1 for v in dedup.values() if len(v) > 1),
        "note": "Rows and query provenance are preserved. Title categories do not decide full-text eligibility or final corpus membership.",
    }
    (ROOT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
