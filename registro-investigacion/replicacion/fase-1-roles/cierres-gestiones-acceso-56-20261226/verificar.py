#!/usr/bin/env python3
"""Rebuild and verify the bounded administrative access-route ledger offline."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PHASE = ROOT / "registro-investigacion/replicacion/fase-1-roles"

PATHS = {
    "saldo": PHASE / "saldo322-recepcion-limitada-20261225/saldo-historico-1749.csv",
    "admin322": PHASE / "saldo322-recepcion-limitada-20261225/cierres-administrativos-322.csv",
    "inventory": PHASE / "campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv",
    "response_ledger": PHASE / "campana-metadata-e05-pd-1969-local-20261223/response-ledger.csv",
    "pilot": ROOT / "registro-investigacion/piloto.csv",
    "sources": ROOT / "02-bibliografia/fuentes.csv",
}

EXPECTED_SHA256 = {
    "saldo": "f8e07d42baf03ea5dd411b2dfba7fcb3ca44cf99dd1eed22183403386e423522",
    "admin322": "cffd58ae94a04b4933a34b3083c2c82913c747b9fd21ee812c2cad66c1b6a457",
    "inventory": "e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded",
    "response_ledger": "0231d0e34861147a1d64869352aa8af94334330100dc35be486111bc5320d088",
    "pilot": "896b8da2309c1bfeaac84810a932bbadbcd3988eb6433cae89efa3fe004cb0fc",
    "sources": "c8acf6e899d7e74fd215fdc3034c3c8198c7a94401d3db90c976b15f2d5972a0",
}

COMMENT_META = {
    8062411608: ("2026-12-25T09:34:33Z", 701, ["W4387960465", "W4415322676", "W4400995558", "W7165057550", "W4386100128", "W7134126487"]),
    8062730461: ("2026-12-25T09:50:05Z", 883, ["W7168105057", "W7163752961", "W7143382690"]),
    8063877493: ("2026-12-25T10:47:05Z", 2367, ["SRC-S-0364", "SRC-S-0367"]),
    8065088785: ("2026-12-25T11:47:16Z", 2700, ["SRC-S-0248"]),
    8065831623: ("2026-12-25T12:17:40Z", 1886, ["SRC-S-1005", "SRC-S-1023"]),
    8067299689: ("2026-12-25T13:18:57Z", 668, ["W1498444112"]),
    8068496899: ("2026-12-25T14:17:48Z", 2925, ["SRC-S-0920"]),
    8069083242: ("2026-12-25T14:47:26Z", 3078, ["SRC-S-1004"]),
    8069094660: ("2026-12-25T14:48:00Z", 1743, ["SRC-S-0969"]),
    8070306424: ("2026-12-25T15:48:44Z", 3841, ["SRC-S-0723", "SRC-055", "SRC-004", "SRC-S-0641"]),
    8071513858: ("2026-12-25T16:48:52Z", 4174, ["SRC-S-0807", "SRC-S-0721"]),
    8072093879: ("2026-12-25T17:18:23Z", 3446, ["SRC-S-0673", "SRC-S-0803", "SRC-006"]),
    8072671658: ("2026-12-25T17:48:06Z", 3276, ["SRC-S-0989", "SRC-026", "SRC-S-1006", "SRC-S-0773", "SRC-S-0800", "SRC-S-0766"]),
    8083546121: ("2026-12-26T03:30:50Z", 1369, ["SRC-124"]),
    8073266469: ("2026-12-25T18:18:56Z", 3688, ["SRC-S-0761", "SRC-S-0726", "SRC-S-0778", "SRC-S-0801"]),
    8073761750: ("2026-12-25T18:44:41Z", 2254, ["SRC-036", "SRC-101", "SRC-S-0754", "SRC-S-0776"]),
    8073815335: ("2026-12-25T18:47:32Z", 2474, ["SRC-S-0747"]),
    8076292975: ("2026-12-25T20:59:07Z", 2132, ["SRC-088"]),
    8077875036: ("2026-12-25T22:24:36Z", 2402, ["SRC-S-0712"]),
    8077937497: ("2026-12-25T22:28:00Z", 1924, ["W2967578682", "W2907627447", "W2945329575"]),
    8077956285: ("2026-12-25T22:29:02Z", 507, ["W2782619687", "W2278600421", "W2291767769"]),
    8077996224: ("2026-12-25T22:31:14Z", 1051, ["W2001096273", "W2018018212"]),
    8077999678: ("2026-12-25T22:31:25Z", 922, ["SRC-S-0062"]),
    8079491797: ("2026-12-25T23:53:53Z", 3114, ["W2019818855", "W4285818266", "SRC-S-0861"]),
}

EXCLUDED = {
    "SRC-S-0801": "Se excluye del delta: la fuente histórica es la obra de 1978; la ruta indicada corresponde a una edición electrónica de 2012, sin equivalencia de manifestación acreditada.",
}
OUTSIDE_BATCH_WEAKER = [
    "SRC-S-0158", "SRC-S-0950", "SRC-S-0706", "SRC-S-0771",
    "SRC-S-0794", "SRC-S-0767", "SRC-S-0793", "SRC-S-0988",
]

EXPECTED_INPUT_COUNT = 57
EXPECTED_INCLUDED = 56
EXPECTED_GROUP_COUNTS = {"NO_ASIGNABLE": 22, "OTRAS": 34}
EXPECTED_MAIN = {
    "base_sha": "c981448348e3d256c01a824023b4f692d6b456c8",
    "pilot_rows": 727,
    "sources_rows": 295,
    "selection_definitive": 675,
    "selection_pending": 1671,
    "receipt_coverage": "178/197",
}
EXPECTED_AFTER_BALANCE = {
    "MATRIZ": 828,
    "NO_ASIGNABLE": 285,
    "ADMIN": 378,
    "OTRAS": 118,
    "ASIGNABLE_SIN_MATRIZ": 50,
    "A": 12,
}

ALIAS_FROM_LEDGER = {"SRC-S-0712", "SRC-S-0062", "SRC-S-0861"}
ALLOWED_TYPES = {
    "RUTA_NO_ACCESIBLE", "HTTP403", "HTTP503", "HTTP404", "TIMEOUT",
    "HTTP200_INCOMPLETA", "SUSCRIPCION_RESTRINGIDA", "RESTRICCION_EXPRESA",
    "SIN_RESPUESTA_PRIMARIA", "EDICION_NO_EQUIVALENTE",
}
COMMENT_VERIFIED_UTC = "2026-12-26T09:38:28Z"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read_csv_with_physical_starts(path: Path) -> list[tuple[int, dict[str, str]]]:
    """Return each CSV row with the physical source line where that record starts."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        _ = reader.fieldnames
        previous_end = reader.line_num
        records = []
        for row in reader:
            start_line = previous_end + 1
            previous_end = reader.line_num
            records.append((start_line, row))
        return records


def csv_text(fields: list[str], rows: list[dict[str, object]]) -> str:
    import io
    out = io.StringIO(newline="")
    w = csv.DictWriter(out, fieldnames=fields, lineterminator="\n", extrasaction="raise")
    w.writeheader()
    for row in rows:
        w.writerow({k: row.get(k, "") for k in fields})
    return out.getvalue()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def index_unique(rows: list[tuple[int, dict[str, str]]], key: str, label: str) -> dict[str, tuple[int, dict[str, str]]]:
    result: dict[str, tuple[int, dict[str, str]]] = {}
    for physical_line, row in rows:
        value = row.get(key, "")
        if not value:
            continue
        require(value not in result, f"{label}: clave duplicada {value}")
        result[value] = (physical_line, row)
    return result


def load_context() -> dict[str, object]:
    for key, path in PATHS.items():
        require(path.is_file(), f"Falta fuente local {path}")
        actual = sha256(path)
        require(actual == EXPECTED_SHA256[key], f"Huella de fuente cambió: {key} {actual}")
    return {
        "saldo": read_csv(PATHS["saldo"]),
        "admin322": read_csv(PATHS["admin322"]),
        "inventory": read_csv(PATHS["inventory"]),
        "response_ledger": read_csv(PATHS["response_ledger"]),
        "pilot": read_csv(PATHS["pilot"]),
        "sources": read_csv(PATHS["sources"]),
        "source_hashes": {k: EXPECTED_SHA256[k] for k in PATHS},
    }


def validate_candidates(candidates: list[dict[str, str]], ctx: dict[str, object]) -> list[dict[str, object]]:
    saldo = ctx["saldo"]
    inventory = ctx["inventory"]
    ledger = ctx["response_ledger"]
    old_admin = ctx["admin322"]
    pilot = ctx["pilot"]
    sources = ctx["sources"]
    assert isinstance(saldo, list) and isinstance(inventory, list)
    assert isinstance(ledger, list) and isinstance(old_admin, list)
    assert isinstance(pilot, list) and isinstance(sources, list)

    sidx = index_unique(read_csv_with_physical_starts(PATHS["saldo"]), "identidad", "saldo")
    iidx = index_unique(read_csv_with_physical_starts(PATHS["inventory"]), "identidad", "inventario")
    candidate_ids = [x.get("identidad", "") for x in candidates]
    require(len(candidates) == EXPECTED_INCLUDED, f"Se esperaban {EXPECTED_INCLUDED} candidatas, hay {len(candidates)}")
    require(len(set(candidate_ids)) == len(candidate_ids), "Identidad duplicada en candidatos")
    source_target_ids = {ident for _, _, ids in COMMENT_META.values() for ident in ids}
    require(len(source_target_ids) == EXPECTED_INPUT_COUNT, f"Los comentarios fuente no dan {EXPECTED_INPUT_COUNT} IDs únicos")
    require(set(candidate_ids) == source_target_ids - set(EXCLUDED), "El delta debe ser exactamente los objetivos fuente menos la exclusión de edición")
    require(not (set(candidate_ids) & set(EXCLUDED)), "Una exclusión de edición quedó en el delta")

    expected_comment_to_ids: dict[int, set[str]] = defaultdict(set)
    for row in candidates:
        expected_comment_to_ids[int(row["comment_id"])].add(row["identidad"])

    old_ids = {r.get("identidad", "") for r in old_admin}
    old_ws = {r.get("w", "") for r in old_admin if r.get("w")}
    old_dois = {r.get("doi", "").lower() for r in old_admin if r.get("doi")}
    pilot_ids = {r.get("id", "") for r in pilot}
    source_ids = {r.get("id", "") for r in sources}
    source_dois = {r.get("doi", "").lower() for r in sources if r.get("doi")}

    rows_out: list[dict[str, object]] = []
    counts = Counter()
    for candidate in candidates:
        ident = candidate["identidad"]
        group = candidate["categoria"]
        c_id = int(candidate["comment_id"])
        kind = candidate["tipo_limite"]
        note = candidate["motivo"].strip()
        require(group in EXPECTED_GROUP_COUNTS, f"{ident}: categoría fuera de alcance {group}")
        require(kind in ALLOWED_TYPES, f"{ident}: tipo de límite no permitido {kind}")
        require(bool(note), f"{ident}: motivo vacío")
        require(c_id in COMMENT_META, f"{ident}: comentario fuente sin manifiesto {c_id}")
        counts[group] += 1

        require(ident in sidx, f"{ident}: no aparece en saldo histórico")
        s_line, srow = sidx[ident]
        require(srow.get("categoria_documental") == group, f"{ident}: categoría de saldo discrepante")
        require(srow.get("estado_cientifico_en_main") == "SIN_FILA_DEFINITIVA", f"{ident}: saldo no dice SIN_FILA_DEFINITIVA")
        require(srow.get("decision_origen_inventario") in {"P", "P_PENDIENTE"}, f"{ident}: saldo de origen no es P/P_PENDIENTE")

        require(ident in iidx, f"{ident}: no aparece en inventario de metadata")
        i_line, irow = iidx[ident]
        if ident == "SRC-S-0673":
            require(i_line == 1606, "SRC-S-0673 debe apuntar al inicio físico de su registro tras la fila multilínea")
        require(irow.get("decision_actual") == "P", f"{ident}: inventario actual no conserva P")
        doi = irow.get("doi", "").strip()
        w = irow.get("id_openalex", "").strip()
        w_source = "inventario.id_openalex" if w else ""
        if ident.startswith("W"):
            require(not w or w == ident, f"{ident}: el W del inventario no coincide con la identidad")
            w = ident
            w_source = "identidad W exacta"
        elif ident in ALIAS_FROM_LEDGER:
            matching = [
                r for r in ledger
                if r.get("identidad") == ident
                and r.get("doi_match_kind") == "PRIMARY_EXACT"
                and r.get("doi_esperado", "").lower() == doi.lower()
                and r.get("doi_respuesta", "").lower() == doi.lower()
            ]
            require(len(matching) == 1, f"{ident}: puente PRIMARY_EXACT no es único")
            w = matching[0].get("id_openalex_respuesta", "")
            w_source = "response-ledger:PRIMARY_EXACT"
            require(bool(w), f"{ident}: respuesta PRIMARY_EXACT sin W")
        elif w:
            w_source = "inventario.id_openalex"
        else:
            w_source = "sin W exacto"

        require(ident not in old_ids and not (w and w in old_ws) and not (doi and doi.lower() in old_dois),
                f"{ident}: colisión con cierres ADMIN322 por identidad/W/DOI")
        require(ident not in pilot_ids and not (w and w in pilot_ids),
                f"{ident}: colisión de piloto por identidad/W")
        require(ident not in source_ids and not (doi and doi.lower() in source_dois),
                f"{ident}: colisión de fuente integrada por identidad/DOI")

        state = "COTEJO_LIMITADO_SIN_RESPUESTA" if kind == "SIN_RESPUESTA_PRIMARIA" else "RUTA_DOCUMENTADA_SIN_TEXTO_VERIFICABLE"
        action = "Cierre de gestión para esta ruta en este corte; no reconsultar sin nueva evidencia exacta; no es dictamen científico."
        if ident == "SRC-S-1005":
            action = "Cierre de manejo de esta ruta en el corte; no cerrar contraste, E1 ni selección científica."
        row = {
            "identidad": ident,
            "categoria": group,
            "fila_saldo": s_line,
            "fila_inventario": i_line,
            "clasificacion_inventario": irow.get("categoria", ""),
            "w": w,
            "w_fuente": w_source,
            "doi": doi,
            "tipo_limite": kind,
            "motivo": note,
            "evidencia_comment_id": c_id,
            "evidencia_url": f"https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-{c_id}",
            "estado_gestion": state,
            "accion_administrativa": action,
            "estado_cientifico": "P",
            "decision_definitiva_main": "NO",
            "interseccion_admin322": "NO",
        }
        if ident == "SRC-S-1004":
            require("intento único de custodia del postprint" in note.lower(), "SRC-S-1004: corregir a intento único de custodia del postprint")
            require("único postprint" not in note.lower(), "SRC-S-1004: wording overstates uniqueness of the postprint")
        if ident in {"W2019818855", "W4285818266", "SRC-S-0861"}:
            require(kind == "SIN_RESPUESTA_PRIMARIA", f"{ident}: no_response case was misclassified as an exhausted route")
        rows_out.append(row)
    require(dict(counts) == EXPECTED_GROUP_COUNTS, f"Conteos por categoría incorrectos: {dict(counts)}")
    return rows_out


def generate(candidates: list[dict[str, str]], ctx: dict[str, object]) -> dict[str, str]:
    out_rows = validate_candidates(candidates, ctx)
    fields = [
        "identidad", "categoria", "fila_saldo", "fila_inventario", "clasificacion_inventario", "w", "w_fuente", "doi",
        "tipo_limite", "motivo", "evidencia_comment_id", "evidencia_url", "estado_gestion",
        "accion_administrativa", "estado_cientifico", "decision_definitiva_main", "interseccion_admin322",
    ]
    gestures_csv = csv_text(fields, out_rows)

    source_ids_by_comment = {c_id: set(ids) for c_id, (_, _, ids) in COMMENT_META.items()}
    included_by_comment: dict[int, list[str]] = defaultdict(list)
    for r in candidates:
        included_by_comment[int(r["comment_id"])].append(r["identidad"])
    comment_rows = []
    for c_id, (created, chars, targets) in COMMENT_META.items():
        included = included_by_comment.get(c_id, [])
        excluded = sorted(source_ids_by_comment[c_id] - set(included))
        comment_rows.append({
            "comment_id": c_id,
            "url": f"https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-{c_id}",
            "created_utc": created,
            "author": "cesarbenjamindotnet",
            "body_length_utf16_code_units": chars,
            "identidades_objetivo_fuente": "|".join(targets),
            "identidades_en_delta": "|".join(included),
            "identidades_excluidas": "|".join(excluded),
            "verificado_en_api_utc": COMMENT_VERIFIED_UTC,
            "contenido_completo_reproducido": "no",
        })
    comment_fields = [
        "comment_id", "url", "created_utc", "author", "body_length_utf16_code_units",
        "identidades_objetivo_fuente", "identidades_en_delta", "identidades_excluidas",
        "verificado_en_api_utc", "contenido_completo_reproducido",
    ]
    comments_csv = csv_text(comment_fields, comment_rows)

    summary = {
        "base_main": EXPECTED_MAIN["base_sha"],
        "input_candidates_before_edition_correction": EXPECTED_INPUT_COUNT,
        "included_route_records": EXPECTED_INCLUDED,
        "excluded_identity_manifestation": EXCLUDED,
        "outside_batch_weaker_candidates": OUTSIDE_BATCH_WEAKER,
        "included_by_category": EXPECTED_GROUP_COUNTS,
        "unique_public_issue_comments": len(COMMENT_META),
        "scientific_state_all_rows": "P",
        "new_scientific_decisions": 0,
        "current_selection": {
            "cohort": 2346,
            "definitive": EXPECTED_MAIN["selection_definitive"],
            "pending": EXPECTED_MAIN["selection_pending"],
            "pilot_rows": EXPECTED_MAIN["pilot_rows"],
            "source_rows": EXPECTED_MAIN["sources_rows"],
        },
        "receipt_coverage_unchanged": EXPECTED_MAIN["receipt_coverage"],
        "pending_balance_before": {
            "MATRIZ": 828, "NO_ASIGNABLE": 307, "ADMIN": 322, "OTRAS": 152,
            "ASIGNABLE_SIN_MATRIZ": 50, "A": 12,
        },
        "pending_balance_after": EXPECTED_AFTER_BALANCE,
        "pending_balance_sum": sum(EXPECTED_AFTER_BALANCE.values()),
        "scope_note": "Cierre de 56 gestiones de rutas documentadas para el corte; no es cierre global de acceso ni decisión científica.",
        "source_hashes": ctx["source_hashes"],
    }
    return {
        "gestiones.csv": gestures_csv,
        "comentarios.csv": csv_text(comment_fields, comment_rows),
        "resumen.json": json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        "fuentes-locales.sha256.json": json.dumps(ctx["source_hashes"], ensure_ascii=False, indent=2) + "\n",
    }


def verify_negative_fixtures(candidates: list[dict[str, str]], ctx: dict[str, object]) -> list[str]:
    results = []
    fixtures = []
    fixtures.append(("pérdida", candidates[1:]))
    fixtures.append(("duplicado", candidates + [dict(candidates[0])]))
    substituted = [dict(r) for r in candidates]
    for row in substituted:
        if row["identidad"] == "SRC-S-0712":
            row["identidad"] = "W378295026"
            break
    fixtures.append(("sustitución de identidad SRC→W", substituted))
    miscateg = [dict(r) for r in candidates]
    for row in miscateg:
        if row["identidad"] == "SRC-S-0364":
            row["categoria"] = "NO_ASIGNABLE"
            break
    fixtures.append(("categoría discrepante", miscateg))
    excluded = [dict(r) for r in candidates] + [{
        "identidad": "SRC-S-0801", "categoria": "OTRAS", "comment_id": "8073266469",
        "tipo_limite": "EDICION_NO_EQUIVALENTE", "motivo": "manifestación no acreditada",
    }]
    fixtures.append(("edición no equivalente", excluded))
    for label, fixture in fixtures:
        try:
            validate_candidates(fixture, ctx)
        except (ValueError, KeyError):
            results.append(f"OK negativo: {label}")
        else:
            raise ValueError(f"El negativo no se rechazó: {label}")
    return results


def write_outputs(outputs: dict[str, str]) -> None:
    for name, content in outputs.items():
        (HERE / name).write_text(content, encoding="utf-8", newline="")
    files = sorted(["candidatos.csv", *outputs.keys(), "README.md", "verificar.py"])
    lines = [f"{sha256(HERE / name)}  {name}" for name in files]
    (HERE / "SHA256SUMS").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="")


def verify_outputs(outputs: dict[str, str]) -> None:
    for name, expected in outputs.items():
        path = HERE / name
        require(path.is_file(), f"Falta {name}")
        require(path.read_text(encoding="utf-8") == expected, f"{name} no coincide con reconstrucción offline")
    for line in (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        require(sha256(HERE / name) == digest, f"SHA256SUMS no coincide para {name}")
    listed = (HERE / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    expected_files = {"candidatos.csv", *outputs.keys(), "README.md", "verificar.py"}
    require({line.split("  ", 1)[1] for line in listed} == expected_files, "SHA256SUMS tiene archivos faltantes o extra")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true", help="reconstruir las salidas desde las entradas locales fijadas")
    args = parser.parse_args()
    try:
        ctx = load_context()
        candidates = read_csv(HERE / "candidatos.csv")
        outputs = generate(candidates, ctx)
        negatives = verify_negative_fixtures(candidates, ctx)
        if args.write:
            write_outputs(outputs)
        else:
            verify_outputs(outputs)
        print(f"OK: {len(candidates)}/56 gestiones, 22 NO_ASIGNABLE + 34 OTRAS; 24 comentarios; 0 decisiones científicas; P conservada.")
        print("OK: saldo 322 histórico preservado; saldo posterior 378 ADMIN, 285 NO_ASIGNABLE, 118 OTRAS, 828 MATRIZ, 50 ASIGNABLE, 12 A = 1671.")
        print("OK: " + "; ".join(negatives))
        return 0
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
