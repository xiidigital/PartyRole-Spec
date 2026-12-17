#!/usr/bin/env python3
"""Cruza offline las 300 filas E-05 con los antecedentes versionados del piloto.

No consulta la red ni decide inclusión/exclusión E-08. Conserva cada fila y
procedencia, distingue DOI/ID exactos, nivel de lectura y diferencias de edición.
"""
import csv
import copy
import hashlib
import html
import json
import pathlib
import re
import unicodedata
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[3]
BASE = ROOT / "registro-investigacion/replicacion/fase-1-roles"
EXPORT = ROOT / "registro-investigacion/exportaciones"
S0268_PATH = ROOT / "registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/decisiones-S-0268.json"
S0268_OVERLAY_PATH = BASE / "disposiciones-E08.json"
REST_PATH = BASE / "disposiciones-resto-E08.csv"
MANIFEST_PATH = BASE / "SHA256SUMS"
CROSSWALK_PATH = BASE / "cruce-piloto-E08.csv"
AMBIGUITIES_PATH = BASE / "ambiguedades-piloto-E08.csv"
SUMMARY_PATH = BASE / "resultado-cruce-piloto-E08.json"

REPO = "https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/"
ISSUES = "https://github.com/xiidigital/PartyRole-Spec/issues/"

FILES = {
    "OpenAlex_p1": "2026-12-16-openalex-roles-e05-pagina-1.csv",
    "OpenAlex_p2": "2026-12-16-openalex-roles-e05-pagina-2.csv",
    "Crossref_p1": "2026-12-16-crossref-roles-e05-pagina-1.csv",
}

# Índice de identidades de obra respaldado por IDs/DOI y por los registros
# indicados; los localizadores y el nivel no se infieren de título o resumen.
PILOT = {
    "SRC-0001": {
        "doi": "10.1016/S0169-023X(00)00023-9", "work": "doi:10.1016/s0169-023x(00)00023-9",
        "title": "On the Representation of Roles in Object-Oriented and Conceptual Modelling", "level": "lectura_dirigida_semilla",
        "status": "lectura_dirigida_semilla_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/semillas.md#L7-L13; {REPO}02-bibliografia/referencias.bib#L1-L9; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L2",
        "locator": "§4.2, pp. 98–99, puntos señalados en semillas.md.",
        "mechanism": "El rol delimita un lugar relacional; la misma identidad de objeto puede participar en asociaciones simultáneas y conservarse entre ellas.",
        "rq": "RQ-03; RQ-04; RQ-05; RQ-06",
        "edition": "SRC-0001, artículo de 2000; DOI exacto en semillas.md y BibTeX.",
        "ambiguity": "Semilla con lectura dirigida; no se encontró fila con DOI/ID exacto entre las 300. El verificador comprueba ausencia sin inferir agotamiento del corpus.",
    },
    "SRC-0003": {
        "doi": "10.3233/AO-210244", "work": "doi:10.3233/ao-210244",
        "title": "Roles and Their Three Facets: A Foundational Perspective", "level": "lectura_dirigida_semilla",
        "status": "lectura_dirigida_semilla_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/semillas.md#L23-L29; {REPO}02-bibliografia/referencias.bib#L28-L37; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L4",
        "locator": "§§3.1–3.3, pp. 166–167.",
        "mechanism": "La posición es relativa a una entidad de referencia; la especificación impone condiciones contextuales y el potencial se introduce por analogía con capacidad.",
        "rq": "RQ-03; RQ-04; RQ-05; RQ-06",
        "edition": "SRC-0003, edición de Applied Ontology (2021), DOI exacto.",
        "ambiguity": "Semilla con lectura dirigida; no se encontró fila con DOI/ID exacto entre las 300. No convertir el título en una nueva coincidencia.",
    },
    "W2013175759": {
        "doi": "10.1177/004839317700700202", "work": "doi:10.1177/004839317700700202",
        "title": "The Ontology of Social Roles", "level": "solo_metadatos_sin_lectura_de_contenido",
        "status": "antecedente_piloto_sin_lectura_de_contenido_E08",
        "refs": f"{REPO}registro-investigacion/piloto.csv#L5; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L2; {ISSUES}78",
        "locator": "Sin pasaje leído; el cierre registra falta de acceso/resumen.",
        "mechanism": "", "rq": "",
        "edition": "Artículo de 1977 identificado por OpenAlex ID/DOI; el piloto no registra lectura de contenido.",
        "ambiguity": "El piloto conserva una fila exacta pero no un pasaje leído; no asignar mecanismo ni RQ por título.",
    },
    "W2198544034": {
        "doi": "10.1007/978-3-642-85978-6_18", "work": "doi:10.1007/978-3-642-85978-6_18",
        "title": "Anonymity and Recognition: Toward an Ontology of Social Roles", "level": "lectura_parcial_vista_previa_editorial",
        "status": "lectura_parcial_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L15-L21; {REPO}registro-investigacion/piloto.csv#L7; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L4",
        "locator": "Vista previa editorial, pp. 255–256; no cubre el capítulo completo (pp. 255–271).",
        "mechanism": "Distinción registrada entre rol como unidad cultural, posición como unidad social y self como unidad de personalidad; reconocimiento y honor del rol.",
        "rq": "RQ-03; RQ-04",
        "edition": "Capítulo Springer 1966, DOI exacto; solo vista previa editorial de pp. 255–256.",
        "ambiguity": "Lectura parcial solamente; el texto restante quedó pendiente. No describir como lectura completa.",
    },
    "W2121939662": {
        "doi": "10.3233/apo-2007-031", "work": "doi:10.3233/apo-2007-031",
        "title": "Abstract vs. social roles – Towards a general theoretical account of roles", "level": "lectura_completa_piloto",
        "status": "lectura_previa_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L23-L29; {REPO}registro-investigacion/piloto.csv#L8; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L5",
        "locator": "§2.1, p. 131; §§2.2, 3.1–3.2, 3.5–3.7, pp. 133–147.",
        "mechanism": "Distingue jugador, individuo/universal de rol y contexto; identidad propia del individuo de rol; límites sobre dinamicidad y transferencia.",
        "rq": "RQ-03; RQ-06",
        "edition": "Copia institucional del autor con paginación editorial; lectura completa registrada, sin licencia abierta declarada.",
        "ambiguity": "Lectura completa documentada en el piloto; E-08 no reevalúa su transferibilidad.",
    },
    "W2099405401": {
        "doi": "10.1007/s10506-007-9030-8", "work": "doi:10.1007/s10506-007-9030-8",
        "title": "The ontological properties of social roles in multi-agent systems: definitional dependence, powers and roles playing roles", "level": "lectura_completa_version_autor",
        "status": "lectura_previa_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L31-L37; {REPO}registro-investigacion/piloto.csv#L9; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L6",
        "locator": "Manuscrito de autor de 2005, pp. 1–15; §§3–6 y figs. 4.5/4.9, p. 14.",
        "mechanism": "Dependencia institución–rol, poderes institucionales y adquisición/abandono/transferencia de roles.",
        "rq": "RQ-05",
        "edition": "DOI de artículo 2007; el piloto leyó la versión de autor de 2005, no cotejó cambios editoriales.",
        "ambiguity": "Identidad de obra por DOI exacto; la versión leída fue el manuscrito de autor, no la edición editorial.",
    },
    "W2760571717": {
        "doi": "10.4230/lipics.cosit.2017.6", "work": "doi:10.4230/lipics.cosit.2017.6",
        "title": "Urban Artefacts and Their Social Roles: Towards an Ontology of Social Practices", "level": "lectura_completa_piloto",
        "status": "lectura_previa_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L39-L45; {REPO}registro-investigacion/piloto.csv#L10; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L7",
        "locator": "§3, pp. 6:5–6:7; §4.1, p. 6:9; §5, p. 6:12.",
        "mechanism": "Roles antirrígidos fundados por prácticas colectivas reconocidas en un tiempo; portadores pueden desempeñar varios roles y empezar/dejar de hacerlo.",
        "rq": "RQ-03; RQ-04",
        "edition": "Edición completa de actas LIPIcs, DOI exacto; lectura completa registrada.",
        "ambiguity": "Lectura piloto acreditada; la extensión del mecanismo al modelo E-08 sigue sin decidirse.",
    },
    "W2804814898": {
        "doi": "10.25046/aj030235", "work": "doi:10.25046/aj030235",
        "title": "Ontology Modeling of Social Roles of Users in Mobile Computing Environments", "level": "lectura_completa_piloto",
        "status": "lectura_previa_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L55-L61; {REPO}registro-investigacion/piloto.csv#L13; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L9",
        "locator": "§3.1 y reglas 1–6.",
        "mechanism": "Interfaces de dispositivo determinan modos de interacción llamados roles; la subontología de actores de cadena de suministro es separada. El pase marca límites de identidad, normatividad y vigencia.",
        "rq": "RQ-03; RQ-05; RQ-06",
        "edition": "Texto editorial completo (2018), DOI exacto; no consta licencia de redistribución.",
        "ambiguity": "Dos filas de proveedor comparten DOI y se conservan como procedencias; una obra, no dos.",
    },
    "W7250647378": {
        "doi": "", "work": "seed:SRC-0002",
        "title": "Social Roles and their Descriptions", "level": "lectura_dirigida_semilla_por_duplicado_explicito",
        "status": "lectura_dirigida_semilla_sin_adjudicacion_E08",
        "refs": f"{REPO}registro-investigacion/piloto.csv#L14; {REPO}02-bibliografia/semillas.md#L15-L21; {REPO}02-bibliografia/referencias.bib#L11-L20",
        "locator": "SRC-0002: §§3.2–3.3; §4.1, según semillas.md.",
        "mechanism": "Concepto y descripción social disjuntos; rol antirrígido y fundado, clasificación situada en tiempo; límites de la formulación temporal.",
        "rq": "RQ-03; RQ-04; RQ-05; RQ-06",
        "edition": "La fila W7250647378 declara `duplicado_de=SRC-0002`; no trae DOI. La lectura se cita bajo la semilla, sin atribuir DOI no registrado.",
        "ambiguity": "Vínculo exacto al piloto por ID y campo de duplicado; no es una lectura separada ni un nuevo DOI/obra.",
    },
    "W3012288473": {
        "doi": "10.4324/9780429435393-7", "work": "doi:10.4324/9780429435393-7",
        "title": "What Explains Social Role Normativity?", "level": "solo_titulo_sin_lectura_completa_del_capitulo",
        "status": "antecedente_piloto_sin_lectura_del_capitulo_E08",
        "refs": f"{REPO}registro-investigacion/piloto-cierre-fase-0.csv#L10; {REPO}registro-investigacion/salida-fase-0.md#piloto-décimo-registro-nuevo",
        "locator": "Sin páginas del capítulo cotejadas; el registro declara pertinencia potencial por título y que no se leyó completo.",
        "mechanism": "", "rq": "",
        "edition": "Capítulo 2020, DOI 10.4324/9780429435393-7; obra distinta del libro 2023 de Witt (10.1093/oso/9780197574799.001.0001).",
        "ambiguity": "El piloto solo registra el título/ficha y confirma que el capítulo no se leyó; no transferirle la lectura del libro 2023.",
    },
    "W4405285128": {
        "doi": "10.32326/2618-9267-2023-6-3-105-117", "work": "doi:10.32326/2618-9267-2023-6-3-105-117",
        "title": "Homo urbanus in the modal discourse of being: the problem of part and whole", "level": "lectura_dirigida_posterior_pp_112_114",
        "status": "lectura_dirigida_posterior_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L7-L13; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L3; {ISSUES}79#issuecomment-7716474816; {REPO}registro-investigacion/salida-fase-0.md#piloto-décimo-registro-nuevo",
        "locator": "Edición de revista, pp. 112–114; lectura dirigida posterior registrada en #79.",
        "mechanism": "Posibilidad de elegir roles y su manifestación actual se distinguen; el cotejo no identifica una asignación ni ejercicio concreto.",
        "rq": "RQ-03",
        "edition": "Artículo editorial 2023, DOI exacto; el pase inicial era resumen/metadatos y una revisión posterior registró lectura dirigida, no lectura completa.",
        "ambiguity": "Conservar ambos momentos del registro: `pases-piloto.md` describe el estado inicial; cierre/#79 agregan cotejo dirigido pp. 112–114. No llamar lectura completa.",
    },
    "W4381888725": {
        "doi": "10.1093/oso/9780197574799.001.0001", "work": "doi:10.1093/oso/9780197574799.001.0001",
        "title": "Social Goodness: The Ontology of Social Norms", "level": "lectura_dirigida_posterior_de_paginas_no_libro_completo",
        "status": "lectura_dirigida_posterior_piloto_sin_adjudicacion_E08",
        "refs": f"{REPO}02-bibliografia/pases-piloto.md#L47-L53; {REPO}registro-investigacion/piloto-cierre-fase-0.csv#L8; {ISSUES}81#issuecomment-7716478534; {REPO}registro-investigacion/salida-fase-0.md#piloto-décimo-registro-nuevo; {REPO}registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/README.md",
        "locator": "Cotejo dirigido posterior: pp. 12–16, 40–44 y 119–122; no lectura completa del libro.",
        "mechanism": "La nota de lectura distingue ocupación de posición y expectativas normativas del rol, y no las trata como prueba de ejercicio o mandato.",
        "rq": "RQ-04; RQ-05 (asociación del pase, no nueva adjudicación).",
        "edition": "Libro 2023, DOI exacto de la ficha/editor; distinto del capítulo Witt 2020, DOI 10.4324/9780429435393-7.",
        "ambiguity": "El estado inicial del pase dice que el libro no se daba por leído; el cierre y #81 añaden páginas cotejadas. No inferir lectura integral ni cambiar automáticamente S-0268/E-08.",
    },
}

def fail(message):
    raise SystemExit("FAIL: " + message)

def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))

def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def norm_doi(value):
    value = (value or "").strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi\.org/", "", value)
    return value.rstrip(" .;,")

def norm_title(value):
    text = unicodedata.normalize("NFKD", html.unescape(value or ""))
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()

manifest = {}
for line in MANIFEST_PATH.read_text(encoding="utf-8").splitlines():
    digest, rel = line.split("  ", 1)
    manifest[rel] = digest
raw, raw_counts, raw_hashes = {}, {}, {}
for provider, filename in FILES.items():
    rel = "registro-investigacion/exportaciones/" + filename
    path = EXPORT / filename
    if rel not in manifest or not path.is_file():
        fail("falta archivo/hash E-05: " + rel)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != manifest[rel]:
        fail("hash exportación E-05 distinto: " + rel)
    records = read_csv(path)
    if len(records) != 100:
        fail(provider + " no contiene 100 filas")
    raw[provider] = records
    raw_counts[provider] = len(records)
    raw_hashes[rel] = digest

pilot_csv = read_csv(ROOT / "registro-investigacion/piloto.csv")
pilot_close = read_csv(ROOT / "registro-investigacion/piloto-cierre-fase-0.csv")
pilot_ids = {r.get("id", "") for r in pilot_csv if r.get("id")}
close_ids = {r.get("id_openalex", "") for r in pilot_close if r.get("id_openalex")}
pilot_csv_by_id = {r["id"]: r for r in pilot_csv if r.get("id")}
pilot_close_by_id = {r["id_openalex"]: r for r in pilot_close if r.get("id_openalex")}
passes_text = (ROOT / "02-bibliografia/pases-piloto.md").read_text(encoding="utf-8")
seeds_text = (ROOT / "02-bibliografia/semillas.md").read_text(encoding="utf-8")
phase0_text = (ROOT / "registro-investigacion/salida-fase-0.md").read_text(encoding="utf-8")
bib_text = (ROOT / "02-bibliografia/referencias.bib").read_text(encoding="utf-8")
pilot_csv_text = (ROOT / "registro-investigacion/piloto.csv").read_text(encoding="utf-8")
pilot_close_text = (ROOT / "registro-investigacion/piloto-cierre-fase-0.csv").read_text(encoding="utf-8")

for work_id, item in PILOT.items():
    if work_id == "W7250647378":
        rec = pilot_csv_by_id.get(work_id)
        if not rec or rec.get("duplicado_de") != "SRC-0002":
            fail("no se acredita la relación exacta W7250647378→SRC-0002")
        if "## SRC-0002" not in seeds_text or "Masolo et al. (2004)" not in seeds_text:
            fail("falta la semilla SRC-0002 que respalda el cruce duplicado")
    elif work_id.startswith("SRC-"):
        if f"## {work_id}" not in seeds_text or item["doi"].lower() not in (seeds_text + bib_text).lower():
            fail("identidad/DOI de semilla no está acreditada: " + work_id)
    elif work_id not in pilot_ids and work_id not in close_ids:
        fail("ID piloto no aparece en registros versionados: " + work_id)
    if item["doi"] and item["doi"].lower() not in (passes_text + phase0_text + bib_text + seeds_text + pilot_csv_text + pilot_close_text).lower():
        fail("DOI no acreditado por pase/cierre/ficha versionados: " + work_id)

pilot_doi_to_id = defaultdict(list)
pilot_title_to_ids = defaultdict(list)
for work_id, item in PILOT.items():
    if item["doi"]:
        pilot_doi_to_id[norm_doi(item["doi"])].append(work_id)
    pilot_title_to_ids[norm_title(item["title"])].append(work_id)

s0268_source = json.loads(S0268_PATH.read_text(encoding="utf-8"))
s0268_rows = s0268_source["filas"]
if len(s0268_rows) != 33 or len({r["openalex_id"] for r in s0268_rows}) != 33:
    fail("S-0268 debe contener 33 IDs OpenAlex únicos")
s0268_ids = {r["openalex_id"] for r in s0268_rows}
s0268_overlay = json.loads(S0268_OVERLAY_PATH.read_text(encoding="utf-8"))
s0268_overlay_by_id = {r["openalex_id"]: r for r in s0268_overlay["fuentes_s0268"]}
if set(s0268_overlay_by_id) != s0268_ids:
    fail("el overlay S-0268 no cubre exactamente sus 33 filas")

rest = read_csv(REST_PATH)
expected_rest = {}
for provider, records in raw.items():
    for record in records:
        doi = norm_doi(record.get("doi"))
        if provider == "OpenAlex_p1" and record.get("id_indice") in s0268_ids:
            continue
        row_key = record.get("id_indice", "").strip()
        if provider == "Crossref_p1":
            row_key = f"Crossref-p1#{record['orden']}|{doi or 'sin-doi'}"
        expected_rest[(provider, row_key)] = record
if len(rest) != 267 or len({(r["indice"], r["fila"]) for r in rest}) != 267:
    fail("la capa residual debe conservar 267 claves de fila únicas")
if {(r["indice"], r["fila"]) for r in rest} != set(expected_rest):
    fail("filas residuales no coinciden con las exportaciones menos S-0268")

def classify(row, layer):
    row_id = (row.get("id_indice") or row.get("openalex_id") or "").strip()
    doi = norm_doi(row.get("doi"))
    if row_id in PILOT:
        item = PILOT[row_id]
        if item["doi"] and doi and norm_doi(item["doi"]) != doi:
            fail(f"ID exacto con DOI contradictorio: {row_id}: {doi}")
        basis = "openalex_id_exacto"
        if row_id == "W7250647378":
            basis = "openalex_id_y_duplicado_semilla_explicito"
        elif item["doi"] and doi == norm_doi(item["doi"]):
            basis = "openalex_id_y_doi_exactos"
    elif doi in pilot_doi_to_id:
        item = PILOT[pilot_doi_to_id[doi][0]]
        basis = "doi_exacto_cross_provider"
    else:
        title = norm_title(row.get("titulo") or row.get("titulo_openalex"))
        ids = pilot_title_to_ids.get(title, [])
        if ids:
            return {
                "match": "titulo_exacto_sin_id_doi_ambiguo", "basis": "titulo_exacto_sin_id_doi",
                "pilot_record": ";".join(ids), "work_key": "", "level": "sin_confirmacion_de_identidad",
                "refs": "", "locator": "", "mechanism": "", "rq": "",
                "edition": "Coincidencia exacta de título solamente; no unir obras ni transferir lectura.",
                "ambiguity": "Posible homónimo/variante sin ID o DOI exacto; queda separado como ambiguo.",
            }
        return {
            "match": "sin_coincidencia_exacta", "basis": "", "pilot_record": "", "work_key": "",
            "level": "", "refs": "", "locator": "", "mechanism": "", "rq": "", "edition": "",
            "ambiguity": "",
        }
    return {
        "match": "antecedente_piloto_exacto", "basis": basis, "pilot_record": row_id if row_id in PILOT else pilot_doi_to_id[doi][0],
        "work_key": item["work"], "level": item["level"], "refs": item["refs"], "locator": item["locator"],
        "mechanism": item["mechanism"], "rq": item["rq"], "edition": item["edition"], "ambiguity": item["ambiguity"],
    }

def source_row(provider, rawrow):
    doi = norm_doi(rawrow.get("doi"))
    row_id = rawrow.get("id_indice", "").strip()
    if provider == "Crossref_p1":
        row_id = f"Crossref-p1#{rawrow['orden']}|{doi or 'sin-doi'}"
    return provider, row_id

expected_lookup = {}
for provider, records in raw.items():
    for rawrow in records:
        key = source_row(provider, rawrow)
        expected_lookup[key] = rawrow

rest_fields = list(rest[0])
new_fields = ["cruce_piloto", "nivel_lectura_piloto", "referencias_piloto", "ambiguedad_piloto"]
for field in new_fields:
    if field not in rest_fields:
        rest_fields.append(field)
crosswalk = []
matches_by_row, exact_works = {}, set()
for row in rest:
    key = (row["indice"], row["fila"])
    src = expected_lookup[key]
    for field, source_field in [("id_indice", "id_indice"), ("doi", "doi"), ("titulo", "titulo"), ("anio", "anio"), ("autor_inicial", "autor_inicial"), ("decision_historica_E05", "clasificacion_titulo")]:
        wanted = norm_doi(src.get(source_field)) if field == "doi" else src.get(source_field, "")
        actual = norm_doi(row.get(field)) if field == "doi" else row.get(field, "")
        if wanted != actual:
            fail(f"campo E-05 cambió en {key}: {field}")
    info = classify(row, "267")
    if info["match"] == "antecedente_piloto_exacto":
        item = PILOT[info["pilot_record"]]
        row["disposicion_E08"] = item["status"]
        if row["corpus_directo_activo"] != "no" or row["exclusion_sustentada"] != "no" or row["mecanismo_transferible_verificado"] != "no":
            fail("cruce piloto se convirtió en adjudicación E-08: " + row["fila"])
        row["cruce_piloto"] = info["basis"]
        row["nivel_lectura_piloto"] = info["level"]
        row["referencias_piloto"] = info["refs"]
        row["ambiguedad_piloto"] = info["ambiguity"]
        row["antecedente_lectura_piloto"] = info["pilot_record"] + " · " + item["title"]
        row["localizador_lectura_piloto"] = info["locator"]
        row["mecanismo_y_RQ_lectura_piloto"] = (info["mechanism"] + (" (" + info["rq"] + ")" if info["rq"] else ""))
        if item["rq"]:
            row["pregunta"] = item["rq"] + "; antecedente piloto; E-08 sin adjudicar"
        row["nivel_evidencia"] = item["level"] + "; evidencia registrada en piloto; esta auditoría no relee la fuente"
        row["seguimiento_preexistente"] = "Antecedente piloto enlazado; no equivale a adjudicación E-08"
        matches_by_row[key] = info
        exact_works.add(info["work_key"])
    else:
        row["cruce_piloto"] = info["basis"] or "sin_coincidencia_exacta"
        row["nivel_lectura_piloto"] = info["level"]
        row["referencias_piloto"] = info["refs"]
        row["ambiguedad_piloto"] = info["ambiguity"]
    crosswalk.append({
        "capa": "267_residuales", "proveedor": row["indice"], "fila": row["fila"],
        "openalex_id_o_fila": row["id_indice"], "doi": norm_doi(row["doi"]), "titulo": row["titulo"],
        "decision_historica_E05": row["decision_historica_E05"], "decision_S0268": "",
        "disposicion_capa": row["disposicion_E08"], **info,
    })

# El overlay de 33 no se reescribe desde decisiones-S-0268: se agrega anotación
# separada a una copia del resultado E-08, manteniendo intactos E-05/S-0268.
new_overlay = json.loads(S0268_OVERLAY_PATH.read_text(encoding="utf-8"))
overlay_by_id = {r["openalex_id"]: r for r in new_overlay["fuentes_s0268"]}
e08_before = {ident: copy.deepcopy(row.get("e08")) for ident, row in overlay_by_id.items()}
source_by_id = {r["openalex_id"]: r for r in s0268_rows}
for source in s0268_rows:
    row_id = source["openalex_id"]
    info = classify({"openalex_id": row_id, "doi": source.get("doi"), "titulo_openalex": source.get("titulo_openalex")}, "S0268")
    layerrow = overlay_by_id[row_id]
    if source["decision_original_e05"] != "dudoso" or source["cambio_corte_original"] != "ninguno; la decisión E-05 por título permanece intacta":
        fail("S-0268/E-05 histórico cambió: " + row_id)
    if row_id == "W4381888725":
        e08 = layerrow.get("e08", {})
        if e08.get("disposition") != "ambiguo_en_espera" or e08.get("active_corpus") is not False:
            fail("no se conserva la disposición E-08 en espera de Witt")
        layerrow["antecedente_piloto"] = info
    crosswalk.append({
        "capa": "S0268_33", "proveedor": "OpenAlex_p1", "fila": row_id,
        "openalex_id_o_fila": row_id, "doi": norm_doi(source.get("doi")),
        "titulo": source["titulo_openalex"], "decision_historica_E05": source["decision_original_e05"],
        "decision_S0268": source["decision_s0268"], "disposicion_capa": layerrow.get("e08", {}).get("disposition", ""), **info,
    })
if any(overlay_by_id[ident].get("e08") != state for ident, state in e08_before.items()):
    fail("el cruce cambió una disposición E-08 preexistente de S-0268")
annotated_ids = {r["openalex_id"] for r in new_overlay["fuentes_s0268"] if "antecedente_piloto" in r}
if annotated_ids != {"W4381888725"}:
    fail("la anotación del antecedente debe estar solo en el Witt 2023 de ID/DOI exactos")

if len(crosswalk) != 300:
    fail(f"el cruce debe contener 300 filas; contiene {len(crosswalk)}")
cross_keys = [(r["capa"], r["proveedor"], r["fila"]) for r in crosswalk]
if len(set(cross_keys)) != 300:
    fail("clave de fila duplicada en el cruce 300")
exact_rows = [r for r in crosswalk if r["match"] == "antecedente_piloto_exacto"]
title_ambiguous = [r for r in crosswalk if r["match"] == "titulo_exacto_sin_id_doi_ambiguo"]
if len(exact_rows) != 13 or len({r["work_key"] for r in exact_rows}) != 10:
    observed = [(r["capa"], r["proveedor"], r["fila"], r["doi"], r["pilot_record"], r["basis"]) for r in exact_rows]
    fail(f"cruce exacto esperado 13 filas/10 obras; observado {len(exact_rows)}/{len({r['work_key'] for r in exact_rows})}: {observed}")
if len(title_ambiguous) != 1 or (title_ambiguous[0]["capa"], title_ambiguous[0]["fila"], title_ambiguous[0]["pilot_record"]) != ("S0268_33", "W4402326894", "W4381888725"):
    fail("esperada solo la ambigüedad de título S-0268 W4402326894↔W4381888725, no una unión exacta: " + repr([(r["capa"], r["proveedor"], r["fila"], r["titulo"], r["pilot_record"]) for r in title_ambiguous]))
levels = Counter(r["level"] for r in exact_rows)
# Boella es lectura completa, pero la identidad de versión se desglosa por work ID.
full_work_rows = [r for r in exact_rows if r["pilot_record"] in {"W2121939662", "W2099405401", "W2760571717", "W2804814898"}]
if len(full_work_rows) != 5 or {r["pilot_record"] for r in full_work_rows} != {"W2121939662", "W2099405401", "W2760571717", "W2804814898"}:
    fail("lecturas completas del piloto deben ser 5 filas/4 obras (Asuquo en dos proveedores)")
if levels["lectura_parcial_vista_previa_editorial"] != 2:
    fail("Natanson debe conservar dos filas de proveedor y lectura parcial")
if levels["lectura_dirigida_posterior_pp_112_114"] != 1 or levels["lectura_dirigida_posterior_de_paginas_no_libro_completo"] != 1:
    fail("faltan los cotejos dirigidos posteriores de Trubina o Witt")
for row in exact_rows:
    if row["pilot_record"] in {"W2013175759", "W3012288473"} and row["mechanism"]:
        fail("no inferir mecanismo de las dos coincidencias de solo título/metadatos")
    if not row["basis"] or not row["level"] or not row["refs"] or not row["edition"] or not row["ambiguity"]:
        fail("toda coincidencia exacta debe registrar base, nivel, referencias, edición y límite")
    if row["capa"] == "267_residuales" and row["disposicion_capa"] == "ambiguo_metadatos_solo":
        fail("coincidencia exacta del piloto quedó como ambiguo_metadatos_solo: " + row["fila"])
if sum(1 for r in exact_rows if r["capa"] == "267_residuales") != 12:
    fail("capa residual debe reconocer 12 filas exactas/9 obras, sin contar S-0268")
if len({r["work_key"] for r in exact_rows if r["capa"] == "267_residuales"}) != 9:
    fail("capa residual debe contener 9 obras piloto exactas")
if sum(1 for r in exact_rows if r["capa"] == "S0268_33") != 1 or not any(r["pilot_record"] == "W4381888725" and r["capa"] == "S0268_33" for r in exact_rows):
    fail("capa S-0268 debe reconocer solo el libro Witt exacto, manteniendo su disposición en espera")
if sum(1 for r in rest if r["disposicion_E08"] == "ambiguo_metadatos_solo") != 252:
    fail("deben quedar 252 filas residuales sin cruce piloto exacto como metadatos ambiguos")

# Ambigüedades documentadas por obra/edición/alcance, separadas de los hits.
ambiguities = [
    {"codigo":"MASOLO_ID_SIN_DOI","filas":"OpenAlex_p1/W7250647378","obras":"1 (SRC-0002)","detalle":"El piloto marca duplicado_de=SRC-0002; la exportación no trae DOI. La lectura citada es la dirigida de semillas.md, no una nueva lectura del registro E-08.","referencias":PILOT["W7250647378"]["refs"]},
    {"codigo":"NATANSON_PREVIEW_PARCIAL","filas":"OpenAlex_p1/W2198544034; Crossref_p1/10.1007/978-3-642-85978-6_18","obras":"1","detalle":"DOI exacto en dos proveedores; solo vista previa pp. 255–256, no el capítulo completo.","referencias":PILOT["W2198544034"]["refs"]},
    {"codigo":"BOELLA_VERSION_LEIDA","filas":"OpenAlex_p1/W2099405401","obras":"1","detalle":"El DOI identifica el artículo editorial de 2007; el piloto leyó la versión de autor de 2005. No se equiparan los textos ni se afirma cotejo editorial.","referencias":PILOT["W2099405401"]["refs"]},
    {"codigo":"TRUBINA_ESTADO_TEMPORAL","filas":"OpenAlex_p2/W4405285128","obras":"1","detalle":"El pase inicial dejó resumen/metadatos y acceso pendiente; cierre y #79 registran lectura dirigida posterior de pp. 112–114, no lectura completa.","referencias":PILOT["W4405285128"]["refs"]},
    {"codigo":"WITT_LIBRO_LECTURA_DIRIGIDA","filas":"S0268_33/OpenAlex_p1/W4381888725","obras":"1","detalle":"El pase inicial dice que el libro no se daba por leído; cierre/#81 añaden lectura dirigida de páginas concretas. El libro completo no se declara leído; E-08 sigue en espera.","referencias":PILOT["W4381888725"]["refs"]},
    {"codigo":"WITT_LIBRO_VS_CAPITULO","filas":"S0268_33/W4381888725; OpenAlex_p1/W3012288473","obras":"2","detalle":"DOI de libro 2023 y DOI de capítulo 2020 son obras distintas; el capítulo queda sin lectura completa. No transferirle páginas del libro.","referencias":PILOT["W4381888725"]["refs"]+"; "+PILOT["W3012288473"]["refs"]},
    {"codigo":"WITT_TITULO_SIN_ID_DOI","filas":"S0268_33/W4402326894; antecedente W4381888725","obras":"no resuelto por título","detalle":"Título exacto del libro Witt, pero la fila no aporta ID/DOI exacto; no se une al libro ni hereda su lectura dirigida o edición. Conservar como ambigüedad verificable separada.","referencias":PILOT["W4381888725"]["refs"]},
    {"codigo":"FALES_SIN_LECTURA","filas":"OpenAlex_p1/W2013175759; Crossref_p1/10.1177/004839317700700202","obras":"1","detalle":"ID/DOI exactos enlazan ambas procedencias con el piloto, pero los registros dejan contenido/resumen no leído; no asignar mecanismo o RQ.","referencias":PILOT["W2013175759"]["refs"]},
    {"codigo":"ASUQUO_PROVEEDORES","filas":"OpenAlex_p1/W2804814898; Crossref_p1/10.25046/aj030235","obras":"1","detalle":"Dos filas con DOI exacto son una obra; conservar la procedencia de cada proveedor.","referencias":PILOT["W2804814898"]["refs"]},
    {"codigo":"S0268_TITULO_VARIANTE_WITT","filas":"S0268_33/W4381888725","obras":"1","detalle":"OpenAlex da el título largo y Crossref registra Social Goodness; DOI exacto conserva identidad, pero la variante de título permanece en el registro S-0268.","referencias":f"{REPO}registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/README.md"},
]

write_csv(CROSSWALK_PATH, crosswalk, list(crosswalk[0]))
write_csv(AMBIGUITIES_PATH, ambiguities, list(ambiguities[0]))
S0268_OVERLAY_PATH.write_text(json.dumps(new_overlay, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
write_csv(REST_PATH, rest, rest_fields)

summary = {
    "alcance": "Cruce offline de las 300 filas ya recuperadas; 267 residuales y 33 S-0268, sin consultas ni nuevas lecturas.",
    "filas": {"total": 300, "residuales": 267, "S0268": 33, "con_cruce_piloto_exacto": 13, "residuales_con_cruce_exacto": 12, "S0268_con_cruce_exacto": 1, "sin_cruce_exactamente_identificable": 287, "titulo_exacto_sin_id_doi_ambiguo": 1},
    "obras_piloto_distintas": 10,
    "obras_en_residuales": 9,
    "obras_en_S0268": 1,
    "niveles_lectura_filas": dict(sorted(levels.items())),
    "lectura_completa_piloto": {"filas": 5, "obras": 4},
    "lectura_dirigida_o_parcial": {"filas": 5, "obras": 4},
    "semilla_por_duplicado_explicito": {"filas": 1, "obras": 1},
    "solo_titulo_o_metadatos_sin_lectura": {"filas": 3, "obras": 2},
    "residuales_sin_cruce_piloto": 252,
    "seguimientos_preexistentes": 3,
    "residuales_disposicion": dict(sorted(Counter(r["disposicion_E08"] for r in rest).items())),
    "S0268_decisiones": dict(sorted(Counter(r["decision_s0268"] for r in s0268_rows).items())),
    "exportaciones_E05_sha256": dict(sorted(raw_hashes.items())),
    "ambiguedades_separadas": len(ambiguities),
    "E05_preservado": True,
    "E06_ratificado": False,
    "limites": ["Las coincidencias exactas identifican registros/obras; no autorizan decisión de inclusión/exclusión E-08.", "Lectura dirigida/parcial o versión de autor no se declara lectura completa de la edición editorial.", "Sin coincidencia exacta no significa ausencia en el corpus del piloto; este cruce no usa similitud difusa ni nuevas consultas."],
}
SUMMARY_PATH.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2))
