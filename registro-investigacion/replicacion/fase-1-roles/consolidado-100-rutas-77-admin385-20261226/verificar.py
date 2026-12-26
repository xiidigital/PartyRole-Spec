#!/usr/bin/env python3
"""Verificación offline de la conciliación E-05 de 100 candidatos y 77 rutas."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

D = Path(__file__).resolve().parent
REPO = D.parents[3]
BASE = "registro-investigacion/replicacion/fase-1-roles/"

MAIN = {
    "pilot": "registro-investigacion/piloto.csv",
    "sources": "02-bibliografia/fuentes.csv",
    "admin56": BASE + "cierres-gestiones-acceso-56-20261226/gestiones.csv",
    "admin322": BASE + "saldo322-recepcion-limitada-20261225/cierres-administrativos-322.csv",
    "saldo1749": BASE + "saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv",
    "disposition1791": BASE + "disposicion-saldo-historico-1791-20261224/disposicion-1791.csv",
    "inventory1969": BASE + "campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv",
    "screen1467": BASE + "cribado-r6-local-20261222/cribado-1467.csv",
}

EXPECTED_BLOBS = {
    MAIN["pilot"]: "3b6ba2688c53725ca9cc070497a1b14cb50789a2",
    MAIN["sources"]: "0c7a03842efdeb5d1cc57ba39fa3816fd356780a",
    MAIN["admin56"]: "57a449d131e970ef9d67e88f31f7351a7aca1ff9",
    MAIN["admin322"]: "a7360fade2f44118db3924369e3879c449687bd4",
}

EXPECTED_NEW_403 = {
    "W4213097648", "W2015817201", "W3008357906", "W3043054429",
    "W2057800888", "W2076478804", "W2161284502",
}
EXPECTED_EXCLUDED_403 = {
    "W7124257987", "W2945721829", "W7124172599", "W7124152923",
    "W4391682072",
}
POSITIONS = {
    "W4213097648": (1341, 771, 843),
    "W2015817201": (806, 180, 200),
    "W3008357906": (1255, 682, 745),
    "W3043054429": (1275, 702, 767),
    "W2057800888": (843, 224, 248),
    "W2076478804": (855, 237, 262),
    "W2161284502": (925, 313, 345),
}
OWN_RAW_PATHS = {
    "W7167065144": BASE + "e05-relectura-0879-0799-0858-20261225/recibos-w340/responses/W7167065144/p001.json",
    "W4283322020": BASE + "recibos-propios-w428332-w441484-20261226/responses/W4283322020-p001.json",
    "W4414847913": BASE + "recibos-propios-w428332-w441484-20261226/responses/W4414847913-p001.json",
}
R7_MANIFEST_PATH = BASE + "adenda-recibos-r7-completa-20261224/manifiesto.json"
R7_RAW_PREFIX = BASE + "adenda-recibos-r7-completa-20261224/"
R7_MANIFEST_SHA256 = "52e2a6d9671de1284856ee3421c7dfaff601833fdf9a895158868cd3a74aab63"
R7_W251_TOTAL = 1440

HEADER_ALIASES = {
    "candidatos-100.csv": {
        "identidad_openalex": "id_openalex",
        "coincidencia_admin322": "admin322_match",
        "coincidencia_admin56": "admin56_match",
        "edicion_metadatos": "edicion_metadata",
    },
    "recibos-ruta-77.csv": {
        "identidad_openalex": "id_openalex",
        "estado_http": "http",
        "tipo_contenido": "content_type",
        "longitud_contenido_declarada": "content_length_header",
        "edicion_metadatos": "edicion_metadata",
    },
    "coincidencias-admin322.csv": {"identidad_openalex": "id_openalex"},
    "admin56-cruce.csv": {
        "decision_definitiva_actual": "decision_definitiva_main",
        "coincidencia_admin322_archivada": "interseccion_admin322_archivada",
        "coincide_cohorte_100": "match_candidatos_100",
        "id_comentario_evidencia": "evidencia_comment_id",
    },
    "403-rutas-nuevas.tsv": {
        "identidad_openalex": "id_openalex",
        "estado_http": "http",
        "colision_admin378": "admin378_collision",
        "coincidencia_piloto_exacta_actual": "current_pilot_exact_match",
        "registro_acceso_terminal_previo": "prior_terminal_access_record",
        "interpretacion": "interpretation",
    },
    "403-rutas-excluidas.tsv": {
        "identidad_openalex": "id_openalex",
        "estado_http": "http",
        "alcance_observado": "disposition",
        "evidencia": "evidence",
    },
    "lecturas-pdf-efimeras-10.csv": {
        "identidad_openalex": "id_openalex",
        "estado_http": "http",
        "tipo_contenido": "content_type",
    },
    "recibos-terminales-propios.csv": {
        "w_objetivo": "target_w",
        "identidad_o_alias_piloto": "pilot_identity_or_alias",
        "total_declarado": "declared_total",
        "resultados_recibidos": "rows_received",
        "estado_http": "http_status",
        "condicion_terminal": "terminal_condition",
        "hash_sha256_bruto": "raw_sha256",
        "hash_sha256_esperado": "expected_sha256",
        "verificacion_sha256": "raw_sha_matches_expected",
        "verificacion_conteo": "count_status",
        "verificado_por_json_versionado": "verified_by_local_raw",
    },
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit("FAIL: " + message)


def read_csv(path: Path, delimiter: str = ",") -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter=delimiter))
    aliases = HEADER_ALIASES.get(path.name, {})
    return [{aliases.get(k, k): v for k, v in row.items()} for row in rows]


def read_main(path: str) -> list[dict[str, str]]:
    raw = subprocess.check_output(["git", "show", "HEAD:" + path], cwd=REPO)
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def doi_key(value: str | None) -> str:
    value = (value or "").strip().lower()
    value = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value)
    return value


def doi_index_key(value: str | None) -> str:
    return re.sub(r"[^a-z0-9]", "", doi_key(value))


def id_doi_keys(row: dict[str, str], id_fields: tuple[str, ...], doi_fields: tuple[str, ...]) -> set[tuple[str, str]]:
    out: set[tuple[str, str]] = set()
    for field in id_fields:
        value = (row.get(field) or "").strip()
        if value:
            out.add(("id", value))
    for field in doi_fields:
        value = doi_key(row.get(field))
        if value:
            out.add(("doi", value))
    return out


def candidate_keys(row: dict[str, str]) -> set[tuple[str, str]]:
    return id_doi_keys(
        row,
        ("id_openalex", "identidad_saldo_archivada"),
        ("doi_literal",),
    )


def existing_keys(row: dict[str, str]) -> set[tuple[str, str]]:
    return id_doi_keys(row, ("identidad", "w", "w_fuente"), ("doi", "doi_literal"))


def check_sha_manifest() -> None:
    manifest = D / "SHA256SUMS"
    entries: dict[str, str] = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        expected, name = line.split(None, 1)
        name = name.lstrip("* ")
        path = (D / name).resolve()
        require(path.parent == D.resolve(), "ruta de checksum fuera del expediente")
        require(path.is_file(), "archivo ausente en SHA256SUMS")
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        require(actual == expected, "hash distinto en " + name)
        entries[name] = expected
    actual_names = {p.name for p in D.iterdir() if p.is_file() and p.name != "SHA256SUMS"}
    require(set(entries) == actual_names, "SHA256SUMS no cubre exactamente los archivos del expediente")


def main() -> None:
    check_sha_manifest()
    summary = json.loads((D / "resumen.json").read_text(encoding="utf-8"))

    for path, expected in EXPECTED_BLOBS.items():
        actual = subprocess.check_output(["git", "rev-parse", "HEAD:" + path], cwd=REPO, text=True).strip()
        require(actual == expected, "cambió el blob base: " + path)

    candidates = read_csv(D / "candidatos-100.csv")
    receipts = read_csv(D / "recibos-ruta-77.csv")
    matches322 = read_csv(D / "coincidencias-admin322.csv")
    matches56 = read_csv(D / "admin56-cruce.csv")
    ephemeral = read_csv(D / "lecturas-pdf-efimeras-10.csv")
    own = read_csv(D / "recibos-terminales-propios.csv")
    new403 = read_csv(D / "403-rutas-nuevas.tsv", "\t")
    excluded403 = read_csv(D / "403-rutas-excluidas.tsv", "\t")
    closures = read_csv(D / "cierres-admin-403-7.csv")

    candidate_ids = [r["id_openalex"] for r in candidates]
    require(len(candidates) == 100 and len(set(candidate_ids)) == 100, "cohorte de 100 identidades no única")
    require(Counter(r["bloque"] for r in candidates) == {"1": 50, "2": 50}, "bloques no son 50 + 50")
    doi_values = [doi_key(r.get("doi_literal")) for r in candidates if doi_key(r.get("doi_literal"))]
    require(len(doi_values) == 85 and len(set(doi_values)) == 85, "conteo DOI no concuerda")
    normalized_groups: dict[str, set[str]] = {}
    for candidate in candidates:
        literal = doi_key(candidate.get("doi_literal"))
        normalized = (candidate.get("doi_normalizado") or "").strip().lower()
        if literal:
            require(normalized == doi_index_key(literal), "DOI normalizado no concuerda con el literal de " + candidate["id_openalex"])
            normalized_groups.setdefault(normalized, set()).add(literal)
    require(all(len(literals) == 1 for literals in normalized_groups.values()), "dos DOI literales distintos colisionan al quitar puntuación")
    require(doi_key("10.1000/a-b") != doi_key("10.1000/ab") and doi_index_key("10.1000/a-b") == doi_index_key("10.1000/ab"), "prueba de colisión potencial del índice DOI no funciona")
    exact_probe = {"identidad_saldo_archivada": "", "doi_literal": "10.1000/a-b"}
    require(("doi", "10.1000/a-b") in candidate_keys(exact_probe) and ("doi", "10.1000/ab") not in candidate_keys(exact_probe), "la unión de identidad aplasta puntuación DOI")

    receipt_ids = [r["id_openalex"] for r in receipts]
    require(len(receipts) == 77 and len(set(receipt_ids)) == 77, "las 77 rutas no son únicas")
    require(set(receipt_ids) <= set(candidate_ids), "recibo fuera de la cohorte")
    require(len(set(candidate_ids) - set(receipt_ids)) == 23, "saldo de rutas sin recibo no es 23")
    status_counts = Counter(r["http"] for r in receipts)
    require(status_counts == {"200": 29, "202": 21, "403": 12, "429": 2, "503": 9, "TRANSPORTE_SIN_HTTP": 4}, "estados de ruta cambiaron")
    for row in receipts:
        for field, value in row.items():
            if field and "url" in field.lower() and value:
                require("?" not in value and "x-amz-" not in value.lower() and "token=" not in value.lower(), "URL sin sanear")

    admin322 = read_main(MAIN["admin322"])
    admin56 = read_main(MAIN["admin56"])
    pilot = read_main(MAIN["pilot"])
    sources = read_main(MAIN["sources"])
    require(len(admin322) == 322 and len(admin56) == 56, "tamaño del ledger administrativo base cambió")
    matched322 = {c["id_openalex"] for c in candidates if any(candidate_keys(c) & existing_keys(a) for a in admin322)}
    matched56 = {c["id_openalex"] for c in candidates if any(candidate_keys(c) & existing_keys(a) for a in admin56)}
    require(len(matches322) == 7 and matched322 == {r["id_openalex"] for r in matches322}, "cruce ADMIN322 no reproduce siete IDs")
    require(len(matches56) == 56 and not matched56 and all(r["match_candidatos_100"] == "NO" for r in matches56), "ADMIN56 colisiona con la cohorte")

    pilot_by_id = {r["id"]: r for r in pilot}
    source_ids_by_doi: dict[str, set[str]] = {}
    for row in sources:
        key = doi_key(row.get("doi"))
        if key:
            source_ids_by_doi.setdefault(key, set()).add(row["id"])
    current_matches: dict[str, set[str]] = {}
    for candidate in candidates:
        ids = {value for value in (candidate.get("id_openalex"), candidate.get("identidad_saldo_archivada")) if value and value in pilot_by_id}
        for source_id in source_ids_by_doi.get(doi_key(candidate.get("doi_literal")), set()):
            if source_id in pilot_by_id:
                ids.add(source_id)
        if ids:
            current_matches[candidate["id_openalex"]] = {pilot_by_id[i]["etapa1"] for i in ids}
    require(current_matches == {"W4407139466": {"E1"}}, "estado definitivo actual de la cohorte cambió")
    require(len(set(candidate_ids) - set(current_matches)) == 99, "saldo de 99 candidatas no definitivas cambió")
    matches322_ids = {r["id_openalex"] for r in matches322}
    for candidate in candidates:
        identity = candidate["id_openalex"]
        expected_disposition = (
            "COINCIDE_ADMIN322_EXISTENTE_SIN_NUEVO_CIERRE"
            if identity in matches322_ids
            else "RETIRAR_DE_PROPUESTA_POR_E1_VIGENTE"
            if identity in current_matches
            else "SIN_COINCIDENCIA_ADMIN378_NI_ESTADO_I_E1_E2_D_EXACTO"
        )
        require(candidate["disposicion_administrativa_actual"] == expected_disposition, "disposición de cohorte contradice ADMIN378 o el piloto para " + identity)

    all403 = {r["id_openalex"] for r in receipts if r["http"] == "403"}
    new_ids = {r["id_openalex"] for r in new403}
    excluded_ids = {r["id_openalex"] for r in excluded403}
    require(new_ids == EXPECTED_NEW_403 and excluded_ids == EXPECTED_EXCLUDED_403, "partición de las 12 observaciones 403 cambió")
    require(all403 == new_ids | excluded_ids and not new_ids & excluded_ids, "las 12 observaciones 403 no concilian")
    route_by_id = {r["id_openalex"]: r for r in receipts}
    for row in new403 + excluded403:
        route = route_by_id[row["id_openalex"]]
        for field in ("doi_literal", "http", "fecha_hora_cdmx", "url_solicitada_saneada", "url_final_saneada"):
            require(row[field] == route[field], "fila 403 difiere de las 77 rutas")
        require(row["http"] == "403", "observación separada no es HTTP 403")
    for wid in {"W7124257987", "W2945721829", "W7124172599", "W7124152923"}:
        row = next(r for r in excluded403 if r["id_openalex"] == wid)
        require("10.5555/" in row["url_final_saneada"].lower(), "redirect DOI excluido no concuerda")
    prior = next(r for r in excluded403 if r["id_openalex"] == "W4391682072")
    require("response-ledger.csv" in prior["evidence"] and "disposicion-1791.csv" in prior["evidence"], "antecedente W439 no está documentado")

    historical = read_main(MAIN["saldo1749"])
    dispositions = read_main(MAIN["disposition1791"])
    inventory = read_main(MAIN["inventory1969"])
    screening = read_main(MAIN["screen1467"])
    closure_by_id = {r["identidad"]: r for r in closures}
    require(len(closures) == 7 and set(closure_by_id) == EXPECTED_NEW_403, "ledger nuevo no tiene siete cierres exactos")
    prior_admin_keys = set().union(*(existing_keys(r) for r in admin322 + admin56))
    prior_decision_ids = set(current_matches)
    level_counts = Counter()
    for wid, (dline, iline, cline) in POSITIONS.items():
        row = closure_by_id[wid]
        h = historical[int(row["fila_saldo_1749"]) - 2]
        d = dispositions[dline - 2]
        i = inventory[iline - 2]
        c = screening[cline - 2]
        require(h["identidad"] == wid and h["categoria_documental"] == "MATRIZ" and h["decision_origen_inventario"] == "P_PENDIENTE", "origen de saldo no concuerda")
        require(d["clave"] == wid and i["id_openalex"] == wid and c["id_openalex"] == wid, "localizadores históricos no concuerdan")
        require(row["fila_disposicion_1791"] == str(dline) and row["fila_inventario_1969"] == str(iline) and row["fila_cribado_1467"] == str(cline), "posiciones históricas cambiaron")
        require(row["nivel_evidencia_previo"] == d["nivel_evidencia"] and row["accion_documental_previa"] == d["accion_documental_no_dictamen"], "clasificación previa cambió")
        require(row["gestion_administrativa"] == "CERRAR_SOLO_ESTE_INTENTO_HTTP403" and row["estado_cientifico_previo"] == "P_PENDIENTE", "la gestión altera estado científico")
        require(("id", wid) not in prior_admin_keys and wid not in prior_decision_ids, "cierre 403 no es disjunto")
        level_counts[d["nivel_evidencia"]] += 1
    require(sum(v for k, v in level_counts.items() if "mecanismo_plausible" in k) == 4, "conteo de cuatro disposiciones plausibles cambió")
    require(sum(v for k, v in level_counts.items() if "otra_categoria" in k) == 3, "conteo de tres disposiciones restantes cambió")

    require(len(ephemeral) == 10 and all(r["archivo_conservado"].lower() == "no" for r in ephemeral), "lecturas efímeras cambiaron")
    expected_own = set(OWN_RAW_PATHS) | {"W2514588022"}
    require(len(own) == 4 and {r["target_w"] for r in own} == expected_own, "los cuatro recibos terminales citados no concuerdan")
    for row in own:
        if row["target_w"] == "W2514588022":
            require(row["ruta_en_repositorio"] == R7_MANIFEST_PATH, "ruta del manifiesto W251 no concuerda")
            manifest_raw = subprocess.check_output(["git", "show", "HEAD:" + R7_MANIFEST_PATH], cwd=REPO)
            require(hashlib.sha256(manifest_raw).hexdigest() == R7_MANIFEST_SHA256, "SHA-256 del manifiesto R7 cambió")
            require(row["expected_sha256"] == R7_MANIFEST_SHA256, "hash público del manifiesto W251 no concuerda")
            manifest = json.loads(manifest_raw)
            pages = [p for p in manifest["pages"] if p.get("seed") == "W2514588022"]
            require(len(pages) == 15 and sum(p["rows"] for p in pages) == R7_W251_TOTAL, "páginas W251 o total recibido cambiaron")
            require(sorted(p["page"] for p in pages) == list(range(1, 16)), "numeración de páginas W251 no es 1–15")
            terminal = [p for p in pages if p.get("terminal") is True]
            require(len(terminal) == 1 and terminal[0]["page"] == 15 and terminal[0]["rows"] == 40 and terminal[0]["has_more"] is False, "página terminal W251 no concuerda")
            w251_ids: list[str] = []
            for page in pages:
                raw_page = subprocess.check_output(["git", "show", "HEAD:" + R7_RAW_PREFIX + page["path"]], cwd=REPO)
                data_page = json.loads(raw_page)
                require(hashlib.sha256(raw_page).hexdigest() == page["sha256_file"], "hash de página W251 distinto")
                require(len(data_page.get("results", [])) == page["rows"] and data_page.get("meta", {}).get("count") == R7_W251_TOTAL, "conteo de página W251 distinto")
                w251_ids.extend(str(result.get("id", "")) for result in data_page.get("results", []))
            require(len(w251_ids) == R7_W251_TOTAL and all(w251_ids) and len(set(w251_ids)) == R7_W251_TOTAL, "W251 no contiene 1.440 identidades únicas")
            require(int(row["declared_total"]) == R7_W251_TOTAL and int(row["rows_received"]) == R7_W251_TOTAL, "recibo W251 no queda completo")
            require(row["http_status"] == "HTTP 200 terminal ya contabilizado" and row["raw_sha_matches_expected"] == "15/15 hashes de archivo coinciden con sha256_file del manifiesto" and row["verified_by_local_raw"] == "sí: manifiesto y 15/15 JSON versionados", "W251 no queda señalado como recibo previo y terminal")
            continue
        raw = subprocess.check_output(["git", "show", "HEAD:" + row["ruta_en_repositorio"]], cwd=REPO)
        data = json.loads(raw)
        require(hashlib.sha256(raw).hexdigest() == row["expected_sha256"] == row["raw_sha256"], "hash de recibo terminal no concuerda")
        require(row["ruta_en_repositorio"] == OWN_RAW_PATHS[row["target_w"]], "ruta de recibo terminal no concuerda")
        require(data.get("meta", {}).get("count") == len(data.get("results", [])) == int(row["rows_received"]), "conteo terminal no concuerda")
        require(data.get("meta", {}).get("next_cursor") is None, "recibo no terminal")

    require(summary["total_candidatos"] == 100 and summary["respuestas_de_ruta"] == 77, "resumen de cohorte cambió")
    own_summary = summary["recibos_propios"]
    require(own_summary["conciliado_por_fila"] is False and own_summary["registros_potenciales_locales"] == 19, "límite del saldo 178/197 no está explícito")
    require(own_summary["composicion_local"] == {"sin_destino_exacto_mapeado": 18, "intento_con_resultado_desconocido": 1}, "reconstrucción local de los 19 potenciales cambió")
    require(own_summary["recibo_previo_w2514588022"] == {"paginas": 15, "resultados": 1440, "terminal": True, "incluido_en_corte_base": True}, "recibo W251 no está marcado como terminal ya contabilizado")
    cats_before = summary["categorias_pendientes_base"]
    cats_after = summary["proyeccion_tras_siete_gestiones"]
    require(sum(cats_before.values()) == sum(cats_after[k] for k in cats_before) == 1671, "proyección administrativa cambia el saldo pendiente")
    require(cats_before["MATRIZ"] - cats_after["MATRIZ"] == 7 and cats_after["ADMIN"] - cats_before["ADMIN"] == 7, "proyección ADMIN385/MATRIZ821 incorrecta")
    require(summary["corte_seleccion"] == {"definitivas": 675, "denominador": 2346, "pendientes": 1671}, "saldo de selección cambiado")

    print("OK: 100 candidatas; 77 rutas; ADMIN322=7, ADMIN56=0; disposiciones administrativas conciliadas; W4407139466 es la única E1 actual; 7 intentos HTTP 403 nuevos y 5 observaciones separadas; W2514588022 terminal, con 15/15 páginas y 1.440 identidades únicas; ADMIN385/MATRIZ821 proyectado sin cambiar 675/2.346 ni 1.671 pendientes; 178/197 se conserva como agregado sin conciliación por fila.")


if __name__ == "__main__":
    main()
