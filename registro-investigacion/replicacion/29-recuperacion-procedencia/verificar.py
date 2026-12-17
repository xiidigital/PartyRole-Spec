#!/usr/bin/env python3
"""Control sintético de recuperación de IDs mediante procedencia externa."""
import hashlib
import json
import sys
import xml.etree.ElementTree as ET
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

    # Negativo 1: comprueba los identificadores en el XML real, no en un
    # diccionario construido aparte. La inspección es sintáctica y no valida XSD.
    ns = {
        "cbc": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        "cac": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
    }
    xml_root = ET.fromstring(projection["fragmento_xml"])
    xml_document_id = xml_root.findtext("cbc:ID", default="", namespaces=ns).strip()
    supplier = xml_root.find("cac:AccountingSupplierParty", ns)
    party_id_node = xml_root.find(
        "cac:AccountingSupplierParty/cac:Party/cac:PartyIdentification/cbc:ID", ns
    )
    assert supplier is not None and party_id_node is not None and party_id_node.text
    xml_party_id = party_id_node.text.strip()
    assert xml_document_id == projection["document_id"]
    assert xml_party_id == projection["party_id"]
    xml_identifier_values = [
        (node.text or "").strip()
        for node in xml_root.iter()
        if node.tag == f"{{{ns['cbc']}}}ID" and (node.text or "").strip()
    ]
    xml_values_and_attributes = {
        value
        for node in xml_root.iter()
        for value in [(node.text or "").strip(), *node.attrib.values()]
        if value
    }
    source_ids = sorted(records)
    source_ids_present = [source_id for source_id in source_ids if source_id in xml_values_and_attributes]
    assert not source_ids_present
    assert all(source_id not in projection["fragmento_xml"] for source_id in source_ids)
    message_only = {
        "document_id": xml_document_id,
        "ruta_id_parte": projection["ruta"],
        "funcion_documental": supplier.tag.rsplit("}", 1)[-1],
        "party_id": xml_party_id,
        "identificadores_cbc_id_en_fragmento": xml_identifier_values,
        "ids_asignacion_fuente_presentes": source_ids_present,
    }
    negative_message = {
        "id": "N1-solo-mensaje",
        "estado": "no_recuperable_desde_mensaje",
        "mensaje_inspeccionado_desde_xml": message_only,
        "ids_registros_fuente_recuperados": [],
        "razon": "El XML parseado contiene el ID documental y el ID de parte, pero ninguno de los IDs de asignación fuente; no incluye la tabla externa.",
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

    # Control metamórfico: cambia solo el fragmento, deja fija la tabla y
    # confirma que la huella exacta ya no selecciona su fila. Esto compara bytes,
    # no semántica ni equivalencia XML.
    original_xml = projection["fragmento_xml"]
    assert original_xml.count("P-17") == 1
    mutated_xml = original_xml.replace("P-17", "P-18", 1)
    ET.fromstring(mutated_xml)  # sigue siendo XML parseable; no valida esquema
    mutated_fingerprint = hashlib.sha256(mutated_xml.encode("utf-8")).hexdigest()
    assert mutated_fingerprint != fingerprint
    mutation_matches = [
        row for row in data["tabla_correspondencia"]["filas"]
        if (row["document_id"], row["ruta"], row["fragmento_sha256"])
        == (projection["document_id"], projection["ruta"], mutated_fingerprint)
    ]
    assert not mutation_matches and len(data["tabla_correspondencia"]["filas"]) == 1
    mutation_control = {
        "id": "M1-fragmento-cambiado-tabla-fija",
        "estado": "sin_coincidencia_de_clave_exacta",
        "fragmento_mutado_parseable": True,
        "huella_original_sha256": fingerprint,
        "huella_mutada_sha256": mutated_fingerprint,
        "filas_en_tabla_sin_cambios": len(data["tabla_correspondencia"]["filas"]),
        "coincidencias_para_clave_mutada": len(mutation_matches),
        "limite": "La huella detecta un cambio de bytes; no determina equivalencia XML ni valida UBL XSD.",
    }

    result = {
        "version_fixture": data["version_fixture"],
        "sintetico": data["sintetico"],
        "huella_fragmento_sha256": fingerprint,
        "casos": [positive, negative_message, negative_ambiguous],
        "control_mutacion": mutation_control,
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
