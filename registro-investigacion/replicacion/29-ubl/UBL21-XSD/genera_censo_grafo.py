#!/usr/bin/env python3
"""Censo de alcance de tipos y funciones Party/Role candidatas en XSD UBL 2.1.

El grafo es de tipos/componentes (no de instancias ni de asignaciones). La expansión
de grupos y herencia se limita a construcciones XSD 1.0 declaradas localmente.
"""
from __future__ import annotations

import csv
import hashlib
import json
import platform
import re
from collections import Counter, defaultdict, deque
from pathlib import Path
from lxml import etree

REPO = Path(__file__).resolve().parents[4]
XSD_ROOT = REPO / "ref/src/UBL-2.1/xsd"
MAINDOC = XSD_ROOT / "maindoc"
BASE = REPO / "registro-investigacion/replicacion/29-ubl/UBL21-XSD"
BASE_COMMIT = "64a1d5d2ff76758bdf1dec737850c2ee5d3aca2c"
EXPECTED_XSD_TREE_DIGEST = "e493596f514c8d603ec1c17bbdb070302c7e08156c8eaabb0fbacd1467b7cd8c"
XSD_NS = "http://www.w3.org/2001/XMLSchema"
X = f"{{{XSD_NS}}}"
ROLE_NAME = re.compile(
    r"party|role|person|contact|location|buyer|seller|supplier|customer|"
    r"carrier|consignor|consignee|agent|issuer|payee|originator|forwarder|"
    r"recipient|sender|receiver|provider|signatory|manufacturer|delivery|"
    r"representative|importer|exporter|contractor|contracting|tenderer|"
    r"transportuser|transportserviceprovider|inventoryreporting|"
    r"despatch|shipper|operator|qualifying|endorser|witness|notary",
    re.I,
)
FOCAL_CASES = [
    ("CallForTenders", "ContractingParty"), ("CallForTenders", "OriginatorCustomerParty"),
    ("Tender", "TendererParty"), ("Order", "BuyerCustomerParty"), ("Order", "OriginatorCustomerParty"),
    ("InventoryReport", "RetailerCustomerParty"), ("InventoryReport", "InventoryReportingParty"), ("InventoryReport", "SellerSupplierParty"),
    ("TransportExecutionPlan", "TransportUserParty"), ("TransportExecutionPlan", "TransportServiceProviderParty"),
    ("TransportExecutionPlan", "PayeeParty"), ("TransportExecutionPlan", "CarrierParty"),
    ("TransportExecutionPlanRequest", "TransportUserParty"), ("TransportExecutionPlanRequest", "TransportServiceProviderParty"),
    ("TransportExecutionPlanRequest", "PayeeParty"),
    ("DespatchAdvice", "DespatchSupplierParty"), ("DespatchAdvice", "DeliveryCustomerParty"),
    ("DespatchAdvice", "CarrierParty"),
]

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def qname(value: str | None, node: etree._Element, fallback_ns: str) -> tuple[str, str] | None:
    if not value:
        return None
    if ":" in value:
        prefix, local = value.split(":", 1)
        return node.nsmap.get(prefix, ""), local
    return node.nsmap.get(None, fallback_ns), value

def key(ns: str, name: str) -> str:
    return f"{{{ns}}}{name}"

def card(node: etree._Element) -> tuple[int, int | None]:
    lo = int(node.get("minOccurs", "1"))
    hi = node.get("maxOccurs", "1")
    return lo, None if hi == "unbounded" else int(hi)

def multiply_max(a: int | None, b: int | None) -> int | None:
    return None if a is None or b is None else a * b

def card_text(lo: int, hi: int | None) -> str:
    return f"{lo}..{'unbounded' if hi is None else hi}"

def lexical_category(name: str) -> str:
    if re.search(r"party|role", name, re.I): return "party_role_named"
    if re.search(r"person|contact", name, re.I): return "person_or_contact_named"
    if re.search(r"location|delivery|shipment|consignment|despatch|transport|payment|reference|document", name, re.I): return "context_or_document_named"
    return "other_lexical_candidate"

class GraphBuilder:
    def __init__(self) -> None:
        parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
        self.docs: dict[Path, etree._Element] = {}
        self.schema_ns: dict[Path, str] = {}
        self.elements: dict[tuple[str, str], tuple[etree._Element, Path]] = {}
        self.types: dict[tuple[str, str], tuple[etree._Element, Path]] = {}
        self.simple_types: set[tuple[str, str]] = set()
        self.groups: dict[tuple[str, str], tuple[etree._Element, Path]] = {}
        self.nodes: dict[str, tuple[etree._Element, Path, str, str]] = {}
        self.edges: list[dict] = []
        self.unresolved: list[dict] = []
        self.group_cycles: list[dict] = []
        self.wildcards: list[dict] = []
        for path in sorted(XSD_ROOT.rglob("*.xsd")):
            root = etree.parse(str(path), parser).getroot()
            ns = root.get("targetNamespace", "")
            self.docs[path] = root
            self.schema_ns[path] = ns
            for decl in root:
                if not isinstance(decl.tag, str):
                    continue
                kind = etree.QName(decl).localname
                name = decl.get("name")
                if not name:
                    continue
                q = (ns, name)
                if kind == "element": self.elements[q] = (decl, path)
                elif kind == "complexType":
                    self.types[q] = (decl, path)
                    self.nodes[key(ns, name)] = (decl, path, name, "named")
                elif kind == "simpleType": self.simple_types.add(q)
                elif kind == "group": self.groups[q] = (decl, path)
        self._add_anonymous_global_element_types()

    def _add_anonymous_global_element_types(self) -> None:
        for (ns, name), (element, path) in self.elements.items():
            inline = element.find(X + "complexType")
            if inline is not None:
                node = f"anon:{path.relative_to(REPO)}:L{inline.sourceline}:{name}"
                self.nodes[node] = (inline, path, name, "anonymous-global-element")

    def _global_element(self, particle: etree._Element, path: Path):
        ref = qname(particle.get("ref"), particle, self.schema_ns[path])
        if ref:
            return self.elements.get(ref), ref, True
        name = particle.get("name")
        ns = self.schema_ns[path]
        if particle.get("form") == "unqualified": ns = ""
        return ((particle, path), (ns, name), False) if name else (None, None, False)

    def _type_node(self, element: etree._Element, element_path: Path, element_name: str, parent_node=None):
        inline = element.find(X + "complexType")
        if inline is not None:
            node = f"anon:{element_path.relative_to(REPO)}:L{inline.sourceline}:{element_name}"
            self.nodes.setdefault(node, (inline, element_path, element_name, "anonymous-element"))
            return node
        typ = qname(element.get("type"), element, self.schema_ns[element_path])
        if not typ:
            return None
        if typ in self.types:
            return key(*typ)
        if typ not in self.simple_types and typ[0] != XSD_NS:
            self.unresolved.append({
                "type_qname": key(*typ),
                "archivo": str(element_path.relative_to(REPO)),
                "linea": element.sourceline,
                "elemento": element_name,
                "desde": parent_node,
            })
        return None

    def _walk_particles(self, node: etree._Element, path: Path, parent_node: str, min_parent=1, max_parent=1,
                        in_choice=False, group_chain=(), group_stack=()):
        kind = etree.QName(node).localname if isinstance(node.tag, str) else ""
        lo, hi = card(node) if kind in {"sequence", "choice", "all", "group", "element"} else (1, 1)
        min_here = min_parent * lo
        max_here = multiply_max(max_parent, hi)
        choice_here = in_choice or kind == "choice"
        if kind == "element":
            resolved, element_q, is_ref = self._global_element(node, path)
            if resolved:
                decl, decl_path = resolved
                display_name = element_q[1] if element_q else decl.get("name", "")
                child_node = self._type_node(decl, decl_path, display_name, parent_node)
                # Para elementos locales con inline complexType, resolver el nodo del particle.
                if not child_node:
                    child_node = self._type_node(node, path, display_name, parent_node)
                eff_min = 0 if choice_here else min_here
                if child_node:
                    self.edges.append({
                        "desde": parent_node,
                        "relacion": "elemento",
                        "elemento": display_name,
                        "elemento_qname": key(*(element_q or (self.schema_ns[path], display_name))),
                        "hacia": child_node,
                        "min_efectivo_en_componente": eff_min,
                        "max_cota_en_componente": max_here,
                        "choice": choice_here,
                        "grupos": ">".join(group_chain),
                        "archivo_particula": path,
                        "linea_particula": node.sourceline,
                        "archivo_declaracion": decl_path,
                        "linea_declaracion": decl.sourceline,
                    })
            return
        if kind == "group" and node.get("ref"):
            q = qname(node.get("ref"), node, self.schema_ns[path])
            if not q:
                return
            if q in group_stack:
                self.group_cycles.append({"grupo": key(*q), "archivo": str(path.relative_to(REPO)), "linea": node.sourceline})
                return
            target = self.groups.get(q)
            if not target:
                self.unresolved.append({"group_qname": key(*q), "archivo": str(path.relative_to(REPO)), "linea": node.sourceline, "desde": parent_node})
                return
            group, group_path = target
            for child in group:
                if isinstance(child.tag, str) and etree.QName(child).namespace == XSD_NS:
                    self._walk_particles(child, group_path, parent_node, min_here, max_here, choice_here,
                                         group_chain + (key(*q),), group_stack + (q,))
            return
        if kind in {"sequence", "choice", "all", "group"}:
            for child in node:
                if isinstance(child.tag, str) and etree.QName(child).namespace == XSD_NS:
                    self._walk_particles(child, path, parent_node, min_here, max_here, choice_here,
                                         group_chain, group_stack)
        elif kind == "any":
            self.wildcards.append({"archivo": str(path.relative_to(REPO)), "linea": node.sourceline, "desde": parent_node})

    def build(self) -> None:
        queue = deque(self.nodes)
        processed = set()
        while queue:
            parent = queue.popleft()
            if parent in processed:
                continue
            processed.add(parent)
            typ, path, _, _ = self.nodes[parent]
            # La herencia por extensión hace alcanzable el contenido del tipo base.
            for ext in typ.xpath("./x:complexContent/x:extension", namespaces={"x": XSD_NS}):
                base = qname(ext.get("base"), ext, self.schema_ns[path])
                if base and base in self.types:
                    target = key(*base)
                    self.edges.append({
                        "desde": parent, "relacion": "extiende", "elemento": "", "elemento_qname": "",
                        "hacia": target, "min_efectivo_en_componente": 1, "max_cota_en_componente": 1,
                        "choice": False, "grupos": "", "archivo_particula": path,
                        "linea_particula": ext.sourceline, "archivo_declaracion": self.types[base][1],
                        "linea_declaracion": self.types[base][0].sourceline,
                    })
                    queue.append(target)
                elif base and base not in self.simple_types and base[0] != XSD_NS:
                    self.unresolved.append({"base_qname": key(*base), "archivo": str(path.relative_to(REPO)), "linea": ext.sourceline, "desde": parent})
            # Restriction no hereda el contenido como si fuera una extensión: solo su forma restringida cuenta.
            for restriction in typ.xpath("./x:complexContent/x:restriction", namespaces={"x": XSD_NS}):
                base = qname(restriction.get("base"), restriction, self.schema_ns[path])
                if base:
                    self.edges.append({
                        "desde": parent, "relacion": "restringe", "elemento": "", "elemento_qname": "",
                        "hacia": key(*base), "min_efectivo_en_componente": 1, "max_cota_en_componente": 1,
                        "choice": False, "grupos": "", "archivo_particula": path,
                        "linea_particula": restriction.sourceline,
                        "archivo_declaracion": str(self.types.get(base, (None, path))[1].relative_to(REPO)) if base in self.types else "",
                        "linea_declaracion": self.types[base][0].sourceline if base in self.types else "",
                    })
            # Contenido propio directo de tipo; no se recorre recursivamente por XML arbitrario.
            containers = []
            for child in typ:
                if not isinstance(child.tag, str) or etree.QName(child).namespace != XSD_NS:
                    continue
                if etree.QName(child).localname in {"sequence", "choice", "all", "group", "any"}:
                    containers.append(child)
                elif etree.QName(child).localname in {"complexContent", "simpleContent"}:
                    for grand in child:
                        if isinstance(grand.tag, str) and etree.QName(grand).namespace == XSD_NS:
                            for particle in grand:
                                if isinstance(particle.tag, str) and etree.QName(particle).namespace == XSD_NS and etree.QName(particle).localname in {"sequence", "choice", "all", "group", "any"}:
                                    containers.append(particle)
            for container in containers:
                self._walk_particles(container, path, parent)
            # Enqueue anonymous types discovered from element declarations.
            for node_key in list(self.nodes):
                if node_key not in processed:
                    queue.append(node_key)
        # Edges were emitted while current parent was known only after type iteration.
        # Set the parent by the nearest source type line via recorded staging below.

    def roots(self):
        result = []
        for path in sorted(MAINDOC.glob("*.xsd")):
            schema = self.docs[path]
            ns = self.schema_ns[path]
            root_element = next((c for c in schema if isinstance(c.tag, str) and etree.QName(c).localname == "element" and c.get("name")), None)
            if root_element is None:
                continue
            name = root_element.get("name")
            target = self._type_node(root_element, path, name)
            result.append({"raiz": name, "schema": path, "element_line": root_element.sourceline, "type_node": target})
        return result

def tarjan(nodes, adjacency):
    index = 0
    stack = []
    on_stack = set()
    indices = {}
    low = {}
    components = []
    def visit(v):
        nonlocal index
        indices[v] = low[v] = index; index += 1
        stack.append(v); on_stack.add(v)
        for w in adjacency.get(v, ()):
            if w not in indices:
                visit(w); low[v] = min(low[v], low[w])
            elif w in on_stack:
                low[v] = min(low[v], indices[w])
        if low[v] == indices[v]:
            comp = []
            while True:
                w = stack.pop(); on_stack.remove(w); comp.append(w)
                if w == v: break
            components.append(sorted(comp))
    for node in sorted(nodes):
        if node not in indices: visit(node)
    return components

def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columns); w.writeheader()
        for row in rows: w.writerow(row)

def main() -> None:
    builder = GraphBuilder()
    builder.build()
    roots = builder.roots()
    if len(roots) != 65:
        raise ValueError(f"se esperaban 65 esquemas raíz en maindoc; hallados {len(roots)}")
    # Deduplica solo declaraciones idénticas del mismo borde tipado; conserva
    # declaraciones en distinto archivo/línea aunque el nombre visible coincida.
    dedup = {}
    for e in builder.edges:
        sig = (e["desde"], e["relacion"], e["elemento_qname"], e["hacia"], str(e["archivo_particula"]), e["linea_particula"])
        dedup[sig] = e
    edges = list(dedup.values())
    for e in edges:
        e["archivo_particula"] = str(e["archivo_particula"].relative_to(REPO))
        if isinstance(e["archivo_declaracion"], Path): e["archivo_declaracion"] = str(e["archivo_declaracion"].relative_to(REPO))
    edges.sort(key=lambda e: (e["desde"], e["relacion"], e["elemento"], e["hacia"], e["archivo_particula"], e["linea_particula"]))
    adjacency = defaultdict(list)
    outgoing = defaultdict(list)
    for i, e in enumerate(edges):
        if e["relacion"] in {"elemento", "extiende"} and e["hacia"] in builder.nodes:
            adjacency[e["desde"]].append(e["hacia"])
            outgoing[e["desde"]].append((e["hacia"], i))
    reach = {}
    predecessors = {}
    for root in roots:
        start = root["type_node"]
        if not start:
            reach[root["raiz"]] = set(); predecessors[root["raiz"]] = {}; continue
        prev = {start: None}; q = deque([start])
        while q:
            here = q.popleft()
            for nxt, edge_i in sorted(outgoing.get(here, ()), key=lambda p: (edges[p[1]]["elemento"], edges[p[1]]["relacion"], p[0])):
                if nxt not in prev:
                    prev[nxt] = (here, edge_i); q.append(nxt)
        reach[root["raiz"]] = set(prev)
        predecessors[root["raiz"]] = prev
    roots_by_type = defaultdict(list)
    for root in roots:
        for node in reach[root["raiz"]]: roots_by_type[node].append(root["raiz"])
    roots_by_edge = defaultdict(list)
    for i, e in enumerate(edges):
        if e["relacion"] == "elemento":
            roots_by_edge[i] = sorted(r["raiz"] for r in roots if e["desde"] in reach[r["raiz"]])

    # Candidatos léxicos: filtro de nombres para revisión focalizada, no clasificación semántica.
    function_rows = []
    for i, e in enumerate(edges):
        if e["relacion"] != "elemento" or not ROLE_NAME.search(e["elemento"]): continue
        reachable_roots = roots_by_edge[i]
        if not reachable_roots: continue
        root_name = reachable_roots[0]
        start = next(r["type_node"] for r in roots if r["raiz"] == root_name)
        prev = predecessors[root_name]
        node = e["desde"]
        route_edges = []
        while node != start:
            parent, edge_i = prev[node]
            route_edges.append(edges[edge_i])
            node = parent
        route_edges.reverse()
        route = [root_name]
        for edge in route_edges:
            if edge["relacion"] == "elemento": route.append(edge["elemento"])
            else: route.append(f"[base:{edge['hacia']}]")
        route.append(e["elemento"])
        parent_kind = builder.nodes.get(e["desde"], (None, None, None, ""))[3]
        child_kind = builder.nodes.get(e["hacia"], (None, None, None, ""))[3]
        function_rows.append({
            "componente_padre": e["desde"], "clase_padre": parent_kind,
            "funcion_elemento_candidata": e["elemento"], "qname_elemento": e["elemento_qname"],
            "componente_destino": e["hacia"], "clase_destino": child_kind,
            "categoria_lexica": lexical_category(e["elemento"]),
            "min_componente": e["min_efectivo_en_componente"],
            "max_cota_componente": "unbounded" if e["max_cota_en_componente"] is None else e["max_cota_en_componente"],
            "choice": e["choice"], "grupos_xsd": e["grupos"],
            "archivo_particula": e["archivo_particula"], "linea_particula": e["linea_particula"],
            "archivo_declaracion": e["archivo_declaracion"], "linea_declaracion": e["linea_declaracion"],
            "raices_documentales_alcanzables": ";".join(reachable_roots),
            "n_raices_alcanzables": len(reachable_roots),
            "raiz_de_ruta_minima_ejemplo": root_name,
            "ruta_minima_ejemplo": "/".join(route),
            "nivel": "candidato léxico estructural; verificar semántica en prosa/artefacto antes de mapear",
        })
    function_rows.sort(key=lambda r: (r["funcion_elemento_candidata"], r["componente_padre"], r["componente_destino"], r["archivo_particula"], r["linea_particula"]))

    # Censo por raíz: BFS con visitados; depth es la distancia mínima a cada tipo, no una ruta completa.
    root_rows = []
    for root in roots:
        reach_set = reach[root["raiz"]]
        candidate_edge_count = sum(1 for i, e in enumerate(edges) if e["relacion"] == "elemento" and ROLE_NAME.search(e["elemento"]) and e["desde"] in reach_set)
        reachable_unresolved = sum(1 for u in builder.unresolved if u.get("desde") in reach_set)
        root_rows.append({
            "raiz_documental": root["raiz"], "xsd_raiz": str(root["schema"].relative_to(REPO)),
            "linea_elemento_raiz": root["element_line"], "tipo_raiz": root["type_node"] or "",
            "tipos_complejos_alcanzables": len(reach_set),
            "max_profundidad_minima_tipos": 0,
            "bordes_funcion_candidato_alcanzables": candidate_edge_count,
            "refs_tipo_no_resueltas_alcanzables": reachable_unresolved,
            "ejemplos_ubl21_por_raiz": sum(1 for r in csv.DictReader((BASE / "results/run-1/ejemplos-ubl21.csv").open(encoding="utf-8")) if r["root_element"] == root["raiz"]),
        })
    # Distancias mínimas y por raíz en una pasada separada (sin expandir ciclos).
    for row, root in zip(root_rows, roots):
        prev = predecessors[root["raiz"]]
        depths = {n: 0 for n in prev if prev[n] is None}
        for n in prev:
            if prev[n] is None: continue
            d = 0; cur = n
            while prev[cur] is not None:
                cur = prev[cur][0]; d += 1
            depths[n] = d
        row["max_profundidad_minima_tipos"] = max(depths.values(), default=0)

    # Rutas focales fuera de Invoice para revisar diferencias de contexto y cotejar
    # presencia solo en ejemplos efectivamente existentes para cada raíz.
    sample_rows = list(csv.DictReader((BASE / "results/run-1/ejemplos-ubl21.csv").open(encoding="utf-8")))
    focal_rows = []
    for root_name, wanted_element in FOCAL_CASES:
        root = next((r for r in roots if r["raiz"] == root_name), None)
        if not root:
            continue
        prev = predecessors[root_name]
        matches = [(i, e) for i, e in enumerate(edges)
                   if e["relacion"] == "elemento" and e["elemento"] == wanted_element and e["desde"] in reach[root_name]]
        if not matches:
            focal_rows.append({"raiz": root_name, "funcion_candidata": wanted_element, "estado": "sin_borde_candidato_alcanzable_en_el_grafo_tipado",
                               "ruta_qname": "", "cadena_cardinalidades": "", "min_compuesta": "", "max_cota_compuesta": "",
                               "ejemplos_locales": 0, "resultados_por_ejemplo": ""})
            continue
        for edge_i, target_edge in matches:
            node = target_edge["desde"]
            route_edge_indices = []
            while node != root["type_node"]:
                previous, prior_edge = prev[node]
                route_edge_indices.append(prior_edge)
                node = previous
            route_edge_indices.reverse()
            path_indices = route_edge_indices + [edge_i]
            names = [root_name]
            min_total, max_total, has_choice = 1, 1, False
            card_chain = []
            for path_edge_i in path_indices:
                path_edge = edges[path_edge_i]
                if path_edge["relacion"] == "elemento":
                    names.append(path_edge["elemento"])
                    min_total *= path_edge["min_efectivo_en_componente"]
                    max_total = multiply_max(max_total, path_edge["max_cota_en_componente"])
                    has_choice |= path_edge["choice"]
                    card_chain.append(f"{path_edge['elemento']}[{card_text(path_edge['min_efectivo_en_componente'], path_edge['max_cota_en_componente'])}]@{path_edge['archivo_particula']}:L{path_edge['linea_particula']}")
                else:
                    card_chain.append(f"[extiende {path_edge['hacia']}]")
            if has_choice:
                min_total = 0
            qroute = "/".join([f"ubl:{names[0]}"] + [f"cac:{n}" for n in names[1:]])
            examples = [r for r in sample_rows if r["root_element"] == root_name]
            per_example = []
            for example in examples:
                xml_path = REPO / example["path"]
                parser = etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
                xml_root = etree.parse(str(xml_path), parser).getroot()
                cac_ns = xml_root.nsmap.get("cac")
                nodes = [xml_root]
                for element_name in names[1:]:
                    qn = f"{{{cac_ns}}}{element_name}"
                    nodes = [child for parent in nodes for child in parent if isinstance(child.tag, str) and child.tag == qn]
                per_example.append(f"{example['path']}#{len(nodes)}@{example['sha256']}")
            focal_rows.append({
                "raiz": root_name, "funcion_candidata": wanted_element,
                "componente_padre": target_edge["desde"], "componente_destino": target_edge["hacia"],
                "estado": "resuelta; nombre candidato léxico, no equivalencia semántica",
                "ruta_qname": qroute, "cadena_cardinalidades": " > ".join(card_chain),
                "min_compuesta": min_total, "max_cota_compuesta": "unbounded" if max_total is None else max_total,
                "ejemplos_locales": len(examples), "resultados_por_ejemplo": ";".join(per_example),
                "archivo_particula": target_edge["archivo_particula"], "linea_particula": target_edge["linea_particula"],
            })
    focal_rows.sort(key=lambda r: (r["raiz"], r["funcion_candidata"], r.get("archivo_particula", ""), r.get("linea_particula", 0)))

    # SCC/ciclos del grafo de componentes (solo aristas de contenido y extensión).
    scc = tarjan(builder.nodes, adjacency)
    cyclic = [c for c in scc if len(c) > 1 or (len(c) == 1 and c[0] in adjacency.get(c[0], ()))]
    cycle_rows = [{"componente_ciclico": f"SCC-{i+1:03d}", "nodos": ";".join(comp), "n_tipos": len(comp)} for i, comp in enumerate(sorted(cyclic, key=lambda c: (len(c), c[0])))]

    edge_rows = []
    for i, e in enumerate(edges):
        edge_rows.append({
            **{k: e[k] for k in ("desde", "relacion", "elemento", "elemento_qname", "hacia", "min_efectivo_en_componente", "choice", "grupos", "archivo_particula", "linea_particula", "archivo_declaracion", "linea_declaracion")},
            "max_cota_en_componente": "unbounded" if e["max_cota_en_componente"] is None else e["max_cota_en_componente"],
            "candidato_party_role_contexto": bool(e["relacion"] == "elemento" and ROLE_NAME.search(e["elemento"])),
            "categoria_lexica": lexical_category(e["elemento"]) if e["relacion"] == "elemento" else "",
            "n_raices_alcanzables_desde_padre": len(roots_by_edge.get(i, [])),
            "raices_alcanzables_desde_padre": ";".join(roots_by_edge.get(i, [])),
        })

    node_rows = []
    for node in sorted(builder.nodes):
        decl, path, name, node_kind = builder.nodes[node]
        reachable_roots = sorted(roots_by_type.get(node, []))
        node_rows.append({
            "tipo_complejo": node, "nombre_local": name, "clase": node_kind,
            "xsd_definicion": str(path.relative_to(REPO)), "linea_definicion": decl.sourceline,
            "alcanzable_desde_raiz_documental": bool(reachable_roots),
            "n_raices_alcanzables": len(reachable_roots),
            "raices_documentales_alcanzables": ";".join(reachable_roots),
        })

    write_csv(BASE / "grafo-componentes-ubl21.csv", edge_rows, list(edge_rows[0]))
    write_csv(BASE / "nodos-componentes-ubl21.csv", node_rows, list(node_rows[0]))
    write_csv(BASE / "funciones-anidadas-ubl21.csv", function_rows, list(function_rows[0]))
    write_csv(BASE / "alcance-raices-ubl21.csv", root_rows, list(root_rows[0]))
    write_csv(BASE / "rutas-focales-fuera-invoice.csv", focal_rows, list(focal_rows[0]))
    write_csv(BASE / "ciclos-tipos-ubl21.csv", cycle_rows, ["componente_ciclico", "nodos", "n_tipos"])
    unresolved_rows = []
    seen_unresolved = set()
    for u in builder.unresolved:
        row = {k: (str(v.relative_to(REPO)) if isinstance(v, Path) else v) for k, v in u.items()}
        sig = tuple(sorted((k, str(v)) for k, v in row.items()))
        if sig not in seen_unresolved: seen_unresolved.add(sig); unresolved_rows.append(row)
    unresolved_cols = sorted({k for r in unresolved_rows for k in r}) or ["tipo_qname", "archivo", "linea"]
    write_csv(BASE / "tipos-no-resueltos-ubl21.csv", unresolved_rows, unresolved_cols)
    hashes = {str(p.relative_to(REPO)): sha(p) for p in sorted(XSD_ROOT.rglob("*.xsd"))}
    reachable_union = set().union(*reach.values()) if reach else set()
    tree_digest = hashlib.sha256("".join(f"{path} {digest}\n" for path, digest in sorted(hashes.items())).encode()).hexdigest()
    if tree_digest != EXPECTED_XSD_TREE_DIGEST:
        raise ValueError(f"el conjunto XSD no coincide con el snapshot fijado: {tree_digest}")
    reachable_edge_count = sum(1 for e in edges if e["relacion"] in {"elemento", "extiende"} and e["desde"] in reachable_union)
    shared_type_count = sum(1 for node in reachable_union if len(roots_by_type[node]) > 1)
    shared_function_edge_count = sum(1 for i, e in enumerate(edges) if e["relacion"] == "elemento" and ROLE_NAME.search(e["elemento"]) and len(roots_by_edge.get(i, [])) > 1)
    summary = {
        "base_commit": BASE_COMMIT,
        "version": "OASIS UBL 2.1 (2013-11-04)",
        "entorno": {"python": platform.python_version(), "lxml": ".".join(map(str, etree.LXML_VERSION[:3]))},
        "entrada": {"xsd_directory": str(XSD_ROOT.relative_to(REPO)), "xsd_count": len(hashes), "xsd_tree_sha256": tree_digest, "xsd_sha256_by_file": hashes},
        "metodo": "Grafo finito de complexType globales y tipos anónimos alcanzados; expansión de secuencia/choice/all/group, referencias de elemento, complexContent extension; BFS con conjunto visitado y SCC para ciclos.",
        "cobertura": {
            "xsd_common": len(list((XSD_ROOT / "common").glob("*.xsd"))),
            "xsd_maindoc": len(list(MAINDOC.glob("*.xsd"))),
            "roots_detected": len(roots), "roots_with_type": sum(bool(r["type_node"]) for r in roots),
            "global_complex_types": len(self_count := builder.types), "named_simple_types": len(builder.simple_types),
            "groups": len(builder.groups), "type_nodes_all_named_plus_anonymous": len(builder.nodes),
            "type_nodes_reachable_from_document_roots": len(reachable_union),
            "type_nodes_unreachable_from_document_roots": len(set(builder.nodes) - reachable_union),
            "reachable_types_shared_by_multiple_roots": shared_type_count,
            "unique_typed_edges_in_component_graph": len(edges), "reachable_element_or_extension_edges": reachable_edge_count,
            "lexical_function_candidate_edges_reachable": len(function_rows),
            "lexical_function_candidate_edges_shared_by_multiple_roots": shared_function_edge_count,
            "focused_route_queries_outside_invoice": len(FOCAL_CASES),
            "focused_route_rows_outside_invoice": len(focal_rows),
            "candidate_edge_counts_by_lexical_category": dict(sorted(Counter(r['categoria_lexica'] for r in function_rows).items())),
            "unresolved_type_or_group_references": len(unresolved_rows), "wildcard_any_particles": len(builder.wildcards),
            "recursive_group_reference_hits": len(builder.group_cycles), "cyclic_sccs_type_graph": len(cyclic),
            "max_shortest_type_depth_any_root": max((r["max_profundidad_minima_tipos"] for r in root_rows), default=0),
        },
        "limitations": [
            "Nombre candidato no es semántica: cada fila lexical debe cotejarse contra definición/prosa antes de mapear.",
            "No se expande substitutionGroup como elementos hijos; se registran sus declaraciones en estadística separada.",
            "xs:any y referencias de grupo recursivas no se expanden; su cantidad se informa.",
            "Las cardinalidades de borde conservan el camino de partícula del componente; no se multiplican por todos los caminos de raíz.",
            "No se inspeccionan valores de instancias ni se valida persistencia, identidad longitudinal, mandato, ejercicio o continuidad.",
            "Profundidad es distancia mínima del grafo de tipos; no es longitud máxima de ruta XML en presencia de ciclos.",
        ],
        "substitution_group_declarations": sum(1 for root in builder.docs.values() for e in root.xpath(".//x:element[@substitutionGroup]", namespaces={"x": XSD_NS})),
        "roots": [{"name": r["raiz"], "schema": str(r["schema"].relative_to(REPO)), "type": r["type_node"]} for r in roots],
    }
    (BASE / "censo-grafo-ubl21.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"root_schemas": len(roots), "xsd_files": len(hashes), "type_nodes": len(builder.nodes), "reachable_type_nodes": len(reachable_union), "edges": len(edges), "candidate_function_edges": len(function_rows), "unresolved": len(unresolved_rows), "cyclic_sccs": len(cyclic), "max_shortest_depth": summary["cobertura"]["max_shortest_type_depth_any_root"], "focused_route_queries": len(FOCAL_CASES), "focused_route_rows": len(focal_rows)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
