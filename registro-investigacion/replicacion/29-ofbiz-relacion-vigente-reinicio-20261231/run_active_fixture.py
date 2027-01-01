#!/usr/bin/env python3
"""Repite una única llamada sintética de OFBiz sobre un contenedor dedicado.

No contiene credenciales. No ejecuta nada salvo que se proporcione
--confirm-synthetic-only.
"""
import argparse
import html.parser
import json
import re
import subprocess
from datetime import datetime, timedelta, timezone
from pathlib import Path

IMAGE_REF = "ghcr.io/apache/ofbiz@sha256:40e78b49325159ce105fa993e33a50dd99ce521c349766a5231c1f15df1e1f7d"
IMAGE_INDEX = "sha256:40e78b49325159ce105fa993e33a50dd99ce521c349766a5231c1f15df1e1f7d"
IMAGE_PLATFORM = "sha256:6509a859846710e9d25be95df7013876059ac6002c79651b3e1494d543241fbb"
IMAGE_CONFIG = "sha256:75067be419284dff4351addd8035af5d60a61e0b5e88282103f5966d14ad583d"
REVISION = "71067f24d15fb567b00af4dedba5b6a626d2051b"
BASE = "https://127.0.0.1:8443"
SERVICE_ENDPOINT = BASE + "/webtools/control/scheduleServiceSync"
READ_ENDPOINT = BASE + "/webtools/control/entity/find/"
REL_FIELDS = [
    "partyIdFrom", "partyIdTo", "roleTypeIdFrom", "roleTypeIdTo",
    "fromDate", "thruDate", "statusId", "relationshipName",
    "securityGroupId", "priorityTypeId", "partyRelationshipTypeId",
    "permissionsEnumId", "positionTitle", "comments", "lastUpdatedStamp",
    "lastUpdatedTxStamp", "createdStamp", "createdTxStamp",
]
EVIDENCE_FIELDS = [
    "partyIdFrom", "partyIdTo", "roleTypeIdFrom", "roleTypeIdTo",
    "partyRelationshipTypeId", "fromDate", "thruDate",
]

class Tables(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.tables, self.table, self.row, self.cell = [], None, None, False
    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self.table = []
            self.tables.append(self.table)
        elif tag == "tr" and self.table is not None:
            self.row = []
            self.table.append(self.row)
        elif tag in ("td", "th") and self.row is not None:
            self.cell = True
            self.row.append("")
    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self.cell = False
        elif tag == "tr":
            self.row = None
        elif tag == "table":
            self.table = None
    def handle_data(self, data):
        if self.cell and self.row:
            self.row[-1] += " ".join(data.split())

class VisibleText(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
    def handle_data(self, data):
        value = " ".join(data.split())
        if value:
            self.parts.append(value)

def run(argv, check=True):
    result = subprocess.run(argv, capture_output=True)
    if check and result.returncode:
        raise RuntimeError("falló un comando local de Docker o curl")
    return result

def check_isolation(container, image_ref):
    image = run(["docker", "image", "inspect", image_ref, "--format",
        "{{.Id}}|{{.Os}}|{{.Architecture}}|{{index .Config.Labels \"org.opencontainers.image.version\"}}|{{index .Config.Labels \"org.opencontainers.image.revision\"}}"]).stdout.decode().strip().split("|")
    if image != [IMAGE_CONFIG, "linux", "amd64", "24.09.09", REVISION]:
        raise RuntimeError("la imagen local no coincide con el pin OFBiz 24.09.09 linux/amd64")
    details = run(["docker", "inspect", container, "--format",
        "{{.Image}}|{{.HostConfig.NetworkMode}}|{{json .NetworkSettings.Ports}}|{{json .HostConfig.Binds}}|{{json .Mounts}}"]).stdout.decode().strip().split("|",4)
    if len(details) != 5 or details[0] != IMAGE_CONFIG or details[1] != "none" or details[2] not in ("{}", "null") or details[3] not in ("[]", "null"):
        raise RuntimeError("se requiere la imagen exacta, red none, sin puertos y sin montajes bind del host")
    mounts = json.loads(details[4])
    if not mounts or any(m.get("Type") != "volume" or not str(m.get("Name", "")).startswith("partyrole29-synthetic-") for m in mounts):
        raise RuntimeError("cada montaje debe ser un volumen Docker separado con prefijo partyrole29-synthetic-")
    return image

def now_utc(container):
    text = run(["docker", "exec", container, "date", "-u", "+%Y-%m-%dT%H:%M:%S"]).stdout.decode().strip()
    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)

def fmt(dt):
    return dt.strftime("%Y-%m-%d %H:%M:%S.000")

def iso(dt):
    return dt.isoformat(timespec="seconds").replace("+00:00", "Z")

def response_message(body):
    parser = VisibleText()
    parser.feed(body.decode("utf-8", "replace"))
    try:
        value = parser.parts[parser.parts.index("responseMessage") + 1]
    except (ValueError, IndexError):
        value = "unknown"
    return value if value in {"success", "error", "fail"} else "unknown"

def http_call(container, cookie_path, method, url, fields):
    args = ["docker", "exec", container, "curl", "-k", "-sS", "--max-time", "60",
            "-b", cookie_path, "-c", cookie_path, "-w", "\\n__HTTP__=%{http_code}"]
    args += ["-X", "POST"] if method == "POST" else ["-G"]
    for key, value in fields.items():
        args += ["--data-urlencode", f"{key}={value}"]
    args.append(url)
    result = run(args, check=False)
    if result.returncode:
        raise RuntimeError("falló el transporte curl dentro del contenedor de prueba")
    try:
        body, status = result.stdout.rsplit(b"\n__HTTP__=", 1)
    except ValueError as exc:
        raise RuntimeError("la respuesta no incluyó el marcador HTTP esperado") from exc
    return status.decode("ascii", "replace").strip(), body

def call_service(container, cookie_path, service, params):
    transport = {"SERVICE_NAME": service, "_RUN_SYNC_": "Y", "POOL_NAME": "", "submitButton": "Submit"}
    fields = dict(transport)
    fields.update(params)
    status, body = http_call(container, cookie_path, "POST", SERVICE_ENDPOINT, fields)
    return {"service": service, "request": {"endpoint": "/webtools/control/scheduleServiceSync", "transport": transport, "service_parameters": params}, "http_status": status, "response_message": response_message(body)}

def read_entity(container, cookie_path, entity, filters):
    status, body = http_call(container, cookie_path, "GET", READ_ENDPOINT + entity, filters)
    text = body.decode("utf-8", "replace")
    rows = []
    if entity == "PartyRelationship":
        parser = Tables()
        parser.feed(text)
        for table in parser.tables:
            for row in table:
                if len(row) >= len(REL_FIELDS) + 1:
                    values = [item.strip() for item in row[-len(REL_FIELDS):]]
                    item = dict(zip(REL_FIELDS, values))
                    if all(item.get(key) == value for key, value in filters.items()):
                        rows.append({key: item.get(key) for key in EVIDENCE_FIELDS})
    return {"entity": entity, "filters": filters, "http_status": status,
            "no_records": bool(re.search(r"No\s+Records\s+Found", text, re.I)), "rows": rows}

def save(path, evidence):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    path.write_text(json.dumps(evidence, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    path.chmod(0o600)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--confirm-synthetic-only", action="store_true", help="confirmar que el contenedor y sus datos son sintéticos y desechables")
    ap.add_argument("--container", required=True)
    ap.add_argument("--cookie-path", required=True, help="ruta local al contenedor; el contenido nunca se copia al expediente")
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--image-ref", default=IMAGE_REF)
    ap.add_argument("--image-index-digest", default=IMAGE_INDEX)
    ap.add_argument("--image-platform-digest", default=IMAGE_PLATFORM)
    a = ap.parse_args()
    if not a.confirm_synthetic_only:
        ap.error("se requiere --confirm-synthetic-only; no usar con datos reales ni volúmenes preexistentes")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,40}", a.run_id):
        ap.error("run-id debe ser un identificador sintético de 1 a 40 caracteres alfanuméricos")
    if a.image_ref != IMAGE_REF or a.image_index_digest != IMAGE_INDEX or a.image_platform_digest != IMAGE_PLATFORM:
        ap.error("se requiere la referencia y los digests de imagen fijados en este expediente")
    image = check_isolation(a.container, a.image_ref)
    suffix = a.run_id[-12:]
    party_a, party_b = "ZZZPAE" + suffix + "A", "ZZZPAE" + suffix + "B"
    negative_a, negative_b = "ZZZNAE" + suffix + "X", "ZZZNAE" + suffix + "Y"
    rel_type = "PRAE" + suffix
    ev = {"schema_version": 1, "run_id": a.run_id,
          "runtime": {"image_ref": a.image_ref, "image_index_digest": a.image_index_digest,
                      "image_platform_digest": a.image_platform_digest, "image_config_digest": image[0],
                      "image_inspect": image, "network_mode": "none", "published_ports": "{}"},
          "fixture": {"party_ids": [party_a, party_b], "relationship_type_id": rel_type,
                      "roles": ["CUSTOMER", "SUPPLIER"], "negative_pair": [negative_a, negative_b]},
          "preflight_reads": {}, "service_calls": [], "reads": {}, "execution_completed": False,
          "halt_reason": None,
          "interpretation_limit": "Una fixture sintética y una llamada al servicio compuesto. No se infiere una regla general de OFBiz ni se atribuye conducta a partes reales.",
          "security": {"raw_response_bodies_retained": False, "credentials_exported": False,
                       "real_party_data_used": False, "sql_written": False}}
    out = Path(a.output)
    c, cookie = a.container, a.cookie_path
    pre = {"party_a": read_entity(c,cookie,"Party",{"partyId":party_a}),
           "party_b": read_entity(c,cookie,"Party",{"partyId":party_b}),
           "relationship_type": read_entity(c,cookie,"PartyRelationshipType",{"partyRelationshipTypeId":rel_type}),
           "relationship_pair": read_entity(c,cookie,"PartyRelationship",{"partyIdFrom":party_a,"partyIdTo":party_b,"partyRelationshipTypeId":rel_type}),
           "negative_pair": read_entity(c,cookie,"PartyRelationship",{"partyIdFrom":negative_a,"partyIdTo":negative_b,"partyRelationshipTypeId":rel_type})}
    ev["preflight_reads"] = pre
    if any(x["http_status"] != "200" or not x["no_records"] for x in pre.values()):
        ev["halt_reason"] = "la lectura previa no confirmó IDs sintéticos ausentes y HTTP 200"
        save(out,ev); return 2
    roles = [read_entity(c,cookie,"RoleType",{"roleTypeId":r}) for r in ("CUSTOMER","SUPPLIER")]
    ev["reads"]["role_types"] = roles
    if any(x["http_status"] != "200" or x["no_records"] for x in roles):
        ev["halt_reason"] = "no se encontraron ambos RoleType base con HTTP 200"
        save(out,ev); return 2
    setup = [
        ("createPartyGroup", {"partyId":party_a,"groupName":"Synthetic OFBiz issue 29 active A "+a.run_id,"partyTypeId":"PARTY_GROUP"}),
        ("createPartyGroup", {"partyId":party_b,"groupName":"Synthetic OFBiz issue 29 active B "+a.run_id,"partyTypeId":"PARTY_GROUP"}),
        ("createPartyRole", {"partyId":party_a,"roleTypeId":"CUSTOMER"}),
        ("createPartyRole", {"partyId":party_b,"roleTypeId":"SUPPLIER"}),
        ("createPartyRelationshipType", {"partyRelationshipTypeId":rel_type,"partyRelationshipName":"Synthetic OFBiz issue 29 active "+a.run_id,"description":"Synthetic isolated active relationship fixture","roleTypeIdValidFrom":"CUSTOMER","roleTypeIdValidTo":"SUPPLIER"}),
    ]
    for service, params in setup:
        rec = call_service(c,cookie,service,params); ev["service_calls"].append(rec)
        if rec["http_status"] != "200" or rec["response_message"] != "success":
            ev["halt_reason"] = "un servicio de preparación no devolvió HTTP 200/success"
            save(out,ev); return 2
    t0 = now_utc(c)
    start, end, requested = t0-timedelta(seconds=60), t0+timedelta(seconds=600), t0+timedelta(seconds=120)
    initial = {"partyIdFrom":party_a,"partyIdTo":party_b,"roleTypeIdFrom":"CUSTOMER","roleTypeIdTo":"SUPPLIER","partyRelationshipTypeId":rel_type,"fromDate":fmt(start),"thruDate":fmt(end)}
    rec = call_service(c,cookie,"createPartyRelationship",initial); ev["service_calls"].append(rec)
    if rec["http_status"] != "200" or rec["response_message"] != "success":
        ev["halt_reason"] = "la creación inicial de relación no devolvió HTTP 200/success"
        save(out,ev); return 2
    filters = {"partyIdFrom":party_a,"partyIdTo":party_b,"partyRelationshipTypeId":rel_type}
    before = read_entity(c,cookie,"PartyRelationship",filters)
    neg_before = read_entity(c,cookie,"PartyRelationship",{"partyIdFrom":negative_a,"partyIdTo":negative_b,"partyRelationshipTypeId":rel_type})
    ev["reads"].update({"active_before_update":before,"negative_before_update":neg_before})
    if before["http_status"] != "200" or len(before["rows"]) != 1 or before["rows"][0].get("fromDate") != fmt(start) or before["rows"][0].get("thruDate") != fmt(end):
        ev["halt_reason"] = "la relación sintética inicial no se confirmó por lectura"
        save(out,ev); return 2
    if neg_before["http_status"] != "200" or not neg_before["no_records"]:
        ev["halt_reason"] = "el control negativo no estaba vacío antes de la llamada"
        save(out,ev); return 2
    call_time = now_utc(c)
    ev["fixture"].update({"t0_utc":iso(t0),"service_call_utc":iso(call_time),"effective_from":fmt(start),"effective_thru":fmt(end),"requested_from":fmt(requested),"active_at_call":start<=call_time<end})
    if not ev["fixture"]["active_at_call"]:
        ev["halt_reason"] = "el reloj salió del intervalo declarado antes de la llamada"
        save(out,ev); return 2
    params = {"partyId":party_a,"partyIdFrom":party_a,"partyIdTo":party_b,"roleTypeIdFrom":"CUSTOMER","roleTypeIdTo":"SUPPLIER","partyRelationshipTypeId":rel_type,"fromDate":fmt(requested),"thruDate":fmt(end)}
    update = call_service(c,cookie,"createUpdatePartyRelationshipAndRoles",params)
    ev["service_calls"].append(update)
    if update["http_status"] != "200" or update["response_message"] != "success":
        ev["halt_reason"] = "la llamada compuesta no devolvió HTTP 200/success"
        save(out,ev); return 2
    ev["reads"]["active_after_update"] = read_entity(c,cookie,"PartyRelationship",filters)
    ev["reads"]["negative_after_update"] = read_entity(c,cookie,"PartyRelationship",{"partyIdFrom":negative_a,"partyIdTo":negative_b,"partyRelationshipTypeId":rel_type})
    after, negative_after = ev["reads"]["active_after_update"], ev["reads"]["negative_after_update"]
    if after["http_status"] != "200" or after["rows"] != before["rows"]:
        ev["halt_reason"] = "la lectura posterior no conserva exactamente la fila inicial"
        save(out,ev); return 2
    if negative_after["http_status"] != "200" or not negative_after["no_records"]:
        ev["halt_reason"] = "el control negativo no quedó vacío después de la llamada"
        save(out,ev); return 2
    ev["execution_completed"] = True
    save(out,ev)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
