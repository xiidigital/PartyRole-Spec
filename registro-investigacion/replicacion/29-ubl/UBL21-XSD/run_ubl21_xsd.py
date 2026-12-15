#!/usr/bin/env python3
"""Validación offline acotada de ejemplos UBL 2.1 contra XSD."""
from __future__ import annotations

import argparse
import csv
import copy
import hashlib
import json
import sys
from collections import Counter
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlparse

from lxml import etree

REPO = Path(__file__).resolve().parents[4]
UBL = REPO / "ref/src/UBL-2.1"
XSD = UBL / "xsd"
XML = UBL / "xml"
XS = "http://www.w3.org/2001/XMLSchema"
NS = {
    "cac": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
    "cbc": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
}
EXPECTED = {
    "UBL-Invoice-2.1.xsd": "40fae8cb436f3a9506d7acce65ba162caef3b0bed4d5cbc0992b2153ded4edf4"
}


def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def rel(path: Path) -> str:
    return path.resolve().relative_to(REPO.resolve()).as_posix()


class LocalOnlyResolver(etree.Resolver):
    """Permite únicamente recursos file:// dentro del árbol XSD fijado."""
    def resolve(self, url, pubid, context):
        parsed = urlparse(url)
        if parsed.scheme not in ("", "file") or parsed.netloc:
            raise OSError("recurso externo bloqueado")
        candidate = Path(unquote(parsed.path)) if parsed.scheme == "file" else Path(unquote(url))
        if not candidate.is_absolute():
            raise OSError("URI relativa sin base verificable bloqueada")
        candidate = candidate.resolve(strict=True)
        if not candidate.is_relative_to(XSD.resolve()):
            raise OSError("recurso fuera del árbol XSD bloqueado")
        if not candidate.is_file():
            raise OSError("recurso local inexistente")
        return self.resolve_filename(str(candidate), context)


def secure_parser(with_xsd_resolver: bool = False):
    parser = etree.XMLParser(
        no_network=True,
        resolve_entities=False,
        load_dtd=False,
        recover=False,
        huge_tree=False,
        remove_comments=False,
    )
    if with_xsd_resolver:
        parser.resolvers.add(LocalOnlyResolver())
    return parser


def parse_xml(path: Path):
    tree = etree.parse(str(path), secure_parser())
    if tree.docinfo.doctype:
        raise ValueError("DOCTYPE no permitido en fixture/ejemplo")
    return tree


def schema_closure(entry: Path) -> list[Path]:
    """Recorre solo schemaLocation locales declarados por XSD."""
    visited: set[Path] = set()
    pending = [entry.resolve(strict=True)]
    while pending:
        current = pending.pop()
        if current in visited:
            continue
        if not current.is_relative_to(XSD.resolve()):
            raise ValueError(f"XSD fuera del árbol permitido: {current}")
        visited.add(current)
        root = etree.parse(str(current), secure_parser()) .getroot()
        for elt in root.xpath(".//*[@schemaLocation]", namespaces={"xs": XS, "xsd": XS}):
            loc = elt.get("schemaLocation")
            parsed = urlparse(loc)
            if parsed.scheme or parsed.netloc:
                raise ValueError(f"schemaLocation externo bloqueado: {loc}")
            child = (current.parent / unquote(loc)).resolve(strict=True)
            if not child.is_relative_to(XSD.resolve()):
                raise ValueError(f"schemaLocation fuera del árbol XSD bloqueado: {loc}")
            pending.append(child)
    return sorted(visited)


def schema_edge_inventory() -> list[dict]:
    """Inspecciona imports/includes de los 79 XSD sin resolver red."""
    edges = []
    for current in sorted(XSD.rglob("*.xsd")):
        root = etree.parse(str(current), secure_parser()).getroot()
        for node in root.xpath(".//*[@schemaLocation]"):
            location = node.get("schemaLocation", "")
            parsed = urlparse(location)
            if parsed.scheme or parsed.netloc:
                raise ValueError(f"schemaLocation no local en {rel(current)}: {location}")
            target = (current.parent / unquote(location)).resolve(strict=True)
            if not target.is_relative_to(XSD.resolve()):
                raise ValueError(f"schemaLocation fuera de xsd/ en {rel(current)}: {location}")
            edges.append({
                "source_xsd": rel(current),
                "declaration": etree.QName(node).localname,
                "schema_location": location,
                "target_xsd": rel(target),
                "target_sha256": sha(target),
            })
    return edges


def compile_schema_path(path: Path):
    parser = secure_parser(with_xsd_resolver=True)
    schema_doc = etree.parse(str(path), parser)
    return etree.XMLSchema(schema_doc), path


def error_trace(schema: etree.XMLSchema) -> list[dict]:
    # No almacenar mensajes que pudieran repetir valores de los ejemplos.
    return [
        {
            "level": e.level_name,
            "domain": e.domain_name,
            "type": e.type_name,
            "line": e.line,
            "column": e.column,
            "path": e.path,
        }
        for e in schema.error_log
    ]


def validate_case(name: str, schema_name: str, schema: etree.XMLSchema, tree, expected_valid: bool,
                  source: Path, mutation: str | None = None) -> dict:
    valid = bool(schema.validate(tree))
    errors = error_trace(schema)
    result = {
        "case": name,
        "schema": f"UBL-{schema_name}-2.1.xsd",
        "input_path": rel(source),
        "input_sha256": sha(source),
        "mutation": mutation,
        "expected": "valid" if expected_valid else "invalid",
        "observed": "valid" if valid else "invalid",
        "match": valid == expected_valid,
        "error_count": len(errors),
        "errors": errors,
    }
    return result


def document_inventory() -> tuple[list[dict], list[dict], list[dict]]:
    """Índice estructural reproducible: 65 raíces, declaraciones comunes y usos relacionados."""
    parser = secure_parser()
    main_files = sorted((XSD / "maindoc").glob("*.xsd"))
    common_files = sorted((XSD / "common").glob("*.xsd"))
    elements = {}
    types = {}
    groups = {}
    declarations = []
    for path in sorted(XSD.rglob("*.xsd")):
        tree = etree.parse(str(path), parser)
        root = tree.getroot()
        tns = root.get("targetNamespace", "")
        for child in root:
            if not isinstance(child.tag, str):
                continue
            tag = etree.QName(child).localname
            name = child.get("name")
            if not name:
                continue
            q = (tns, name)
            if tag == "element":
                elements[q] = child
            elif tag in ("complexType", "simpleType"):
                types[q] = child
            elif tag == "group":
                groups[q] = child
        if path.parent.name == "common":
            for child in root:
                if not isinstance(child.tag, str):
                    continue
                tag = etree.QName(child).localname
                if tag not in ("element", "complexType", "simpleType", "group"):
                    continue
                name = child.get("name")
                if not name:
                    continue
                declarations.append({
                    "xsd": rel(path),
                    "source_line": child.sourceline,
                    "declaration_kind": tag,
                    "name": name,
                    "type": child.get("type", ""),
                })

    related_tokens = (
        "party", "person", "contact", "role", "buyer", "seller", "customer",
        "supplier", "payee", "delivery", "despatch", "consignee", "consignor",
        "carrier", "originator", "recipient", "provider", "representative",
        "signatory", "agent", "owner", "exporter", "importer", "endorser",
        "contractor", "qualifying", "attorney", "mandate", "authority",
        "authorization", "powerof",
    )
    party_paths = []

    def qname_value(raw: str | None, node) -> tuple[str, str] | None:
        if not raw:
            return None
        if raw.startswith("{") and "}" in raw:
            uri, local = raw[1:].split("}", 1)
            return uri, local
        if ":" in raw:
            prefix, local = raw.split(":", 1)
            return node.nsmap.get(prefix, ""), local
        return node.nsmap.get(None, ""), raw

    def walk_type(qtype, path_parts, seen, doc_name, depth=0):
        if qtype not in types or qtype in seen or depth > 24:
            return
        # Un tipo común puede aparecer por muchas rutas. Para mantener acotado el
        # recorrido se registra una ruta representativa por tipo alcanzable desde
        # cada documento; la lista es de referencias estructurales, no expansión
        # de todas las combinaciones de contenido posibles.
        seen.add(qtype)
        typ = types[qtype]
        for child in typ:
            if not isinstance(child.tag, str):
                continue
            tag = etree.QName(child).localname
            if etree.QName(child).namespace != XS:
                continue
            if tag in ("complexContent", "simpleContent"):
                walk_type_content(child, path_parts, seen, doc_name, depth + 1)
            elif tag in ("sequence", "choice", "all", "group"):
                walk_particle(child, path_parts, seen, doc_name, depth + 1)

    def walk_type_content(node, path_parts, seen, doc_name, depth):
        for item in node:
            if not isinstance(item.tag, str):
                continue
            tag = etree.QName(item).localname
            if tag == "extension" or tag == "restriction":
                base = qname_value(item.get("base"), item)
                if base:
                    walk_type(base, path_parts, seen, doc_name, depth + 1)
                walk_particle(item, path_parts, seen, doc_name, depth + 1)

    def walk_particle(node, path_parts, seen, doc_name, depth):
        if depth > 30:
            return
        tag = etree.QName(node).localname
        if tag == "group" and node.get("ref"):
            q = qname_value(node.get("ref"), node)
            if q in groups and q not in seen:
                walk_particle(groups[q], path_parts, seen | {q}, doc_name, depth + 1)
            return
        if tag == "element":
            qref = qname_value(node.get("ref"), node)
            local = qref[1] if qref else node.get("name", "")
            qtype = qname_value(node.get("type"), node)
            if qref in elements:
                decl = elements[qref]
                qtype = qname_value(decl.get("type"), decl) or qtype
            next_path = path_parts + [local]
            low = local.lower()
            if any(token in low for token in related_tokens):
                party_paths.append({
                    "document": doc_name,
                    "path": "/".join(next_path),
                    "element": local,
                    "namespace": qref[0] if qref else "",
                    "type": qtype[1] if qtype else "",
                    "min_occurs": node.get("minOccurs", "1"),
                    "max_occurs": node.get("maxOccurs", "1"),
                })
            inline = node.find(f"{{{XS}}}complexType")
            if inline is not None:
                walk_particle(inline, next_path, seen, doc_name, depth + 1)
            elif qtype:
                walk_type(qtype, next_path, seen, doc_name, depth + 1)
            return
        for child in node:
            if not isinstance(child.tag, str):
                continue
            if etree.QName(child).namespace == XS:
                walk_particle(child, path_parts, seen, doc_name, depth + 1)

    docs = []
    for path in main_files:
        tree = etree.parse(str(path), parser)
        root = tree.getroot()
        global_el = [c for c in root if isinstance(c.tag, str) and etree.QName(c).namespace == XS and etree.QName(c).localname == "element"]
        if len(global_el) != 1:
            raise ValueError(f"se esperaba una raíz global en {rel(path)}; encontrados {len(global_el)}")
        el = global_el[0]
        name = el.get("name", "")
        typ = qname_value(el.get("type"), el)
        sample_glob = list(XML.glob(f"UBL-{name}-2.1-Example*.xml"))
        if typ:
            walk_type(typ, [name], set(), name)
        docs.append({
            "schema_path": rel(path),
            "root_element": name,
            "root_type": typ[1] if typ else "",
            "target_namespace": root.get("targetNamespace", ""),
            "source_sha256": sha(path),
            "example_files_matching_name": len(sample_glob),
            "example_paths": ";".join(rel(x) for x in sample_glob),
        })
    examples = []
    for path in sorted(XML.glob("*2.1-Example*.xml")):
        root = parse_xml(path).getroot()
        tag_counts = Counter()
        for node in root.iter():
            if not isinstance(node.tag, str):
                continue
            local = etree.QName(node).localname
            if any(token in local.lower() for token in related_tokens):
                tag_counts[local] += 1
        examples.append({
            "path": rel(path),
            "root_element": etree.QName(root).localname,
            "root_namespace": etree.QName(root).namespace or "",
            "party_role_related_element_counts": json.dumps(dict(sorted(tag_counts.items())), ensure_ascii=False, separators=(",", ":")),
            "sha256": sha(path),
        })
    codelists = []
    for path in sorted((UBL / "cl/gc").rglob("*.gc")):
        root = parse_xml(path).getroot()
        ident = next((n for n in root if isinstance(n.tag, str) and etree.QName(n).localname == "Identification"), None)
        metadata = {}
        if ident is not None:
            for node in ident:
                if isinstance(node.tag, str):
                    metadata[etree.QName(node).localname] = " ".join(" ".join(node.itertext()).split())
        rows = root.xpath(".//*[local-name()='SimpleCodeList']/*[local-name()='Row']")
        codelists.append({
            "path": rel(path),
            "short_name": metadata.get("ShortName", ""),
            "version": metadata.get("Version", ""),
            "canonical_uri": metadata.get("CanonicalUri", ""),
            "canonical_version_uri": metadata.get("CanonicalVersionUri", ""),
            "row_count": len(rows),
            "sha256": sha(path),
        })
    # Deduplica rutas repetidas derivadas de grupos/extension; no colapsa rutas distintas.
    uniq = {tuple(sorted(x.items())): x for x in party_paths}
    return docs, declarations, list(uniq.values()), examples, codelists


def run(out: Path) -> dict:
    docs, declarations, party_paths, examples, codelists = document_inventory()
    compiled: dict[str, etree.XMLSchema] = {}
    compiled_schemas = []
    all_closure: set[Path] = set()
    for doc in docs:
        xsd_path = REPO / doc["schema_path"]
        schema, _ = compile_schema_path(xsd_path)
        root_name = doc["root_element"]
        if root_name in compiled:
            raise ValueError(f"raíz duplicada en inventario: {root_name}")
        compiled[root_name] = schema
        closure = schema_closure(xsd_path)
        all_closure.update(closure)
        compiled_schemas.append({"root_element": root_name, "schema_path": rel(xsd_path), "sha256": sha(xsd_path), "dependency_count": len(closure)})
    invoice_schema = compiled["Invoice"]
    credit_schema = compiled["CreditNote"]
    invoice_path = XSD / "maindoc/UBL-Invoice-2.1.xsd"
    credit_path = XSD / "maindoc/UBL-CreditNote-2.1.xsd"
    inv_sha = sha(invoice_path)
    if inv_sha != EXPECTED["UBL-Invoice-2.1.xsd"]:
        raise ValueError(f"hash Invoice inesperado: {inv_sha}")
    closure = sorted(all_closure)
    invoice = XML / "UBL-Invoice-2.1-Example.xml"
    invoice_trivial = XML / "UBL-Invoice-2.1-Example-Trivial.xml"
    credit_note = XML / "UBL-CreditNote-2.1-Example.xml"
    main_count = len(list((XSD / "maindoc").glob("*.xsd")))
    common_count = len(list((XSD / "common").glob("*.xsd")))
    xsd_count = len(list(XSD.rglob("*.xsd")))
    if len(compiled) != 65:
        raise AssertionError(f"esquemas raíz compilados esperados 65; observados {len(compiled)}")
    schema_edges = schema_edge_inventory()
    if (main_count, common_count, xsd_count) != (65, 14, 79):
        raise AssertionError(f"denominador XSD cambió: {(main_count, common_count, xsd_count)}")

    cases = []
    for item in examples:
        source = REPO / item["path"]
        tree = parse_xml(source)
        root_name = item["root_element"]
        if root_name not in compiled:
            raise ValueError(f"ejemplo sin esquema raíz correspondiente: {rel(source)} / {root_name}")
        cases.append(validate_case(
            f"EJEMPLO_{source.stem}", root_name, compiled[root_name], tree, True, source,
        ))

    root = parse_xml(invoice).getroot()
    if root.find("cac:AccountingSupplierParty", namespaces=NS) is None:
        raise ValueError("fixture Invoice sin AccountingSupplierParty; no se puede crear mutación")
    removed = copy.deepcopy(root)
    removed.remove(removed.find("cac:AccountingSupplierParty", namespaces=NS))
    cases.append(validate_case(
        "INVOICE_SIN_ACCOUNTING_SUPPLIER_PARTY", "Invoice", invoice_schema,
        etree.ElementTree(removed), False, invoice,
        "Eliminar cac:AccountingSupplierParty, requerido por el esquema (minOccurs=1).",
    ))

    if root.find("cac:PayeeParty", namespaces=NS) is None:
        raise ValueError("fixture Invoice sin PayeeParty; no se puede probar su duplicación")
    doubled = copy.deepcopy(root)
    payee = doubled.find("cac:PayeeParty", namespaces=NS)
    ix = list(doubled).index(payee)
    doubled.insert(ix + 1, copy.deepcopy(payee))
    cases.append(validate_case(
        "INVOICE_DUPLICA_PAYEE_PARTY", "Invoice", invoice_schema,
        etree.ElementTree(doubled), False, invoice,
        "Duplicar cac:PayeeParty; el esquema declara maxOccurs=1.",
    ))
    cases.append(validate_case(
        "INVOICE_CON_XSD_CREDITNOTE", "CreditNote", credit_schema, parse_xml(invoice), False, invoice,
        "Validar la raíz Invoice frente al esquema CreditNote (control de tipo documental).",
    ))

    for case in cases:
        if not case["match"]:
            raise AssertionError(f"resultado no coincide con expectativa: {case['case']}")

    out.mkdir(parents=True, exist_ok=True)
    with (out / "documentos-ubl21.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(docs[0]), lineterminator="\n")
        w.writeheader(); w.writerows(docs)
    with (out / "componentes-comunes.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(declarations[0]), lineterminator="\n")
        w.writeheader(); w.writerows(declarations)
    with (out / "rutas-partes-roles.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["document", "path", "element", "namespace", "type", "min_occurs", "max_occurs"]
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(sorted(party_paths, key=lambda r: (r["document"], r["path"])))
    with (out / "ejemplos-ubl21.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(examples[0]), lineterminator="\n")
        w.writeheader(); w.writerows(examples)
    with (out / "listas-codigos.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(codelists[0]), lineterminator="\n")
        w.writeheader(); w.writerows(codelists)
    with (out / "dependencias-xsd.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(schema_edges[0]), lineterminator="\n")
        w.writeheader(); w.writerows(schema_edges)

    env = {
        "python": sys.version.split()[0],
        "lxml": ".".join(map(str, etree.LXML_VERSION)),
        "libxml2": ".".join(map(str, etree.LIBXML_VERSION)),
        "libxml2_compiled": ".".join(map(str, etree.LIBXML_COMPILED_VERSION)),
    }
    result = {
        "run_kind": "REPLICA_LOCAL_NUEVA",
        "generated_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "source_commit": "64a1d5d2ff76758bdf1dec737850c2ee5d3aca2c",
        "environment": env,
        "security": {
            "network": "disabled (no_network=True)",
            "external_entities": "disabled (resolve_entities=False, load_dtd=False)",
            "xsd_resolution": "local files only within ref/src/UBL-2.1/xsd",
            "distribution_code_executed": False,
        },
        "schema_inputs": [{"path": rel(p), "sha256": sha(p)} for p in closure],
        "compiled_document_schemas": compiled_schemas,
        "known_expected_hashes": EXPECTED,
        "case_count": len(cases),
        "valid_expected_count": sum(c["expected"] == "valid" for c in cases),
        "invalid_expected_count": sum(c["expected"] == "invalid" for c in cases),
        "cases_matching_expectations": sum(bool(c["match"]) for c in cases),
        "inventory": {
            "maindoc_xsd_count": main_count,
            "common_xsd_count": common_count,
            "all_xsd_count": xsd_count,
            "document_root_count": len(docs),
            "common_global_declaration_count": len(declarations),
            "party_role_related_paths_count": len(party_paths),
            "example_21_file_count": len(examples),
            "genericode_gc_count": len(codelists),
            "schema_location_edge_count": len(schema_edges),
            "compiled_document_schema_count": len(compiled_schemas),
        },
        "cases": cases,
    }
    (out / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    manifest = {
        "source_commit": result["source_commit"],
        "ubl_spec_pdf": {"path": rel(UBL / "UBL-2.1.pdf"), "sha256": sha(UBL / "UBL-2.1.pdf")},
        "invoice_example": {"path": rel(invoice), "sha256": sha(invoice)},
        "invoice_trivial_example": {"path": rel(invoice_trivial), "sha256": sha(invoice_trivial)},
        "creditnote_example": {"path": rel(credit_note), "sha256": sha(credit_note)},
        "schema_dependencies": result["schema_inputs"],
        "compiled_document_schemas": compiled_schemas,
        "inventory_inputs": [
            {"path": rel(p), "sha256": sha(p)}
            for p in sorted(list(XSD.rglob("*.xsd")) + [XML / r["path"].split("/xml/", 1)[1] for r in examples] + list((UBL / "cl/gc").rglob("*.gc")))
        ],
        "known_external_reference": "Invoice XSD hash expected from prior #102 record: " + EXPECTED["UBL-Invoice-2.1.xsd"],
        "zip_verification": "No se verificó el ZIP íntegro en esta réplica; el hash del XSD raíz de Invoice sí coincide con el registrado anteriormente.",
        "environment": env,
    }
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "run_kind": result["run_kind"],
        "source_commit": result["source_commit"],
        "case_count": result["case_count"],
        "valid_expected_count": result["valid_expected_count"],
        "invalid_expected_count": result["invalid_expected_count"],
        "matches": result["cases_matching_expectations"],
        "inventory": result["inventory"],
        "output": rel(out),
    }, ensure_ascii=False, sort_keys=True))
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", required=True, help="Directorio de salida; no debe estar dentro de ref/src/UBL-2.1")
    args = ap.parse_args()
    out = Path(args.out).resolve()
    if out.is_relative_to(UBL.resolve()):
        ap.error("la salida no puede escribirse dentro del corpus fuente")
    run(out)


if __name__ == "__main__":
    main()
