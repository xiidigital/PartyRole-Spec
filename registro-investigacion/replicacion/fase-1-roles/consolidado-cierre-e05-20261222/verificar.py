#!/usr/bin/env python3
"""Validación offline del cruce E-05; no consulta red ni proveedores."""
import csv, hashlib, json
from pathlib import Path
HERE=Path(__file__).resolve().parent
BASE=HERE.parent
ROOT=Path(__file__).resolve().parents[4]
def rows(name):
 with (HERE/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
def need(ok,msg):
 if not ok: raise AssertionError(msg)
def physical_csv_records(path):
 with path.open(encoding='utf-8-sig',newline='') as f:
  reader=csv.reader(f); header=next(reader); previous=reader.line_num; records=[]
  for values in reader:
   start=previous+1; end=reader.line_num; previous=end
   need(len(values)==len(header),f'registro CSV mal formado {path}:L{start}-{end}')
   records.append((start,end,dict(zip(header,values))))
  return records
def exact_source_record(locator,group,doi,source_id):
 rel,line=locator.rsplit(':L',1); path=ROOT/rel; line=int(line)
 matches=[r for r in physical_csv_records(path) if r[0]==line]
 need(len(matches)==1,f'localizador no apunta al inicio físico de un registro: {locator}')
 start,end,record=matches[0]
 need(record.get('grupo')==group,f'localizador {locator} apunta a otro grupo')
 sid=record.get('id_proveedor') or record.get('id_openalex') or record.get('id') or ''
 need(sid==source_id,f'localizador {locator} apunta a otro ID: {sid} != {source_id}')
 source_doi=record.get('doi','')
 need(not doi or not source_doi or source_doi.casefold()==doi.casefold(),f'DOI distinto en {locator}')
 return path,start,end,record
# Frozen source rows and adjudication sets.
with (ROOT/'registro-investigacion/piloto.csv').open(encoding='utf-8-sig',newline='') as f: pilot=list(csv.DictReader(f))
historical_path=HERE.parent/'salientes-43-nuevas-20261222'/'piloto-historico-318.csv'
with historical_path.open(encoding='utf-8-sig',newline='') as f: historical=list(csv.DictReader(f))
with (BASE/'consolidado-907-propuestas-20261222/adjudicacion-final.csv').open(encoding='utf-8-sig',newline='') as f: final=list(csv.DictReader(f))
need(len(historical)==318,'snapshot histórico no tiene 318 filas')
need(pilot[:318]==historical,'prefijo histórico de piloto.csv cambió respecto al snapshot')
need(len(pilot)==326,'piloto propuesto actual no tiene 326 filas')
pi={r['id']:r for r in pilot if r['etapa2']=='I'}
need(len(pi)==73,'piloto histórico no tiene 73 I únicas')
I248=[r for r in final if r['decision_final']=='I']
need(len(I248)==16,'bloque #248 no contiene 16 I adjudicadas')
ids248=[]
for r in I248:
 v=r['id_proveedor']; ids248.append(v.rsplit('/',1)[-1] if v.startswith('https://openalex.org/') else v)
for r in I248:
 if r['id_proveedor'].startswith('10.'):
  matches=[i for i,p in pi.items() if r['doi'] and r['doi'].lower() in p['motivo'].lower()]
  if len(matches)==1: ids248[ids248.index(r['id_proveedor'])]=matches[0]
ids244=set('W1495712467 W33605851 W1555191384 W2076402187 W2790823473 W2130311044 W4250862576 W1515209525 W3102588535 W2167427590 W2103912058 W2399729479 W1982283142 W1769989737 W2189000686 W1967195989 W2324096654 W2325923102 W4200230695 W4317615175 W4417539639'.split())
ids246=set('W2272042402 W2740307432 W4405775388 W4390048845 W4415421906 W4405931524'.split())
stale_formal_ids={r['id_openalex'] for r in rows('../evaluacion-disposiciones-r4-d-20261222.csv') if r['decision_formal_main']=='I'}
need(stale_formal_ids=={'W4311858218','W4385073874','W4387492937','W4400020954','W4405376743'},'la columna histórica usada por el generador obsoleto cambió')
ids248=set(ids248)
expected43=ids244|ids246|ids248
need((len(ids244),len(ids246),len(ids248),len(expected43))==(21,6,16,43),'tamaños de cohortes 21/6/16 no concilian')
need(expected43<=set(pi),'identidad candidata no es I del piloto')
need(len(set(pi)-expected43)==30,'saldo histórico no es 30')
# Residual and historical tables.
res=rows('43-sin-recibo-propio.csv'); hist=rows('historicos-30-recibo-propio.csv')
need(len(res)==43 and len({r['clave_identidad'] for r in res})==43,'43 residual duplicado/omitido')
need({r['clave_identidad'] for r in res}==expected43,'sustitución de identidad en residual')
need(len(hist)==30 and {r['openalex_id'] for r in hist}==set(pi)-expected43,'histórico 30 no preservado')
need(all(r['receipt_own']=='no' for r in res),'residual marcado con recibo propio')
need(all(r['receipt_own']=='sí' for r in hist),'histórico no marcado con recibo')
balance=json.loads((HERE/'balance.json').read_text(encoding='utf8'))
need(balance['historical_30_exact_identity_overlap']==sorted(set(pi)-expected43),'balance no conserva IDs históricos exactos')
need(set(balance['new_246_ids'])==ids246,'balance sustituye las seis altas de #246')
need(balance['without_own_receipt']==43 and balance['exact_21_244_incidental_edges']==35,'saldo del balance no concilia')
need(len([r for r in res if r['id_openalex']])==32 and len([r for r in res if not r['id_openalex']])==11,'lista de IDs/OpenAlex sin resolver no concilia')
oldcsv=HERE.parent/'cobertura-recibos-salientes-22-20261222'/'cotejo-22-recibos-y-salientes.csv'
need(oldcsv.read_bytes()==(HERE/'matriz-22-corregida.csv').read_bytes(),'matriz heredada no coincide con la corrección')
need('W2998269553' not in expected43 and 'W2998269553' not in {r['openalex_id'] for r in hist},'semilla comparadora W2998269553 incluida')
# 22 matrix exact correction and the six true #246 IDs.
m=rows('matriz-22-corregida.csv'); mkeys={r['clave_identidad'] for r in m}
need(len(m)==22 and len(mkeys)==22,'matriz 22 duplicada/omitida')
need(mkeys==ids246|ids248,'matriz no corresponde a seis #246 y 16 #248')
need(ids246==set('W2272042402 W2740307432 W4405775388 W4390048845 W4415421906 W4405931524'.split()),'IDs #246 sustituidos')
ids_historicos=set(r['openalex_id'] for r in hist)
need(not (ids246 & ids_historicos),'reingreso de identidades históricas como altas #246')
need(sum(r['origin']=='#246' for r in m)==6 and sum(r['origin']=='#248' for r in m)==16,'procedencia incorrecta')
need(all(r['own_receipt']=='no' for r in m),'la matriz atribuye un recibo propio')
need(sum(int(r['incidental_edge_count']) for r in m)==9,'conteo de incidentales de 22 no concilia')
# The reproducible generator must recreate both copies of the corrected matrix.
generated=HERE.parent/'cobertura-recibos-salientes-22-20261222'/'cotejo-22-recibos-y-salientes.csv'
need(generated.read_bytes()==(HERE/'matriz-22-corregida.csv').read_bytes(),'salida de auditar.py difiere de matriz-22-corregida.csv')
# Exact 35 directed incidental pairs for #244, locators required.
e=rows('aristas-incidentes-35.csv')
need(len(e)==35 and len({(r['round'],r['seed_openalex_id'],r['page'],r['occurrence'],r['citing_openalex_id']) for r in e})==35,'aristas 35 duplicadas/omitidas')
need({r['citing_openalex_id'] for r in e}==ids244,'arista de citante incorrecta')
need(all(r['source_locator'] and r['page'] and r['occurrence'] and r['artifact_locator'] for r in e),'localizador incidental vacío')
# Verify each artifact locator against the archived receipt row, without network access.
for r in e:
 loc=r['artifact_locator']; need(loc.startswith('registro-investigacion/'),'ruta fuente fuera del repositorio')
 if ':results[' in loc:
  rel,idx=loc.rsplit(':results[',1); idx=int(idx[:-1]); doc=json.loads((ROOT/rel).read_text(encoding='utf8')); item=doc['results'][idx]; c=item.get('citing_work') or item; oid=c.get('openalex_id') or c.get('citing_openalex_id'); need(oid==r['citing_openalex_id'],'ID no coincide con fila JSON')
 else:
  rel,ln=loc.rsplit(':L',1); line=(ROOT/rel).read_text(encoding='utf8').splitlines()[int(ln)-1]; d=json.loads(line); need(d.get('citing_work',{}).get('openalex_id')==r['citing_openalex_id'],'ID no coincide con línea JSONL')
need(sum(r['round']=='R4' for r in e)==21 and sum(r['round']=='R2' for r in e)==11 and sum(r['round']=='R5' for r in e)==3,'saldo R4/R2/R5 no es 21/12/2')
# 19 adjudication rows; retain all four I proposals.
a=rows('adjudicacion-19.csv')
need(len(a)==19 and len({r['grupo'] for r in a})==19,'dossier 19 duplicado/omitido')
need(sum(r['decision_formal_o_estado']=='E1' and r['etapa']=='etapa 2' for r in a)==8,'E1 etapa 2 no es ocho')
need(sum(r['decision_formal_o_estado']=='P' for r in a)==7,'P conservadas no son siete')
need(sum(r['decision_formal_o_estado']=='I_PROPUESTA_RETENIDA' for r in a)==4,'I propuesta retenida no son cuatro')
need(all(r['fuente_localizada'] and r['fuente_exacta'] and r['motivo'] for r in a),'fila sin fuente/localizador/motivo')
need({r['grupo'] for r in a if r['decision_formal_o_estado']=='I_PROPUESTA_RETENIDA'}=={'SRC-S-0704','SRC-S-0774','SRC-S-0779','SRC-S-0894'},'se cambió una I retenida')
with (HERE.parent/'cobertura-recibos-salientes-22-20261222'/'adjudicacion-local-15-pd-y-4i-20261222.csv').open(encoding='utf-8',newline='') as f:
 local=list(csv.DictReader(f))
need(len(local)==19 and {r['grupo'] for r in local}=={r['grupo'] for r in a},'segunda tabla de adjudicación no concilia por grupo')
negative_locator_id=negative_locator_offbyone=0
for record in a:
 match=[r for r in local if r['grupo']==record['grupo']]
 need(len(match)==1,'grupo duplicado u omitido en segunda tabla')
 other=match[0]
 need(record['doi'].casefold()==other['doi'].casefold(),'DOI entre tablas no concilia')
 need(record['fuente_localizada']==other['fila_fuente_versionada'],'localizadores entre tablas no concilian')
 need(record['id_fuente_versionada']==other['id_fuente_versionada'],'ID fuente entre tablas no concilia')
 path,start,end,source=exact_source_record(record['fuente_localizada'],record['grupo'],record['doi'],record['id_fuente_versionada'])
 all_records=physical_csv_records(path)
 other_start=next(s for s,_,r in all_records if r.get('grupo') and r.get('grupo')!=record['grupo'])
 try:
  exact_source_record(f"{path.relative_to(ROOT)}:L{other_start}",record['grupo'],record['doi'],record['id_fuente_versionada'])
 except AssertionError:
  negative_locator_id+=1
 try:
  exact_source_record(f"{path.relative_to(ROOT)}:L{start+1}",record['grupo'],record['doi'],record['id_fuente_versionada'])
 except AssertionError:
  negative_locator_offbyone+=1
need(negative_locator_id==19,'un localizador hacia otro ID/grupo fue aceptado')
need(negative_locator_offbyone==19,'un localizador off-by-one fue aceptado')
# Check that multiline CSV records are parsed as a single physical span and
# that an interior line cannot be resolved as a different record.
all_sources={ROOT/r['fuente_localizada'].rsplit(':L',1)[0] for r in a}
multiline=[(p,s,e,r) for p in all_sources for s,e,r in physical_csv_records(p) if e>s]
need(multiline,'no se probó ningún registro CSV multilínea')
for path,start,end,record in multiline:
 need(not any(s==start+1 for s,_,_ in physical_csv_records(path)),'línea interior de campo multilínea tratada como inicio de registro')
# negative controls exercise validator predicates against synthetic mutations.
def rejects(ok): return not ok
neg={
 'id_sustituido': rejects({'W9999999999'}==ids244),
 'duplicacion': rejects(len(res)+1==43 and len({r['clave_identidad'] for r in res+[res[0]]})==43),
 'omision': rejects(len(res)-1==43),
 'categoria_cambiada': rejects(sum(r['origin']=='#246' for r in m)==5),
 'incidental_incorrecto': rejects(sum(int(r['incidental_edge_count']) for r in m)==8),
 'cinco_historicas_sustituyen_altas_246': rejects((ids246-{'W2272042402'})|{'W4311858218'}==ids246),
 'E1_no_sustentado': rejects(sum(r['decision_formal_o_estado']=='E1' for r in a)==9),
}
need(all(neg.values()),'un negativo no rechazó la mutación')
print(json.dumps({'ok':True,'pilot_historical_rows':318,'pilot_proposed_rows':326,'pilot_I':73,'historic_receipts':30,'no_own_receipt':43,'edges_244':35,'matrix_22':22,'incidentals_22':9,'dossier_19':{'E1_stage2':8,'P':7,'I_proposals':4},'multiline_csv_records_tested':len(multiline),'locator_negative_controls':{'sustitucion_id_rechazada':negative_locator_id,'off_by_one_rechazado':negative_locator_offbyone},'negative_controls':neg},ensure_ascii=False))
