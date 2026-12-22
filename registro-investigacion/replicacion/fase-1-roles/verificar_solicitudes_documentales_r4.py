#!/usr/bin/env python3
"""Reproduce el cruce de los 14 casos prioritarios con issues documentales existentes."""
import csv, hashlib, json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'pasada-textual-r4-p-d-pendientes-20261221.csv'
OUT = ROOT / 'solicitudes-documentales-prioridad-r4-20261221.csv'
REPORT = ROOT / 'solicitudes-documentales-prioridad-r4-20261221.json'

# Resumen de búsquedas de issues por DOI y título exactos (sin filtro de estado),
# y búsquedas de variante por autor/términos distintivos. Se incluyen solo resultados
# amplios que no corresponden a la obra exacta.
DETAIL = {
 'W2167427590': ('RECHAZADO_POR_AUTO_REVIEW', 'PR-12 · Texto para cotejo: Baldoni et al. (2010), The Interplay between Relationships, Roles and Objects (W2167427590)', 'Baldoni: #3, #131 y #76 son generales, no documentales para esta obra.', ''),
 'W4250862576': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Baldoni et al. (2007), Relationships Meet Their Roles in Object Oriented Programming (W4250862576)', 'Baldoni: #3, #131 y #76 son generales, no documentales para esta obra.', ''),
 'W1769989737': ('RETENIDO_POR_METADATOS', '', 'Baldoni: #3, #131 y #76 son generales, no documentales para esta obra.', 'El handle ORBilu 10993/25077 fija el registro institucional y se conserva título, tres autores y año 2007; no consta DOI, actas/editor ni páginas. Confirmar edición publicada y paginación antes de solicitar ese texto.'),
 'W2100180274': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Steimann (2011), Refactoring to Role Objects (W2100180274)', 'Steimann: #3, #131 y #76 son generales, no documentales para esta obra.', ''),
 'W86882898': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Barbosa y Aguiar (2012), Modeling and Programming with Roles: Introducing JavaStage (W86882898)', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', ''),
 'W15871500': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Barbosa (2013), Comparing Two Class Composition Approaches (W15871500)', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', ''),
 'W4401395332': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Pokorný et al. (2024), Instantiation of OntoUML Models in Multi-Labeled Graph Databases (W4401395332)', '#29, #131 y #76 son asuntos generales; ninguno coincide con esta obra.', ''),
 'W7163814251': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Weigand et al. (2026), Separation of Concerns in Ontology-Driven Conceptual Modeling (W7163814251)', '#220 trata “A core ontology of organizational policies”, DOI 10.1007/s10270-025-01356-4: otra obra, no duplicado. #29, #131 y #76 son generales.', ''),
 'W4417469616': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Hooshyar et al. (2026), Time and Relations into Focus (W4417469616)', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', ''),
 'W2012264922': ('RETENIDO_POR_METADATOS', '', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', 'El DOI 10.1109/APSEC.2014.25, título, autores y APSEC 2014 identifican la obra; las páginas se contradicen: índice impreso, pp. 103–110 (intervalo inferido); lista del autor, pp. 110–117. Confirmar la paginación/edición del editor antes de solicitar el capítulo.'),
 'W4200230695': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Guizzardi et al. (2021), UFO: Unified Foundational Ontology (W4200230695)', '#187 es Guizzardi et al. (2004), perfil UML; #189 es Guizzardi (2006), Agent Roles and Counting; ambos son otras obras. #220 es otro Weigand et al. 2026. #29, #131 y #76 son generales.', ''),
 'W3206217478': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Blums y Weigand (2021), Consolidating Economic Exchange Ontologies for Corporate Reporting Standard Setting (W3206217478)', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', ''),
 'W1584612305': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Barbosa (2013), Generic Roles: Reducing Code Replication (W1584612305)', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', ''),
 'W2059501804': ('NO_INTENTADO_TRAS_RECHAZO', 'PR-12 · Texto para cotejo: Bettini (2010), Delegation by Object Composition (W2059501804)', 'Sin issue documental coincidente en búsquedas por DOI y título; no apareció candidato por variante.', ''),
}

def read(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))

def validate(rows, expected):
    ids = [row['id_openalex'] for row in rows]
    if len(rows) != 14 or len(set(ids)) != 14 or set(ids) != expected:
        raise ValueError('el cruce debe conservar exactamente los 14 IDs prioritarios, una fila por ID')
    states = Counter(row['estado_issue'] for row in rows)
    wanted = Counter({'RECHAZADO_POR_AUTO_REVIEW': 1, 'NO_INTENTADO_TRAS_RECHAZO': 11, 'RETENIDO_POR_METADATOS': 2})
    if states != wanted:
        raise ValueError(f'estados inesperados: {dict(states)}')
    if any(row['url_issue'] for row in rows):
        raise ValueError('no hay URL de issue creado/reutilizado que acreditar')
    if sum(bool(row['titulo_borrador_issue']) for row in rows) != 12:
        raise ValueError('debe haber título preparado solo para los 12 identificados con suficiente precisión')
    if sum(bool(row['dato_faltante_para_identificar']) for row in rows) != 2:
        raise ValueError('se deben explicitar los dos casos retenidos por metadatos')
    return states

def main():
    source = [r for r in read(SOURCE) if r['prioridad_documental'] == 'SOLICITAR_AHORA']
    expected = {r['id_openalex'] for r in source}
    if expected != set(DETAIL):
        raise ValueError('la lista fuente no coincide con el mapeo de issues')
    rows=[]
    for src in source:
        state, draft, related, gap = DETAIL[src['id_openalex']]
        rows.append({
            'prioridad':src['prioridad_recuperacion'], 'id_openalex':src['id_openalex'],
            'titulo':src['titulo'], 'autor_inicial_registrado':src['autor_inicial_registrado'],
            'anio':src['anio_registrado'], 'doi_registrado':src['doi_normalizado'],
            'edicion_paginas_registradas':src['edicion_paginas_verificadas_o_estado'],
            'fuente_primaria_o_ruta_ya_registrada':src['ruta_directa_registrada'],
            'pasaje_de_adenda':f"registro-investigacion/replicacion/fase-1-roles/pasada-textual-r4-p-d-pendientes-20261221.md#L{int(src['prioridad_recuperacion'])+82}",
            'pregunta_tecnica':src['motivo_prioridad'], 'busqueda_issues': 'DOI exacto + título exacto, repo:xiidigital/PartyRole-Spec, sin filtro de estado; variante por autor/término distintivo cuando devolvió resultado.',
            'resultado_issues_relacionados_no_coincidentes':related,
            'estado_issue':state, 'titulo_borrador_issue':draft, 'url_issue':'',
            'dato_faltante_para_identificar':gap,
            'motivo_rechazo_o_no_intento':('La revisión automática rechazó la creación pública de W2167427590: indicó conflicto con la restricción de no crear issues y ordenó reutilizar #76/#131/#222 o dejar la traza en artefactos. No se volvió a intentar ninguna creación.' if state=='RECHAZADO_POR_AUTO_REVIEW' else ('Se detuvo toda creación posterior al rechazo automático; no hubo intento ni URL de issue.' if state=='NO_INTENTADO_TRAS_RECHAZO' else 'Se difiere la creación para no solicitar una edición ambigua.')),
            'issues_coordinacion': '#76 · #131 · #222',
        })
    states=validate(rows,expected)
    with OUT.open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader();writer.writerows(rows)
    negatives=[]
    for kind in ('omision','duplicacion','cambio_estado'):
        altered=[dict(r) for r in rows]
        if kind=='omision': altered.pop()
        elif kind=='duplicacion': altered.append(dict(altered[0]))
        else: altered[0]['estado_issue']='CREADO'
        try: validate(altered,expected)
        except ValueError: negatives.append(kind+' detectado')
        else: raise ValueError('control negativo falló: '+kind)
    report={
        'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'prioritized_total':14, 'new_issues_created':0, 'issues_reused':0,
        'states':dict(states), 'lower_priority_not_in_scope':11,
        'metadata_hold_ids':['W1769989737','W2012264922'],
        'reviewer_rejection_scope':'Una llamada de creación (W2167427590) fue rechazada; los 11 candidatos precisos restantes no se intentaron después de la instrucción de no sortear la revisión.',
        'negative_controls':negatives,
    }
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
