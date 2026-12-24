#!/usr/bin/env python3
"""Verifica el overlay E-08 contra archivos E-05/S-0268 congelados; sin red."""
import csv, hashlib, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parents[3]
BASE = ROOT / "registro-investigacion/replicacion/fase-1-roles"
MANIFEST = BASE / "SHA256SUMS"
SOURCE = ROOT / "registro-investigacion/replicacion/S-0268-doi-dudosos-openalex-p1/decisiones-S-0268.json"
OVERLAY = BASE / "disposiciones-E08.json"
HASH_PATHS = [
    "registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv",
    "registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-2.csv",
    "registro-investigacion/exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv",
    "registro-investigacion/replicacion/fase-1-roles/openalex-metadatos.csv",
    "registro-investigacion/replicacion/fase-1-roles/openalex-metadatos-pagina-2.csv",
    "registro-investigacion/replicacion/fase-1-roles/crossref-metadatos.csv",
    "registro-investigacion/replicacion/fase-1-roles/decisiones.json",
]
EXPECTED = {
    "openalex_p1": {"pertinente": 22, "dudoso": 33, "ajeno": 45},
    "openalex_p2": {"pertinente": 0, "dudoso": 10, "ajeno": 90},
    "crossref_p1": {"pertinente": 7, "dudoso": 67, "ajeno": 26},
}
def fail(message):
    raise SystemExit("FAIL: " + message)
manifest = {}
for line in MANIFEST.read_text(encoding="utf-8").splitlines():
    sha, rel = line.split("  ", 1)
    manifest[rel] = sha
verified = {}
for rel in HASH_PATHS:
    target = ROOT / rel
    if rel not in manifest or not target.is_file():
        fail("missing original hash entry/file: " + rel)
    actual = hashlib.sha256(target.read_bytes()).hexdigest()
    if actual != manifest[rel]:
        fail("original E-05 hash changed: " + rel)
    verified[rel] = actual
def tally(rel):
    with (ROOT / rel).open(encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh))
    result = {k: 0 for k in ("pertinente", "dudoso", "ajeno")}
    for row in rows:
        label = (row.get("clasificacion_titulo") or "").strip().lower()
        if label in result:
            result[label] += 1
    return result
counts = {
    "openalex_p1": tally("registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv"),
    "openalex_p2": tally("registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-2.csv"),
    "crossref_p1": tally("registro-investigacion/exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv"),
}
if counts != EXPECTED:
    fail("historical E-05 counts differ: " + json.dumps(counts, sort_keys=True))
source = json.loads(SOURCE.read_text(encoding="utf-8"))
overlay = json.loads(OVERLAY.read_text(encoding="utf-8"))
if overlay.get("enmienda") != "E-08" or overlay.get("estado") != "propuesta pendiente de revisión; no cambia E-05 ni ratifica E-06":
    fail("E-08 state is not pending review")
historic = {row["openalex_id"]: row for row in source["filas"]}
rows = overlay["fuentes_s0268"]
ids = [row["openalex_id"] for row in rows]
if len(rows) != 33 or len(ids) != len(set(ids)) or set(ids) != set(historic):
    fail("overlay must contain the exact 33 S-0268 IDs once each")
for row in rows:
    old = historic[row["openalex_id"]]
    for key, value in old.items():
        if row.get(key) != value:
            fail("historical field differs: " + row["openalex_id"] + "/" + key)
dispositions = {}
for row in rows:
    label = row.get("e08", {}).get("disposition")
    if not label:
        fail("missing E-08 disposition: " + row["openalex_id"])
    dispositions[label] = dispositions.get(label, 0) + 1
by_id = {row["openalex_id"]: row for row in rows}
required = {
    "W4405824083": "excluido_directo",
    "W4405883415": "excluido_directo",
    "W7168253532": "comparador_formal_candidato",
    "W2148828907": "comparador_formal_candidato",
    "W7203450224": "solo_contexto",
}
for ident, want in required.items():
    if by_id[ident]["e08"]["disposition"] != want:
        fail("unexpected E-08 disposition for " + ident)
for row in rows:
    if row["e08"]["disposition"] in {"ambiguo_en_espera", "ambiguo_sin_doi", "solo_contexto"} and row["e08"].get("active_corpus"):
        fail("ambiguous/context item marked active: " + row["openalex_id"])
result = {
    "base_main": overlay["corte_main"],
    "verificacion": "PASS",
    "red": False,
    "nuevas_consultas": 0,
    "E05_historico_preservado": True,
    "conteos_E05": counts,
    "S0268": {"registros": len(rows), "campos_historicos_preservados": True},
    "E08": {"estado": "propuesta pendiente de revisión", "disposiciones": dict(sorted(dispositions.items()))},
    "sha256_originales_verificados": dict(sorted(verified.items())),
    "limite": "Verifica integridad, conteos y correspondencia; no lee fuentes, no estima exhaustividad ni sustituye una revisión temática."
}
sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
