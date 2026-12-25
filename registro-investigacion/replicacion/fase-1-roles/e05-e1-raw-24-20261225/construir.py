#!/usr/bin/env python3
"""Construye las 24 decisiones E1 desde el corte y raw versionados de main."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "2344b27ecc1fef6fa880806d3d183e95458b6aa2"
PILOT = "registro-investigacion/piloto.csv"
CATALOG = "02-bibliografia/fuentes.csv"
SALDO = "registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
ADJ = "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv"
PRIOR_EXCLUSIONS = "registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/revision-exclusiones.csv"
PRIOR_INCLUSIONS = "registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/revision-inclusiones.csv"
RAWROOT = "registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/responses/raw"
REJECTED = ["W4387007153", "W4387776124", "W7239510002", "W2303689427", "W2939138998"]
FIELDS = ["fecha", "responsable", "id", "etapa1", "motivo", "etapa2", "pendiente", "duplicado_de", "motivo_etapa2"]
EXPECTED_LOCATORS = {
    "W151657593": ("OPENALEX-ID-01.json", 95), "W2002016913": ("OPENALEX-ID-02.json", 44),
    "W2499237081": ("OPENALEX-ID-05.json", 59), "W2287459731": ("OPENALEX-ID-05.json", 70),
    "W2613814549": ("OPENALEX-ID-06.json", 25), "W2602600427": ("OPENALEX-ID-06.json", 46),
    "W2619004138": ("OPENALEX-ID-06.json", 54), "W3119877651": ("OPENALEX-ID-08.json", 51),
    "W4205490828": ("OPENALEX-ID-09.json", 34), "W4400353916": ("OPENALEX-ID-10.json", 31),
    "W4391249477": ("OPENALEX-ID-10.json", 44), "W4401908667": ("OPENALEX-ID-10.json", 61),
    "W4415687814": ("OPENALEX-ID-11.json", 16), "W4403977027": ("OPENALEX-ID-11.json", 71),
    "W7225015918": ("OPENALEX-ID-14.json", 52), "W2014440494": ("OPENALEX-ID-02.json", 99),
    "W2057143752": ("OPENALEX-ID-03.json", 4), "W4292494775": ("OPENALEX-ID-09.json", 24),
    "W4393441040": ("OPENALEX-ID-10.json", 32), "W4392538894": ("OPENALEX-ID-10.json", 92),
    "W4407139466": ("OPENALEX-ID-11.json", 70), "SRC-S-0897": ("DOI-LIST-02.json", 54),
    "SRC-S-0898": ("DOI-LIST-02.json", 57), "SRC-S-1055": ("OPENALEX-ID-11.json", 82),
}
EXPECTED_W = {identity: identity for identity in EXPECTED_LOCATORS if identity.startswith("W")}
EXPECTED_W.update({"SRC-S-0897": "W1974322510", "SRC-S-0898": "W2537218439", "SRC-S-1055": "W4406077121"})


def root() -> Path:
    return Path(__file__).resolve().parents[4]


def git_bytes(repo: Path, spec: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", spec])


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_csv_bytes(data: bytes) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8"), newline="")))


def doi_key(value: str) -> str:
    return value.strip().lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/")


def expected_rows(repo: Path, decisions_override: list[dict[str, str]] | None = None) -> tuple[list[dict[str, str]], dict[str, str]]:
    package = Path(__file__).resolve().parent
    decisions = decisions_override if decisions_override is not None else read_csv_bytes((package / "decisiones.csv").read_bytes())
    if len(decisions) != 24 or {r["id"] for r in decisions} != set(EXPECTED_LOCATORS):
        raise ValueError("decisiones.csv no contiene exactamente las 24 identidades ratificadas")
    saldo = {r["identidad"]: r for r in read_csv_bytes(git_bytes(repo, f"{BASE}:{SALDO}"))}
    adjudicacion = {r["identidad"]: r for r in read_csv_bytes(git_bytes(repo, f"{BASE}:{ADJ}"))}
    sources = read_csv_bytes(git_bytes(repo, f"{BASE}:{CATALOG}"))
    catalog_dois = {doi_key(r.get("doi", "")) for r in sources if r.get("doi")}
    pilot = read_csv_bytes(git_bytes(repo, f"{BASE}:{PILOT}"))
    pilot_ids = {r["id"] for r in pilot}
    prior_review_ids: set[str] = set()
    for path in (PRIOR_EXCLUSIONS, PRIOR_INCLUSIONS):
        prior_review_ids.update(r.get("grupo", "") for r in read_csv_bytes(git_bytes(repo, f"{BASE}:{path}")))
    if len(pilot) != 676 or len(pilot_ids) != len(pilot):
        raise ValueError("corte de piloto base distinto de 676 filas únicas")

    rows: list[dict[str, str]] = []
    raw_hashes: dict[str, str] = {}
    seen_dois: set[str] = set()
    for decision in decisions:
        identity, wid, doi = decision["id"], decision["openalex_id"], doi_key(decision["doi"])
        if identity in prior_review_ids:
            raise ValueError(f"identidad ya adjudicada en revisión de #247: {identity}")
        if decision["raw_file"] != EXPECTED_LOCATORS[identity][0] or int(decision["raw_index"]) != EXPECTED_LOCATORS[identity][1]:
            raise ValueError(f"localizador raw no coincide con la revisión ratificada: {identity}")
        if wid != EXPECTED_W[identity]:
            raise ValueError(f"identidad fuente/OpenAlex sustituida: {identity}")
        expected_review = "8077972035" if identity in {"SRC-S-0897", "SRC-S-0898", "SRC-S-1055"} else "8077959048"
        if not decision["review_ref"].endswith(expected_review):
            raise ValueError(f"revisión independiente incorrecta: {identity}")
        if identity in pilot_ids:
            raise ValueError(f"identidad ya presente en piloto base: {identity}")
        if doi in catalog_dois or doi in seen_dois:
            raise ValueError(f"DOI duplicado en catálogo o lote: {doi}")
        seen_dois.add(doi)
        inv = saldo.get(identity)
        if not inv or inv["categoria_documental"] != "MATRIZ" or inv["estado_cientifico_en_main"] != "SIN_FILA_DEFINITIVA" or inv["decision_origen_inventario"] not in {"P", "P_PENDIENTE"}:
            raise ValueError(f"identidad no es MATRIZ/P sin fila definitiva: {identity}")
        adjud = adjudicacion.get(identity)
        if not adjud or adjud["decision_actual"] != "P" or adjud["decision_propuesta"] != "P" or adjud["resumen_asignable_a_edicion"] != "si":
            raise ValueError(f"identidad no conserva estado P ni resumen asignable en adjudicación: {identity}")
        raw_path = f"{RAWROOT}/{decision['raw_file']}"
        raw_data = git_bytes(repo, f"{BASE}:{raw_path}")
        raw_hashes[raw_path] = sha(raw_data)
        raw = json.loads(raw_data)
        index = int(decision["raw_index"])
        result = raw["results"][index]
        result_id = result.get("id", "").rstrip("/").rsplit("/", 1)[-1]
        result_doi = doi_key(result.get("doi", ""))
        if result_id != wid or result_doi != doi:
            raise ValueError(f"ID/DOI no coinciden con raw en {identity}: {result_id}/{result_doi}")
        inv_index = result.get("abstract_inverted_index") or {}
        positions = sorted(p for ps in inv_index.values() for p in ps)
        if not positions or positions != list(range(max(positions) + 1)):
            raise ValueError(f"resumen exacto ausente o incompleto en {identity}")
        if decision["decision"] != "E1":
            raise ValueError(f"decisión no es E1 de etapa 1: {identity}")
        why = f"Etapa 1 E1: {decision['reason']} Evidencia: {raw_path} $.results[{index}].abstract_inverted_index; resumen asignable a la edición. Segunda revisión independiente: {decision['review_ref']}."
        rows.append({
            "fecha": "2026-12-25", "responsable": "César Benjamín", "id": identity,
            "etapa1": "E1", "motivo": why, "etapa2": "", "pendiente": "",
            "duplicado_de": "", "motivo_etapa2": "",
        })

    for identity in REJECTED:
        inv = saldo.get(identity)
        adjud = adjudicacion.get(identity)
        if not inv or inv["categoria_documental"] != "MATRIZ" or inv["decision_origen_inventario"] not in {"P", "P_PENDIENTE"}:
            raise ValueError(f"propuesta retirada dejó de estar pendiente en saldo: {identity}")
        if identity in pilot_ids or identity in {r["id"] for r in rows}:
            raise ValueError(f"propuesta retirada no puede formalizarse: {identity}")
        if not adjud or adjud["decision_actual"] != "P" or adjud["decision_propuesta"] != "P":
            raise ValueError(f"propuesta retirada no sigue P en adjudicación: {identity}")

    return rows, raw_hashes


def encode_rows(rows: list[dict[str, str]]) -> bytes:
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=FIELDS, lineterminator="\n")
    for row in rows:
        writer.writerow(row)
    return stream.getvalue().encode("utf-8")


def main() -> None:
    repo = root()
    package = Path(__file__).resolve().parent
    base = git_bytes(repo, f"{BASE}:{PILOT}")
    current = (repo / PILOT).read_bytes()
    rows, raw_hashes = expected_rows(repo)
    sources = git_bytes(repo, f"{BASE}:{CATALOG}")
    suffix = encode_rows(rows)
    if not base.endswith(b"\n"):
        raise ValueError("piloto base no termina en LF; se rehúsa a cambiar el prefijo")
    candidate = base + suffix
    if current not in (base, candidate):
        raise ValueError("piloto actual no es exactamente base o candidato previo; no se sobrescribe")
    (repo / PILOT).write_bytes(candidate)
    manifest = {
        "schema": "e05-e1-raw-24-v1",
        "base_commit": BASE,
        "base_tree": subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{BASE}^{{tree}}"]).decode().strip(),
        "base_pilot_rows": 676,
        "candidate_pilot_rows": 700,
        "new_stage1_e1": 24,
        "candidate_stage1_e1": 452,
        "stage2_i_preserved": 171,
        "candidate_definitive": 647,
        "cohort_denominator": 2346,
        "candidate_pending": 1699,
        "source_catalog_rows_preserved": 265,
        "identities": [r["id"] for r in read_csv_bytes((package / "decisiones.csv").read_bytes())],
        "rejected_to_p": REJECTED,
        "review_refs": ["https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077959048", "https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077972035"],
        "pilot_base_sha256": sha(base),
        "pilot_candidate_sha256": sha(candidate),
        "source_catalog_sha256": sha(sources),
        "raw_sha256": raw_hashes,
        "candidate_scope": "stage1 E1 only; no full-text claim, no source-catalog additions, no changes to the five independently retained P proposals",
    }
    (package / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Construido piloto: 676 filas base intactas + 24 E1 = {len(read_csv_bytes(candidate))} filas")


if __name__ == "__main__":
    main()
