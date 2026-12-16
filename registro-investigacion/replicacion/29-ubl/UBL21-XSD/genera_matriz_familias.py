#!/usr/bin/env python3
"""Genera la matriz por documento desde el PDF/XSD local, sin ejecutar contenido UBL."""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import re
import subprocess
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlparse
from lxml import etree

REPO = Path(__file__).resolve().parents[4]
BASE = REPO / 'registro-investigacion/replicacion/29-ubl/UBL21-XSD'
PDF = REPO / 'ref/src/UBL-2.1/UBL-2.1.pdf'
RESULTS = BASE / 'results/run-1'
# Raíces con lectura humana focalizada documentada en README; no equivale a validación de instancia.
MANUAL = {
    'ApplicationResponse', 'AwardedNotification', 'CallForTenders',
    'ContractNotice', 'ContractAwardNotice', 'GuaranteeCertificate',
    'PriorInformationNotice', 'Tender', 'TenderReceipt',
    'TendererQualification', 'TendererQualificationResponse', 'UnawardedNotification',
    'Invoice', 'CreditNote', 'RemittanceAdvice', 'FreightInvoice',
    'DespatchAdvice', 'ReceiptAdvice', 'Order', 'TransportExecutionPlan',
    'Catalogue', 'CatalogueDeletion', 'CatalogueItemSpecificationUpdate',
    'CataloguePricingUpdate', 'CatalogueRequest', 'ExceptionCriteria',
    'ExceptionNotification', 'Forecast', 'ForecastRevision',
    'ForwardingInstructions', 'GoodsItemItinerary', 'InstructionForReturns',
    'InventoryReport', 'ItemInformationRequest', 'BillOfLading', 'PackingList',
    'ProductActivity', 'RetailEvent', 'StockAvailabilityReport',
    'TradeItemLocationProfile', 'TransportExecutionPlanRequest',
    'TransportProgressStatus', 'TransportProgressStatusRequest',
    'TransportServiceDescription', 'TransportServiceDescriptionRequest',
    'TransportationStatus', 'TransportationStatusRequest', 'Waybill',
    'FulfilmentCancellation', 'AttachedDocument', 'CertificateOfOrigin',
    'DebitNote', 'DocumentStatus', 'DocumentStatusRequest', 'OrderCancellation',
    'OrderChange', 'OrderResponse', 'OrderResponseSimple', 'Quotation',
    'Reminder', 'RequestForQuotation', 'SelfBilledCreditNote',
    'SelfBilledInvoice', 'Statement', 'UtilityStatement',
}
ROOT_ROLE_NAME = re.compile(r'(party|role|person|contact|location|supplier|customer|buyer|seller|consignor|consignee|carrier|forwarder|shipper|provider|receiver|sender|originator|payee|agent|inventoryreporting|transportuser|issuer)', re.I)
FIELDS = ('Processes involved', 'Submitter role', 'Receiver role', 'Normative schema')
LABEL = re.compile(r'^\s*(Processes involved|Submitter role|Receiver role|Normative schema)\s{2,}(.*)\s*$')
END_METADATA = re.compile(r'^\s*(Runtime schema|RELAX NG schema|Document model|Summary report|UBL 2\.1 example instance|UBL-2\.1|Standards Track Work Product|Page \d+)')


def sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()


def norm(value: str) -> str:
    return re.sub(r'[^a-z0-9]', '', value.lower())


def get_metadata(block: str) -> dict[str,str]:
    lines=block.splitlines(); found={}
    i=0
    while i < len(lines):
        m=LABEL.match(lines[i])
        if not m:
            i+=1; continue
        key=m.group(1)
        if key in found:
            raise ValueError(f'campo repetido en bloque PDF: {key}')
        parts=[m.group(2).strip()]
        j=i+1
        while j < len(lines) and not LABEL.match(lines[j]) and not END_METADATA.match(lines[j]):
            continuation=lines[j].strip()
            if continuation:
                if parts[-1].endswith('-') and continuation[:1].islower():
                    parts[-1]=parts[-1][:-1]+continuation
                else:
                    parts.append(continuation)
            j+=1
        found[key]=' '.join(parts).strip()
        i=j
    missing=set(FIELDS)-set(found)
    if missing:
        raise ValueError(f'faltan campos en bloque PDF: {sorted(missing)}')
    return found


def inspect_root_xsd(schema: Path) -> dict[str,str]:
    """Extrae cardinalidades y elementos directos; el nombre solo es un candidato, no semántica."""
    parser=etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    root=etree.parse(str(schema), parser).getroot()
    xns={'x':'http://www.w3.org/2001/XMLSchema'}
    document=root.find('x:element',xns)
    if document is None or not document.get('type'):
        raise ValueError(f'raíz/documento sin elemento tipado: {schema}')
    type_name=document.get('type').split(':')[-1]
    complex_type=root.find(f"x:complexType[@name='{type_name}']",xns)
    sequence=complex_type.find('x:sequence',xns) if complex_type is not None else None
    if sequence is None:
        raise ValueError(f'secuencia raíz no identificada: {schema}')
    elements=sequence.findall('x:element',xns)
    def card(element):
        return f"{element.get('minOccurs','1')}..{element.get('maxOccurs','1')}"
    source_lines=schema.read_text(encoding='utf-8').splitlines()
    def ref_line(element):
        ref=element.get('ref')
        if not ref: return element.sourceline
        matches=[i for i,line in enumerate(source_lines,1) if f'ref=\"{ref}\"' in line]
        if not matches: raise ValueError(f'ref XSD sin localizador textual: {ref} en {schema}')
        return min(matches,key=lambda i:abs(i-element.sourceline))
    id_element=next((e for e in elements if (e.get('ref') or '').split(':')[-1]=='ID'),None)
    validity=next((e for e in elements if (e.get('ref') or '').split(':')[-1]=='ValidityPeriod'),None)
    candidates=[]
    for element in elements:
        name=element.get('ref') or element.get('name') or ''
        if ROOT_ROLE_NAME.search(name):
            candidates.append(f'{name}[{card(element)}]@L{ref_line(element)}')
    return {
        'cbc_id_raiz': f'{card(id_element)}@L{ref_line(id_element)}' if id_element is not None else '',
        'periodo_validez_raiz': f'{card(validity)}@L{ref_line(validity)}' if validity is not None else '',
        'elementos_party_role_raiz_candidatos': ';'.join(candidates),
    }


def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',default=str(BASE/'matriz-familias-party-role.csv'))
    args=ap.parse_args()
    converted=subprocess.run(['pdftotext','-layout',str(PDF),'-'],check=True,capture_output=True,text=True).stdout.replace('\f','\n')
    headings=list(re.finditer(r'(?m)^3\.1\.(\d+)\s+(.+?)\s*$',converted))
    if len(headings)!=65:
        raise SystemExit(f'conteo de secciones §3.1 inesperado: {len(headings)}; esperado 65')
    docs={r['root_element']:r for r in csv.DictReader((RESULTS/'documentos-ubl21.csv').open(newline=''))}
    route_counts=Counter(r['document'] for r in csv.DictReader((RESULTS/'rutas-partes-roles.csv').open(newline='')))
    example_rows=list(csv.DictReader((RESULTS/'ejemplos-ubl21.csv').open(newline='')))
    compiled=json.loads((RESULTS/'results.json').read_text())['compiled_document_schemas']
    reported_closures={row['root_element']:row['dependency_count'] for row in compiled}
    xsd_root=(REPO/'ref/src/UBL-2.1/xsd').resolve()
    common_root=(xsd_root/'common').resolve()
    parser=etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
    def schema_closure(entry: Path) -> set[Path]:
        # Recorre el grafo local real; no cuenta el esquema raíz como módulo común.
        pending=[entry.resolve(strict=True)]; visited=set()
        while pending:
            current=pending.pop()
            if current in visited: continue
            if not current.is_relative_to(xsd_root):
                raise ValueError(f'XSD fuera del árbol permitido: {current}')
            visited.add(current)
            root=etree.parse(str(current),parser).getroot()
            for node in root.xpath('.//*[@schemaLocation]'):
                location=node.get('schemaLocation','')
                parsed=urlparse(location)
                if parsed.scheme or parsed.netloc:
                    raise ValueError(f'schemaLocation externo bloqueado: {location}')
                target=(current.parent/unquote(location)).resolve(strict=True)
                if not target.is_relative_to(xsd_root):
                    raise ValueError(f'schemaLocation fuera del árbol XSD bloqueado: {location}')
                pending.append(target)
        return visited
    common_counts={}; closure_counts={}
    for root,doc in docs.items():
        root_path=(REPO/doc['schema_path']).resolve(strict=True)
        closure=schema_closure(root_path)
        common_modules={path for path in closure if path.is_relative_to(common_root)}
        if root_path not in closure:
            raise AssertionError(f'la clausura no incluye su raíz: {root}')
        if root_path in common_modules:
            raise AssertionError(f'la raíz fue contada como módulo común: {root}')
        if closure-{root_path} != common_modules:
            raise AssertionError(f'la clausura de {root} contiene rutas que no son raíz ni XSD común')
        if len(closure) != reported_closures[root]:
            raise AssertionError(f'la clausura real de {root} ({len(closure)}) no coincide con results.json ({reported_closures[root]})')
        common_counts[root]=len(common_modules)
        closure_counts[root]=len(closure)
    invoice_closure=closure_counts['Invoice']; invoice_common=common_counts['Invoice']
    if (invoice_closure,invoice_common)!=(14,13):
        raise AssertionError(f'Invoice debe tener 14 archivos de clausura (raíz incluida), 13 comunes; observado {(invoice_closure,invoice_common)}')
    examples_by_root={root:[r for r in example_rows if r['root_element']==root] for root in docs}
    sections={}
    for i,h in enumerate(headings):
        end=headings[i+1].start() if i+1<len(headings) else len(converted)
        title=h.group(2).strip()
        root=next((r for r in docs if norm(r)==norm(title)),None)
        if not root: raise SystemExit(f'título §3.1 sin raíz XSD: {title}')
        if root in sections: raise SystemExit(f'raíz duplicada §3.1: {root}')
        sections[root]=(int(h.group(1)),title,get_metadata(converted[h.end():end]))
    if set(sections)!=set(docs):
        raise SystemExit(f'diferencia de raíces: falta {sorted(set(docs)-set(sections))}; extra {sorted(set(sections)-set(docs))}')
    fields=['raiz_documental','seccion_pdf','titulo_pdf','proceso_declarado','rol_emisor_declarado','rol_receptor_declarado','xsd_referido_en_pdf','xsd_raiz','sha256_xsd_raiz','cantidad_xsd_comunes_reutilizadas','ejemplos_xml_locales','cantidad_ejemplos','rutas_party_role_candidatas_lexicas','cbc_id_raiz','periodo_validez_raiz','elementos_party_role_raiz_candidatos','xsd_raiz_compilado','nivel_revision_party_role','sha256_pdf_especificacion']
    out=Path(args.out)
    out.parent.mkdir(parents=True,exist_ok=True)
    with out.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); w.writeheader()
        for root,doc in sorted(docs.items()):
            n, title, meta=sections[root]
            ex=examples_by_root[root]
            pdf_schema='ref/src/UBL-2.1/'+meta['Normative schema']
            if doc['schema_path'] != pdf_schema:
                raise SystemExit(f'XSD declarado en PDF no coincide con raíz inventariada: {root}: {pdf_schema} != {doc["schema_path"]}')
            direct=inspect_root_xsd(REPO / doc['schema_path'])
            w.writerow({
                'raiz_documental':root,
                'seccion_pdf':f'§3.1.{n}',
                'titulo_pdf':title,
                'proceso_declarado':meta['Processes involved'],
                'rol_emisor_declarado':meta['Submitter role'],
                'rol_receptor_declarado':meta['Receiver role'],
                'xsd_referido_en_pdf':meta['Normative schema'],
                'xsd_raiz':doc['schema_path'],
                'sha256_xsd_raiz':doc['source_sha256'],
                'cantidad_xsd_comunes_reutilizadas':common_counts[root],
                'ejemplos_xml_locales':';'.join(x['path'] for x in ex),
                'cantidad_ejemplos':len(ex),
                'rutas_party_role_candidatas_lexicas':route_counts[root],
                **direct,
                'xsd_raiz_compilado':'sí',
                'nivel_revision_party_role':'cotejo humano focalizado de cardinalidades (ver README)' if root in MANUAL else 'solo compilación e inventario léxico automatizado; semántica individual pendiente',
                'sha256_pdf_especificacion':sha(PDF),
            })
    grouped={}
    for row in csv.DictReader(out.open(newline='',encoding='utf-8')):
        grouped.setdefault(row['proceso_declarado'],[]).append(row)
    summary=out.with_name('resumen-familias.csv')
    with summary.open('w',newline='',encoding='utf-8') as f:
        sw=csv.DictWriter(f,fieldnames=['proceso_declarado','cantidad_tipos_documentales','raices_documentales','cantidad_ejemplos_xml','raices_sin_ejemplo','raices_con_cotejo_humano_party_role'],lineterminator='\n')
        sw.writeheader()
        for process,items in sorted(grouped.items()):
            roots=[x['raiz_documental'] for x in items]
            sw.writerow({
                'proceso_declarado':process,
                'cantidad_tipos_documentales':len(items),
                'raices_documentales':';'.join(roots),
                'cantidad_ejemplos_xml':sum(int(x['cantidad_ejemplos']) for x in items),
                'raices_sin_ejemplo':';'.join(x['raiz_documental'] for x in items if int(x['cantidad_ejemplos'])==0),
                'raices_con_cotejo_humano_party_role':';'.join(x['raiz_documental'] for x in items if x['nivel_revision_party_role'].startswith('cotejo humano')),
            })
    try: out_label=out.relative_to(REPO).as_posix()
    except ValueError: out_label=str(out)
    try: summary_label=summary.relative_to(REPO).as_posix()
    except ValueError: summary_label=str(summary)
    print(f'filas={len(docs)} procesos={len(grouped)} secciones={len(headings)} ejemplos={sum(len(v) for v in examples_by_root.values())} raíces_con_ejemplo={sum(bool(v) for v in examples_by_root.values())} modulos_comunes_por_raiz={min(common_counts.values())}..{max(common_counts.values())} invoice_clausura={invoice_closure} invoice_comunes={invoice_common} pdf_sha256={sha(PDF)} salida={out_label} resumen={summary_label}')

if __name__=='__main__': main()
