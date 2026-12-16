#!/usr/bin/env python3
"""Diagnóstico EPCIS local, no modifica los artefactos oficiales."""
from __future__ import annotations

import hashlib
import json
import logging
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

logging.disable(logging.CRITICAL)
from lxml import etree
from pyshacl import validate
from pyshacl.errors import ReportableRuntimeError, ShapeLoadError
from rdflib import Graph, Literal, Namespace, RDF

HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parent
REPO = PACKAGE.parents[2]
ART = REPO / "ref/src/EPICS"
PIN = "de739ec91e37f54a3e4d8901e4e73cf47242dce6"
HISTORICAL_XSD_SHA = "5c91229c5a5af02d54fcad61dc34656ec578076011f0a7808b6be5f3b615ed2b"
XSD = ART / "epcglobal-epcis-2_0.xsd.xml"
SHACL = ART / "epcis-shacl.ttl.ttl"
CONTEXT = ART / "epcis-context.jsonld.jsonld"

SH = Namespace("http://www.w3.org/ns/shacl#")
EP = Namespace("https://ref.gs1.org/epcis/")
CBV = Namespace("https://ref.gs1.org/cbv/")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def safe_xsd_analysis() -> dict:
    raw = XSD.read_bytes()
    root = etree.fromstring(raw, parser=etree.XMLParser(resolve_entities=False, load_dtd=False, no_network=True))
    variants = {
        "raw": raw,
        "bom_removed": raw.removeprefix(b"\xef\xbb\xbf"),
        "crlf_to_lf": raw.replace(b"\r\n", b"\n"),
        "lf_to_crlf": raw.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n"),
        "trailing_newlines_removed": raw.rstrip(b"\r\n"),
        "one_lf_terminated": raw.rstrip(b"\r\n") + b"\n",
        "one_crlf_terminated": raw.replace(b"\r\n", b"\n").rstrip(b"\n").replace(b"\n", b"\r\n") + b"\r\n",
        "xml_c14n": etree.tostring(root, method="c14n"),
    }
    vrows = {name: {"bytes": len(data), "sha256": sha(data), "matches_pr104_hash": sha(data) == HISTORICAL_XSD_SHA}
             for name, data in variants.items()}
    refs = []
    for el in root.iter():
        if not isinstance(el.tag, str):
            continue
        local = etree.QName(el).localname
        if local in {"import", "include", "redefine"}:
            refs.append({"kind": local, "namespace": el.get("namespace"), "schemaLocation": el.get("schemaLocation")})
    canonical = etree.tostring(root, method="c14n")
    return {
        "path": str(XSD.relative_to(REPO)),
        "bytes": len(raw),
        "sha256_raw": sha(raw),
        "git_blob_sha1": subprocess.check_output(["git", "hash-object", str(XSD)], cwd=REPO, text=True).strip(),
        "pr104_expected_raw_sha256": HISTORICAL_XSD_SHA,
        "raw_matches_pr104": sha(raw) == HISTORICAL_XSD_SHA,
        "bom_prefix_hex": raw[:4].hex(),
        "crlf_count": raw.count(b"\r\n"),
        "lf_count": raw.count(b"\n"),
        "ends_with_newline": raw.endswith((b"\n", b"\r")),
        "xml_well_formed": True,
        "schema_version": root.get("version"),
        "target_namespace": root.get("targetNamespace"),
        "direct_schema_references": refs,
        "c14n_sha256": sha(canonical),
        "variants": vrows,
        "recursive_resolver_names_from_prior_run": json.loads((PACKAGE / "results/results.json").read_text())["resolver"]["xml_locations"],
    }


def parse_error(error: Exception) -> dict:
    msg = str(error)
    groups = re.split(r"Constraint Violation in ", msg)[1:]
    findings = []
    for group in groups:
        def field(label: str) -> str:
            match = re.search(rf"{re.escape(label)}: ([^\n]+)", group)
            return match.group(1).strip() if match else ""
        component = group.split(" (", 1)[0].splitlines()[0]
        findings.append({
            "constraint_component": component,
            "focus_node": field("Focus Node"),
            "result_path": field("Result Path"),
            "message": field("Message"),
        })
    findings.sort(key=lambda x: (x["focus_node"], x["result_path"], x["constraint_component"], x["message"]))
    return {"exception": type(error).__name__, "first_line": msg.splitlines()[0], "reportable_findings": findings}


def normalized_findings(result: dict) -> list[str]:
    rows = []
    for finding in result.get("reportable_findings", []):
        row = json.dumps(finding, sort_keys=True, ensure_ascii=False)
        row = row.replace("epcis:", "https://ref.gs1.org/epcis/")
        row = row.replace("sh:", "http://www.w3.org/ns/shacl#")
        row = row.replace("<https://ref.gs1.org/epcis/", "https://ref.gs1.org/epcis/")
        row = row.replace("<http://www.w3.org/ns/shacl#", "http://www.w3.org/ns/shacl#")
        row = row.replace(">", "")
        rows.append(row)
    return sorted(rows)


def finding_counts(result: dict) -> dict[str, int]:
    counts = Counter(f"{x['constraint_component']} @ {x['result_path']}" for x in result.get("reportable_findings", []))
    return dict(sorted(counts.items()))


def clone_graph(g: Graph) -> Graph:
    out = Graph()
    for triple in g:
        out.add(triple)
    return out


def shacl_diagnosis() -> dict:
    before = {name: sha((ART / name).read_bytes()) for name in ("epcis-shacl.ttl.ttl", "epcis-context.jsonld.jsonld")}
    source = Graph().parse(data=(ART / "epcis-shacl.ttl.ttl").read_bytes(), format="turtle")
    source_path = sorted(set(source.subjects(RDF.type, SH.NodeShape)), key=str)
    path_nodes = [n for n in source_path if list(source.objects(n, SH.path))]
    path_rows = [{
        "node": str(n),
        "line_label": str(n).rsplit("/", 1)[-1],
        "paths": sorted(str(x) for x in source.objects(n, SH.path)),
        "exact_triples": sorted(
            [f"<{n}> <{RDF.type}> <{SH.NodeShape}> ."]
            + [f"<{n}> <{SH.path}> <{path}> ." for path in source.objects(n, SH.path)]
        ),
    } for n in path_nodes]

    original_direct: dict
    try:
        validate(data_graph=Graph(), shacl_graph=source, inference="none", do_owl_imports=False, meta_shacl=False, advanced=False)
        original_direct = {"status": "returned"}
    except (ShapeLoadError, ReportableRuntimeError) as exc:
        original_direct = parse_error(exc)

    try:
        validate(data_graph=Graph(), shacl_graph=source, inference="none", do_owl_imports=False, meta_shacl=True, advanced=False)
        original_meta = {"status": "returned"}
    except (ShapeLoadError, ReportableRuntimeError) as exc:
        original_meta = parse_error(exc)

    # Diagnostic A: only retype every NodeShape that has sh:path.
    # This is an in-memory experiment, not a proposed correction of GS1's file.
    type_only = clone_graph(source)
    type_change_rows = []
    for node in path_nodes:
        type_only.remove((node, RDF.type, SH.NodeShape))
        type_only.add((node, RDF.type, SH.PropertyShape))
        type_change_rows.append({"node": str(node), "remove": str(SH.NodeShape), "add": str(SH.PropertyShape)})
    try:
        validate(data_graph=Graph(), shacl_graph=type_only, inference="none", do_owl_imports=False, meta_shacl=True, advanced=False)
        type_only_meta = {"status": "returned"}
    except (ShapeLoadError, ReportableRuntimeError) as exc:
        type_only_meta = parse_error(exc)

    # Diagnostic B: smallest source-derived fragment for the two EPCIS party-list paths.
    # The fragment changes their two shape types and attaches them as property shapes
    # to a new, explicitly diagnostic ObjectEvent shape. It is not the GS1 graph.
    mini = Graph()
    relevant = [EP.SourceListShape, EP.DestinationListShape, EP.SourceShape, EP.DestinationShape, EP.SourceOrDestinationTypeShape]
    for subject in relevant:
        for triple in source.triples((subject, None, None)):
            mini.add(triple)
    changed_list_types = []
    for subject in (EP.SourceListShape, EP.DestinationListShape):
        mini.remove((subject, RDF.type, SH.NodeShape))
        mini.add((subject, RDF.type, SH.PropertyShape))
        changed_list_types.append({"node": str(subject), "removed_triple": f"<{subject}> <{RDF.type}> <{SH.NodeShape}> .", "added_triple": f"<{subject}> <{RDF.type}> <{SH.PropertyShape}> ."})
    diagnostic_parent = EP.DiagnosticPartyRoleEventShape
    mini.add((diagnostic_parent, RDF.type, SH.NodeShape))
    mini.add((diagnostic_parent, SH.targetClass, EP.ObjectEvent))
    mini.add((diagnostic_parent, SH.property, EP.SourceListShape))
    mini.add((diagnostic_parent, SH.property, EP.DestinationListShape))
    mini_meta = validate(data_graph=Graph(), shacl_graph=mini, inference="none", do_owl_imports=False, meta_shacl=True, advanced=False)

    def data_graph(case: str) -> Graph:
        g = Graph()
        events = [EP.event1, EP.event2]
        for ix, ev in enumerate(events):
            g.add((ev, RDF.type, EP.ObjectEvent))
        rows = [
            (0, "sourceList", "owning_party", "party:A"),
            (0, "sourceList", "possessing_party", "party:A"),
            (0, "sourceList", "location", "loc:N"),
            (0, "destinationList", "owning_party", "party:A"),
            (0, "destinationList", "possessing_party", "party:B"),
            (0, "destinationList", "location", "loc:S"),
            (1, "sourceList", "owning_party", "party:A"),
            (1, "sourceList", "possessing_party", "party:D" if case == "discontinuity" else "party:B"),
            (1, "sourceList", "location", "loc:S"),
            (1, "destinationList", "owning_party", "party:A"),
            (1, "destinationList", "possessing_party", "party:C"),
            (1, "destinationList", "location", "loc:T"),
        ]
        for ix, prop, kind, identifier in rows:
            if case == "omit_owning_party_destination" and ix == 0 and prop == "destinationList" and kind == "owning_party":
                continue
            obj = EP[f"event{ix+1}-{prop}-{kind}"]
            g.add((events[ix], EP[prop], obj))
            if case == "empty_identifier" and ix == 0 and prop == "destinationList" and kind == "owning_party":
                g.add((obj, EP.sourceOrDestination, Literal("")))
            else:
                g.add((obj, EP.sourceOrDestination, EP[identifier]))
            final_kind = "location" if case == "retype_location" and ix == 0 and prop == "destinationList" and kind == "owning_party" else kind
            if not (case == "missing_type" and ix == 0 and prop == "destinationList" and kind == "owning_party"):
                typ = CBV[f"SDT-{final_kind}"] if final_kind in {"owning_party", "possessing_party", "location"} else EP.customRole
                if case == "custom_type_iri" and ix == 0 and prop == "destinationList" and kind == "owning_party":
                    typ = EP.customRole
                g.add((obj, EP.sourceOrDestinationType, typ))
        return g

    case_map = {
        "base": "base",
        "sin_owning_party_en_destino": "omit_owning_party_destination",
        "desfase_posesion_b_a_d": "discontinuity",
        "uri_destino_vacia": "empty_identifier",
        "type_ausente": "missing_type",
        "mismo_valor_tipo_location": "retype_location",
        "tipo_iri_personalizado": "custom_type_iri",
    }
    case_rows = {}
    for prior_name, case in case_map.items():
        data = data_graph(case)
        conforms, report, report_text = validate(
            data_graph=data, shacl_graph=mini, inference="none", do_owl_imports=False,
            meta_shacl=True, advanced=False, abort_on_first=False,
        )
        items = []
        for res in report.subjects(RDF.type, SH.ValidationResult):
            items.append({
                "focus_node": str(report.value(res, SH.focusNode)),
                "result_path": str(report.value(res, SH.resultPath)),
                "source_shape": str(report.value(res, SH.sourceShape)),
                "constraint_component": str(report.value(res, SH.sourceConstraintComponent)),
                "message": str(report.value(res, SH.resultMessage)),
            })
        items.sort(key=lambda x: (x["focus_node"], x["result_path"], x["source_shape"], x["constraint_component"]))
        case_rows[prior_name] = {"synthetic_rdf_case": case, "conforms": bool(conforms), "result_count": len(items), "results": items}

    after = {name: sha((ART / name).read_bytes()) for name in ("epcis-shacl.ttl.ttl", "epcis-context.jsonld.jsonld")}
    hashes = {}
    for name in ("epcglobal-epcis-2_0.xsd.xml", "epcis-shacl.ttl.ttl", "epcis-context.jsonld.jsonld"):
        file_path = ART / name
        hashes[name] = {
            "bytes": file_path.stat().st_size,
            "sha256": sha(file_path.read_bytes()),
            "git_blob_sha1": subprocess.check_output(["git", "hash-object", str(file_path)], cwd=REPO, text=True).strip(),
        }
    return {
        "three_artifact_hashes": hashes,
        "reported_pr104_shacl_sha256": "7db2547a7a55e7d6e6f19c0ad472d1f0987ef19f3d04a43b195bca55c0cc7f42",
        "shacl_raw_sha_matches_pr104": hashes["epcis-shacl.ttl.ttl"]["sha256"] == "7db2547a7a55e7d6e6f19c0ad472d1f0987ef19f3d04a43b195bca55c0cc7f42",
        "artifact_sha256_before_and_after": {name: {"before": before[name], "after": after[name], "unchanged": before[name] == after[name]} for name in before},
        "source_graph_triples": len(source),
        "node_shapes_with_path_count": len(path_rows),
        "node_shapes_with_path": path_rows,
        "official_graph_direct_validation": original_direct,
        "official_graph_meta_shacl": original_meta,
        "official_graph_meta_shacl_finding_counts": finding_counts(original_meta),
        "type_only_graph_variant_change_count": len(type_change_rows),
        "type_only_graph_variant_changes": type_change_rows,
        "type_only_graph_variant_meta_shacl": type_only_meta,
        "type_only_graph_variant_meta_shacl_finding_counts": finding_counts(type_only_meta),
        "type_only_graph_variant_meta_findings_same_after_prefix_normalization": normalized_findings(original_meta) == normalized_findings(type_only_meta),
        "minimal_derived_party_role_shapes": {
            "classification": "diagnóstico local derivado; no es corrección oficial ni validación del grafo SHACL original",
            "source_shape_subjects": [str(x) for x in relevant],
            "triples_in_fragment": len(mini),
            "meta_shacl_conforms": bool(mini_meta[0]),
            "meta_shacl_result_triples": len(mini_meta[1]),
            "type_changes": changed_list_types,
            "new_diagnostic_parent_triples": [
                f"<{diagnostic_parent}> <{RDF.type}> <{SH.NodeShape}> .",
                f"<{diagnostic_parent}> <{SH.targetClass}> <{EP.ObjectEvent}> .",
                f"<{diagnostic_parent}> <{SH.property}> <{EP.SourceListShape}> .",
                f"<{diagnostic_parent}> <{SH.property}> <{EP.DestinationListShape}> .",
            ],
            "cases": case_rows,
        },
    }


def main() -> None:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    manifest = json.loads((PACKAGE / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("commit") != PIN or manifest.get("file_count") != 22:
        raise SystemExit("El manifiesto no fija el snapshot y el censo esperado de 22 artefactos")
    ancestry = subprocess.run(
        ["git", "merge-base", "--is-ancestor", PIN, head],
        cwd=REPO,
        check=False,
        capture_output=True,
        text=True,
    )
    if ancestry.returncode != 0:
        raise SystemExit(f"El snapshot fuente {PIN} no es ancestro de HEAD {head}")
    for entry in manifest["files"]:
        path = REPO / entry["path"]
        data = path.read_bytes()
        if len(data) != entry["bytes"] or sha(data) != entry["sha256"]:
            raise SystemExit(f"Integridad distinta: {entry['path']}")
        blob = subprocess.check_output(["git", "hash-object", entry["path"]], cwd=REPO, text=True).strip()
        source_blob = subprocess.check_output(
            ["git", "rev-parse", f"{PIN}:{entry['path']}"], cwd=REPO, text=True
        ).strip()
        if blob != entry["git_blob"] or source_blob != entry["git_blob"]:
            raise SystemExit(f"Git blob distinto en snapshot fuente/checkout: {entry['path']}")
    out = {
        "classification": "lectura y ejecución local; caso derivado SHACL separado del artefacto original",
        "commit": PIN,
        "checkout_head": head,
        "runtime": {
            "python": sys.version.split()[0],
            "lxml": __import__("importlib.metadata", fromlist=["version"]).version("lxml"),
            "pyshacl": __import__("importlib.metadata", fromlist=["version"]).version("pyshacl"),
            "rdflib": __import__("importlib.metadata", fromlist=["version"]).version("rdflib"),
        },
        "xsd_hash_reconciliation": safe_xsd_analysis(),
        "shacl_diagnosis": shacl_diagnosis(),
    }
    path = HERE / "diagnosis-results.json"
    path.write_text(json.dumps(out, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
