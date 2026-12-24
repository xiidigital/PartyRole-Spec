#!/usr/bin/env python3
"""Comprueba dos pérdidas direccionales sintéticas, sin dependencias externas."""
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path


def iso_date(s):
    return date.fromisoformat(s[:10])


def valid_on(valid_for, day):
    # Comparación de fixture sobre fechas; no interpreta semántica normativa de intervalos.
    return iso_date(valid_for["startDateTime"]) <= day <= iso_date(valid_for["endDateTime"])


def invoice_fragment(factura, assignment):
    # Resolución de identidad y correspondencia de etiqueta son supuestos explícitos del fixture.
    assert assignment["engagedParty"] == factura["partyId"], "La identidad entre TMF y UBL requiere el enlace externo del fixture."
    role_to_element = {"Supplier": "AccountingSupplierParty"}
    assert role_to_element[assignment["role"]] == factura["elemento_funcion"], "La traducción de la función es una regla sintética local."
    # XML ilustrativo de una ruta UBL; no ejecuta validación XSD ni reglas de perfil.
    return (
        '<Invoice xmlns="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2" '
        'xmlns:cac="urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2" '
        'xmlns:cbc="urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2">'
        f'<cbc:ID>{factura["id"]}</cbc:ID>'
        f'<cbc:IssueDate>{factura["issueDate"]}</cbc:IssueDate>'
        '<cac:AccountingSupplierParty><cac:Party><cac:PartyIdentification>'
        f'<cbc:ID schemeID="{factura["partyIdScheme"]}">{factura["partyId"]}</cbc:ID>'
        '</cac:PartyIdentification></cac:Party></cac:AccountingSupplierParty></Invoice>'
    )


def org_to_tmf_projection(membership):
    period = membership["memberDuring"]
    return {
        "@type": "PartyRole",
        "role": membership["role_label"],
        "engagedParty": {"@type": "PartyRef", "id": membership["member"].rsplit(":", 1)[-1]},
        "validFor": {
            "startDateTime": period["start"] + "T00:00:00Z",
            "endDateTime": period["end"] + "T23:59:59Z"
        }
    }


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    c1, c2 = data["casos"]
    issue_day = iso_date(c1["fecha_documento"])
    eligible = [a for a in c1["asignaciones_tmf669"] if valid_on(a["validFor"], issue_day)]
    assert len(eligible) == 2, "El fixture requiere exactamente dos asignaciones vigentes a la fecha del documento."
    ubls = [invoice_fragment(c1["factura"], a) for a in eligible]
    assert ubls[0] == ubls[1], "Las proyecciones documentales deben coincidir byte a byte."
    assert all(a["id"] not in ubls[0] and a["contexto_externo"] not in ubls[0] for a in eligible)

    memberships = c2["membresias_org"]
    projections = [org_to_tmf_projection(m) for m in memberships]
    assert len(memberships) == 2 and memberships[0]["organization"] != memberships[1]["organization"]
    assert memberships[0]["iri"] != memberships[1]["iri"]
    assert projections[0] == projections[1], "La proyección parcial debe colapsar los dos contextos de ORG."
    assert "organization" not in projections[0] and "id" not in projections[0]

    result = {
        "version_fixture": data["version_fixture"],
        "casos": [
            {
                "id": c1["id"],
                "fuente": "TMF669 PartyRole v5.0.0 (instancias sintéticas)",
                "destino": "fragmento UBL 2.1 Invoice sintético",
                "fecha_documento": c1["fecha_documento"],
                "asignaciones_vigentes_en_fecha": [a["id"] for a in eligible],
                "conteo_asignaciones_vigentes": len(eligible),
                "reglas_de_enlace_externo": ["TMF engagedParty.id P-17 = UBL PartyIdentification/ID P-17", "TMF role Supplier → UBL AccountingSupplierParty; regla sintética, no norma"],
                "salidas_documentales_identicas": ubls[0] == ubls[1],
                "fragmento_ubl": ubls[0],
                "datos_no_recuperables_desde_el_fragmento": ["PartyRole.id", "contexto_externo", "validFor de cada asignación", "autoridad", "si ocurrió el suministro"],
                "dato_documental_observable": "AccountingSupplierParty para esta factura y fecha de emisión"
            },
            {
                "id": c2["id"],
                "fuente": "W3C ORG 2014 Membership (instancias sintéticas)",
                "destino": "proyección parcial al subconjunto TMF669 PartyRole especificado en entrada.json",
                "membership_iris": [m["iri"] for m in memberships],
                "organizaciones_origen": [m["organization"] for m in memberships],
                "salidas_partyrole": projections,
                "salidas_identicas": projections[0] == projections[1],
                "datos_omitidos_por_esta_regla_de_proyeccion": ["Membership IRI", "org:organization", "URI de org:Role"],
                "nota": "No implica que TMF669 no pueda transportar relaciones o identificadores; no se asignó una correspondencia semántica para ello."
            }
        ],
        "conclusion": "Ambas proyecciones son muchos-a-uno bajo las reglas explícitas del fixture. La información perdida no puede recuperarse invirtiendo solo la salida; requiere enlaces o datos de origen externos.",
        "limites": [
            "Datos y transformaciones sintéticos; no son un mapeo normativo ni una recomendación de conformidad.",
            "El fragmento UBL se usa para identificar una función declarada en un documento; no se valida contra XSD ni EN 16931.",
            "No se infiere ejercicio general, autoridad, mandato legal, vacancia ni equivalencia entre vocabularios.",
            "Las fechas se comparan localmente para el fixture; no se prueba una política de intervalos de producto."
        ]
    }
    sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python3 verificar.py entrada.json")
    main(sys.argv[1])
