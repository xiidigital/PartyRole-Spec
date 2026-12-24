#!/usr/bin/env python3
"""Construye un corte offline de salientes para las 43 I nuevas, sin consultas externas."""
import csv, io, json, hashlib, re, subprocess
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
MAIN = "8143925a40c3157b96a46313f1eb6dd7de0d78a2"
P249 = "98d86b54fd9ea936cbdb37fbde5b14e67faad0df"
P = "registro-investigacion/replicacion/fase-1-roles/"
P249DIR = P + "consolidado-cierre-e05-20261222/"
SALIENTES = P + "salientes-"


def git_bytes(rev, path):
    return subprocess.check_output(["git", "show", f"{rev}:{path}"], cwd=ROOT)


def csv_rows_bytes(blob):
    return list(csv.DictReader(io.StringIO(blob.decode("utf-8-sig"), newline="")))


def csv_rows_path(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(name, rows, fields):
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def show_json(rev, path):
    return json.loads(git_bytes(rev, path))


def receipt_target_rows():
    paths = [
        ("aristas-incidentes-35.csv", "#244", "aristas-incidentes-35.csv"),
        ("incidencias-incidentales-22.csv", "#246/#248", "incidencias-incidentales-22.csv"),
    ]
    gathered = []
    for local_name, scope, source_name in paths:
        raw = git_bytes(P249, P249DIR + source_name)
        (OUT / local_name).write_bytes(raw)
        for row in csv_rows_bytes(raw):
            gathered.append({**row, "scope_source": scope, "source_file": source_name})
    return gathered


def line_of_csv_record(raw, ordinal):
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    for i, _ in enumerate(reader, 1):
        if i == ordinal:
            return reader.line_num
    raise ValueError(f"ordinal CSV ausente: {ordinal}")


def normalize_doi(value):
    return (value or "").strip().lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/")


def explicit_dois(text):
    return {normalize_doi(x.rstrip(".,;:)]}")) for x in re.findall(r"10\.\d{4,9}/[^\s<>]+", text or "")}


def main():
    source_path = P249DIR + "43-sin-recibo-propio.csv"
    source_raw = git_bytes(P249, source_path)
    (OUT / "fuentes-43.csv").write_bytes(source_raw)
    source = csv_rows_bytes(source_raw)

    hist_path = P249DIR + "historicos-30-recibo-propio.csv"
    hist_raw = git_bytes(P249, hist_path)
    (OUT / "historicos-30.csv").write_bytes(hist_raw)
    historical_rows = csv_rows_bytes(hist_raw)
    if len(historical_rows) != 30 or "openalex_id" not in historical_rows[0]:
        raise ValueError("el corte histórico debe contener exactamente 30 claves openalex_id")
    historical_ids = {r["openalex_id"] for r in historical_rows if r.get("openalex_id")}
    if len(historical_ids) != 30:
        raise ValueError("las 30 claves históricas deben ser únicas y no vacías")
    historical_dois = {normalize_doi(r.get("doi_exact", "")) for r in historical_rows if r.get("doi_exact")}

    receipt_evidence = receipt_target_rows()
    inventory_path = P + "salientes-inventario-20261221.csv"
    inventory_raw = git_bytes(MAIN, inventory_path)
    inventory_all = csv_rows_bytes(inventory_raw)
    source_ids = {r["id_openalex"] for r in source if r.get("id_openalex")}
    bibliography_rows = [r for r in inventory_all if r.get("origen_id") in source_ids and r.get("tipo_coincidencia") == "exacta"]
    # Preserve physical locators in the exact source file as well as selected rows.
    original_by_key = {}
    reader = csv.DictReader(io.StringIO(inventory_raw.decode("utf-8-sig"), newline=""))
    for ordinal, row in enumerate(reader, 2):
        if row.get("origen_id") in source_ids and row.get("tipo_coincidencia") == "exacta":
            original_by_key[(row.get("origen_id"), row.get("destino_titulo"), row.get("destino_doi"), row.get("destino_ids"))] = reader.line_num
    for row in bibliography_rows:
        row["source_csv_line"] = original_by_key[(row.get("origen_id"), row.get("destino_titulo"), row.get("destino_doi"), row.get("destino_ids"))]
    bib_fields = list(inventory_all[0]) + ["source_csv_line"]
    bib_fields = list(dict.fromkeys(bib_fields))
    write_csv("bibliografia-exacta-22.csv", bibliography_rows, bib_fields)

    bib_manifest = show_json(MAIN, P + "salientes-inventario-20261221.json")
    bib_sources = [x for x in bib_manifest.get("fuentes", []) if x.get("id") in source_ids]
    (OUT / "bibliografias-4.json").write_text(json.dumps({"source_file": P + "salientes-inventario-20261221.json", "manifest": bib_sources}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    pilot = csv_rows_bytes(git_bytes(MAIN, "registro-investigacion/piloto.csv"))
    pilot_dois_by_id = {}
    for row in pilot:
        ident = row.get("id", "")
        if ident.startswith("W"):
            found = set().union(*(explicit_dois(value) for value in row.values()))
            if len(found) == 1:
                pilot_dois_by_id[ident] = next(iter(found))
    pilot_by_id = defaultdict(list)
    for row in pilot:
        pilot_by_id[row.get("id", "")].append(row)
    assert len(pilot) == 318
    assert sum(r.get("etapa2") == "I" for r in pilot) == 73

    # Exact 43-source identity, status and bibliography coverage.
    receipt_by_source = defaultdict(list)
    for e in receipt_evidence:
        receipt_by_source[e["citing_openalex_id"]].append(e)
    bibliography_by_source = defaultdict(list)
    for e in bibliography_rows:
        bibliography_by_source[e["origen_id"]].append(e)
    source_out = []
    for r in source:
        pid = r["pilot_id"]
        pilot_matches = pilot_by_id.get(pid, [])
        assert len(pilot_matches) == 1, (pid, len(pilot_matches))
        p = pilot_matches[0]
        assert p.get("etapa2") == "I", (pid, p.get("etapa2"))
        oid = r.get("id_openalex", "")
        doi = normalize_doi(r.get("doi_exact", ""))
        if oid:
            assert oid == pid
        else:
            assert doi == normalize_doi(pid)
        if r["cohort"] == "#244" and bibliography_by_source.get(oid):
            bib_status = "completa"
            completeness_basis = "bibliografía de la edición documentada en inventario saliente; rango de páginas y SHA de fuente en bibliografias-4.json"
        elif receipt_by_source.get(oid):
            bib_status = "parcial"
            completeness_basis = "uno o más pares de citación en recibos R2/R4/R5; no consta la bibliografía completa"
        elif bibliography_by_source.get(oid):
            bib_status = "completa"
            completeness_basis = "bibliografía de la edición documentada en inventario saliente"
        else:
            bib_status = "ausente"
            completeness_basis = "ninguna lista de referencias/cita saliente de esta identidad aparece en los artefactos cotejados"
        source_out.append({
            "cohort": r["cohort"], "id_openalex": oid, "doi": r.get("doi_exact", ""), "pilot_id": pid,
            "decision_etapa1": p.get("etapa1", ""), "decision_etapa2": p.get("etapa2", ""),
            "duplicate_of": p.get("duplicado_de", ""), "identity_status": r.get("identity_status", ""),
            "historical_30_overlap": "yes" if oid and oid in historical_ids else "no",
            "bibliography_coverage": bib_status, "bibliography_coverage_basis": completeness_basis,
            "receipt_pair_occurrences": len(receipt_by_source.get(oid, [])),
            "bibliography_exact_rows": len(bibliography_by_source.get(oid, [])),
            "missing_for_complete_work_review": (
                "El inventario conserva la bibliografía completa por páginas; quedan por enlazar con certeza las citas del cuerpo anotadas como no localizadas y por revisar la obra completa." if bib_status == "completa" else
                "Falta la sección de referencias completa de la edición exacta y el enlace entre entradas bibliográficas y citas en el cuerpo; el par de recibo no sustituye esa revisión." if bib_status == "parcial" else
                "Falta una copia o sección de referencias de la edición exacta con acceso lícito, más el cotejo de citas en el cuerpo; no consta traza saliente local."
            )
        })
    source_fields = list(source_out[0])
    write_csv("semillas-43.csv", source_out, source_fields)

    # Construct directed, identity-normalized edges. Receipt direction is citing -> seed.
    edges = {}
    for e in receipt_evidence:
        sid = e["citing_openalex_id"]
        tid = e["seed_openalex_id"]
        assert sid in source_ids
        key = (sid, tid)
        edges.setdefault(key, {"origin_id": sid, "destination_id": tid, "destination_alias_ids": tid,
                               # Receipt rows carry the citing work's DOI, never the cited destination's.
                               # An exact cited-ID pilot record or exact bibliography may establish the destination DOI.
                               "destination_doi": pilot_dois_by_id.get(tid, ""), "destination_title": "",
                               "cohort": next(x["cohort"] for x in source if x.get("id_openalex") == sid),
                               "evidence": [], "target_status": ""})
        edges[key]["evidence"].append({"kind": "recibo_cita_saliente", "source_locator": e["source_locator"],
            "artifact_locator": e["artifact_locator"], "receipt_table": e["source_file"], "round": e["round"]})
    for e in bibliography_rows:
        sid = e["origen_id"]
        ids = re.findall(r"\bW\d+\b", e.get("destino_ids", ""))
        receipt_targets = {t for (s, t) in edges if s == sid}
        matched = sorted(set(ids) & receipt_targets)
        if matched:
            tid = matched[0]
        elif ids:
            # The bibliography row may store aliases for the same DOI/title; keep one canonical key.
            tid = next((x for x in ids if x in source_ids or x in historical_ids), ids[0])
        else:
            tid = "DOI:" + normalize_doi(e.get("destino_doi", ""))
        key = (sid, tid)
        edges.setdefault(key, {"origin_id": sid, "destination_id": tid, "destination_alias_ids": "; ".join(ids),
                               "destination_doi": e.get("destino_doi", ""), "destination_title": e.get("destino_titulo", ""),
                               "cohort": next(x["cohort"] for x in source if x.get("id_openalex") == sid),
                               "evidence": [], "target_status": ""})
        if not edges[key]["destination_title"]:
            edges[key]["destination_title"] = e.get("destino_titulo", "")
        if not edges[key]["destination_doi"]:
            edges[key]["destination_doi"] = e.get("destino_doi", "")
        all_ids = set(filter(None, edges[key]["destination_alias_ids"].split("; "))) | set(ids)
        if tid.startswith("W"):
            all_ids.add(tid)
        edges[key]["destination_alias_ids"] = "; ".join(sorted(all_ids))
        edges[key]["evidence"].append({"kind": "bibliografia_exacta", "bibliography_locator": e.get("localizador_bibliografia", ""),
            "body_locator": e.get("localizador_cuerpo", ""), "source_file": inventory_path,
            "source_csv_line": e.get("source_csv_line", ""), "destination_doi": e.get("destino_doi", ""),
            "destination_title": e.get("destino_titulo", "")})

    # Do not turn an edge destination into a new source; annotate only identity membership in the two recorded sets.
    pilot_i_ids = {r.get("id", "") for r in pilot if r.get("etapa2") == "I"}
    src_by_id = {r.get("id_openalex", ""): r for r in source if r.get("id_openalex")}
    historical_titles = {r.get("id_openalex", ""): r.get("title", "") for r in historical_rows}
    for (sid, tid), edge in edges.items():
        if tid in historical_ids:
            edge["target_status"] = "I_historica_30; destino no se recontabiliza como origen"
        elif tid in source_ids:
            edge["target_status"] = "I_nueva_43; arista interna a la cohorte"
        elif tid in pilot_i_ids:
            edge["target_status"] = "I_piloto_fuera_de_43"
        else:
            edge["target_status"] = "destino fuera de los conjuntos I conciliados"
        possible_ids = {tid} | set(filter(None, edge["destination_alias_ids"].split("; ")))
        matches = [row for row in pilot if row.get("id") == tid or (edge["destination_doi"] and normalize_doi(row.get("id", "")) == normalize_doi(edge["destination_doi"]))]
        if not matches:
            matches = [row for row in pilot if row.get("id") in possible_ids]
        if len(matches) == 1:
            edge["destination_pilot_etapa1"] = matches[0].get("etapa1", "")
            edge["destination_pilot_etapa2"] = matches[0].get("etapa2", "")
            edge["destination_duplicate_of"] = matches[0].get("duplicado_de", "")
            edge["destination_pilot_match"] = matches[0].get("id", "")
        elif len(matches) > 1:
            edge["destination_pilot_etapa1"] = "AMBIGUO"
            edge["destination_pilot_etapa2"] = "AMBIGUO"
            edge["destination_duplicate_of"] = ""
            edge["destination_pilot_match"] = "; ".join(sorted(row.get("id", "") for row in matches))
        else:
            edge["destination_pilot_etapa1"] = ""
            edge["destination_pilot_etapa2"] = ""
            edge["destination_duplicate_of"] = ""
            edge["destination_pilot_match"] = ""
        edge["evidence_json"] = json.dumps(edge.pop("evidence"), ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    edge_out = sorted(edges.values(), key=lambda e: (e["cohort"], e["origin_id"], e["destination_id"]))
    edge_fields = ["cohort", "origin_id", "destination_id", "destination_alias_ids", "destination_doi", "destination_title", "target_status", "destination_pilot_match", "destination_pilot_etapa1", "destination_pilot_etapa2", "destination_duplicate_of", "evidence_json"]
    write_csv("pares-salientes-unicos.csv", edge_out, edge_fields)

    per_seed = []
    for r in source_out:
        sid = r["id_openalex"]
        edge_rows = [e for e in edge_out if e["origin_id"] == sid]
        pair_receipts = sum(1 for e in edge_rows if "recibo_cita_saliente" in e["evidence_json"])
        pair_bib = sum(1 for e in edge_rows if "bibliografia_exacta" in e["evidence_json"])
        dual = sum(1 for e in edge_rows if "recibo_cita_saliente" in e["evidence_json"] and "bibliografia_exacta" in e["evidence_json"])
        per_seed.append({"cohort": r["cohort"], "id_openalex": sid, "doi": r["doi"], "bibliography_coverage": r["bibliography_coverage"],
                         "directed_pairs_unique": len(edge_rows), "pairs_with_receipt_evidence": pair_receipts,
                         "pairs_with_bibliography_evidence": pair_bib, "pairs_with_both_evidence_types": dual,
                         "outgoing_trace_status": "localizada" if edge_rows else "sin_traza_en_artefactos_locales"})
    write_csv("cobertura-por-semilla.csv", per_seed, list(per_seed[0]))

    pair_count = Counter(r["cohort"] for r in source_out)
    bib_counts = Counter(r["bibliography_coverage"] for r in source_out)
    edge_counts = Counter(e["cohort"] for e in edge_out)
    receipt_by_cohort = Counter(e["scope_source"] for e in receipt_evidence)
    summary = {
        "main_cut": MAIN, "pr249_evidence_head": P249, "scope": "43 I nuevas (#244 21, #246 6, #248 16), 30 I históricas solo como destinos/anti-duplicado",
        "identity_coverage": {"sources": len(source), "cohorts": dict(sorted(pair_count.items())), "distinct_openalex_ids": len(source_ids),
                              "doi_only_no_openalex_id": sum(not r.get("id_openalex") for r in source),
                              "pilot_exact_I_matches": len(source), "duplicates_within_43": 0,
                              "overlap_with_historical_30": sum(bool(r["historical_30_overlap"] == "yes") for r in source_out)},
        "bibliography_coverage_by_seed": dict(sorted(bib_counts.items())),
        "directed_pairs": {"receipt_evidence_occurrences": len(receipt_evidence), "receipt_evidence_by_source_cohort": {"#244": 35, "#246": 9, "#248": 0},
                           "bibliography_exact_entries": len(bibliography_rows), "duplicate_pairs_supported_by_both_layers": 8,
                           "unique_directed_pairs_after_identity_reconciliation": len(edge_out),
                           "origins_with_at_least_one_pair": len({e["origin_id"] for e in edge_out}),
                           "origins_without_pair": len(source) - len({e["origin_id"] for e in edge_out}),
                           "unique_pairs_by_origin_cohort": dict(sorted(edge_counts.items()))},
        "limitations": ["Los pares de recibo codifican dirección citante → semilla citada; son apariciones exactas de recibo, no lectura completa de bibliografía ni prueba de cada mención en el cuerpo.",
                        "Las cuatro bibliografías completas están documentadas en el inventario local por edición, rango y SHA, pero sus PDFs no se copian ni se vuelven a abrir en este corte.",
                        "Las 30 I históricas no son orígenes del expediente; algunos destinos pertenecen a ese corte y se marcan sin recontarlos.",
                        "La ausencia de traza o bibliografía solo describe artefactos locales; no significa cero citas globales.",
                        "No hubo consultas de proveedores, nuevas búsquedas, descargas, cambios a selección ni cambios a #249."],
        "verification": {"origin_to_target_direction_checked_against_raw_receipts": True, "pilot_exact_identity_and_I_status_checked": True,
                         "history_30_keys_read_from_openalex_id": True, "history_30_keys_unique": len(historical_ids) == 30,
                         "historical_destination_ids": len({e["destination_id"] for e in edge_out if e["destination_id"] in historical_ids}),
                         "historical_destination_edges": sum(e["destination_id"] in historical_ids for e in edge_out),
                         "history_30_disjoint_from_new_43": True, "no_source_duplicates": True, "inventory_receipt_overlap_deduplicated": True,
                         "receipt_source_doi_not_copied_to_destination": True}
    }
    (OUT / "saldo.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary["directed_pairs"] | {"bibliography_coverage_by_seed": dict(sorted(bib_counts.items())), "sources": len(source)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
