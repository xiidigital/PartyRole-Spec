#!/usr/bin/env python3
"""Verifica conciliación #241/#249 y las ocho decisiones E1, sin red."""
import csv,io,json,re,subprocess,copy
from collections import Counter
from pathlib import Path
OUT=Path(__file__).resolve().parent; ROOT=Path(__file__).resolve().parents[4]
MAIN='8143925a40c3157b96a46313f1eb6dd7de0d78a2'; P249='98d86b54fd9ea936cbdb37fbde5b14e67faad0df'
P='registro-investigacion/replicacion/fase-1-roles/'; BASE=P+'salientes-30i-20261221/'; P249DIR=P+'consolidado-cierre-e05-20261222/'
def blob(rev,path):return subprocess.check_output(['git','show',f'{rev}:{path}'],cwd=ROOT)
def readcsv(path):return list(csv.DictReader(open(path,encoding='utf-8-sig',newline='')))
def rows(data):return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline='')))
def alias(x):return {'W2038429440':'SRC-0001','W7250647378':'SRC-0002','W3135634956':'SRC-0003'}.get(x,x)
def key(a,b):return alias(a)+'>'+alias(b)
def normdoi(x):return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def explicit_dois(text):return {normdoi(x.rstrip('.,;:)]}')) for x in re.findall(r'10\.\d{4,9}/[^\s<>]+',text or '')}
def historical_id_set(history_rows):
 assert len(history_rows)==30, f'corte histórico esperado: 30 filas, recibido {len(history_rows)}'
 assert history_rows and 'openalex_id' in history_rows[0], 'historicos-30.csv debe usar la columna openalex_id'
 ids=[r.get('openalex_id','') for r in history_rows]
 assert all(ids) and len(set(ids))==30, 'las 30 claves históricas deben ser únicas y no vacías'
 return set(ids)

def validate_doi_and_history(edges,bibs,seed_ids,historical_ids,source_dois,pilot_i_ids,pilot_dois_by_id):
 bib_by_line={str(r['source_csv_line']):r for r in bibs}
 for edge in edges:
  doi_candidates=set(); ev=json.loads(edge['evidence_json'])
  for item in ev:
   if item['kind']=='bibliografia_exacta':
    bib=bib_by_line[str(item['source_csv_line'])]
    doi=normdoi(bib.get('destino_doi',''))
    if doi: doi_candidates.add(doi)
  if pilot_dois_by_id.get(edge['destination_id']): doi_candidates.add(pilot_dois_by_id[edge['destination_id']])
  assert len(doi_candidates)<=1, f'DOIs de destino incompatibles: {edge["destination_id"]}'
  doi=normdoi(edge.get('destination_doi',''))
  assert (doi in doi_candidates) if doi_candidates else not doi, f'DOI del destino no verificado: {edge["origin_id"]}>{edge["destination_id"]}: {doi}'
  if any(x['kind']=='recibo_cita_saliente' for x in ev) and not doi_candidates:
   assert not doi, f'no copiar DOI del citante desde recibo: {edge["origin_id"]}>{edge["destination_id"]}'
  target=edge['destination_id']
  expected=('I_historica_30; destino no se recontabiliza como origen' if target in historical_ids else
            'I_nueva_43; arista interna a la cohorte' if target in seed_ids else
            'I_piloto_fuera_de_43' if target in pilot_i_ids else
            'destino fuera de los conjuntos I conciliados')
  assert edge.get('target_status')==expected, f'etiqueta histórica incorrecta para {target}'
 assert len({e['destination_id'] for e in edges if e['destination_id'] in historical_ids})==6
 assert sum(e['destination_id'] in historical_ids for e in edges)==31
def verify_edge_evidence(edges,bibs,seed_ids):
 bib_by_line={str(r['source_csv_line']):r for r in bibs}
 supported=set();receipt_support=set();bibliography_support=set()
 for edge in edges:
  origin,destination=edge['origin_id'],edge['destination_id']
  assert origin in seed_ids, f'origen no corresponde a una semilla exacta: {origin}'
  aliases={alias(x.strip()) for x in edge['destination_alias_ids'].split(';') if x.strip()}
  assert alias(destination) in aliases, f'destino no está en alias explícitos: {origin}>{destination}'
  ev=json.loads(edge['evidence_json']);assert ev, f'arista sin evidencia: {origin}>{destination}'
  for item in ev:
   if item['kind']=='bibliografia_exacta':
    bib=bib_by_line.get(str(item.get('source_csv_line','')))
    assert bib is not None, f'fila bibliográfica ausente: {item}'
    assert item.get('source_file')=='registro-investigacion/replicacion/fase-1-roles/salientes-inventario-20261221.csv'
    assert bib['origen_id']==origin, f'origen bibliográfico no coincide: {origin}>{destination}'
    assert item.get('destination_title')==bib['destino_titulo'] and normdoi(item.get('destination_doi'))==normdoi(bib['destino_doi']), f'DOI/título bibliográfico no coincide: {item}'
    assert item.get('bibliography_locator')==bib['localizador_bibliografia'] and item.get('body_locator')==bib['localizador_cuerpo'], f'localizador bibliográfico no coincide: {item}'
    bib_destinations={alias(x.strip()) for x in bib['destino_ids'].split(';') if x.strip()}
    assert alias(destination) in bib_destinations, f'destino no está en IDs de bibliografía: {origin}>{destination}'
    bibliography_support.add((alias(origin),alias(destination)))
   elif item['kind']=='recibo_cita_saliente':
    loc=item['artifact_locator']
    if ':L' in loc and re.search(r':L\d+$',loc):
     path,line=loc.rsplit(':L',1);lines=blob(MAIN,path).decode('utf-8-sig').splitlines();obj=json.loads(lines[int(line)-1])
     cited=obj.get('seed_id','');citing=obj.get('citing_work',{}).get('openalex_id','');page=obj.get('page');ordinal=obj.get('position')
    else:
     match=re.fullmatch(r'(.+\.json):results\[(\d+)\]',loc);assert match, f'localizador de recibo inválido: {loc}'
     obj=json.loads(blob(MAIN,match.group(1)));result=obj['results'][int(match.group(2))]
     cited=obj.get('seed_id','');citing=result.get('citing_openalex_id','')
     pos=re.search(r':p(\d+)/o(\d+)$',item.get('source_locator',''));assert pos, f'localizador lógico inválido: {item}'
     page,ordinal=map(int,pos.groups())
    assert citing==origin and alias(cited)==alias(destination), f'recibo no respalda par exacto {origin}>{destination}: {loc}'
    assert item.get('source_locator')==f"{item.get('round')}:{cited}:p{page}/o{ordinal}", f'localizador no coincide con recibo: {loc}'
    receipt_support.add((alias(origin),alias(destination)))
   else: raise AssertionError(f'tipo de evidencia inesperado: {item.get("kind")}')
  supported.add((alias(origin),alias(destination)))
 edge_set={(alias(r['origin_id']),alias(r['destination_id'])) for r in edges}
 assert edge_set==supported,'pares publicados no son exactamente los reconstruidos de evidencia'
 return edge_set,receipt_support,bibliography_support
def reconstruct_old():
 out=[]
 for r in rows(blob(MAIN,BASE+'referencias-dirigidas.csv')):out.append((r['origen_id'],r['destino_id']))
 for fn in ['adenda-12-pares-documentales.md','adenda-seis-origenes.md','adenda-dos-origenes-finales.md']:
  for line in blob(MAIN,BASE+fn).decode('utf-8').splitlines():
   m=re.match(r'^\|\s*`?(W\d+|SRC-\d+)`?\s*\|\s*`?(W\d+|SRC-\d+)`?\s*\|',line)
   if m:out.append((m.group(1),m.group(2)))
 return out

def validate(old, new, cross, formal, keep, historical, proposed, original, bib, seed_ids):
 assert len(old)==38 and len({key(*x) for x in old})==38
 assert len(new)==58 and len({key(r['origin_id'],r['destination_id']) for r in new})==58
 edge_set,receipt_support,bibliography_support=verify_edge_evidence(new,bib,seed_ids)
 assert len(edge_set)==58 and len(receipt_support)==44 and len(bibliography_support)==22
 overlap={key(*x) for x in old}&{key(r['origin_id'],r['destination_id']) for r in new}
 assert not overlap
 assert len({key(*x) for x in old}|{key(r['origin_id'],r['destination_id']) for r in new})==96
 assert len(formal)==8 and {r['decision'] for r in formal}=={'E1'} and {r['etapa'] for r in formal}=={'etapa 2'}
 assert len(keep)==11 and Counter(r['decision_propuesta'] for r in keep)==Counter({'P':7,'I_PROPUESTA_RETENIDA':4})
 oldrows=rows(original); prows=rows(proposed)
 assert len(oldrows)==318 and len(prows)==326
 assert proposed.startswith(original)
 assert sum(r['etapa2']=='I' for r in oldrows)==73==sum(r['etapa2']=='I' for r in prows)
 assert sum(r['etapa2']=='E1' for r in oldrows)==33 and sum(r['etapa2']=='E1' for r in prows)==41
 old_ids={r['id'] for r in oldrows}
 old_dois={r['id'].strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/') for r in oldrows if '/' in (r['id'] or '')}
 new_ids=[r['id_piloto'] for r in formal]
 assert len(set(new_ids))==8 and not old_ids&set(new_ids)
 assert not old_dois&{r['doi'].strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/') for r in formal}
 added=prows[318:]
 assert [r['id'] for r in added]==new_ids
 assert all(r['etapa1']=='P' and r['etapa2']=='E1' and not r['duplicado_de'] for r in added)
 assert all('cruce fuente no/no' in r['no_duplicado_piloto'] for r in formal)
 # Exact aliases only; never collapse by a title.
 assert len(cross)==58
 assert {(r['origen_id'],r['destino_id']) for r in cross}=={(r['origin_id'],r['destination_id']) for r in new}
 assert all(r['coincide_con_38_pr241']=='no' for r in cross)
 return {'pares_241':38,'pares_nuevos':58,'interseccion':0,'union':96,'formalizadas_E1':8,'retenidas_P':7,'retenidas_I_propuesta':4,'piloto':{'318_historicas_byte_iguales':True,'326_propuesto':True,'I':73,'E1_etapa2':41}}

def negatives(old,new,cross,formal,keep,historical,proposed,original,bib,seed_ids):
 results=[]
 f=copy.deepcopy(formal);f[0]['id_piloto']='W0000000000'
 try:validate(old,new,cross,f,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('sustitución de ID detectada')
 else:raise AssertionError('no detectó sustitución de ID E1')
 f=copy.deepcopy(formal);f.append(copy.deepcopy(f[0]))
 try:validate(old,new,cross,f,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('duplicación E1 detectada')
 else:raise AssertionError('no detectó duplicación E1')
 e=copy.deepcopy(new);e.pop()
 try:validate(old,e,cross,formal,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('omisión de par saliente detectada')
 else:raise AssertionError('no detectó omisión de par')
 e=copy.deepcopy(cross);e[0]['coincide_con_38_pr241']='sí'
 try:validate(old,new,e,formal,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('solapamiento falso detectado')
 else:raise AssertionError('no detectó solapamiento falso')
 e=copy.deepcopy(new);e.append(copy.deepcopy(e[0]))
 try:validate(old,e,cross,formal,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('arista duplicada detectada')
 else:raise AssertionError('no detectó duplicado')
 keep2=copy.deepcopy(keep);keep2[0]['decision_propuesta']='E1'
 try:validate(old,new,cross,formal,keep2,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('reclasificación indebida de P/I detectada')
 else:raise AssertionError('no detectó reclasificación')
 assert len(proposed[0:len(original)])==len(original)
 e=copy.deepcopy(new);e[0]['destination_id']='W0000000000'
 try:validate(old,e,cross,formal,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('sustitución de destino detectada por evidencia exacta')
 else:raise AssertionError('no detectó sustitución de destino')
 e=copy.deepcopy(new);e[0]['origin_id']='W0000000000'
 try:validate(old,e,cross,formal,keep,historical,proposed,original,bib,seed_ids)
 except AssertionError:results.append('sustitución de origen/semilla detectada')
 else:raise AssertionError('no detectó sustitución de origen/semilla')
 # Reproduce the reported source-DOI -> cited-destination-DOI corruption.
 source_rows=readcsv(OUT/'fuentes-43.csv');source_dois={r['id_openalex']:normdoi(r.get('doi_exact','')) for r in source_rows if r.get('id_openalex')}
 hids=historical_id_set(readcsv(OUT/'historicos-30.csv'))
 prows=rows(historical);pilot_i_ids={r.get('id','') for r in prows if r.get('etapa2')=='I'}
 pilot_dois_by_id={}
 for row in prows:
  ident=row.get('id','');found=set().union(*(explicit_dois(v) for v in row.values()))
  if ident.startswith('W') and len(found)==1:pilot_dois_by_id[ident]=next(iter(found))
 bad=copy.deepcopy(new);idx=next(i for i,r in enumerate(bad) if r['origin_id']=='W4200230695' and r['destination_id']=='W2130485792')
 bad[idx]['destination_doi']=source_dois['W4200230695']
 try:validate_doi_and_history(bad,bib,seed_ids,hids,source_dois,pilot_i_ids,pilot_dois_by_id)
 except AssertionError:results.append('sustitución de DOI origen/destino detectada')
 else:raise AssertionError('aceptó DOI del citante como DOI del destino')
 bad=copy.deepcopy(new);idx=next(i for i,r in enumerate(bad) if r['destination_id'] in hids);bad[idx]['target_status']='destino fuera de los conjuntos I conciliados'
 try:validate_doi_and_history(bad,bib,seed_ids,hids,source_dois,pilot_i_ids,pilot_dois_by_id)
 except AssertionError:results.append('etiqueta histórica incorrecta detectada')
 else:raise AssertionError('aceptó etiqueta histórica incorrecta')
 try:historical_id_set([{k:v for k,v in r.items() if k!='openalex_id'} for r in readcsv(OUT/'historicos-30.csv')])
 except AssertionError:results.append('columna histórica openalex_id ausente detectada')
 else:raise AssertionError('aceptó columna histórica ausente')
 return results

def main():
 old=reconstruct_old(); oldcsv=readcsv(OUT/'aristas-38-pr241.csv')
 assert {(r['origen_id'],r['destino_id']) for r in oldcsv}==set(old)
 new=readcsv(OUT/'pares-salientes-unicos.csv');cross=readcsv(OUT/'cruce-58-vs-38-pr241.csv');formal=readcsv(OUT/'formalizacion-8-e1.csv');keep=readcsv(OUT/'retenciones-7p-4i.csv')
 historical=blob(MAIN,'registro-investigacion/piloto.csv'); proposed=(OUT/'piloto-propuesto-326.csv').read_bytes()
 bib=readcsv(OUT/'bibliografia-exacta-22.csv');seed_ids={r['openalex_id'] for r in readcsv(OUT/'cobertura-entrante-43.csv')}
 hist_rows=readcsv(OUT/'historicos-30.csv'); historical_ids=historical_id_set(hist_rows)
 source_rows=readcsv(OUT/'fuentes-43.csv'); source_dois={r['id_openalex']:normdoi(r.get('doi_exact','')) for r in source_rows if r.get('id_openalex')}
 pilot_i_ids={r.get('id','') for r in rows(historical) if r.get('etapa2')=='I'}
 pilot_dois_by_id={}
 for row in rows(historical):
  ident=row.get('id','');found=set().union(*(explicit_dois(v) for v in row.values()))
  if ident.startswith('W') and len(found)==1:pilot_dois_by_id[ident]=next(iter(found))
 validate_doi_and_history(new,bib,seed_ids,historical_ids,source_dois,pilot_i_ids,pilot_dois_by_id)
 source=blob(P249,P249DIR+'adjudicacion-19.csv');assert (OUT/'adjudicacion-19-fuente.csv').read_bytes()==source
 result=validate(old,new,cross,formal,keep,historical,proposed,historical,bib,seed_ids)
 result['negativos']=negatives(old,new,cross,formal,keep,historical,proposed,historical,bib,seed_ids)
 result['destinos_historicos_exactos']=len({r['destination_id'] for r in new if r['destination_id'] in historical_ids})
 result['aristas_hacia_destinos_historicos']=sum(r['destination_id'] in historical_ids for r in new)
 print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
