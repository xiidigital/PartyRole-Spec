#!/usr/bin/env python3
"""Valida el expediente saneado y deriva recuentos C1/C2 sin llamar a OFBiz."""
from __future__ import annotations

import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TRACE = ROOT / "trazas.json"


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def parse_date(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%d %H:%M:%S.%f")


def active_count(rows: list[dict], moment: str) -> int:
    instant = parse_date(moment)
    return sum(
        parse_date(r["fromDate"]) < instant < parse_date(r["thruDate"])
        for r in rows
    )


def main() -> int:
    data = json.loads(TRACE.read_text(encoding="utf-8"))
    require(data["schema_version"] == 1, "schema_version no admitida")

    calls = data["service_calls"]
    require(len(calls) == 18, f"se esperaban 18 llamadas; hay {len(calls)}")
    errors = [c for c in calls if "error" in c["sanitized_output"]]
    successful = [c for c in calls if c["sanitized_output"].get("responseMessage") == "success"]
    require(len(errors) == 1 and errors[0]["id"] == "C1-update-requested-correction", "la única excepción debe ser la actualización C1 observada")
    require(len(successful) == 17, f"se esperaban 17 respuestas success; hay {len(successful)}")
    for call in calls:
        req = call["request"]
        require(req["transport"]["SERVICE_NAME"] in {
            "createPartyGroup", "createPartyRole", "createPartyRelationshipType",
            "createPartyRelationship", "updatePartyRelationship",
        }, f"servicio no permitido en {call['id']}")
        require(req["transport"]["_RUN_SYNC_"] == "Y", f"llamada no síncrona en {call['id']}")
        require(call["http_status"] == 200, f"HTTP inesperado en {call['id']}")
    update = errors[0]
    require(update["request"]["service_parameters"]["fromDate"] == "2025-01-05 00:00:00.000", "fecha de corrección C1 no coincide")
    require("setNonPKFields() on null object" in update["sanitized_output"]["error"], "falta el error observado de C1")

    source = data["source_html_sha256"]
    require(len(source) == 36, f"se esperaban 36 hashes de HTML; hay {len(source)}")
    for item in source:
        require(re.fullmatch(r"[0-9a-f]{64}", item["sha256"]) is not None, f"SHA-256 inválido: {item['filename']}")
        require(item["retained_in_repo"] is False, "el HTML bruto no debe publicarse")

    before = {r["id"]: r for r in data["pre_restart_reads"]}
    after = {r["id"]: r for r in data["post_resume_reads"]}
    require(len(before) == 6 and len(after) == 12, "recuento de lecturas no coincide")
    original_before = before["before-restart-C1-all-A"]["rows"]
    original_after = after["resume-C1-original"]["rows"]
    require(len(original_before) == 1 and original_before == original_after, "la fila original C1 debe coincidir antes y después")
    require(after["resume-C1-corrected-key"]["rows"] == [], "la clave C1 corregida no debe tener fila")

    c_before = before["before-restart-C2-all-disjoint"]["rows"]
    e_before = before["before-restart-C2-all-continuous"]["rows"]
    c_after = after["resume-C2-all-disjoint"]["rows"]
    e_after = after["resume-C2-all-continuous"]["rows"]
    require(c_before == c_after and len(c_after) == 2, "las dos filas C2 disjuntas deben persistir")
    require(e_before == e_after and len(e_after) == 1, "la fila de control continua debe persistir")

    moments = ["2025-01-15 00:00:00.000", "2025-02-15 00:00:00.000", "2025-03-15 00:00:00.000"]
    counts = [active_count(c_after, m) for m in moments]
    control = [active_count(e_after, m) for m in moments]
    require(counts == [1, 0, 1], f"recuentos C2 disjuntos inesperados: {counts}")
    require(control == [1, 1, 1], f"recuentos C2 de control inesperados: {control}")
    for family, expected in [("C", counts), ("E", control)]:
        observed = [len(after[f"resume-C2-{family}-{d}"]["rows"]) for d in ("0115", "0215", "0315")]
        require(observed == expected, f"lecturas C2 {family} no concuerdan con intervalos: {observed} != {expected}")
    require(after["resume-EntityAuditLog-for-C1-A"]["rows"] == [], "resultado de auditoría inesperado")
    require(data["runtime"]["network_mode"] == "none" and data["runtime"]["published_ports"] == {}, "el runtime no debe exponer red o puertos")
    require(data["runtime"]["current_state"].startswith("exited"), "el contenedor debe quedar detenido")
    restart = data["runtime"]["restart_log"]
    log_bytes = (ROOT / restart["filename"]).read_bytes()
    require(len(log_bytes) == restart["bytes"], "tamaño del extracto de reinicio no coincide")
    import hashlib
    require(hashlib.sha256(log_bytes).hexdigest() == restart["sha256"], "SHA-256 del extracto de reinicio no coincide")
    require(b"is started and ready" in log_bytes, "falta el marcador de disponibilidad de OFBiz")

    print("trazas: OK")
    print(f"llamadas: {len(calls)} ({len(successful)} success, 1 excepción C1 observada)")
    print(f"lecturas: {len(before)} antes del reinicio documentado; {len(after)} nueva serie de solo lectura")
    print(f"C2 disjunto: {counts}; control continuo: {control}; auditoría: sin registros")
    print(f"hashes fuente HTML: {len(source)}; bruto no incluido")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"trazas: ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
