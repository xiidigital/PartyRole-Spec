#!/usr/bin/env python3
"""Cotejo exacto y adjudicación aditiva de resúmenes JSON ya versionados."""
from __future__ import annotations
import csv, hashlib, html, json, re, subprocess, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
QUEUE=ROOT/'registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/cola-identidades-exactas.csv'
S18=ROOT/'registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221/resumenes-18-20261221/resumenes-18.csv'
P_KEEP={x.casefold() for x in {
 'W1571904739','W3029173285','W4322019054','W2108234081','W2123694583','W1993539737',
 'W1990571397','W2028070292','W1972567977','W2159474558','W2165545799','W2191853063',
 'W2268823953','W2998579681','W3113325714','W3185748721','W3202553733','W4280628613',
 'W4402265972','W4409780312','W631929349','W7171771963','W2243521276','W4402239892',
 'W1967690521','W2536062772','jdm.2003070101','978-1-61499-472-5-1'
}}
P_REASONS={
'W1571904739':'El resumen explicita diseño formal de RBAC, relaciones usuario–rol y rol–permiso, jerarquía, revocación y algoritmos de consistencia; pasa a cotejo textual como mecanismo técnico, sin inclusión formal.',
'W3029173285':'El resumen describe generación, selección y asignación de roles mediante role mining en RBAC; conserva P para cotejar formalización y transferencia en texto.',
'W4322019054':'El resumen analiza el concepto de knowledge role en ingeniería del conocimiento y propone propiedades para caracterizarlo; pasa a cotejo conceptual/textual, sin inclusión formal.',
'W2108234081':'El resumen aborda ontología fundacional para modelos estructurales e incluye objetos, relaciones, roles y tipos, con aplicación a UML; es un comparador metodológico directo pendiente de texto.',
'W2123694583':'El resumen propone combinar OWL/UML con ontologías fundacionales para representar ontologías de dominio y resolver interoperabilidad semántica; conserva P como comparador técnico pendiente de texto.',
'W1993539737':'El resumen describe una metodología y prototipo que usan ontologías de dominio para construir modelos entidad–relación; mantiene P como antecedente de modelado técnico, sin inferir un mecanismo Party–Role.',
'W1990571397':'El resumen contrasta modelos de desempeño de roles de consejo mediante estructura, proceso y mediación; mantiene P para comprobar si su unidad/estructura ofrece un comparador de roles organizacionales.',
'W2028070292':'El resumen formaliza conflicto y ambigüedad de rol en contexto organizacional y su relación con prácticas TQM; conserva P como comparador contextual, sin tratarlo como modelo de asignación.',
'W1972567977':'El resumen propone un modelo del papel de asociaciones público–privadas en desarrollo regional; conserva P porque el objeto involucra parties públicas/privadas, a cotejar para mecanismo y unidad representada.',
'W2159474558':'El resumen presenta un modelo bidimensional de comunicación de roles profesionales; conserva P para cotejar representación de actor, rol y contexto en el texto.',
'W2165545799':'El resumen modela cómo empresas multinacionales y subsidiarias pueden intervenir en conflictos bajo condiciones contextuales; conserva P para cotejar parties, relaciones y condiciones de participación.',
'W2191853063':'El resumen compara modelos de universidad e instituciones de política pública, y sus actividades/outputs; conserva P como posible comparador de entidades institucionales y roles/contexto.',
'W2268823953':'El resumen modela un cluster turístico mediante determinantes y agentes que interactúan; conserva P para cotejar parties, relaciones y participación representadas.',
'W2998579681':'El resumen propone medir la función/compromiso de gobiernos locales en apoyo de industrias creativas y comparar unidades administrativas; conserva P como comparador institucional contextual.',
'W3113325714':'El resumen identifica funciones de investigación institucional y responsabilidades y propone su papel en responsabilidad social universitaria; conserva P para cotejar instituciones, responsabilidades y relaciones.',
'W3185748721':'El resumen incluye stakeholders como participantes de un proceso de sostenibilidad y menciona su participación en medición; conserva P para cotejar la unidad de participación y su mecanismo.',
'W3202553733':'El resumen sitúa a emprendedores como stakeholders en un sistema de gestión turística y modela sus relaciones/variables; conserva P para cotejar parties y participación contextual.',
'W4280628613':'El resumen distingue funciones tradicionales y gerenciales de jueces y modela conflicto/ambigüedad de rol en contexto institucional; conserva P para cotejo de actor, roles y contexto.',
'W4402265972':'El resumen trata responsabilidad, competencia e independencia de auditores y mecanismos digitales de control; conserva P para cotejar parties, facultad/responsabilidad y evidencia textual.',
'W4409780312':'El resumen declara dos modelos conceptuales para doctores y pacientes en salud asistida por herramientas BI; conserva P para cotejar explícitamente esas parties y las relaciones modeladas.',
'W631929349':'El resumen modela un conjunto de roles del ejecutivo de sistemas y selección por organización y ejecutivo; conserva P como comparador directo de roles/selección contextual.',
'W7171771963':'El resumen compara estructuras, relaciones, acciones y resultados de modelos de rol clínico; conserva P como comparador directo pendiente de texto.',
'W2243521276':'El resumen modela el vínculo entre competencias de empleados de marketing y desempeño; conserva P porque explicita una categoría de actor y una relación de función/desempeño, pendiente de cotejo de mecanismo.',
'W4402239892':'El resumen construye un modelo del papel del instructor y su influencia en estudiantes; conserva P para cotejar la relación actor–función/contexto, sin considerarlo inclusión formal.',
'W1967690521':'El resumen enlaza identidad de ciudadanía de empleados, comportamientos extra-rol y resultados; conserva P para cotejar la distinción rol/identidad y su mecanismo, sin asumir transferencia técnica.',
'W2536062772':'El campo recuperado solo describe una sesión/simposio sobre diferencias individuales en negociación; no contiene resumen sustantivo. Se mantiene el P histórico por título y queda pendiente evidencia suficiente.',
'jdm.2003070101':'El resumen describe el uso de teorías ontológicas para fundamentar investigación y prácticas de modelado conceptual, con ejemplos y predicciones contrastadas. El resumen no permite decidir si hay un mecanismo transferible para parties/roles; conservar P y cotejar texto, sin incluir formalmente.',
'978-1-61499-472-5-1':'El resumen describe patrones de estructuras de bases de datos que se repiten en aplicaciones, incluidos modelos de referencia y estereotipos. No demuestra por sí solo un mecanismo de parties/roles ni su irrelevancia transferible; conservar P para cotejo textual, sin inclusión formal.'
}
E1_ALLOW={
 'SRC-010','SRC-011','SRC-016','SRC-017','SRC-018','SRC-020','SRC-021','SRC-024','SRC-028','SRC-030','SRC-032','SRC-034','SRC-040','SRC-044','SRC-047','SRC-051','SRC-056','SRC-060','SRC-062','SRC-063','SRC-065','SRC-070','SRC-074','SRC-075','SRC-076','SRC-077','SRC-082','SRC-085','SRC-089','SRC-090','SRC-091','SRC-094','SRC-102','SRC-103','SRC-105','SRC-106','SRC-107','SRC-109','SRC-113','SRC-115','SRC-116','SRC-118','SRC-119','SRC-121','SRC-123','SRC-125','SRC-127','SRC-131','SRC-133','SRC-135','SRC-S-0642','SRC-S-0654'
}

def normid(v):
 s=str(v or '').strip().rstrip('/').casefold()
 return s.rsplit('/',1)[-1]
def normdoi(v): return re.sub(r'^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)','',str(v or '').strip(),flags=re.I).casefold()
def abstract_text(k,v):
 if isinstance(v,str): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',v))).strip()
 if isinstance(v,dict) and 'abstract' in k.casefold():
  words=[]
  for word,positions in v.items():
   if isinstance(positions,list):
    for pos in positions:
     if isinstance(pos,int): words.append((pos,word))
  return ' '.join(word for _,word in sorted(words))
 return ''
def read_csv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write_csv(p,rows,fields):
 clean=({k:(re.sub(r'\s+',' ',v).strip() if isinstance(v,str) else v) for k,v in row.items()} for row in rows)
 with p.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(clean)
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def exact_match(ident,doi,byid,bydoi):
 hits=[]
 if normid(ident) in byid:hits.append(byid[normid(ident)])
 if normdoi(doi) in bydoi:hits.append(bydoi[normdoi(doi)])
 groups={x['grupo_identidad_exacta'] for x in hits}
 return (hits[0] if len(groups)==1 else None) if hits and len(groups)<=1 else None
def first_sentence(s):
 m=re.search(r'(?<=[.!?])\s+',s)
 return s[:m.start()+1].strip() if m else s[:260].strip()

def build():
 queue=read_csv(QUEUE); byid={normid(x['id_proveedor']):x for x in queue if x.get('id_proveedor')};bydoi={normdoi(x['doi']):x for x in queue if x.get('doi')}
 files=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')[:-1]
 evidence=[]
 for rel in files:
  if Path(rel).suffix.lower() not in {'.json','.jsonl','.jsonld'}:continue
  if OUT in (ROOT/rel).parents:continue
  p=ROOT/rel
  try:
   raw=p.read_text(encoding='utf-8')
   docs=[json.loads(line) for line in raw.splitlines() if line.strip()] if p.suffix.lower()=='.jsonl' else [json.loads(raw)]
  except (OSError,UnicodeError,json.JSONDecodeError):continue
  def walk(obj,loc='$'):
   if isinstance(obj,dict):
    ident=doi=''
    for k,v in obj.items():
     if k.casefold() in {'id','openalex_id','work_id','citing_openalex_id','citing_id'}:ident=normid(v)
     elif k.casefold() in {'doi','doi_normalized','doi_url'}:doi=normdoi(v)
    matches=[]
    if ident in byid:matches.append(byid[ident])
    if doi in bydoi:matches.append(bydoi[doi])
    groups={x['grupo_identidad_exacta'] for x in matches}
    if len(groups)>1: raise AssertionError(f'join exacto ambiguo {rel} {loc}: {groups}')
    if groups:
     qrow=matches[0]
     for k,v in obj.items():
      if not any(z in k.casefold() for z in ('abstract','summary','description')):continue
      text=abstract_text(k,v)
      if not text:continue
      evidence.append({'grupo':qrow['grupo_identidad_exacta'],'id':qrow['id_proveedor'],'doi':qrow['doi'],'titulo':qrow['titulo'],'estado_base':qrow['estado_cola'],'archivo':rel,'json_path':loc+'.'+str(k),'campo':k,'texto':text,'hash':sha(text)})
    for k,v in obj.items():
     if isinstance(v,dict):yield from walk(v,loc+'.'+str(k))
     elif isinstance(v,list):
      for i,item in enumerate(v):
       if isinstance(item,dict):yield from walk(item,loc+f'.{k}[{i}]')
   elif isinstance(obj,list):
    for i,item in enumerate(obj):
     if isinstance(item,dict):yield from walk(item,loc+f'[{i}]')
  for d in docs:
   for _ in walk(d):pass
 # Preserve every record-level version while deciding once per exact identity.
 evidence.sort(key=lambda x:(x['grupo'],x['archivo'],x['json_path'],x['hash']))
 bygroup=defaultdict(list)
 for e in evidence:bygroup[e['grupo']].append(e)
 chosen=[]
 for gid,versions in sorted(bygroup.items()):
  if len({x['hash'] for x in versions})!=1:
   raise AssertionError(f'El campo de resumen difiere entre respuestas para {gid}; requiere conciliación explícita')
  # Prefer the longest exact field; shorter or repeated source fields remain listed in the evidence manifest.
  best=max(versions,key=lambda x:(len(x['texto']),x['archivo'],x['json_path']))
  wid=normid(best['id'])
  if wid in P_KEEP:
   decision='P_RESUMEN_O_TITULO_PARA_TEXTO'; reason=next(v for k,v in P_REASONS.items() if k.casefold()==wid)
  elif gid in E1_ALLOW:
   decision='E1_FINAL_RESUMEN';
   opening=first_sentence(best['texto'])
   reason=('El resumen exacto de «'+best['titulo']+'» caracteriza su objeto así: «'+opening[:260]+'». El objeto descrito en el resumen no presenta un mecanismo transferible de parties/roles, identidad, asignación/contexto, facultad, participación o ejercicio; se propone E1 por el contenido del resumen, no por una palabra aislada ni por disciplina. La decisión sigue limitada por la completitud no verificada del campo frente a la publicación.')
  else:
   raise AssertionError(f'Identidad sin disposición explícita: {gid} ({best["titulo"]})')
  all_locs=' || '.join(f"{x['archivo']}::{x['json_path']} [{x['campo']}; sha256={x['hash']}]" for x in versions)
  lengths={len(x['texto']) for x in versions}
  completeness='campo de resumen sustantivo; completitud frente a la publicación no verificada' if len(best['texto'])>=180 else 'descripción breve/no sustantiva; no alcanza para adjudicar el objeto'
  chosen.append({'grupo_identidad_exacta':gid,'id_proveedor':best['id'],'doi':best['doi'],'titulo':best['titulo'],'estado_base':best['estado_base'],'decision_resumen':decision,'motivo_individual':reason,'archivo_fuente':best['archivo'],'json_path_campo':best['json_path'],'campo':best['campo'],'longitud_caracteres':str(len(best['texto'])),'sha256_resumen':best['hash'],'versiones_fuente_exactas':str(len(versions)),'variantes_textuales_distintas':str(len({x['hash'] for x in versions})),'longitudes_versiones':','.join(map(str,sorted(lengths))),'otros_localizadores_exactos':all_locs,'estado_documental':completeness,'resumen_textual':best['texto']})
 # The independent 18-item R5 summary set is disjoint by exact W ID/DOI.
 summaries18=read_csv(S18);ids18={normid(x.get('openalex_id','') or x.get('id','')) for x in summaries18};dois18={normdoi(x.get('doi','')) for x in summaries18 if x.get('doi')}
 overlap=[x for x in chosen if normid(x['id_proveedor']) in ids18 or normdoi(x['doi']) in dois18]
 assert not overlap, 'No atribuir/repetir los 18 resúmenes R5; match exacto encontrado: '+str([(x['id_proveedor'],x['doi']) for x in overlap])
 assert len({x['grupo_identidad_exacta'] for x in chosen})==len(chosen)
 assert all(x['archivo_fuente'] in files for x in chosen)
 assert all(x['json_path_campo'] and x['sha256_resumen'] and x['motivo_individual'] for x in chosen)
 # Exact-identity negatives: titles alone and conflicting/missing identifiers never join.
 assert exact_match('W0000000000','10.0000/not-a-match',byid,bydoi) is None
 assert exact_match('W0000000000','',byid,bydoi) is None
 idrow=next(x for x in queue if x.get('id_proveedor') and x.get('doi'))
 doiref=next(x for x in queue if x.get('doi') and x['grupo_identidad_exacta']!=idrow['grupo_identidad_exacta'])
 assert exact_match(idrow['id_proveedor'],doiref['doi'],byid,bydoi) is None
 assert len(chosen)==80 and len(evidence)==156
 assert P_KEEP=={k.casefold() for k in P_REASONS}
 assert len(E1_ALLOW)==52 and not any(x['grupo_identidad_exacta'] in E1_ALLOW for x in chosen if x['decision_resumen']=='P_RESUMEN_O_TITULO_PARA_TEXTO')
 assert {x['grupo_identidad_exacta'] for x in chosen if x['decision_resumen']=='E1_FINAL_RESUMEN'}==E1_ALLOW
 assert Counter(x['decision_resumen'] for x in chosen)==Counter({'E1_FINAL_RESUMEN':52,'P_RESUMEN_O_TITULO_PARA_TEXTO':28})
 technical_kept={x['id_proveedor']:x['decision_resumen'] for x in chosen if x['grupo_identidad_exacta'] in {'SRC-S-0640','SRC-S-0643'}}
 assert technical_kept=={'10.4018/jdm.2003070101':'P_RESUMEN_O_TITULO_PARA_TEXTO','10.3233/978-1-61499-472-5-1':'P_RESUMEN_O_TITULO_PARA_TEXTO'}
 assert sum(len(x['resumen_textual'])>=180 for x in chosen)==79
 write_csv(OUT/'resumenes-json-exactos.csv',chosen,list(chosen[0]))
 counts=Counter(x['decision_resumen'] for x in chosen);base=Counter(x['estado_base'] for x in chosen)
 cross=Counter()
 for x in chosen:
  original=next(q for q in queue if q['grupo_identidad_exacta']==x['grupo_identidad_exacta'])
  cross[(original['estado_cola'],x['decision_resumen'])]+=int(original['apariciones'])
 summary={'fuentes_json_versionadas_inspeccionadas':sum(1 for p in files if Path(p).suffix.lower() in {'.json','.jsonl','.jsonld'} and OUT not in (ROOT/p).parents),'archivos_json_con_campo_resumen_exactos':len({x['archivo'] for x in evidence}),'registros_de_campo_resumen_con_match_exacto':len(evidence),'identidades_exactas_con_campo_resumen':len(chosen),'versiones_resumen_conservadas':len(evidence),'resumenes_sustantivos':sum(len(x['resumen_textual'])>=180 for x in chosen),'descripciones_breves_no_sustantivas':sum(len(x['resumen_textual'])<180 for x in chosen),'identidades_por_estado_base':dict(base),'identidades_por_decision_aditiva':dict(counts),'apariciones_base_por_decision':{k:sum(v for (base_state,decision),v in cross.items() if decision==k) for k in counts},'apariciones_por_estado_base_y_decision':{base_state:{decision:value for (state,decision),value in cross.items() if state==base_state} for base_state in sorted({state for state,_ in cross})},'grupos_cola_restantes':{'P_COTEJO_DE_MECANISMO':872-sum(1 for x in chosen if x['estado_base']=='P_COTEJO_DE_MECANISMO' and x['decision_resumen']=='E1_FINAL_RESUMEN')+sum(1 for x in chosen if x['estado_base']=='D_INSUFICIENCIA_PENDIENTE' and x['decision_resumen']=='P_RESUMEN_O_TITULO_PARA_TEXTO'),'D_INSUFICIENCIA_PENDIENTE':87-sum(1 for x in chosen if x['estado_base']=='D_INSUFICIENCIA_PENDIENTE' and x['decision_resumen']=='E1_FINAL_RESUMEN')-sum(1 for x in chosen if x['estado_base']=='D_INSUFICIENCIA_PENDIENTE' and x['decision_resumen']=='P_RESUMEN_O_TITULO_PARA_TEXTO')},'apariciones_cola_restantes':{'P_COTEJO_DE_MECANISMO':961-sum(v for (base_state,decision),v in cross.items() if base_state=='P_COTEJO_DE_MECANISMO' and decision=='E1_FINAL_RESUMEN')+sum(v for (base_state,decision),v in cross.items() if base_state=='D_INSUFICIENCIA_PENDIENTE' and decision=='P_RESUMEN_O_TITULO_PARA_TEXTO'),'D_INSUFICIENCIA_PENDIENTE':116-sum(v for (base_state,decision),v in cross.items() if base_state=='D_INSUFICIENCIA_PENDIENTE' and decision in {'E1_FINAL_RESUMEN','P_RESUMEN_O_TITULO_PARA_TEXTO'})},'coincidencias_exactas_con_resumenes_18':0,'texto_completo_local_adicional':0,'fase_1_cerrada':False,'negativos':{'cruce_solo_por_titulo_rechazado':True,'cruce_doi_conflictivo_rechazado':True,'resumenes18_reutilizados':False}}
 (OUT/'resultado.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 return summary
if __name__=='__main__':print(json.dumps(build(),ensure_ascii=False,sort_keys=True))
