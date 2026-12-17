#!/usr/bin/env python3
"""Control sintético de recuperación de IDs mediante procedencia externa."""
import hashlib
import json
import sys
from pathlib import Path


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    projection = data["proyeccion"]
    records = {r["id"]: r for r in data["registros_fuente"]}
    fingerprint = hashlib.sha256(projection["fragmento_xml"].encode("utf-8")).hexdigest()
    exact_key = (projection["document_id"], projection["ruta"], fingerprint)
    matching = [
        row for row in data["tabla_correspondencia"]["filas"]
        if (row["document_id"], row["ruta"], row["fragmento_sha256"]) == exact_key
    ]
    assert len(matching) == 1, "La correspondencia positiva debe tener una única fila para la clave compuesta."
    declared_ids = matching[0]["ids_registros_fuente_asociados"]
    assert len(declared_ids) == len(set(declared_ids)) and all(i in records for i in declared_ids)

    # Positivo: recuperar el conjunto que la tabla sintética asocia a la salida.
    recovered = [records[i] for i in sorted(declared_ids)]
    positive = {
        "id": "P1-clave-exacta-con-procedencia",
        "estado": "conjunto_registrado_recuperado",
        "version_tabla": data["tabla_correspondencia"]["version"],
        "clave": {
            "document_id": projection["document_id"],
            "ruta": projection["ruta"],
            "fragmento_sha256": fingerprint,
        },
        "ids_registros_fuente_recuperados": sorted(declared_ids),
        "registros_fuente": recovered,
        "asignacion_que_realmente_participo": "no inferida",
        "autoridad": "no inferida",
        "vigencia_efectiva_para_el_hecho": "no inferida",
    }

    # Negativo 1: el mensaje contiene solo identidad documental y función.
    message_only = {
        "document_id": projection["document_id"],
        "ruta": projection["ruta"],
        "party_id": projection["party_id"],
        "funcion_documental": projection["funcion_documental"],
    }
    assert not any(k.startswith("source_record") or k.startswith("ids_") for k in message_only)
    negative_message = {
        "id": "N1-solo-mensaje",
        "estado": "no_recuperable_desde_mensaje",
        "mensaje": message_only,
        "ids_registros_fuente_recuperados": [],
        "razon": "El fragmento no incluye IDs TMF ni la tabla externa de correspondencia.",
        "asignacion_que_realmente_participo": "no inferida",
    }

    # Negativo 2: la clave ambigua devuelve dos filas, no una relación exacta al documento.
    table = data["tabla_clave_ambigua"]
    ambiguous = [
        row for row in table["filas"]
        if row["party_id"] == projection["party_id"]
        and row["role_label"] == "Supplier"
    ]
    candidate_ids = sorted({row["source_record_id"] for row in ambiguous})
    assert len(ambiguous) == 2 and candidate_ids == ["PR-A", "PR-B"]
    negative_ambiguous = {
        "id": "N2-clave-ambigua",
        "estado": "ambiguo_sin_enlace_exacto_al_documento",
        "version_tabla": table["version"],
        "clave_consultada": {"party_id": projection["party_id"], "role_label": "Supplier"},
        "ids_candidatos": candidate_ids,
        "ids_registros_fuente_recuperados_como_vinculo_exacto": [],
        "razon": "La clave coincide con ambas asignaciones y no identifica una fila de procedencia del documento.",
        "asignacion_que_realmente_participo": "no inferida",
    }

    result = {
        "version_fixture": data["version_fixture"],
        "sintetico": data["sintetico"],
        "huella_fragmento_sha256": fingerprint,
        "casos": [positive, negative_message, negative_ambiguous],
        "limites": [
            "La tabla y las filas son supuestos sintéticos; el resultado verifica solo su consistencia interna.",
            "Recuperar el conjunto de IDs registrado no determina cuál asignación participó en la factura.",
            "Se muestran los intervalos almacenados en los registros, pero no se evalúa su vigencia efectiva.",
            "No se infiere ejercicio, autoridad, mandato, cumplimiento ni identidad legal.",
            "No valida UBL XSD, TMF669 ni el comportamiento de un sistema externo.",
        ],
    }
    sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 verificar.py entrada.json")
    main(sys.argv[1])
