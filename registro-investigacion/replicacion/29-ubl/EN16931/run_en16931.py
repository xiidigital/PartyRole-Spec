#!/usr/bin/env python3
"""Ejecuta el XSLT fijado de EN 16931 sobre el paquete y fixtures reconstruidos.

El paquete oficial es una entrada externa y no se copia al repositorio. El
script emite SVRL normalizado y sanitiza las rutas y valores temporales del
diagnóstico guardado. La resolución de entidades y el acceso XML a red están
deshabilitados.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import tempfile
import zipfile
from pathlib import Path, PurePosixPath

from lxml import etree as ET
from saxonche import PySaxonProcessor

PACKAGE_SHA256 = "bf02a0e3f6cbe692a4a28e70be7bdcaded5612b4169b543e13d6cb4f33c29e92"
XSLT_SHA256 = "fc4e6cfa8596bba0c2abd19038a98960c6ee9fc1f44566787c115efd4f4aca7c"
PACKAGE_URL = "https://github.com/ConnectingEurope/eInvoicing-EN16931/releases/download/validation-1.3.17/en16931-ubl-1.3.17.zip"
XSLT_MEMBER = "xslt/EN16931-UBL-validation.xslt"
GUIDE_MEMBER = "examples/guide-example2.xml"
CAC = "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
CBC = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"
UBL = "urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"
SVRL = "http://purl.oclc.org/dsdl/svrl"
NS = {"cac": CAC, "cbc": CBC, "ubl": UBL}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def diagnostic_error_code(diagnostic: str, exception_text: str = "") -> str | None:
    """Devuelve un código Saxon solo si aparece en el diagnóstico observado."""
    observed = diagnostic + "\n" + exception_text
    match = re.search(r"\b(?:XT|XP|XQ|FO|FOD|SXXP|SERE)\w*\d{4}\b", observed)
    return match.group(0) if match else None


def classify_transform_failure(diagnostic: str, exception_text: str = "") -> tuple[str, str | None]:
    """Clasifica un error de transformación sin inventar un código ausente."""
    code = diagnostic_error_code(diagnostic, exception_text)
    return ("TRANSFORM_ERROR_WITH_CODE", code) if code else ("TRANSFORM_ERROR_UNCLASSIFIED", None)


def sanitize_diagnostic(text: str, paths: tuple[Path, ...] = ()) -> str:
    safe = text
    for path in paths:
        safe = safe.replace(str(path), "[RUTA-TEMPORAL]")
        safe = safe.replace(path.as_uri(), "[URI-TEMPORAL]")
    safe = re.sub(r"file:/[^\s<]+", "[URI-TEMPORAL]", safe)
    # Saxon puede incluir valores del fixture en un error de tipos. Se conservan
    # la expresión y el código de error, pero no esos valores de ejemplo.
    safe = re.sub(r"\{\s*\((.*?)\)\s*\}", "{ [valores del fixture omitidos] }", safe, flags=re.S)
    return safe


def transform_with_stderr_capture(xslt, source_file: Path) -> tuple[str | None, str, Exception | None]:
    """Captura el stderr nativo de Saxon sin guardar datos sin sanitizar."""
    saved_stderr = os.dup(2)
    failure = None
    result = None
    diagnostic = ""
    try:
        with tempfile.TemporaryFile(mode="w+b") as captured:
            os.dup2(captured.fileno(), 2)
            try:
                result = xslt.transform_to_string(source_file=str(source_file))
            except Exception as exc:
                failure = exc
            finally:
                os.dup2(saved_stderr, 2)
            captured.seek(0)
            diagnostic = captured.read().decode("utf-8", errors="replace")
    finally:
        os.dup2(saved_stderr, 2)
        os.close(saved_stderr)
    return result, diagnostic, failure


def secure_parser() -> ET.XMLParser:
    return ET.XMLParser(resolve_entities=False, load_dtd=False, no_network=True,
                        huge_tree=False, remove_blank_text=False)


def parse_xml(data: bytes, label: str) -> ET._ElementTree:
    tree = ET.ElementTree(ET.fromstring(data, parser=secure_parser()))
    if tree.docinfo.doctype:
        raise ValueError(f"DOCTYPE rejected in {label}")
    return tree


def set_text(parent: ET._Element, xpath: str, value: str) -> None:
    nodes = parent.xpath(xpath, namespaces=NS)
    if len(nodes) != 1:
        raise ValueError(f"expected one node at {xpath}; found {len(nodes)}")
    nodes[0].text = value


def mutation_cases(base: ET._ElementTree) -> list[tuple[str, str, ET._ElementTree]]:
    def fresh() -> ET._ElementTree:
        return parse_xml(ET.tostring(base, encoding="UTF-8"), "mutation base")

    rows: list[tuple[str, str, ET._ElementTree]] = []
    tree = fresh(); node = tree.xpath("/ubl:Invoice/cac:PayeeParty", namespaces=NS)[0]
    node.getparent().remove(node)
    rows.append(("A_remove_payee", "Remove the sole cac:PayeeParty.", tree))

    tree = fresh(); node = tree.xpath("/ubl:Invoice/cac:PayeeParty", namespaces=NS)[0]
    for child in node.xpath("cac:PartyName", namespaces=NS): node.remove(child)
    rows.append(("B_remove_payee_partyname", "Remove cac:PartyName under cac:PayeeParty.", tree))

    tree = fresh(); node = tree.xpath("//cac:PaymentMeans/cac:PayeeFinancialAccount/cbc:ID", namespaces=NS)[0]
    node.getparent().remove(node)
    rows.append(("C_remove_account_id", "Remove cbc:ID under PayeeFinancialAccount.", tree))

    tree = fresh(); node = tree.xpath("//cac:PaymentMeans/cac:PayeeFinancialAccount/cbc:ID", namespaces=NS)[0]
    node.addnext(ET.fromstring(ET.tostring(node)))
    rows.append(("D_duplicate_account_id", "Duplicate that cbc:ID as a sibling.", tree))

    tree = fresh(); payment_means = tree.getroot().xpath("cac:PaymentMeans", namespaces=NS)
    if len(payment_means) != 1: raise ValueError("E expects one PaymentMeans")
    clone = ET.fromstring(ET.tostring(payment_means[0]))
    ids = clone.xpath("cac:PayeeFinancialAccount/cbc:ID", namespaces=NS)
    if len(ids) != 1: raise ValueError("E expects one account identifier")
    ids[0].text = (ids[0].text or "") + "-SECOND"
    payment_means[0].addnext(clone)
    rows.append(("E_two_paymentmeans_distinct_accounts", "Clone PaymentMeans and append -SECOND to its account ID; retain one PayeeParty.", tree))

    tree = fresh()
    supplier = tree.xpath("//cac:AccountingSupplierParty/cac:Party", namespaces=NS)[0]
    payee = tree.xpath("/ubl:Invoice/cac:PayeeParty", namespaces=NS)[0]
    supplier_id = supplier.xpath("cac:PartyIdentification/cbc:ID", namespaces=NS)[0].text or ""
    supplier_name = supplier.xpath("cac:PartyLegalEntity/cbc:RegistrationName", namespaces=NS)[0].text or ""
    supplier_company_id = supplier.xpath("cac:PartyLegalEntity/cbc:CompanyID", namespaces=NS)[0].text or ""
    set_text(payee, "cac:PartyIdentification/cbc:ID", supplier_id)
    set_text(payee, "cac:PartyName/cbc:Name", supplier_name)
    set_text(payee, "cac:PartyLegalEntity/cbc:CompanyID", supplier_company_id)
    rows.append(("F_align_payee_identifiers_with_supplier", "Set payee party ID, PartyName/Name and PartyLegalEntity/CompanyID to corresponding supplier values.", tree))

    tree = fresh(); node = tree.xpath("/ubl:Invoice/cac:PayeeParty", namespaces=NS)[0]
    node.addnext(ET.fromstring(ET.tostring(node)))
    rows.append(("G_duplicate_payee_party", "Duplicate cac:PayeeParty as a sibling.", tree))

    tree = fresh(); node = tree.xpath("/ubl:Invoice/cac:PayeeParty", namespaces=NS)[0]
    for child in list(node): node.remove(child)
    rows.append(("H_empty_payee_party", "Remove all child elements from cac:PayeeParty.", tree))
    return rows


def safe_stylesheet(data: bytes) -> None:
    tree = ET.parse(__import__("io").BytesIO(data), parser=secure_parser())
    if tree.xpath("//*[local-name()='include' or local-name()='import' or local-name()='result-document']"):
        raise ValueError("stylesheet has include/import/result-document")
    loader = re.compile(r"(?<![A-Za-z0-9_-])(?:doc|document|collection|unparsed-text|uri-collection)\s*\(", re.I)
    for elem in tree.getroot().iter():
        for attr in ("select", "test", "match", "use", "href", "stylesheet-location"):
            value = elem.get(attr)
            if value and loader.search(value):
                raise ValueError(f"external document loader in {attr} on {ET.QName(elem).localname}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--package", required=True, type=Path, help="external EN 16931 1.3.17 ZIP")
    ap.add_argument("--out", required=True, type=Path, help="output directory")
    args = ap.parse_args()
    package_bytes = args.package.read_bytes()
    if sha256_bytes(package_bytes) != PACKAGE_SHA256:
        raise SystemExit("EN package SHA-256 mismatch")
    out = args.out.resolve(); (out / "svrl").mkdir(parents=True, exist_ok=True)
    # Abrir el mismo búfer cuyos bytes se acaban de verificar evita una segunda
    # lectura de la ruta y elimina una posible ventana de sustitución TOCTOU.
    with zipfile.ZipFile(io.BytesIO(package_bytes)) as zf:
        bad = zf.testzip()
        if bad: raise SystemExit(f"ZIP integrity error: {bad}")
        names = sorted(n for n in zf.namelist() if n.startswith("examples/") and n.lower().endswith(".xml"))
        xslt_bytes = zf.read(XSLT_MEMBER)
        if sha256_bytes(xslt_bytes) != XSLT_SHA256:
            raise SystemExit("EN XSLT SHA-256 mismatch")
        if GUIDE_MEMBER not in names:
            raise SystemExit("guide-example2.xml missing")
        examples = [("package_" + PurePosixPath(n).stem, n, parse_xml(zf.read(n), n)) for n in names]
        guide = parse_xml(zf.read(GUIDE_MEMBER), GUIDE_MEMBER)
    if len(examples) != 19:
        raise SystemExit(f"expected 19 package XML examples; found {len(examples)}")
    roots = [ET.QName(tree.getroot()).localname for _, _, tree in examples]
    invoice_roots, creditnote_roots = roots.count("Invoice"), roots.count("CreditNote")
    if (invoice_roots, creditnote_roots) != (18, 1):
        raise SystemExit(f"unexpected package root distribution: Invoice={invoice_roots}, CreditNote={creditnote_roots}")
    safe_stylesheet(xslt_bytes)
    results = []
    with tempfile.TemporaryDirectory(prefix="partyrole-en16931-") as td:
        temp = Path(td); stylesheet = temp / "validation.xslt"
        stylesheet.write_bytes(xslt_bytes)
        processor = PySaxonProcessor(license=False)
        processor.set_configuration_property("http://saxon.sf.net/feature/allowedProtocols", "file")
        xslt = processor.new_xslt30_processor().compile_stylesheet(stylesheet_file=str(stylesheet))
        cases = examples + [(case_id, "synthetic mutation of " + GUIDE_MEMBER, tree)
                            for case_id, _, tree in mutation_cases(guide)]
        sanitized_stderr = []
        classification_controls = []
        for case_id, origin, tree in cases:
            fixture = temp / (case_id + ".xml")
            fixture.write_bytes(ET.tostring(tree, encoding="UTF-8", xml_declaration=True, pretty_print=True))
            parse_xml(fixture.read_bytes(), case_id)
            record = {"case_id": case_id, "input_origin": origin,
                      "input_sha256": sha256_bytes(fixture.read_bytes()),
                      "input_bytes": fixture.stat().st_size}
            text, native_diagnostic, exc = transform_with_stderr_capture(xslt, fixture)
            if exc is not None:
                status, error_code = classify_transform_failure(native_diagnostic, str(exc))
                safe_text = sanitize_diagnostic(str(exc), (temp, out))
                safe_native = sanitize_diagnostic(native_diagnostic, (temp, out))
                diagnostic = safe_native.strip() or safe_text
                sanitized_stderr.append(f"[{case_id}] {type(exc).__name__}: {diagnostic}\n")
                record["en16931"] = {"status": status, "return_code": 1,
                                      "error_code": error_code, "svrl": None,
                                      "error_source": "Saxon native stderr" if error_code else "no Saxon error code observed"}
                if case_id == "D_duplicate_account_id":
                    classification_controls.append({
                        "control_id": "D_actual_saxon_diagnostic",
                        "kind": "real transformation diagnostic",
                        "expected": "TRANSFORM_ERROR_WITH_CODE / XPTY0004 / no SVRL",
                        "observed": {"status": status, "error_code": error_code,
                                     "svrl": None, "diagnostic_sanitized": True},
                        "passed": status == "TRANSFORM_ERROR_WITH_CODE" and error_code == "XPTY0004"})
                results.append(record); continue
            svrl_tree = parse_xml(text.encode("utf-8"), case_id + " SVRL")
            for active in svrl_tree.xpath("//*[local-name()='active-pattern']"):
                if active.get("documents"):
                    active.set("documents", "urn:partyrole-fixture:" + case_id)
            normalized = ET.tostring(svrl_tree, encoding="UTF-8", xml_declaration=True, pretty_print=True)
            output = out / "svrl" / (case_id + ".svrl")
            output.write_bytes(normalized)
            failures = svrl_tree.xpath("//*[local-name()='failed-assert']")
            record["en16931"] = {"status": "EXECUTED", "return_code": 0,
                                  "failed_assert_count": len(failures),
                                  "failed_assert_ids": [e.get("id") for e in failures],
                                  "svrl_file": output.name, "svrl_sha256": sha256_bytes(normalized)}
            results.append(record)
        (out / "processor-stderr.txt").write_text("".join(sanitized_stderr), encoding="utf-8")
    mutations = results[-8:]
    package_examples = results[:-8]
    mutation_errors = sum(1 for row in mutations if row.get("en16931", {}).get("status", "").startswith("TRANSFORM_ERROR"))
    package_example_errors = sum(1 for row in package_examples if row.get("en16931", {}).get("status", "").startswith("TRANSFORM_ERROR"))
    total_transform_errors = mutation_errors + package_example_errors
    # Este control sintético verifica que un fallo sin código Saxon observado no
    # se etiquete como XPTY0004. No añade una entrada 28 a la suite.
    no_code_status, no_code = classify_transform_failure(
        "simulated processor failure without a Saxon code", "simulated exception")
    classification_controls.append({
        "control_id": "synthetic_failure_without_code",
        "kind": "classifier-only synthetic control; not an EN input case",
        "expected": "TRANSFORM_ERROR_UNCLASSIFIED / null error_code / no SVRL",
        "observed": {"status": no_code_status, "error_code": no_code, "svrl": None},
        "passed": no_code_status == "TRANSFORM_ERROR_UNCLASSIFIED" and no_code is None})
    summary = {"package_url": PACKAGE_URL, "package_sha256": PACKAGE_SHA256,
               "xslt_member": XSLT_MEMBER, "xslt_sha256": XSLT_SHA256,
               "python": __import__("platform").python_version(),
               "lxml": ET.LXML_VERSION, "libxml2": ET.LIBXML_VERSION,
               "saxonche": __import__("saxonche").__version__,
               "package_xml_count": len(examples), "package_invoice_roots": invoice_roots,
               "package_creditnote_roots": creditnote_roots, "mutations": 8,
               "all_cases": len(results), "mutations_with_failed_asserts": sum(1 for r in mutations if r.get("en16931", {}).get("failed_assert_count", 0)),
               "mutations_without_failed_asserts": sum(1 for r in mutations if r.get("en16931", {}).get("failed_assert_count") == 0),
               "mutations_processor_errors_without_svrl": mutation_errors,
               "package_examples_processor_errors_without_svrl": package_example_errors,
               "all_cases_processor_errors_without_svrl": total_transform_errors,
               "error_classification_controls": classification_controls,
               "package_examples_with_failed_asserts": sum(1 for r in results[:-8] if r.get("en16931", {}).get("failed_assert_count", 0)),
               "xsd_validations": 0, "results": results}
    (out / "results.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in summary.items() if k != "results"}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
