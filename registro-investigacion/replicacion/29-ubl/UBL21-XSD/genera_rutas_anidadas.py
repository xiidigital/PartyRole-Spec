#!/usr/bin/env python3
"""Resuelve un conjunto fijado de rutas anidadas UBL 2.1 sin ejecutar documentos."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from lxml import etree

REPO = Path(__file__).resolve().parents[4]
BASE = REPO / "registro-investigacion/replicacion/29-ubl/UBL21-XSD"
XSD = REPO / "ref/src/UBL-2.1/xsd"
ROUTE_SCHEMAS = [
    XSD / "maindoc/UBL-Invoice-2.1.xsd",
    XSD / "common/UBL-CommonAggregateComponents-2.1.xsd",
]
NS_XSD = "http://www.w3.org/2001/XMLSchema"
NS_UBL = "urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"
NS_CAC = "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
X = f"{{{NS_XSD}}}"
EXPECTED_SHA256 = {
    "invoice": "40fae8cb436f3a9506d7acce65ba162caef3b0bed4d5cbc0992b2153ded4edf4",
    "cac": "939172ad8dd057cd403e7f763f6532184dd5ed4b9de24c42ebb35db4792ba613",
}

# Rutas deliberadamente seleccionadas para contrastar contexto, no un censo de todas
# las rutas del árbol. Cada segmento es el nombre local del elemento descendiente.
CASES = [
    ("cabecera · cliente contable / identificación", "Invoice/AccountingCustomerParty/Party/PartyIdentification", "Identificación de Party dentro de la envoltura AccountingCustomerParty."),
    ("cabecera · cliente contable / entidad legal", "Invoice/AccountingCustomerParty/Party/PartyLegalEntity", "Entidad legal como componente del Party anidado; no clave de asignación."),
    ("cabecera · cliente contable / contacto", "Invoice/AccountingCustomerParty/Party/Contact", "Contacto de Party en contexto de cabecera."),
    ("cabecera · cliente contable / persona", "Invoice/AccountingCustomerParty/Party/Person", "Persona descrita bajo Party; no se infiere que sea titular del rol contable."),
    ("línea · originador", "Invoice/InvoiceLine/OriginatorParty/PartyIdentification", "OriginatorParty (PartyType directo) pertenece a la línea, no al encabezado."),
    ("línea · fabricante de artículo", "Invoice/InvoiceLine/Item/ManufacturerParty/PartyIdentification", "Atribución de fabricante bajo Item en la línea."),
    ("entrega · destinatario", "Invoice/Delivery/DeliveryParty/PartyIdentification", "DeliveryParty (PartyType directo) aparece bajo Delivery."),
    ("entrega · transportista de consignación", "Invoice/Delivery/Shipment/Consignment/CarrierParty/PartyIdentification", "CarrierParty bajo consignación del envío."),
    ("entrega · transportista por etapa", "Invoice/Delivery/Shipment/ShipmentStage/CarrierParty/PartyIdentification", "CarrierParty en una etapa de Shipment; distinto del CarrierParty de Consignment."),
    ("firma · agente de poder", "Invoice/Signature/SignatoryParty/PowerOfAttorney/AgentParty/PartyIdentification", "Agente dentro de PowerOfAttorney de SignatoryParty; estructura documental."),
    ("cabecera · agente bajo Party", "Invoice/AccountingCustomerParty/Party/AgentParty/PartyIdentification", "AgentParty opcional directamente bajo el Party de cliente; distinto de AgentParty dentro de PowerOfAttorney."),
    ("referencia · emisor citado", "Invoice/OrderReference/DocumentReference/IssuerParty/PartyIdentification", "IssuerParty pertenece al documento referenciado."),
    ("envío · ubicación de entrega final", "Invoice/Delivery/Shipment/Consignment/FinalDeliveryParty/PartyIdentification", "Parte de entrega final bajo Consignment, si esa ruta está declarada en este agregado."),
]
EXPECTED_NONTRIVIAL_SAMPLE_ROUTES = {case[1] for case in CASES[:4]}

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def qname(value: str | None, node: etree._Element) -> tuple[str, str] | None:
    if not value:
        return None
    if ":" in value:
        prefix, local = value.split(":", 1)
        return (node.nsmap.get(prefix, ""), local)
    return (node.nsmap.get(None, ""), value)

class Resolver:
    def __init__(self) -> None:
        parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
        self.docs: dict[Path, etree._Element] = {}
        self.globals: dict[tuple[str, str, str], tuple[etree._Element, Path]] = {}
        for path in ROUTE_SCHEMAS:
            root = etree.parse(str(path), parser).getroot()
            self.docs[path] = root
            ns = root.get("targetNamespace", "")
            for child in root:
                if not isinstance(child.tag, str):
                    continue
                kind = etree.QName(child).localname
                if kind in {"element", "complexType", "group", "attributeGroup"} and child.get("name"):
                    self.globals[(ns, child.get("name"), kind)] = (child, path)

    def named_type(self, element: etree._Element) -> tuple[etree._Element | None, Path | None]:
        if element.find(X + "complexType") is not None:
            return element.find(X + "complexType"), None
        typ = qname(element.get("type"), element)
        if typ:
            return self.globals.get((typ[0], typ[1], "complexType"), (None, None))
        ref = qname(element.get("ref"), element)
        if ref:
            return self.globals.get((ref[0], ref[1], "element"), (None, None))
        return None, None

    def particles(self, typ: etree._Element, typ_path: Path | None, seen: frozenset[tuple[str, str]] = frozenset(), choice=False):
        """Yield element particle, declaration, source path, compositor context."""
        # Base type particles are inherited by extension/restriction.
        for base in typ.xpath("./x:complexContent/x:extension/@base | ./x:complexContent/x:restriction/@base", namespaces={"x": NS_XSD}):
            q = qname(base, typ)
            if q and q not in seen:
                found = self.globals.get((q[0], q[1], "complexType"))
                if found:
                    yield from self.particles(found[0], found[1], seen | {q}, choice)

        def walk(node: etree._Element, source: Path | None, in_choice: bool):
            kind = etree.QName(node).localname
            if kind == "element":
                ref = qname(node.get("ref"), node)
                if ref:
                    global_el, global_path = self.globals.get((ref[0], ref[1], "element"), (None, None))
                    if global_el is not None:
                        yield node, global_el, source or global_path, in_choice
                else:
                    yield node, node, source, in_choice
                return
            if kind == "group" and node.get("ref"):
                q = qname(node.get("ref"), node)
                if q and q not in seen:
                    group = self.globals.get((q[0], q[1], "group"))
                    if group:
                        for sub in group[0]:
                            yield from walk(sub, group[1], in_choice or kind == "choice")
                return
            if kind in {"sequence", "choice", "all", "group"}:
                nested_choice = in_choice or kind == "choice"
                for sub in node:
                    if not isinstance(sub.tag, str):
                        continue
                    if etree.QName(sub).namespace == NS_XSD:
                        yield from walk(sub, source, nested_choice)

        for node in typ:
            if not isinstance(node.tag, str):
                continue
            if etree.QName(node).namespace == NS_XSD and etree.QName(node).localname in {"sequence", "choice", "all", "group"}:
                yield from walk(node, typ_path, choice)

    def find(self, route: str):
        parts = route.split("/")
        root_matches = [(el, p) for (ns, name, kind), (el, p) in self.globals.items()
                        if kind == "element" and name == parts[0] and ns == NS_UBL and p.name == "UBL-Invoice-2.1.xsd"]
        if len(root_matches) != 1:
            raise ValueError(f"raíz no única: {route} ({len(root_matches)})")
        current, current_path = root_matches[0]
        chain = [{"name": parts[0], "path": current_path, "particle": current, "declaration": current, "choice": False}]
        for name in parts[1:]:
            typ, typ_path = self.named_type(current)
            if typ is None:
                raise ValueError(f"tipo complejo no resuelto antes de {name}: {route}")
            candidates = []
            for particle, decl, source, in_choice in self.particles(typ, typ_path):
                ref = qname(particle.get("ref"), particle)
                elem_name = (ref[1] if ref else particle.get("name") or decl.get("name"))
                if elem_name == name:
                    candidates.append((particle, decl, source, in_choice))
            if len(candidates) != 1:
                raise ValueError(f"elemento {name} no único/no encontrado en {route}: {len(candidates)}")
            particle, decl, source, in_choice = candidates[0]
            chain.append({"name": name, "path": source, "particle": particle, "declaration": decl, "choice": in_choice})
            current, current_path = decl, source
        return chain

def card(node: etree._Element) -> tuple[int, int | None]:
    lo = int(node.get("minOccurs", "1"))
    hi = node.get("maxOccurs", "1")
    return lo, (None if hi == "unbounded" else int(hi))

def fmt_card(lo: int, hi: int | None) -> str:
    return f"{lo}..{'∞' if hi is None else hi}"

def sample_count(xml_path: Path, route: str) -> int:
    parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    root = etree.parse(str(xml_path), parser).getroot()
    nodes = [root]
    for name in route.split("/")[1:]:
        qn = f"{{{NS_CAC}}}{name}"
        nodes = [child for parent in nodes for child in parent if isinstance(child.tag, str) and child.tag == qn]
    return len(nodes)

def main() -> None:
    resolver = Resolver()
    source_hashes = {
        "invoice": sha(XSD / "maindoc/UBL-Invoice-2.1.xsd"),
        "cac": sha(XSD / "common/UBL-CommonAggregateComponents-2.1.xsd"),
    }
    if source_hashes != EXPECTED_SHA256:
        raise ValueError(f"huellas XSD distintas de la base fijada: {source_hashes}")
    samples = {
        "Invoice_Example": REPO / "ref/src/UBL-2.1/xml/UBL-Invoice-2.1-Example.xml",
        "Invoice_Example_Trivial": REPO / "ref/src/UBL-2.1/xml/UBL-Invoice-2.1-Example-Trivial.xml",
    }
    rows = []
    for label, route, interpretation in CASES:
        chain = resolver.find(route)
        sample_observed = {key: sample_count(path, route) for key, path in samples.items()}
        sample_expected = {"Invoice_Example": 1 if route in EXPECTED_NONTRIVIAL_SAMPLE_ROUTES else 0,
                          "Invoice_Example_Trivial": 0}
        if sample_observed != sample_expected:
            raise ValueError(f"conteo de ejemplo distinto de lo cotejado para {route}: {sample_observed}")
        eff_min, eff_max, any_choice = 1, 1, False
        chain_text = []
        for item in chain:
            lo, hi = card(item["particle"])
            eff_min *= lo
            eff_max = None if eff_max is None or hi is None else eff_max * hi
            any_choice |= item["choice"]
            if item["choice"]:
                eff_min = 0
            path = item["path"]
            line = item["particle"].sourceline
            chain_text.append(f"{item['name']}[{fmt_card(lo, hi)}]@{path.relative_to(REPO)}:L{line}")
        leaf = chain[-1]
        leaf_type = leaf["declaration"].get("type", "inline")
        rows.append({
            "contraste": label,
            "ruta_qname_local": "/".join(["ubl:Invoice"] + [f"cac:{p}" for p in route.split("/")[1:]]),
            "ruta_local": route,
            "cadena_cardinalidades": " > ".join(chain_text),
            "cardinalidad_efectiva_min_conservadora": eff_min,
            "cardinalidad_efectiva_max_cota": "unbounded" if eff_max is None else eff_max,
            "atraviesa_choice": any_choice,
            "tipo_declarado_hoja": leaf_type,
            "xsd_hoja": str(leaf["path"].relative_to(REPO)),
            **{f"muestra_{key}_ocurrencias_esperadas": sample_expected[key] for key in samples},
            **{f"muestra_{key}_ocurrencias_observadas": sample_observed[key] for key in samples},
            "conteos_coinciden": True,
            "interpretacion_del_cotejo": interpretation,
            "alcance": "Inspección estática del XSD UBL 2.1 fijado; no demuestra semántica de negocio externa, persistencia, identidad global ni hecho ocurrido.",
        })
    out = BASE / "rutas-anidadas.csv"
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    manifest = {
        "base_commit": "64a1d5d2ff76758bdf1dec737850c2ee5d3aca2c",
        "edicion": "OASIS UBL 2.1 (2013-11-04)",
        "fuente": "ref/src/UBL-2.1/xsd",
        "sha256_invoice_xsd": source_hashes["invoice"],
        "sha256_cac_xsd": source_hashes["cac"],
        "ejemplos_locales_inspeccionados": {key: {"ruta": str(path.relative_to(REPO)), "sha256": sha(path), "metodo": "conteo de nodos por ruta QName directa; sin almacenar valores"} for key, path in samples.items()},
        "rutas_seleccionadas": len(rows),
        "metodo": "recorrido de tipos/grupos XSD con parser XML sin red ni entidades externas; cardinalidad efectiva conservadora como producto de ocurrencias ancestrales; cota, no expansión de choice.",
        "resultados": rows,
    }
    (BASE / "rutas-anidadas.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"rutas": len(rows), "csv": str(out.relative_to(REPO)), "json": str((BASE / 'rutas-anidadas.json').relative_to(REPO)), "sha256_invoice": manifest['sha256_invoice_xsd'], "sha256_cac": manifest['sha256_cac_xsd']}, ensure_ascii=False))

if __name__ == "__main__":
    main()
