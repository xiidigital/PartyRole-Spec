#!/usr/bin/env python3
"""Count explicit OCS OWL class declarations without resolving imports."""

import json
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OWL_FILE = ROOT / "ref/pub/owl/SRC-0176_hlaszny-ocs-ontology-v1-002.owl"
OWL_NS = "http://www.w3.org/2002/07/owl#"
RDF_NS = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"
RDFS_NS = "http://www.w3.org/2000/01/rdf-schema#"
RDF_ABOUT = f"{{{RDF_NS}}}about"
RDF_ID = f"{{{RDF_NS}}}ID"
RDF_RESOURCE = f"{{{RDF_NS}}}resource"
LOCAL_BASE = "https://www.edithlaszny.eu/OCS/data/"


def main() -> None:
    root = ET.parse(OWL_FILE).getroot()
    class_elements = root.findall(f".//{{{OWL_NS}}}Class")
    iris = [element.get(RDF_ABOUT) or element.get(RDF_ID) for element in class_elements]
    typed_descriptions = [
        element
        for element in root.findall(f".//{{{RDF_NS}}}Description")
        if any(
            child.tag == f"{{{RDF_NS}}}type"
            and child.get(RDF_RESOURCE) == f"{OWL_NS}Class"
            for child in element
        )
    ]
    imports = sorted(
        element.get(RDF_RESOURCE)
        for element in root.findall(f".//{{{OWL_NS}}}imports")
        if element.get(RDF_RESOURCE)
    )
    result = {
        "artifact": "SRC-0176 OCS OWL version 1-002",
        "path": "ref/pub/owl/SRC-0176_hlaszny-ocs-ontology-v1-002.owl",
        "method": "Count explicit owl:Class elements in the RDF/XML file; do not dereference owl:imports.",
        "owl_class_elements": len(class_elements),
        "distinct_named_iris": len({iri for iri in iris if iri}),
        "anonymous_owl_class_elements": sum(iri is None for iri in iris),
        "rdf_description_typed_owl_class_elements": len(typed_descriptions),
        "distinct_iris_in_local_ocs_namespace": sum(
            iri.startswith(LOCAL_BASE) for iri in set(iri for iri in iris if iri)
        ),
        "imports_not_resolved": imports,
        "limit": "This is a file-local declaration count for OWL v1-002, not a count including imported BFO and not a count claimed by the related v1-001 descriptive PDF.",
    }
    out = HERE / "conteo-owl.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
