#!/usr/bin/env python3
"""Extrae 14 registros archivados de resúmenes exactos para las coincidencias P del corte."""
import csv,json,pathlib,hashlib,collections
ROOT=pathlib.Path(__file__).resolve().parent
IDS=['W1498444112','W2108234081','W2083177526','W4213418540','W4234309508','W7124158316','W118380698','W1491753525','W1758946657','W2116046643','W2799899844','W4213097648','W4292963424','W4392988614']
PH='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/'
DIRECT={
 'W1498444112':'registro-investigacion/replicacion/fase-1-roles/formalizacion-r6-51-e1-etapa1-20261223/consultas-dirigidas-openalex-13-20261223/W1498444112.json',
 'W2108234081':'registro-investigacion/replicacion/fase-1-roles/consultas-modelado-conceptual-20261218/openalex_role_conceptual_modelling_page1.json',
 'W4213418540':PH+'responses/raw/DOI-LIST-01.json',
 'W4234309508':PH+'responses/raw/DOI-LIST-02.json'}
PHRASES={
 'W1498444112':'evolves a role taxonomy, and assigns agents to roles based on their observed performance',
 'W2108234081':'the roles they play, and the types they instantiate',
 'W2083177526':'overlapping relationships among higher order abstraction entities such as organizations of agents',
 'W4213418540':'functionally organized group agent',
 'W4234309508':'the assignment of function, and constitutive rules',
 'W7124158316':'social relationships represented as commitments',
 'W118380698':'dynamically introduce and resolve hierarchy layers',
 'W1491753525':'estructura, funcionalidad, normalización, dinamicidad y entorno',
 'W1758946657':'the whole system changes it structure by adding or removing agents',
 'W2116046643':'customisable agent-oriented methodology based on consistent, well-defined concepts',
 'W2799899844':'individual tasks are allocated to autonomous entities, known as agents',
 'W4213097648':'different knowledge engineers could generate mutually inconsistent models',
 'W4292963424':'ontologies de domaine',
 'W4392988614':'taxonomy based exclusively on their unity and individuation principles'}
INTERP={
'W1498444112':('Mecanismo directo de roles: evolución de una taxonomía y asignación de agentes de software según el desempeño observado.','Muestra expectativas descriptivas del papel; no establece identidad de una parte real, autoridad jurídica ni ejercicio normativo del papel.'),
'W2108234081':('La ontología estructural fundacional incluye explícitamente objetos, relaciones, roles y tipos.','El resumen identifica constructos, pero no contiene definiciones detalladas ni evidencia por pasaje o página de la tesis.'),
'W2083177526':('El modelo organizacional de sistemas multiagente contempla organizaciones, mundos y universos de orden superior que se superponen.','El resumen describe un modelo informal o semiformal; no muestra un mecanismo específico de asignación de papel a una parte ni de autoridad.'),
'W4213418540':('Intencionalidad colectiva, agentes grupales, participación y grupos bajo control externo.','El resumen es de ontología social; no aporta un modelo formal de partes y roles ni evidencia operativa de asignación o ejercicio.'),
'W4234309508':('Los conceptos fundacionales incluyen intencionalidad colectiva, asignación de función y reglas constitutivas.','El resumen no muestra las reglas formales ni una correspondencia entre parte y papel.'),
'W7124158316':('Las relaciones sociales entre agentes de software se representan como compromisos mediante protocolos y artefactos de compromiso.','Modelo de simulación o programación de agentes; no establece partes humanas o jurídicas ni autoridad jurídica efectiva.'),
'W118380698':('Formación dinámica y distribuida de jerarquías en un sistema multiagente organizacional.','El resumen presenta un método de jerarquía y control, no una tipificación de partes y roles ni autoridad jurídica.'),
'W1491753525':('La tesis propone estructura organizacional, funciones, normas, dinámica, entorno y metamodelos para sistemas multiagente abiertos.','Modelo de organización de agentes de software; hace falta el texto íntegro para comprobar los constructos de papel y asignación.'),
'W1758946657':('La revisión distingue la reorganización de agentes de la reorganización de la organización.','Solo resumen de revisión; no se establece un mecanismo específico y transferible de partes y roles.'),
'W2116046643':('O-MaSE es una metodología de ingeniería de sistemas multiagente basada en organizaciones, con conceptos definidos y complementos.','El resumen no identifica una relación parte-papel ni distingue asignación de papel y ejecución.'),
'W2799899844':('La revisión sobre sistemas multiagente señala la asignación de tareas a agentes autónomos.','La asignación de tareas por sí sola no constituye un modelo de partes y roles.'),
'W4213097648':('Los casos de modelado con ontologías fundacionales buscan una práctica de modelado más coherente.','Contexto metodológico o editorial; el resumen no define mecanismos de partes y roles.'),
'W4292963424':('El resumen de las actas describe ontologías de dominio y herramientas de la Web semántica para humanidades digitales.','El resumen no enuncia un mecanismo de partes y roles; esto no es una exclusión por texto íntegro.'),
'W4392988614':('El resumen trata la individuación de procesos, la constitución temporalizada y una taxonomía de procesos.','Podría informar la distinción entre intervalos de procesos y de roles; no enuncia un mecanismo de partes y roles.'),
}
def readcsv(path):return list(csv.DictReader(open(path,encoding='utf-8-sig',newline='')))
def find(obj,w,path='$'):
 if isinstance(obj,dict):
  if (obj.get('id') or '').endswith('/'+w):return obj,path
  for k,v in obj.items():
   x=find(v,w,path+'.'+k)
   if x:return x
 elif isinstance(obj,list):
  for i,v in enumerate(obj):
   x=find(v,w,f'{path}[{i}]')
   if x:return x
 return None
def render(a):return ' '.join(word for pos,word in sorted((pos,word) for word,poses in a.items() for pos in poses))
def build(snapshot):
 snap=pathlib.Path(snapshot);phase=snap/'registro-investigacion/replicacion/fase-1-roles';meta=phase/'campana-metadata-e05-pd-1969-local-20261223'
 sem={r['identidad']:r for r in readcsv(meta/'adjudicacion-semantica-1708.csv')}
 rec=[]
 for w in IDS:
  r=sem.get(w)
  rel=DIRECT.get(w)
  if rel is None:
   if not r or not r.get('archivo_json'):raise SystemExit('missing exact archived response locator: '+w)
   rel=PH+r['archivo_json']
  path=snap/rel;obj=json.loads(path.read_text(encoding='utf8'))
  hit=find(obj,w)
  if not hit:raise SystemExit('exact response ID absent from archived JSON: '+w)
  work,jpath=hit;abstract=work.get('abstract_inverted_index')
  if not isinstance(abstract,dict):raise SystemExit('abstract absent from exact response: '+w)
  text=render(abstract);phrase=PHRASES[w]
  if phrase not in text:raise SystemExit('short evidence phrase not found in normalized abstract: '+w)
  authors='; '.join(a.get('author',{}).get('display_name','') for a in work.get('authorships',[]) if a.get('author'))
  loc=work.get('primary_location') or {};source=(loc.get('source') or {}).get('display_name','')
  rec.append({'work_id':w,'title':work.get('title',''),'doi':(work.get('doi') or '').replace('https://doi.org/',''),'date':work.get('publication_date',''),'year':work.get('publication_year',''),'authors':authors,'venue_or_repository':source,'status':'P; solo resumen exacto; sin cambio de selección','source_path':rel,'response_json_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'response_record_json_pointer':jpath+'.abstract_inverted_index','abstract_chars':len(text),'abstract_sha256':hashlib.sha256(text.encode()).hexdigest(),'short_exact_abstract_phrase':phrase,'abstract_level_assessment':INTERP[w][0],'limits':INTERP[w][1]+' Solo resumen de metadatos; sin verificación por página, sección o texto íntegro.'})
 if len(rec)!=14 or len({r['work_id'] for r in rec})!=14:raise SystemExit('14-ID coverage/uniqueness mismatch')
 out=ROOT/'p23-local-abstract-audit.csv'
 with out.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rec[0]));w.writeheader();w.writerows(rec)
 print('rows=14 unique=14 exact abstract locators=14 no full-text claims')
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);build(ap.parse_args().snapshot_dir)
