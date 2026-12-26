#!/usr/bin/env python3
"""Extract 14 exact archived abstract records for the current P crossmatches."""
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
'W1498444112':('Direct role mechanism: evolving a role taxonomy and assigning software agents by observed performance.','Shows descriptive role expectations; does not establish real-party identity, legal authority, or normative role exercise.'),
'W2108234081':('Foundational structural ontology explicitly includes objects, relations, roles and types.','Abstract identifies constructs but gives no detailed definitions or passage/page evidence from the thesis.'),
'W2083177526':('Organizational MAS model has overlapping higher-order organizations/worlds/universes.','Abstract says informal/semi-formal model; no specific party-role assignment or authority mechanism shown.'),
'W4213418540':('Collective intentionality, group agents, participation and externally controlled groups.','Abstract is social-ontological; no formal party-role model or operational assignment/exercise evidence.'),
'W4234309508':('Foundational concepts include collective intentionality, function assignment and constitutive rules.','Abstract does not show the formal rules or a party-role mapping.'),
'W7124158316':('Software-agent social relationships are commitments represented by commitment protocols/artifacts.','Agent simulation/programming model; does not establish human/legal parties or actual legal authority.'),
'W118380698':('Dynamic distributed formation of hierarchy within organizational MAS.','Abstract gives hierarchy/control method, not party-role typing or legal authority.'),
'W1491753525':('Thesis proposes organizational structure, functions, norms, dynamics, environment and meta-models for open MAS.','Software-agent organization model; full text needed to check role/assignment constructs.'),
'W1758946657':('Overview distinguishes agent-level and organization-level reorganization.','Survey abstract only; no specific transferable party-role mechanism established.'),
'W2116046643':('O-MaSE is an organization-based MAS engineering methodology with defined concepts and plugins.','Abstract does not identify a party-role relation or distinguish role assignment from execution.'),
'W2799899844':('MAS survey notes task allocation to autonomous agents.','Task allocation alone is not a party-role model.'),
'W4213097648':('Foundational-ontology modeling cases seek more consistent modeling practice.','Methodological/editorial context; abstract does not define party-role mechanisms.'),
'W4292963424':('Proceedings abstract describes domain ontologies and semantic-web tools for digital humanities.','No party-role mechanism is stated in the abstract; this is not a full-text exclusion.'),
'W4392988614':('Abstract discusses process individuation, temporalized constitution and a process taxonomy.','Could inform process/role interval distinctions; no party-role mechanism stated.'),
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
  rec.append({'work_id':w,'title':work.get('title',''),'doi':(work.get('doi') or '').replace('https://doi.org/',''),'date':work.get('publication_date',''),'year':work.get('publication_year',''),'authors':authors,'venue_or_repository':source,'status':'P; exact abstract only; no change to selection','source_path':rel,'response_json_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'response_record_json_pointer':jpath+'.abstract_inverted_index','abstract_chars':len(text),'abstract_sha256':hashlib.sha256(text.encode()).hexdigest(),'short_exact_abstract_phrase':phrase,'abstract_level_assessment':INTERP[w][0],'limits':INTERP[w][1]+' Metadata abstract only; no page/section or full-text verification.'})
 if len(rec)!=14 or len({r['work_id'] for r in rec})!=14:raise SystemExit('14-ID coverage/uniqueness mismatch')
 out=ROOT/'p23-local-abstract-audit.csv'
 with out.open('w',encoding='utf-8',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rec[0]));w.writeheader();w.writerows(rec)
 print('rows=14 unique=14 exact abstract locators=14 no full-text claims')
if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);build(ap.parse_args().snapshot_dir)
