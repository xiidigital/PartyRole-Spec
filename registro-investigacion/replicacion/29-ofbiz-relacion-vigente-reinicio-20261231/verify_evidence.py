#!/usr/bin/env python3
"""Valida localmente el registro saneado; no llama a Docker ni a OFBiz."""
import hashlib
import json
import re
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "evidence.json"
INDEX = "sha256:40e78b49325159ce105fa993e33a50dd99ce521c349766a5231c1f15df1e1f7d"
PLATFORM = "sha256:6509a859846710e9d25be95df7013876059ac6002c79651b3e1494d543241fbb"
CONFIG = "sha256:75067be419284dff4351addd8035af5d60a61e0b5e88282103f5966d14ad583d"
REVISION = "71067f24d15fb567b00af4dedba5b6a626d2051b"
PR461 = "072140de9d6e736a5938fc1d0aa324d250ac6d40"
PR462 = "3ca52fb84e1b9b34cfdc79a7e21490f3ca1ffdce"

def require(ok, message):
    if not ok:
        raise SystemExit("FAIL: " + message)

def parse(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S.%f")

def validate_runtime(rt):
    require(rt["image_ref"].endswith(INDEX.split(":",1)[1]) and rt["image_index_digest"] == INDEX, "digest de índice OCI")
    require(rt["image_platform_digest"] == PLATFORM and rt["image_config_digest"] == CONFIG, "manifest amd64 y digest de configuración")
    require(rt["image_inspect"][0] == CONFIG, "docker image inspect .Id debe ser el digest de configuración")
    require(rt["image_inspect"][1:5] == ["linux","amd64","24.09.09",REVISION], "versión, arquitectura y revisión")

def main():
    ev = json.loads(EVIDENCE.read_text(encoding="utf-8"))
    require(ev["schema_version"] == 1 and ev["execution_completed"] is True and ev["halt_reason"] is None, "registro de ejecución completo")
    require(set(ev) == {"schema_version","run_id","runtime","fixture","preflight_reads","service_calls","reads","execution_completed","halt_reason","interpretation_limit","references","security","post_restart_check"}, "campos públicos permitidos")
    rt = ev["runtime"]
    validate_runtime(rt)
    wrong_first = dict(rt); wrong_first["image_inspect"] = [INDEX] + rt["image_inspect"][1:]
    try:
        validate_runtime(wrong_first)
    except SystemExit:
        pass
    else:
        require(False, "se aceptó el índice OCI como image_inspect .Id")
    require(rt["network_mode"] == "none" and rt["published_ports"] == "{}", "red aislada y sin puertos publicados")
    fixture = ev["fixture"]
    require(fixture["active_at_call"] is True, "intervalo vigente al instante de la llamada")
    call_time = datetime.strptime(fixture["service_call_utc"], "%Y-%m-%dT%H:%M:%SZ")
    require(parse(fixture["effective_from"]) <= call_time < parse(fixture["effective_thru"]), "reloj de servicio dentro del intervalo inicial")
    require(parse(fixture["effective_from"]) < parse(fixture["requested_from"]) < parse(fixture["effective_thru"]), "inicio solicitado distinto dentro del intervalo")
    pre = ev["preflight_reads"]
    require(set(pre) == {"party_a","party_b","relationship_type","relationship_pair","negative_pair"}, "conjunto de lecturas previas")
    require(all(x["http_status"] == "200" and x["no_records"] and x["rows"] == [] for x in pre.values()), "IDs sintéticos y control negativo ausentes antes del fixture")
    calls = ev["service_calls"]
    required = ["createPartyGroup","createPartyGroup","createPartyRole","createPartyRole","createPartyRelationshipType","createPartyRelationship","createUpdatePartyRelationshipAndRoles"]
    require([x["service"] for x in calls] == required, "secuencia sintética única")
    require(all(x["http_status"] == "200" and x["response_message"] == "success" for x in calls), "respuestas de los servicios")
    require(len([x for x in calls if x["service"] == "createUpdatePartyRelationshipAndRoles"]) == 1, "una sola llamada compuesta")
    before, after = ev["reads"]["active_before_update"], ev["reads"]["active_after_update"]
    require(before["http_status"] == after["http_status"] == "200" and len(before["rows"]) == len(after["rows"]) == 1, "una fila antes y después de la actualización")
    require(before["rows"] == after["rows"], "fila normalizada sin cambio por la llamada")
    row = after["rows"][0]
    require(row["fromDate"] == fixture["effective_from"] and row["thruDate"] == fixture["effective_thru"], "fechas observadas conservadas")
    require(calls[-1]["request"]["service_parameters"]["fromDate"] == fixture["requested_from"], "parámetro fromDate enviado")
    for key in ("negative_before_update","negative_after_update"):
        require(ev["reads"][key]["http_status"] == "200" and ev["reads"][key]["no_records"] and ev["reads"][key]["rows"] == [], "control negativo " + key)
    post = ev["post_restart_check"]
    restart_time = post["container_started_at_utc"][:19].replace("T", " ")
    require(parse(restart_time + ".000") > parse(fixture["effective_thru"]), "el reloj de la lectura posterior ya supera thruDate")
    require(post["update_service_reinvoked"] is False, "sin segunda llamada de actualización")
    persisted = post["relation_after_restart"]
    require(persisted["http_status"] == "200" and len(persisted["rows"]) == 1, "fila legible después de reiniciar")
    require(persisted["rows"] == after["rows"], "campos de la fila iguales tras reiniciar")
    neg = post["negative_after_restart"]
    require(neg["http_status"] == "200" and neg["no_records"] and neg["rows"] == [], "control negativo vacío después de reiniciar")
    require(post["method"] == "GET /webtools/control/entity/find/PartyRelationship", "lectura GET posterior al reinicio")
    refs = ev["references"]
    require(refs["pr_461"]["head"] == PR461 and refs["pr_461"]["service"] == "updatePartyRelationship", "#461 es una llamada distinta")
    old = refs["pr_462"]
    require(old["head"] == PR462 and old["service"] == "createUpdatePartyRelationshipAndRoles", "head y servicio exactos de #462")
    require(old["runtime_date"] == "2026-12-28" and old["response"] == "HTTP 200/success" and old["rows_after"] == 2, "resultado del control vencido #462")
    require(old["from_dates"] == ["2025-01-05 00:00:00.000","2025-01-10 00:00:00.000"], "inicios observados en #462")
    require(ev["security"] == {"raw_response_bodies_retained":False,"credentials_exported":False,"real_party_data_used":False,"sql_written":False}, "controles de contenido saneado")
    serialized = EVIDENCE.read_text(encoding="utf-8").lower()
    for forbidden in ("lib" + "file_","/" + "users/","container" + "_id","pass" + "word=","session" + "id=","author" + "ization:","docker" + "_existing_resources","volume" + "_names","host" + "_disk"):
        require(forbidden not in serialized, "no incluir metadatos locales o de sesión")
    require("No se infiere una regla general" in ev["interpretation_limit"], "límite de interpretación")
    print("OK: OFBiz 24.09.09 y digests fijados")
    print("CONTROL: image_inspect .Id se valida como config; índice, manifiesto y config permanecen separados")
    print("OK: fixture sintética y llamada compuesta única con relación vigente al reloj")
    print("OBSERVADO: HTTP 200/success; una fila conserva fromDate y thruDate")
    print("OBSERVADO: tras un reinicio, GET halló la misma fila; el reloj ya superaba thruDate")
    print("CONTROL: #462 ejecutó el mismo servicio sobre relación vencida y registró dos filas")
    print("DISTINCIÓN: #461 corresponde a updatePartyRelationship")
    print("OK: no hay inventario local, identificadores privados ni cuerpos/respuestas de sesión")
    print("LÍMITE: secuencias sintéticas separadas; no se afirma regla universal ni cobertura integrada")

if __name__ == "__main__":
    main()
