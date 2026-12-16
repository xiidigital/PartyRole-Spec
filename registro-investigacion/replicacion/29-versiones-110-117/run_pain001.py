#!/usr/bin/env python3
"""Valida fixtures ficticios con XSD pain.001.001.11 y .12 fijados en el checkout."""
from __future__ import annotations
import hashlib, json, platform
from pathlib import Path
from lxml import etree, __version__ as lxml_version

ROOT = Path(__file__).resolve().parents[3]
PKG = Path(__file__).resolve().parent
FIX = PKG / "fixtures"
OUT = PKG / "results" / "pain001-results.json"
SOURCES = {
    "11": ROOT / "ref/src/ISO_20022/pain.001.001.11.xsd",
    "12": ROOT / "ref/src/ISO_20022/archive_payments_initiation_14_5562feaf0d/pain.001.001.12.xsd",
}
HASHES = {
    "11": "136a8a76e4cc4c94bb9f12057232268d50cf09feca8351eea383a3b29604aed2",
    "12": "7b045a27ad631255e5b5c9235046363a24792ecad774b3a18270da86ad6d8b2c",
}
NS = "http://www.w3.org/2001/XMLSchema"
PARSER = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False, huge_tree=False)

def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def compile_schema(version: str):
    path = SOURCES[version]
    actual = sha(path)
    if actual != HASHES[version]:
        raise SystemExit(f"STOP: schema {version} hash mismatch: {actual}")
    tree = etree.parse(str(path), PARSER)
    root = tree.getroot()
    if root.get("targetNamespace") != f"urn:iso:std:iso:20022:tech:xsd:pain.001.001.{version}":
        raise SystemExit(f"STOP: unexpected namespace for schema {version}")
    if tree.xpath("//xs:include/@schemaLocation | //xs:import/@schemaLocation | //xs:redefine/@schemaLocation", namespaces={"xs": NS}):
        raise SystemExit(f"STOP: external schema dependencies present in {version}")
    return etree.XMLSchema(tree)

def child(parent, local):
    return parent.find(f"{{{parent.tag.split('}')[0][1:]}}}{local}")

def validate(schema, data: bytes):
    doc = etree.fromstring(data, PARSER)
    ok = schema.validate(doc)
    messages = [str(e.message) for e in schema.error_log]
    return ok, messages

def remove_once(root, xpath: str, label: str):
    matches = root.xpath(xpath, namespaces={"p": root.nsmap.get(None)})
    if len(matches) != 1:
        raise SystemExit(f"STOP: mutation {label} expected one target, got {len(matches)}")
    node = matches[0]
    node.getparent().remove(node)

def requiredness(schema_path: Path, names: list[str]) -> dict[str, dict[str, str]]:
    tree = etree.parse(str(schema_path), PARSER)
    result = {}
    for name in names:
        found = tree.xpath(f"//xs:complexType[@name='{name}']/xs:sequence/xs:element", namespaces={"xs": NS})
        result[name] = {e.get("name"): f"{e.get('minOccurs','1')}..{e.get('maxOccurs','1')}" for e in found if e.get("name")}
    return result

def main():
    schemas = {v: compile_schema(v) for v in ("11", "12")}
    fixtures = {v: (FIX / f"pain001_v{v}.xml").read_bytes() for v in ("11", "12")}
    cases = []
    def record(name, schema_v, data, expected, operation):
        observed, errors = validate(schemas[schema_v], data)
        item = {"case":name,"schema":schema_v,"expected_valid":expected,"observed_valid":observed,"pass":observed == expected,"operation":operation,"errors":errors[:3]}
        cases.append(item)
        print(f"{name}: schema={schema_v} expected={'valid' if expected else 'invalid'} observed={'valid' if observed else 'invalid'} pass={item['pass']}")
        if errors:
            print("  error:", errors[0])
    record("v11_native_positive", "11", fixtures["11"], True, "fixture .11 sin mutación")
    record("v12_native_positive", "12", fixtures["12"], True, "fixture .12 sin mutación")
    record("v12_on_v11_negative", "11", fixtures["12"], False, "misma instancia .12 contrastada contra namespace/XSD .11")
    record("v11_on_v12_negative", "12", fixtures["11"], False, "misma instancia .11 contrastada contra namespace/XSD .12")
    p12 = etree.fromstring(fixtures["12"], PARSER)
    ns12 = {"p": p12.nsmap[None]}
    no_init = etree.fromstring(fixtures["12"], PARSER)
    remove_once(no_init, "/p:Document/p:CstmrCdtTrfInitn/p:GrpHdr/p:InitgPty", "missing_initiator")
    record("v12_missing_initiator_negative", "12", etree.tostring(no_init), False, "mutación única: quitar GrpHdr/InitgPty")
    no_debtor = etree.fromstring(fixtures["12"], PARSER)
    remove_once(no_debtor, "/p:Document/p:CstmrCdtTrfInitn/p:PmtInf/p:Dbtr", "missing_debtor")
    record("v12_missing_debtor_negative", "12", etree.tostring(no_debtor), False, "mutación única: quitar PmtInf/Dbtr")
    if not all(c["pass"] for c in cases):
        raise SystemExit("FAIL: unexpected validation outcome")
    structural = {}
    for v, names in [("11", ["GroupHeader95","PaymentInstruction40","CreditTransferTransaction54"]),("12", ["GroupHeader114","PaymentInstruction44","CreditTransferTransaction61"])]:
        structural[v] = requiredness(SOURCES[v], names)
    expected = {
      "11": {"GroupHeader95":{"InitgPty":"1..1"},"PaymentInstruction40":{"Dbtr":"1..1","DbtrAgt":"1..1","UltmtDbtr":"0..1"},"CreditTransferTransaction54":{"UltmtDbtr":"0..1","CdtrAgt":"0..1","Cdtr":"0..1","UltmtCdtr":"0..1"}},
      "12": {"GroupHeader114":{"InitgPty":"1..1"},"PaymentInstruction44":{"Dbtr":"1..1","DbtrAgt":"1..1","UltmtDbtr":"0..1"},"CreditTransferTransaction61":{"UltmtDbtr":"0..1","CdtrAgt":"0..1","Cdtr":"0..1","UltmtCdtr":"0..1"}},
    }
    for v in expected:
        for typ, fields in expected[v].items():
            for field, occurs in fields.items():
                if structural[v].get(typ,{}).get(field) != occurs:
                    raise SystemExit(f"FAIL: structural cardinality mismatch {v} {typ}/{field}")
    result = {
      "kind":"synthetic_local_reconstruction_not_historical_reproduction",
      "environment":{"python":platform.python_version(),"lxml":lxml_version,"libxml2":etree.LIBXML_VERSION},
      "parser":{"resolve_entities":False,"no_network":True,"load_dtd":False},
      "schemas":{v:{"path":str(p.relative_to(ROOT)),"sha256":sha(p),"target_namespace":f"urn:iso:std:iso:20022:tech:xsd:pain.001.001.{v}","compiled":True,"includes_imports_redefines":0} for v,p in SOURCES.items()},
      "fixtures":{v:{"path":str((FIX/f'pain001_v{v}.xml').relative_to(ROOT)),"sha256":sha(FIX/f'pain001_v{v}.xml')} for v in fixtures},
      "structural_cardinalities_checked":structural,
      "cases":cases,"all_expected_outcomes_matched":True,"exit_status":0
    }
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
    print(f"RESULT: {len(cases)} cases; 6/6 expected outcomes; structural assertions passed; output={OUT.relative_to(ROOT)}")

if __name__ == "__main__": main()
