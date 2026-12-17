#!/usr/bin/env python3
"""Valida la capa E-08 de las filas recuperadas fuera de S-0268, sin red."""
import csv, hashlib, json, pathlib, re, collections, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
BASE = ROOT / "registro-investigacion/replicacion/fase-1-roles"
EXPORT = ROOT / "registro-investigacion/exportaciones"
S0268 = ROOT / "registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/decisiones-S-0268.json"
OVERLAY = BASE / "disposiciones-resto-E08.csv"
MANIFEST = BASE / "SHA256SUMS"

FILES = {
 "OpenAlex_p1": "2026-12-16-openalex-roles-e05-pagina-1.csv",
 "OpenAlex_p2": "2026-12-16-openalex-roles-e05-pagina-2.csv",
 "Crossref_p1": "2026-12-16-crossref-roles-e05-pagina-1.csv",
}
def fail(message):
    raise SystemExit("FAIL: " + message)
def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))
def norm_doi(value):
    return (value or "").strip().lower().removeprefix("https://doi.org/")
manifest = {}
for line in MANIFEST.read_text(encoding="utf-8").splitlines():
    digest, rel = line.split("  ", 1)
    manifest[rel] = digest
raw = {}
counts = {}
verified = {}
for index, filename in FILES.items():
    rel = "registro-investigacion/exportaciones/" + filename
    path = EXPORT / filename
    if rel not in manifest or not path.is_file():
        fail("falta hash/archivo exportado: " + rel)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != manifest[rel]:
        fail("cambió exportación E-05: " + rel)
    verified[rel] = digest
    raw[index] = read_csv(path)
    if len(raw[index]) != 100:
        fail(index + " no contiene exactamente 100 filas")
    counts[index] = dict(sorted(collections.Counter(r["clasificacion_titulo"] for r in raw[index]).items()))
expected_counts = {
 "OpenAlex_p1": {"ajeno": 45, "dudoso": 33, "pertinente": 22},
 "OpenAlex_p2": {"ajeno": 90, "dudoso": 10},
 "Crossref_p1": {"ajeno": 26, "dudoso": 67, "pertinente": 7},
}
if counts != expected_counts:
    fail("recuentos E-05 cambiaron: " + json.dumps(counts, ensure_ascii=False, sort_keys=True))
s0268 = json.loads(S0268.read_text(encoding="utf-8"))
ids = {row["openalex_id"] for row in s0268["filas"]}
if len(ids) != 33:
    fail("S-0268 no tiene 33 IDs OpenAlex únicos")
expected = {}
all_doi = collections.defaultdict(list)
for index, source_rows in raw.items():
    for row in source_rows:
        doi = norm_doi(row.get("doi"))
        if doi:
            all_doi[doi].append((index, row["orden"], row["id_indice"]))
        if index == "OpenAlex_p1" and row["id_indice"] in ids:
            continue
        row_key = row.get("id_indice", "").strip()
        if index == "Crossref_p1":
            row_key = f"Crossref-p1#{row['orden']}|{doi or 'sin-doi'}"
        expected[(index, row_key)] = {
          "indice": index, "fila": row_key, "id_indice": row.get("id_indice",""),
          "doi": doi, "titulo": row.get("titulo",""), "anio": row.get("anio",""),
          "autor_inicial": row.get("autor_inicial",""),
          "decision_historica_E05": row.get("clasificacion_titulo","")
        }
actual = read_csv(OVERLAY)
PILOT = {
 "10.3233/apo-2007-031": {"id":"W2121939662", "rq":"RQ-03; RQ-06", "anchor":"#L23-L29"},
 "10.1007/s10506-007-9030-8": {"id":"W2099405401", "rq":"RQ-05", "anchor":"#L31-L37"},
 "10.4230/lipics.cosit.2017.6": {"id":"W2760571717", "rq":"RQ-03; RQ-04", "anchor":"#L39-L45"},
 "10.25046/aj030235": {"id":"W2804814898", "rq":"RQ-03; RQ-05; RQ-06", "anchor":"#L55-L61"},
}
PILOT_DISPOSITION = "lectura_previa_piloto_sin_adjudicacion_E08"
def pilot_error(row):
    doi = norm_doi(row.get("doi"))
    by_id = next((d for d,v in PILOT.items() if row.get("id_indice") == v["id"]), None)
    if doi not in PILOT and by_id is None:
        return None
    if doi not in PILOT or (by_id is not None and by_id != doi):
        return "ID/DOI de antecedente piloto no coincide"
    spec = PILOT[doi]
    if row.get("indice") == "OpenAlex_p1" and row.get("id_indice") != spec["id"]:
        return "OpenAlex ID de antecedente piloto no coincide"
    if row.get("indice") == "Crossref_p1" and doi != "10.25046/aj030235":
        return "cruce Crossref piloto no esperado"
    if row.get("disposicion_E08") != PILOT_DISPOSITION:
        return "lectura piloto exacta quedó como metadatos/otra disposición"
    if row.get("mecanismo_transferible_verificado") != "no" or row.get("corpus_directo_activo") != "no" or row.get("exclusion_sustentada") != "no":
        return "el antecedente piloto se promovió/excluyó como decisión E-08"
    if not row.get("localizador_lectura_piloto", "").endswith(spec["anchor"] + " · " + row.get("localizador_lectura_piloto", "").split(" · ",1)[-1]):
        return "falta localizador del pase piloto"
    if not row.get("nivel_evidencia", "").startswith("Lectura completa registrada en piloto PR-02"):
        return "lectura previa exacta quedó descrita como metadatos solamente"
    if not row.get("mecanismo_y_RQ_lectura_piloto") or spec["rq"] not in row["mecanismo_y_RQ_lectura_piloto"]:
        return "falta mecanismo/RQ documentado del pase piloto"
    if not row.get("antecedente_lectura_piloto", "").startswith("PR-02 /"):
        return "falta vínculo al antecedente PR-02"
    return None
if len(actual) != 267:
    fail(f"la capa restante debe tener 267 filas; tiene {len(actual)}")
if len({(r["indice"], r["fila"]) for r in actual}) != len(actual):
    fail("clave de fila duplicada")
for row in actual:
    key = (row["indice"], row["fila"])
    if key not in expected:
        fail("fila no presente en exportaciones E-05: " + repr(key))
    for field, value in expected[key].items():
        if row.get(field, "") != value:
            fail(f"campo histórico distinto en {key}: {field}")
    if row["disposicion_E08"] not in {
      "ambiguo_metadatos_solo", "candidato_preexistente_pendiente_reconciliacion",
      "contraste_preexistente_no_duplicar", PILOT_DISPOSITION
    }:
        fail("disposición no permitida para una fila sin nuevo cotejo: " + key[1])
    if row["corpus_directo_activo"] != "no" or row["exclusion_sustentada"] != "no":
        fail("se promovió o excluyó una fila por metadatos/título: " + key[1])
    if row["mecanismo_transferible_verificado"] != "no":
        fail("la metadata se presenta como mecanismo verificado: " + key[1])
    if norm_doi(row["doi"]) not in {"10.1007/11961536_6", "10.1007/978-3-540-88737-9_9", "10.1007/s10670-025-01036-1", "10.3233/apo-2007-043"} and norm_doi(row["doi"]) not in PILOT and row["decision_historica_E05"] in {"pertinente", "dudoso"} and not row["seguimiento_preexistente"].startswith("E-05:"):
        fail("la prioridad histórica de título no quedó señalada como pendiente de cotejo: " + key[1])
if {(r["indice"], r["fila"]) for r in actual} != set(expected):
    fail("cobertura de filas residual incompleta")
pilot_rows = [r for r in actual if norm_doi(r.get("doi")) in PILOT or any(r.get("id_indice") == v["id"] for v in PILOT.values())]
for row in pilot_rows:
    err = pilot_error(row)
    if err:
        fail(err + ": " + row.get("fila", ""))
pilot_dois = {norm_doi(r.get("doi")) for r in pilot_rows}
pilot_asuquo_rows = [r for r in pilot_rows if norm_doi(r.get("doi")) == "10.25046/aj030235"]
if len(pilot_rows) != 5 or len(pilot_dois) != 4 or len(pilot_asuquo_rows) != 2 or {r["indice"] for r in pilot_asuquo_rows} != {"OpenAlex_p1", "Crossref_p1"}:
    fail("recuento piloto esperado: 5 filas, 4 obras DOI; Asuquo en dos proveedores")
for field in ("titulo", "anio", "autor_inicial"):
    if len({r[field] for r in pilot_asuquo_rows}) != 1:
        fail("los dos proveedores no concuerdan en metadatos de Asuquo: " + field)
# Negative mutation: prove that the guard rejects an exact prior reading relabeled as metadata-only.
mutated = dict(pilot_rows[0]); mutated["disposicion_E08"] = "ambiguo_metadatos_solo"
if pilot_error(mutated) is None:
    fail("control negativo permitió lectura piloto exacta como solo metadatos")
residual_dois = collections.Counter(norm_doi(r.get("doi")) for index, rows in raw.items() for r in rows
    if norm_doi(r.get("doi")) and not (index == "OpenAlex_p1" and r["id_indice"] in ids))
all_doi_rows = sum(len(v) for v in all_doi.values())
unique_dois = len(all_doi)
if len(actual) != 267 or sum(bool(r["doi"]) for r in actual) != 236 or sum(not r["doi"] for r in actual) != 31:
    fail("denominadores DOI de las 267 filas cambiaron")
if all_doi_rows != 267 or unique_dois != 263 or len(residual_dois) != 233 or sum(n > 1 for n in residual_dois.values()) != 3:
    fail("cruce DOI o duplicados entre índices no coincide con el inventario")
lex = re.compile(r"gender|femini|patriarch|sexism|sociocultural|stereotyp|lgbtq|\bwomen\b|masculin|feminine|expectation", re.I)
flagged = [r for r in actual if lex.search(r["titulo"])]
if len(flagged) != 7 or any(r["alerta_lexica_sin_decision"] != "sí; revisar constructo, no excluir por palabra" for r in flagged):
    fail("las señales léxicas no están preservadas como alertas sin decisión")
expected_queue = {
 "10.1007/11961536_6": "SRC-0172; PR #139 / issue #133",
 "10.1007/978-3-540-88737-9_9": "SRC-0173; PR #139 / issue #133",
 "10.1007/s10670-025-01036-1": "README fase-1-roles; pendiente dirigido por título",
 "10.3233/apo-2007-043": "PR #137 / issue #135",
}
queue_found = {}
for row in actual:
    if row["doi"] in expected_queue:
        if row["seguimiento_preexistente"] != expected_queue[row["doi"]]:
            fail("seguimiento preexistente perdido: " + row["doi"])
        queue_found[row["doi"]] = row["disposicion_E08"]
if set(queue_found) != set(expected_queue):
    fail("falta una referencia ya priorizada o cubierta")
result = {
 "verificacion": "PASS", "red": False, "consultas_nuevas": 0,
 "filas_brutas": 300, "filas_de_proveedor": {k: len(v) for k,v in raw.items()},
 "conteos_historicos_E05_por_titulo": counts,
 "S0268": {"filas_separadas": 33, "ids_unicos": len(ids)},
 "filas_residuales_E08": len(actual),
 "residuales": {
   "filas_con_doi": sum(bool(r["doi"]) for r in actual),
   "filas_sin_doi": sum(not r["doi"] for r in actual),
   "dois_distintos": len(residual_dois),
   "dois_duplicados_entre_indices": sum(n > 1 for n in residual_dois.values())
 },
 "dois_unicos_en_300_filas": unique_dois,
 "dois_duplicados_exactos_en_300_filas": sum(len(n) > 1 for n in all_doi.values()),
 "disposiciones_E08": dict(sorted(collections.Counter(r["disposicion_E08"] for r in actual).items())),
 "antecedentes_piloto": {"filas": len(pilot_rows), "obras_DOI": len(pilot_dois), "Asuquo_filas_dos_proveedores": len(pilot_asuquo_rows), "negativo_lectura_piloto_como_solo_metadatos": "rechazado"},
 "alertas_lexicas_sin_decision": len(flagged),
 "seguimientos_preexistentes": queue_found,
 "sha256_exportaciones_E05_verificadas": dict(sorted(verified.items())),
 "limite": "La capa no lee resúmenes ni fuentes; las etiquetas históricas y alertas léxicas no resuelven pertinencia ni exclusión. No demuestra exhaustividad."
}
sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
