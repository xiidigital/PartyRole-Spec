#!/usr/bin/env python3
"""Deriva una lectura SHACL local; no altera ni reemplaza el artefacto GS1."""
from __future__ import annotations
import hashlib, json, logging, platform, re, sys
import importlib.util
from collections import Counter
from importlib.metadata import version
from pathlib import Path
from rdflib import BNode, Graph, Literal, Namespace, RDF, URIRef
from pyshacl import validate
from pyshacl.errors import ReportableRuntimeError

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
PACKAGE = REPO / "registro-investigacion/replicacion/29-epcis"
ART = REPO / "ref/src/EPICS"
SOURCE = ART / "epcis-shacl.ttl.ttl"
CONTEXT = ART / "epcis-context.jsonld.jsonld"
SOURCE_SHA = "7db2547a7a55e7d6e6f19c0ad472d1f0987ef19f3d04a43b195bca55c0cc7f42"
CONTEXT_SHA = "5056c65f991425b1d3a35e35edf4f7d0c7ff56cf688c2912b930f93494713737"
SH = Namespace("http://www.w3.org/ns/shacl#")
EP = Namespace("https://ref.gs1.org/epcis/")
CBV = Namespace("https://ref.gs1.org/cbv/")
RDF_NS = Namespace("http://www.w3.org/1999/02/22-rdf-syntax-ns#")
logging.disable(logging.CRITICAL)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def triple_line(t) -> str:
    return " ".join(x.n3() for x in t) + " ."


def canonical_bytes(graph: Graph) -> bytes:
    # Solo se necesita serializar un hash estable; la salida no copia el grafo entero.
    from rdflib.compare import to_canonical_graph
    cg = to_canonical_graph(graph)
    return ("\n".join(sorted(triple_line(t) for t in cg)) + "\n").encode()


def parse_findings(error: Exception) -> list[dict[str, str]]:
    text = str(error)
    rows = []
    for block in text.split("Constraint Violation in ")[1:]:
        first = block.splitlines()[0]
        component = first.split(" (", 1)[0].strip()
        def field(name: str) -> str:
            m = re.search(rf"\n\s*{re.escape(name)}: ([^\n]+)", "\n" + block)
            return m.group(1).strip() if m else ""
        rows.append({"constraint_component": component.rsplit("#", 1)[-1],
                     "focus_node": field("Focus Node"), "result_path": field("Result Path"),
                     "message": field("Message")})
    return sorted(rows, key=lambda r: (r["constraint_component"], r["result_path"], r["focus_node"], r["message"]))


def derive(source: Graph) -> tuple[Graph, list[dict[str, str]]]:
    out = Graph()
    for t in source:
        out.add(t)
    ops: list[dict[str, str]] = []
    removed: set[tuple] = set()
    added: set[tuple] = set()
    # SHACL shapes with a path are property shapes. Re-type only those explicitly
    # declared NodeShape; preserve every path, cardinality and nested constraint.
    path_nodes = sorted(set(out.subjects(RDF.type, SH.NodeShape)) & set(out.subjects(SH.path, None)), key=str)
    for node in path_nodes:
        before = (node, RDF.type, SH.NodeShape); after = (node, RDF.type, SH.PropertyShape)
        out.remove(before); out.add(after)
        removed.add(before); added.add(after)
        ops.append({"kind": "retype_path_shape", "remove": triple_line(before), "add": triple_line(after), "subject": str(node)})
    # A node constraint cannot target a shape that declares a path. Attach that
    # shape as a property constraint at its own path, retaining the path-bearing shape.
    for parent, target in sorted(list(out.subject_objects(SH.node)), key=lambda p: (str(p[0]), str(p[1]))):
        if list(out.objects(target, SH.path)):
            before = (parent, SH.node, target); after = (parent, SH.property, target)
            out.remove(before); out.add(after)
            removed.add(before); added.add(after)
            ops.append({"kind": "node_to_property_for_path", "remove": triple_line(before), "add": triple_line(after), "subject": str(parent), "target": str(target)})
    # A NodeShape without a path was incorrectly attached as a PropertyShape.
    # Keep its node-level disjunction as sh:node; do not invent a path.
    for parent, target in sorted(list(out.subject_objects(SH.property)), key=lambda p: (str(p[0]), str(p[1]))):
        if (target, RDF.type, SH.NodeShape) in out and not list(out.objects(target, SH.path)):
            before = (parent, SH.property, target); after = (parent, SH.node, target)
            out.remove(before); out.add(after)
            removed.add(before); added.add(after)
            ops.append({"kind": "property_to_node_without_invented_path", "remove": triple_line(before), "add": triple_line(after), "subject": str(parent), "target": str(target)})
    return out, ops, removed, added


def role_graph_from_fixture(path: Path, context: dict) -> Graph:
    doc = json.loads(path.read_text(encoding="utf-8"))
    doc["@context"] = context
    # JSON-LD expansion uses only the inline, pinned context; no document loader.
    graph = Graph().parse(data=json.dumps(doc, ensure_ascii=False), format="json-ld")
    # Apply the source context's scoped term definition explicitly to source/destination
    # `type` fields. RDFLib's local expansion emits these scoped values as rdf:type;
    # the committed context maps them to epcis:sourceOrDestinationType instead.
    for event_doc in doc["epcisBody"]["eventList"]:
        matches = [s for s in graph.subjects(EP.eventTime, None) if str(graph.value(s, EP.eventTime)) == event_doc["eventTime"]]
        if len(matches) != 1:
            raise RuntimeError(f"No se identifica unívocamente el evento de {path.name}")
        event_node = matches[0]
        for list_name, value_key in (("sourceList", "source"), ("destinationList", "destination")):
            available = set(graph.objects(event_node, EP[list_name]))
            for row in event_doc.get(list_name, []):
                role = row.get("type"); ident = row.get(value_key)
                candidates = [n for n in available
                              if (ident == "" or ident is None or (n, EP.sourceOrDestination, URIRef(ident)) in graph)
                              and ((role is None and not list(graph.objects(n, RDF_NS.type))) or
                                   (role is not None and any(str(t).rsplit("/", 1)[-1] == role or str(t) == role for t in graph.objects(n, RDF_NS.type))))]
                if len(candidates) != 1:
                    raise RuntimeError(f"No se identifica una entrada {list_name} única: {row}")
                node = candidates[0]; available.remove(node)
                for old in list(graph.objects(node, RDF_NS.type)):
                    graph.remove((node, RDF_NS.type, old))
                if role is not None:
                    mapped = URIRef(role) if role.startswith(("http://", "https://", "urn:")) else CBV["SDT-" + role]
                    graph.add((node, EP.sourceOrDestinationType, mapped))
    return graph


def clone(graph: Graph) -> Graph:
    g = Graph()
    for t in graph: g.add(t)
    return g


def result_rows(report: Graph) -> list[dict[str, str]]:
    rows = []
    for result in report.subjects(RDF.type, SH.ValidationResult):
        def val(pred):
            x = report.value(result, pred)
            if x is None: return ""
            return "_:blank" if isinstance(x, BNode) else str(x)
        rows.append({"focus_node": val(SH.focusNode), "result_path": val(SH.resultPath),
                     "source_shape": val(SH.sourceShape), "component": val(SH.sourceConstraintComponent),
                     "message": val(SH.resultMessage), "value": val(SH.value)})
    return sorted(rows, key=lambda r: tuple(r.values()))


def validate_case(name: str, graph: Graph, shapes: Graph, expected: bool | None, note: str = "") -> dict:
    conforms, report, _ = validate(data_graph=graph, shacl_graph=clone(shapes), inference="none",
                                    do_owl_imports=False, meta_shacl=False, advanced=False,
                                    abort_on_first=False)
    rows = result_rows(report)
    return {"case": name, "expected_conforms": expected, "actual_conforms": bool(conforms),
            "expectation_met": None if expected is None else bool(conforms) == expected, "data_graph_triples": len(graph),
            "result_count": len(rows), "results": rows, "interpretation_limit": note}


def revalidate_xsd_memory() -> dict:
    """Reejecuta XSD solo en memoria mediante el runner ya versionado."""
    runner_path = PACKAGE / "run_epcis.py"
    spec = importlib.util.spec_from_file_location("epcis_source_runner", runner_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("No se pudo cargar el runner XSD versionado")
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    verification = module.verify_source_manifest()
    resolver = module.ClosedXSDResolver(); schema = module.compile_epcis_xsd(resolver)
    rows = []
    for fixture in sorted((PACKAGE / "fixtures/json").glob("*.json")):
        doc = json.loads(fixture.read_text(encoding="utf-8"))
        xml = module.as_xml(doc, fixture.stem)
        observed = module.validate_xml(schema, xml)
        rows.append({"case": fixture.stem, "fixture_json_sha256": sha(fixture.read_bytes()),
                     "generated_xml_sha256": sha(xml), "valid": bool(observed["valid"]),
                     "errors": observed.get("errors", [])})
    return {"classification": "reconstrucción local nueva por el runner versionado; no reproduce fixtures históricos de #104",
            "source_snapshot": verification["source_snapshot"], "checkout_head": verification["head"],
            "verified_artifact_count": verification["verified_artifacts"],
            "xsd_path": str((ART / "epcglobal-epcis-2_0.xsd.xml").relative_to(REPO)),
            "xsd_sha256": sha((ART / "epcglobal-epcis-2_0.xsd.xml").read_bytes()),
            "root_version": "2.0", "target_namespace": "urn:epcglobal:epcis:xsd:2",
            "runtime": {"lxml": version("lxml"), "libxml2": ".".join(map(str, module.etree.LIBXML_VERSION))},
            "resolver_imports": sorted({u.rsplit("/", 1)[-1] for u in resolver.requested}),
            "cases": rows, "totals": {"cases": len(rows), "valid": sum(x["valid"] for x in rows),
                                       "invalid": sum(not x["valid"] for x in rows)}}


def main() -> None:
    source_bytes = SOURCE.read_bytes(); context_bytes = CONTEXT.read_bytes()
    if sha(source_bytes) != SOURCE_SHA or sha(context_bytes) != CONTEXT_SHA:
        raise SystemExit("Huella de entrada distinta; se detiene sin derivar")
    original = Graph().parse(data=source_bytes, format="turtle")
    parsed_triples = len(original)
    try:
        validate(data_graph=Graph(), shacl_graph=original, inference="none", do_owl_imports=False,
                 meta_shacl=True, advanced=False, abort_on_first=False)
        original_meta = {"conforms": True, "findings": []}
    except ReportableRuntimeError as exc:
        findings = parse_findings(exc)
        original_meta = {"conforms": False, "finding_count": len(findings),
                         "counts_by_component_and_path": dict(sorted(Counter(f"{r['constraint_component']} @ {r['result_path'].rsplit('#',1)[-1]}" for r in findings).items())),
                         "findings": findings}
    if original_meta.get("finding_count") != 32:
        raise SystemExit(f"El diagnóstico del original cambió: {original_meta.get('finding_count')}")
    original_path_nodes = sorted(set(original.subjects(RDF.type, SH.NodeShape)) & set(original.subjects(SH.path, None)), key=str)
    derived, operations, removed, added = derive(original)
    if set(original) - set(derived) != removed or set(derived) - set(original) != added:
        raise SystemExit("El diff del grafo excede las operaciones enumeradas")
    # No se borra ni altera ningún parámetro de restricción: solo cambian las
    # declaraciones de tipo de forma y las relaciones de aplicación enumeradas.
    structural = {RDF.type, SH.node, SH.property}
    source_nonstruct = {(s,p,o) for s,p,o in original if p not in structural}
    derived_nonstruct = {(s,p,o) for s,p,o in derived if p not in structural}
    if source_nonstruct != derived_nonstruct:
        raise SystemExit("Cambió un triple no estructural; derivación rechazada")
    # Graph-shape sanity independent of MetaSHACL.
    path_node_remains = [str(n) for n in set(derived.subjects(RDF.type, SH.NodeShape)) if list(derived.objects(n, SH.path))]
    node_path_targets = [str(n) for n in set(derived.objects(None, SH.node)) if list(derived.objects(n, SH.path))]
    property_targets_without_single_path = [str(n) for n in set(derived.objects(None, SH.property)) if len(list(derived.objects(n, SH.path))) != 1]
    if path_node_remains or node_path_targets or property_targets_without_single_path:
        raise SystemExit("Quedó una forma path/tipo o una referencia SHACL inconsistente")
    meta_validation_graph = clone(derived)
    meta_before_triples = len(meta_validation_graph)
    meta_conf, meta_report, meta_text = validate(data_graph=Graph(), shacl_graph=meta_validation_graph,
            inference="none", do_owl_imports=False, meta_shacl=True, advanced=False, abort_on_first=False)
    if not meta_conf:
        raise SystemExit("MetaSHACL no acepta el grafo derivado")
    meta_added = sorted(set(meta_validation_graph) - set(derived), key=lambda t: tuple(map(str, t)))
    if len(derived) != len(original):
        raise SystemExit("La validación MetaSHACL alteró la copia de derivación")
    context_doc = json.loads(context_bytes.decode("utf-8"))["@context"]
    fixture_dir = PACKAGE / "fixtures/json"
    fixture_paths = sorted(fixture_dir.glob("*.json"))
    if len(fixture_paths) != 7:
        raise SystemExit(f"Se esperaban 7 fixtures existentes, hay {len(fixture_paths)}")
    fixture_hashes = {p.name: sha(p.read_bytes()) for p in fixture_paths}
    cases = []
    built = {}
    limits = {
        "uri_destino_vacia.json": "El valor vacío no genera un término de extremo identificable en esta expansión; resultado conforme no prueba aceptación de un IRI vacío. El control RDF literal vacío se ejecuta aparte.",
        "desfase_posesion_b_a_d.json": "La forma valida cada evento; no expresa continuidad entre eventos.",
        "sin_owning_party_en_destino.json": "No hay restricción que exija el tipo owning_party en toda lista destino.",
        "mismo_valor_tipo_location.json": "La forma no acredita que el identificador pertenezca a una ubicación ni valida identidad jurídica.",
        "tipo_iri_personalizado.json": "El patrón estructural acepta un IRI personalizado; no implica término CBV ni equivalencia semántica.",
    }
    fixture_expectations = {"base": True, "desfase_posesion_b_a_d": True,
        "mismo_valor_tipo_location": True, "sin_owning_party_en_destino": True,
        "tipo_iri_personalizado": True, "type_ausente": False, "uri_destino_vacia": None}
    for p in fixture_paths:
        graph = role_graph_from_fixture(p, context_doc)
        built[p.stem] = graph
        expected = fixture_expectations[p.stem]
        row = validate_case("fixture:" + p.stem, graph, derived, expected, limits.get(p.name, ""))
        cases.append(row)
    base = built["base"]
    def target(g: Graph):
        return next(n for e in g.subjects(RDF.type, EP.ObjectEvent)
                    for n in g.objects(e, EP.destinationList)
                    if (n, EP.sourceOrDestinationType, CBV["SDT-owning_party"]) in g)
    g = clone(base); g.remove((target(g), EP.sourceOrDestinationType, None))
    cases.append(validate_case("negativo:sintipo", g, derived, False, "Falta la etiqueta type; debe conservarse el mínimo declarado."))
    g = clone(base); g.add((target(g), EP.sourceOrDestinationType, CBV["SDT-location"]))
    cases.append(validate_case("negativo:tipo-duplicado", g, derived, False, "Dos valores de type; prueba maxCount sin borrar restricciones."))
    g = clone(base); n = target(g); g.remove((n, EP.sourceOrDestination, None)); g.add((n, EP.sourceOrDestination, Literal("")))
    cases.append(validate_case("negativo:extremo-literal-vacio", g, derived, False, "Literal RDF vacío donde la forma exige IRI; distinto del fixture JSON vacío."))
    g = clone(base); n = target(g); g.remove((n, EP.sourceOrDestination, None))
    cases.append(validate_case("negativo:extremo-ausente", g, derived, False, "Se elimina la referencia de extremo; prueba minCount."))
    g = clone(base); e = next(g.subjects(RDF.type, EP.ObjectEvent)); d = BNode("pd-empty"); g.add((e, EP.persistentDisposition, d))
    cases.append(validate_case("negativo:disposicion-sin-set-unset", g, derived, False, "Comprueba que la disyunción de SpecifySetOrUnsetShape sigue activa."))
    g = clone(base); e = next(g.subjects(RDF.type, EP.ObjectEvent)); d = BNode("pd-set"); g.add((e, EP.persistentDisposition, d)); g.add((d, EP.set, URIRef("urn:example:disposition:available")))
    cases.append(validate_case("positivo:disposicion-set", g, derived, True, "Control sintético de la rama set de la disyunción."))
    if not all(x["expectation_met"] is not False for x in cases):
        raise SystemExit("Uno o más resultados no coinciden con las expectativas prefijadas")
    if sha(SOURCE.read_bytes()) != SOURCE_SHA or sha(CONTEXT.read_bytes()) != CONTEXT_SHA:
        raise SystemExit("Se modificó un artefacto de entrada durante la ejecución")
    operation_counts = dict(sorted(Counter(op["kind"] for op in operations).items()))
    finding_resolution = []
    for finding in original_meta["findings"]:
        label = finding["focus_node"].split(":", 1)[-1]
        focus_uri = str(EP[label])
        related = [i for i, op in enumerate(operations) if op.get("subject") == focus_uri or op.get("target") == focus_uri]
        if not related:
            raise SystemExit(f"Hallazgo MetaSHACL sin transformación trazable: {finding}")
        if finding["result_path"] == "sh:path" and label == "SpecifySetOrUnsetShape":
            classification = "node_constraint_without_path: property→node on PersistentDispositionShape; no path invented"
        elif finding["result_path"] == "sh:path":
            classification = "path_shape_misused_as_node_or_declared_node_shape: replace each node edge and retype declared NodeShape"
        else:
            classification = "property_cardinality_on_declared_NodeShape: retype path-bearing shape as PropertyShape; retain cardinality"
        finding_resolution.append({**finding, "classification": classification, "operation_indexes": related})
    if len(finding_resolution) != 32:
        raise SystemExit("No se trazaron todos los 32 hallazgos MetaSHACL")
    result = {
        "classification": "reconstrucción local sintética sobre derivado experimental; no es artefacto GS1 ni reproducción histórica de #104",
        "source": {"reported_release": "EPCIS 2.0.1", "path": str(SOURCE.relative_to(REPO)), "sha256": SOURCE_SHA,
                   "context_path": str(CONTEXT.relative_to(REPO)), "context_sha256": CONTEXT_SHA,
                   "source_graph_triples_at_parse": parsed_triples, "previous_diagnostic_reported_triples": 889,
                   "count_note": "Esta corrida observa 887 triples al parsear los mismos bytes; el informe anterior registró 889. MetaSHACL, al validar una copia del derivado, agrega dos triples de vocabulario a esa copia (se enumeran abajo). Esto muestra una causa posible de conteos posteriores distintos, pero no prueba qué secuencia exacta produjo el 889 previo. Las huellas de entrada coinciden."},
        "runtime": {"python": platform.python_version(), "pyshacl": version("pyshacl"), "rdflib": version("rdflib")},
        "original_meta_shacl": original_meta,
        "original_finding_resolution": finding_resolution,
        "original_shape_nodes_with_path_count": len(original_path_nodes),
        "original_shape_nodes_with_path": [str(n) for n in original_path_nodes],
        "derivation": {"operations_count": len(operations), "operations_by_kind": operation_counts,
                       "operations": operations, "removed_source_constraints": 0,
                       "source_triples_removed": len(removed), "replacement_triples_added": len(added),
                       "preserved_nonstructural_triples": len(source_nonstruct),
                       "source_graph_triples": len(original), "derived_graph_triples": len(derived),
                       "derived_graph_sha256_canonical_ntriples": sha(canonical_bytes(derived)),
                       "meta_shacl_conforms": bool(meta_conf), "meta_shacl_report_triples": len(meta_report),
                       "meta_validation_copy_triples_before": meta_before_triples,
                       "meta_validation_copy_triples_after": len(meta_validation_graph),
                       "meta_shacl_added_triples_to_validation_copy": [triple_line(t) for t in meta_added],
                       "path_node_remains": path_node_remains, "node_path_targets": node_path_targets,
                       "property_targets_without_single_path": property_targets_without_single_path},
        "fixtures": {"count": len(fixture_paths), "sha256": fixture_hashes},
        "xsd_revalidation": revalidate_xsd_memory(),
        "cases": cases,
        "totals": {"cases": len(cases), "expectations_evaluated": sum(x["expectation_met"] is not None for x in cases),
                   "expectations_met": sum(x["expectation_met"] is True for x in cases),
                   "indeterminate_expectation": sum(x["expectation_met"] is None for x in cases),
                   "conforming": sum(x["actual_conforms"] for x in cases),
                   "nonconforming": sum(not x["actual_conforms"] for x in cases),
                   },
    }
    (HERE / "transformaciones.json").write_text(json.dumps({"source_sha256": SOURCE_SHA, "operations": operations}, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    (HERE / "resultados.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"source_sha256": SOURCE_SHA, "source_graph_triples_at_parse": parsed_triples,
                      "original_meta_findings": original_meta.get("finding_count"),
                      "path_node_count": len(original_path_nodes),
                      "derivation": {k:v for k,v in result["derivation"].items() if k not in {"operations"}},
                      "totals": result["totals"], "xsd_totals": result["xsd_revalidation"]["totals"],
                      "cases": [{"case":x["case"],"conforms":x["actual_conforms"],"results":x["result_count"]} for x in cases]}, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
