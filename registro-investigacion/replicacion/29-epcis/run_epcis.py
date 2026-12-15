#!/usr/bin/env python3
"""Reconstrucción sintética local de los controles EPCIS de #104.

Solo lee los artefactos versionados en el commit fijado. XML y JSON-LD usan
resolución cerrada a esos bytes; no se permite resolver recursos externos.
"""
from __future__ import annotations

import copy
import hashlib
import json
import platform
import subprocess
from pathlib import Path
from urllib.parse import urlsplit

from lxml import etree
from jsonschema import Draft7Validator, FormatChecker
from rdflib import Graph, Namespace, URIRef
from rdflib.compare import to_canonical_graph
from rdflib.namespace import RDF, RDFS
from pyshacl import validate as shacl_validate
from pyshacl.errors import ShapeLoadError
import importlib.metadata as metadata


ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
ART = ROOT / "ref/src/EPICS"
MANIFEST = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
PIN = "de739ec91e37f54a3e4d8901e4e73cf47242dce6"
BASE_URL = "https://ref.gs1.org/standards/epcis/2.0.1/"
CONTEXT_URL = BASE_URL + "epcis-context.jsonld"
EPCIS_NS = "urn:epcglobal:epcis:xsd:2"
CBV_URN = "urn:epcglobal:cbv:sdt:"
CBV_WEB = "https://ref.gs1.org/cbv/SDT-"

XSD_FILE_MAP = {
    "epcglobal.xsd": "epcglobal.xsd.xml",
    "StandardBusinessDocumentHeader.xsd": "StandardBusinessDocumentHeader.xsd.xml",
    "DocumentIdentification.xsd": "DocumentIdentification.xsd.xml",
    "Partner.xsd": "Partner.xsd.xml",
    "Manifest.xsd": "Manifest.xsd.xml",
    "BusinessScope.xsd": "BusinessScope.xsd.xml",
    "BasicTypes.xsd": "BasicTypes.xsd.xml",
}
EXPECTED_RESOLVER_NAMES = set(XSD_FILE_MAP)

CBV_TYPES = ("owning_party", "possessing_party", "location")
PARTIES = {"A": "urn:example:party:A", "B": "urn:example:party:B", "C": "urn:example:party:C", "D": "urn:example:party:D"}
LOCATIONS = {"N": "urn:example:location:N", "S": "urn:example:location:S"}
ITEM = "urn:epc:id:sgtin:0614141.107346.2017"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def verify_source_manifest() -> dict[str, object]:
    current = subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    if MANIFEST.get("commit") != PIN or MANIFEST.get("file_count") != 22:
        raise RuntimeError("El manifiesto no fija el commit y el censo de 22 archivos")
    ancestry = subprocess.run(
        ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", PIN, current],
        check=False,
        capture_output=True,
        text=True,
    )
    if ancestry.returncode != 0:
        raise RuntimeError(f"El snapshot fuente {PIN} no es ancestro de HEAD {current}")
    for entry in MANIFEST["files"]:
        path = ROOT / entry["path"]
        content = path.read_bytes()
        if len(content) != entry["bytes"] or sha256(content) != entry["sha256"]:
            raise RuntimeError(f"Integridad distinta: {entry['path']}")
        blob = subprocess.check_output(["git", "-C", str(ROOT), "hash-object", entry["path"]], text=True).strip()
        if blob != entry["git_blob"]:
            raise RuntimeError(f"Git blob distinto: {entry['path']}")
        source_blob = subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", f"{PIN}:{entry['path']}"],
            text=True,
        ).strip()
        if source_blob != entry["git_blob"]:
            raise RuntimeError(f"Blob del snapshot fuente distinto: {entry['path']}")
    return {"head": current, "source_snapshot": PIN, "verified_artifacts": len(MANIFEST["files"])}


class ClosedXSDResolver(etree.Resolver):
    """Resuelve únicamente import/include referidos a los 7 ficheros locales."""

    def __init__(self) -> None:
        super().__init__()
        self.requested: list[str] = []

    def resolve(self, url: str, public_id: str | None, context):
        self.requested.append(url)
        parsed = urlsplit(url)
        name = parsed.path.rsplit("/", 1)[-1]
        expected_url = BASE_URL + name
        if parsed.scheme != "https" or parsed.netloc != "ref.gs1.org" or url != expected_url or name not in XSD_FILE_MAP:
            raise OSError(f"Resolución externa bloqueada: {url}")
        local = ART / XSD_FILE_MAP[name]
        return self.resolve_string(local.read_bytes(), context, base_url=url)


def compile_epcis_xsd(resolver: ClosedXSDResolver) -> etree.XMLSchema:
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False, remove_comments=False)
    parser.resolvers.add(resolver)
    root_bytes = (ART / "epcglobal-epcis-2_0.xsd.xml").read_bytes()
    root = etree.fromstring(root_bytes, parser=parser, base_url=BASE_URL + "epcglobal-epcis-2_0.xsd")
    schema = etree.XMLSchema(etree.ElementTree(root))
    if {urlsplit(u).path.rsplit("/", 1)[-1] for u in resolver.requested} != EXPECTED_RESOLVER_NAMES:
        raise RuntimeError(f"Conjunto de imports/includes inesperado: {resolver.requested}")
    return schema


def event(index: int) -> dict[str, object]:
    if index == 1:
        source = {"owning_party": PARTIES["A"], "possessing_party": PARTIES["A"], "location": LOCATIONS["N"]}
        destination = {"owning_party": PARTIES["A"], "possessing_party": PARTIES["B"], "location": LOCATIONS["S"]}
        time = ("2025-03-03T10:00:00Z", "2025-03-03T10:08:00Z")
    else:
        source = {"owning_party": PARTIES["A"], "possessing_party": PARTIES["B"], "location": LOCATIONS["S"]}
        destination = {"owning_party": PARTIES["C"], "possessing_party": PARTIES["B"], "location": LOCATIONS["S"]}
        time = ("2025-03-07T12:00:00Z", "2025-03-07T12:03:00Z")
    return {
        "type": "ObjectEvent",
        "eventTime": time[0],
        "recordTime": time[1],
        "eventTimeZoneOffset": "+00:00",
        "epcList": [ITEM],
        "action": "OBSERVE",
        "sourceList": [{"type": kind, "source": value} for kind, value in source.items()],
        "destinationList": [{"type": kind, "destination": value} for kind, value in destination.items()],
    }


def build_json_cases() -> dict[str, dict[str, object]]:
    base = {
        "@context": CONTEXT_URL,
        "type": "EPCISDocument",
        "schemaVersion": "2.0",
        "creationDate": "2025-03-07T12:04:00Z",
        "epcisBody": {"eventList": [event(1), event(2)]},
    }
    cases = {"base": copy.deepcopy(base)}
    absent = copy.deepcopy(base)
    absent["epcisBody"]["eventList"][0]["destinationList"] = [
        item for item in absent["epcisBody"]["eventList"][0]["destinationList"] if item["type"] != "owning_party"
    ]
    cases["sin_owning_party_en_destino"] = absent
    discontinuity = copy.deepcopy(base)
    for item in discontinuity["epcisBody"]["eventList"][1]["sourceList"]:
        if item["type"] == "possessing_party":
            item["source"] = PARTIES["D"]
    cases["desfase_posesion_b_a_d"] = discontinuity
    empty = copy.deepcopy(base)
    for item in empty["epcisBody"]["eventList"][0]["destinationList"]:
        if item["type"] == "owning_party":
            item["destination"] = ""
    cases["uri_destino_vacia"] = empty
    missing_type = copy.deepcopy(base)
    for item in missing_type["epcisBody"]["eventList"][0]["destinationList"]:
        if item["type"] == "owning_party":
            del item["type"]
    cases["type_ausente"] = missing_type
    swapped = copy.deepcopy(base)
    for item in swapped["epcisBody"]["eventList"][0]["destinationList"]:
        if item["type"] == "owning_party":
            item["type"] = "location"
    cases["mismo_valor_tipo_location"] = swapped
    custom = copy.deepcopy(base)
    for item in custom["epcisBody"]["eventList"][0]["destinationList"]:
        if item["type"] == "owning_party":
            item["type"] = "https://example.org/vocab/custom-transfer-endpoint"
    cases["tipo_iri_personalizado"] = custom
    return cases


def as_xml(case_doc: dict[str, object], case_name: str) -> bytes:
    ns = "urn:epcglobal:epcis:xsd:2"
    root = etree.Element(f"{{{ns}}}EPCISDocument", nsmap={"epcis": ns}, schemaVersion="2.0", creationDate="2025-03-07T12:04:00Z")
    body = etree.SubElement(root, "EPCISBody")
    event_list = etree.SubElement(body, "EventList")
    for ev in case_doc["epcisBody"]["eventList"]:
        obj = etree.SubElement(event_list, "ObjectEvent")
        for key in ("eventTime", "recordTime", "eventTimeZoneOffset"):
            etree.SubElement(obj, key).text = str(ev[key])
        epcs = etree.SubElement(obj, "epcList")
        for value in ev["epcList"]:
            etree.SubElement(epcs, "epc").text = str(value)
        etree.SubElement(obj, "action").text = str(ev["action"])
        for list_name, value_name, element_name in (("sourceList", "source", "source"), ("destinationList", "destination", "destination")):
            entries = ev.get(list_name, [])
            if not entries:
                continue
            wrapper = etree.SubElement(obj, list_name)
            for entry in entries:
                attrs = {}
                type_value = entry.get("type")
                if type_value is not None:
                    if type_value in CBV_TYPES:
                        attrs["type"] = CBV_URN + type_value
                    else:
                        attrs["type"] = str(type_value)
                node = etree.SubElement(wrapper, element_name, **attrs)
                text = entry.get(value_name)
                if text is not None:
                    node.text = str(text)
    return etree.tostring(root, encoding="UTF-8", xml_declaration=True, pretty_print=True)


def validate_xml(schema: etree.XMLSchema, case_bytes: bytes) -> dict[str, object]:
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    if b"<!DOCTYPE" in case_bytes.upper():
        raise RuntimeError("Fixture XML contiene DOCTYPE")
    root = etree.fromstring(case_bytes, parser=parser)
    valid = schema.validate(root)
    errors = [
        {"domain": e.domain_name, "type": e.type_name, "line": e.line, "message": e.message}
        for e in schema.error_log
    ]
    return {"valid": bool(valid), "errors": errors}


def validate_json_schema(schema: dict[str, object], instance: dict[str, object]) -> dict[str, object]:
    validator = Draft7Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(instance), key=lambda e: (list(map(str, e.absolute_path)), e.message))
    return {
        "valid": not errors,
        "errors": [{"path": list(map(str, e.absolute_path)), "validator": e.validator, "message": e.message} for e in errors],
    }


def term_for_type(kind: str) -> str:
    return CBV_WEB + kind


def graph_from_jsonld(doc: dict[str, object], ctx: dict[str, object]) -> Graph:
    local = copy.deepcopy(doc)
    local["@context"] = ctx
    graph = Graph()
    # JSON-LD context bytes are supplied inline from the pinned local file.
    graph.parse(data=json.dumps(local, ensure_ascii=False), format="json-ld")
    return to_canonical_graph(graph)


def normalize_rdf_term(term) -> str:
    if term is None:
        return ""
    if term.__class__.__name__ == "BNode":
        return "_:blank"
    return term.n3()


def run_shacl(data_graph: Graph, shapes: Graph, ont: Graph) -> dict[str, object]:
    conforms, report_graph, _report_text = shacl_validate(
        data_graph,
        shacl_graph=to_canonical_graph(shapes),
        ont_graph=to_canonical_graph(ont),
        inference="none",
        abort_on_first=False,
        allow_infos=True,
        allow_warnings=True,
        meta_shacl=False,
        advanced=False,
        do_owl_imports=False,
    )
    results = []
    SH = Namespace("http://www.w3.org/ns/shacl#")
    for node in sorted(report_graph.subjects(RDF.type, SH.ValidationResult), key=str):
        row = {}
        for pred, key in (
            (SH.focusNode, "focus"),
            (SH.resultPath, "path"),
            (SH.sourceShape, "shape"),
            (SH.sourceConstraintComponent, "constraint"),
            (SH.value, "value"),
            (SH.resultSeverity, "severity"),
            (SH.resultMessage, "message"),
        ):
            values = list(report_graph.objects(node, pred))
            if values:
                row[key] = sorted(normalize_rdf_term(v) for v in values)
        results.append(row)
    results.sort(key=lambda r: json.dumps(r, sort_keys=True, ensure_ascii=False))
    return {"conforms": bool(conforms), "result_count": len(results), "results": results}


def query_cbv_terms() -> dict[str, dict[str, str]]:
    ttl = ART / "cbv-ontology.ttl.ttl"
    graph = Graph().parse(data=ttl.read_bytes(), format="turtle")
    cbv = Namespace("https://ref.gs1.org/cbv/")
    rows = {}
    for local in CBV_TYPES:
        subject = URIRef(str(cbv) + "SDT-" + local)
        rows[local] = {
            "uri": str(subject),
            "label": str(graph.value(subject, RDFS.label)),
            "comment": str(graph.value(subject, RDFS.comment)),
        }
        if rows[local]["label"] == "None" or rows[local]["comment"] == "None":
            raise RuntimeError(f"Definición CBV no encontrada: {subject}")
    return rows


def main() -> None:
    status = verify_source_manifest()
    resolver = ClosedXSDResolver()
    xsd = compile_epcis_xsd(resolver)
    json_schema = json.loads((ART / "epcis-json-schema.json").read_text(encoding="utf-8"))
    if json_schema.get("$id") != BASE_URL + "epcis-json-schema.json" or json_schema.get("$schema") != "http://json-schema.org/draft-07/schema#":
        raise RuntimeError("ID o dialecto JSON Schema inesperado")
    for uri in _external_refs(json_schema):
        if not uri.startswith("#/"):
            raise RuntimeError(f"Referencia JSON Schema externa bloqueada: {uri}")
    ctx_document = json.loads((ART / "epcis-context.jsonld.jsonld").read_text(encoding="utf-8"))
    ctx = ctx_document["@context"]
    shapes = Graph().parse(data=(ART / "epcis-shacl.ttl.ttl").read_bytes(), format="turtle")
    ont = Graph()
    ont.parse(data=(ART / "epcis-ontology.ttl.ttl").read_bytes(), format="turtle")
    ont.parse(data=(ART / "cbv-ontology.ttl.ttl").read_bytes(), format="turtle")

    cases = build_json_cases()
    descriptions = {
        "base": "Dos eventos; A conserva la propiedad, B tiene posesión física temporal y la ubicación pasa de N a S.",
        "sin_owning_party_en_destino": "Se omite solo la entrada owning_party de destino en el primer evento; las demás entradas permanecen.",
        "desfase_posesion_b_a_d": "La posesión de destino del primer evento es B y la posesión de origen del segundo se cambia a D.",
        "uri_destino_vacia": "Se conserva la entrada owning_party pero su identificador de destino queda como cadena vacía.",
        "type_ausente": "Se conserva el identificador de destino y se elimina solo su atributo type.",
        "mismo_valor_tipo_location": "Se conserva el identificador party:A, pero la etiqueta owning_party se sustituye por location.",
        "tipo_iri_personalizado": "Se reemplaza un tipo CBV por un IRI sintético externo, sin declarar que sea término CBV.",
    }
    expected_names = set(cases)
    for folder in (HERE / "fixtures/xml", HERE / "fixtures/json"):
        folder.mkdir(parents=True, exist_ok=True)
    case_results = {}
    data_graphs = {name: graph_from_jsonld(doc, ctx) for name, doc in cases.items()}
    shacl_block = None
    try:
        # Se invoca una vez con el caso base. Si el parser rechaza el grafo de
        # formas, no se repite por fixture: ningún caso habría llegado a validarse.
        run_shacl(data_graphs["base"], shapes, ont)
    except ShapeLoadError as exc:
        shacl_block = {"type": type(exc).__name__, "message": str(exc)}
    for name, doc in cases.items():
        xml_bytes = as_xml(doc, name)
        json_bytes = (json.dumps(doc, indent=2, ensure_ascii=False) + "\n").encode()
        xml_path = HERE / "fixtures/xml" / f"{name}.xml"
        json_path = HERE / "fixtures/json" / f"{name}.json"
        xml_path.write_bytes(xml_bytes)
        json_path.write_bytes(json_bytes)
        xres = validate_xml(xsd, xml_bytes)
        jres = validate_json_schema(json_schema, doc)
        dgraph = data_graphs[name]
        sres = (
            {"status": "bloqueado_antes_de_evaluar_fixture", **shacl_block}
            if shacl_block is not None
            else run_shacl(dgraph, shapes, ont)
        )
        case_results[name] = {
            "purpose": descriptions[name],
            "fixture_sha256": {"xml": sha256(xml_bytes), "json": sha256(json_bytes)},
            "xml_xsd": xres,
            "json_schema_draft7": jres,
            "jsonld_shacl": {**sres, "data_graph_triples": len(dgraph)},
        }
    cbv_terms = query_cbv_terms()
    out = {
        "classification": "reconstrucción local nueva; no son trazas ni datos XML históricos de #104",
        "source": {**status, "commit": PIN, "directory": "ref/src/EPICS", "source_files": 22},
        "runtime": {
            "python": platform.python_version(),
            "lxml": metadata.version("lxml"),
            "libxml2": ".".join(map(str, etree.LIBXML_VERSION)),
            "jsonschema": metadata.version("jsonschema"),
            "rdflib": metadata.version("rdflib"),
            "pyshacl": metadata.version("pyshacl"),
            "owlrl": metadata.version("owlrl"),
            "format_checkers": sorted(FormatChecker().checkers.keys()),
        },
        "resolver": {
            "xml": "HTTPS/DTD/red externa bloqueados; imports/includes resueltos solo a bytes locales por URI exacta",
            "xml_locations": resolver.requested,
            "json_schema": "solo referencias internas #/; toda referencia externa produce error",
            "jsonld": "contexto local embebido desde epcis-context.jsonld.jsonld; sin document loader ni red",
            "turtle": "parseo de TTL local; owl:imports no se sigue",
            "shacl": {"inference": "none", "do_owl_imports": False, "advanced": False},
        },
        "shape_counts": {"shacl_triples": len(shapes), "ontology_triples_epcis_cbv": len(ont)},
        "shacl_execution": {
            "status": "bloqueado_al_cargar_formas" if shacl_block is not None else "ejecutado",
            "attempted_on": "base" if shacl_block is not None else None,
            "exception": shacl_block,
            "diagnostic_localizers": [
                "ref/src/EPICS/epcis-shacl.ttl.ttl:634-647 (SourceListShape y DestinationListShape se declaran NodeShape con sh:path)"
            ] if shacl_block is not None else [],
        },
        "cbv_source_destination_terms": cbv_terms,
        "cases": case_results,
    }
    (HERE / "results" / "results.json").write_text(json.dumps(out, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False, sort_keys=True))


def _external_refs(value):
    if isinstance(value, dict):
        for key, val in value.items():
            if key == "$ref" and isinstance(val, str):
                yield val
            yield from _external_refs(val)
    elif isinstance(value, list):
        for val in value:
            yield from _external_refs(val)


if __name__ == "__main__":
    main()
