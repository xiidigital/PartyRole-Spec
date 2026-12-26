#!/usr/bin/env python3
"""Verifica la retención P/P de SRC-S-0234 sin formalizar una decisión."""
from __future__ import annotations

import copy
import hashlib
import json
import re

import construir


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def doi_norm(value: str) -> str:
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value.strip(), flags=re.I).lower()


def verify_payload(pilot: bytes, sources: bytes, bib: bytes,
                   decisions=None, pilot_delta=None, source_delta=None,
                   public_pdf_present=None) -> None:
    bp, bs, bb, cp, cs, cb, real_pd, real_sd = construir.base_and_candidate()
    decisions = decisions if decisions is not None else construir.read_delta("decisiones.csv")
    pilot_delta = pilot_delta if pilot_delta is not None else real_pd
    source_delta = source_delta if source_delta is not None else real_sd
    if public_pdf_present is None:
        public_pdf_present = (construir.ROOT / construir.PUBLIC_PDF).exists()

    require(len(decisions) == 1 and decisions[0]["identidad_historica"] == construir.KEY, "decisión histórica omitida, duplicada o sustituida")
    d = decisions[0]
    require(d["openalex_id"] == construir.OPENALEX_ID and doi_norm(d["doi"]) == doi_norm(construir.DOI), "identidad/DOI discordante")
    require(d["decision_etapa1"] == "P" and d["decision_etapa2"] == "P", "la decisión debe permanecer P/P")
    require(all(d[k] for k in ("titulo", "version_y_acceso", "localizadores", "evidencia_y_alcance", "limite", "referencia")), "procedencia o fundamento incompleto")
    require("no se formaliza e2" in d["limite"].lower(), "falta el límite que mantiene P/P")

    require(pilot_delta == [] and real_pd == [], "piloto debe quedar sin delta de selección")
    require(source_delta == real_sd and len(source_delta) == 1 and source_delta[0]["id"] == construir.SOURCE_ID, "delta bibliográfico no contiene SRC-0285 exacto")
    require(doi_norm(source_delta[0]["doi"]) == doi_norm(construir.DOI) and source_delta[0]["status"] == "Candidata dirigida", "DOI/estado bibliográfico incorrecto")
    require("CC BY-NC 4.0" in source_delta[0]["access_level"] and "no redistribuida" in source_delta[0]["access_level"], "licencia o restricción de copia incorrecta")
    require("no url de recuperación" in source_delta[0]["notes"].lower() and "cotejo página a página" in source_delta[0]["notes"].lower(), "falta el límite de procedencia")

    _, base_pilot_rows = construir.rows(bp, construir.PILOT)
    _, base_source_rows = construir.rows(bs, construir.SOURCES)
    _, pilot_rows = construir.rows(pilot, construir.PILOT)
    _, source_rows = construir.rows(sources, construir.SOURCES)
    require(len({r["id"] for r in base_pilot_rows}) == len(base_pilot_rows) and construir.KEY not in {r["id"] for r in base_pilot_rows}, "base piloto duplicada o identidad ya resuelta")
    require(construir.SOURCE_ID not in {r["id"] for r in base_source_rows}, "SRC-0285 ya existe en base")
    require(not any(doi_norm(r["doi"]) == doi_norm(construir.DOI) for r in base_source_rows if r["doi"]), "DOI ya presente en catálogo")
    saldo = construir.rows((construir.ROOT / construir.SALDO).read_bytes(), construir.SALDO)[1]
    match = [r for r in saldo if r["identidad"] == construir.KEY]
    require(len(match) == 1 and match[0]["categoria_documental"] == "MATRIZ" and match[0]["estado_cientifico_en_main"] == "SIN_FILA_DEFINITIVA" and match[0]["decision_origen_inventario"] == "P", "estado histórico de origen discordante")

    raw_bytes = (construir.ROOT / construir.RAW).read_bytes()
    require(hashlib.sha256(raw_bytes).hexdigest() == construir.RAW_SHA256, "raw DOI-LIST-03 cambió")
    records = json.loads(raw_bytes).get("results", [])
    raw = [r for r in records if r.get("id", "").endswith("/" + construir.OPENALEX_ID)]
    require(len(raw) == 1 and doi_norm(raw[0].get("doi", "")) == doi_norm(construir.DOI) and raw[0].get("title") == d["titulo"], "raw no confirma ID/DOI/título exacto")

    require(pilot_rows == base_pilot_rows and pilot == bp, "piloto cambió o perdió correspondencia exacta con base")
    require(source_rows == base_source_rows + source_delta and sources.startswith(bs), "catálogo perdió prefijo o delta exacto")
    require(bib.startswith(bb) and bib == construir.base_and_candidate()[5], "referencias.bib perdió prefijo o delta exacto")
    bib_keys = re.findall(rb"@\w+\s*\{\s*([^,\s]+)", bib)
    base_bib_keys = set(re.findall(rb"@\w+\s*\{\s*([^,\s]+)", bb))
    require(len(bib_keys) == len(set(bib_keys)) and set(bib_keys) - base_bib_keys == {b"SRC0285"}, "clave BibTeX duplicada o falta")
    require(len(pilot_rows) == 727 and len(source_rows) == 296 and sum(r["etapa2"] == "I" for r in pilot_rows) == 197 and sum(r["etapa2"] == "E2" for r in pilot_rows) == 17, "conteo candidato incorrecto")
    require(not public_pdf_present, "PDF CC BY-NC no debe estar en la punta del PR")

    manifest = json.loads((construir.PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    require(manifest == construir.manifest(), "manifest no corresponde a los artefactos")
    expected_sums = "".join(f"{construir.sha((construir.ROOT / p).read_bytes())}  {p}\n" for p in sorted(construir.TRACKED_CHECKS) if (construir.ROOT / p).exists())
    require((construir.PACKAGE / "SHA256SUMS").read_text(encoding="utf-8") == expected_sums, "SHA256SUMS no coincide")


def expect_fail(label, fn) -> None:
    try:
        fn()
    except (ValueError, KeyError):
        return
    raise AssertionError(f"control negativo no rechazó: {label}")


def main() -> None:
    bp, bs, bb, cp, cs, cb, pd, sd = construir.base_and_candidate()
    decision = construir.read_delta("decisiones.csv")
    verify_payload((construir.ROOT / construir.PILOT).read_bytes(), (construir.ROOT / construir.SOURCES).read_bytes(), (construir.ROOT / construir.BIB).read_bytes())
    bad_decision = copy.deepcopy(decision)
    bad_decision[0]["identidad_historica"] = "SRC-S-0235"
    bad_promotion = copy.deepcopy(decision)
    bad_promotion[0]["decision_etapa2"] = "E2"
    bad_source_state = copy.deepcopy(sd)
    bad_source_state[0]["status"] = "Excluida etapa 2 (E2)"
    e2_pilot = [{
        "fecha": "2026-12-26", "responsable": "César Benjamín", "id": construir.KEY,
        "etapa1": "P", "motivo": "control negativo", "etapa2": "E2", "pendiente": "",
        "duplicado_de": "", "motivo_etapa2": "control negativo"
    }]
    negatives = [
        ("decisión omitida", lambda: verify_payload(cp, cs, cb, [])),
        ("identidad sustituida", lambda: verify_payload(cp, cs, cb, bad_decision)),
        ("promoción E2", lambda: verify_payload(cp, cs, cb, bad_promotion)),
        ("fila de piloto E2", lambda: verify_payload(cp, cs, cb, decision, e2_pilot, sd)),
        ("fuente duplicada", lambda: verify_payload(cp, bs + construir.encode(sd + sd, construir.SOURCE_FIELDS), cb, decision, pd, sd + sd)),
        ("DOI de fuente discordante", lambda: verify_payload(cp, cs, cb, decision, pd, [{**sd[0], "doi": "10.0000/not-font"}])),
        ("bibliografía omitida", lambda: verify_payload(cp, cs, bb, decision, pd, sd)),
        ("prefijo histórico alterado", lambda: verify_payload(bytes([bp[0] ^ 1]) + bp[1:], cs, cb, decision, pd, sd)),
        ("PDF público en la punta", lambda: verify_payload(cp, cs, cb, decision, pd, sd, True)),
        ("estado bibliográfico E2", lambda: verify_payload(cp, cs, cb, decision, pd, bad_source_state)),
    ]
    for label, check in negatives:
        expect_fail(label, check)
    print(f"OK: identidad, DOI, P/P, prefijos, licencia, sin PDF público, manifest y hashes; {len(negatives)} controles negativos.")


if __name__ == "__main__":
    main()
