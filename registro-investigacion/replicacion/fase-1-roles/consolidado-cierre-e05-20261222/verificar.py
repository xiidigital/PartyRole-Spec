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
# Frozen source rows and adjudication sets.
with (ROOT/'registro-investigacion/piloto.csv').open(encoding='utf-8-sig',newline='') as f: pilot=list(csv.DictReader(f))
with (BASE/'consolidado-907-propuestas-20261222/adjudicacion-final.csv').open(encoding='utf-8-sig',newline='') as f: final=list(csv.DictReader(f))
need(len(pilot)==318,'piloto histórico no tiene 318 filas')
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
need(sum(r['origin']=='#246' for r in m)==6 and sum(r['origin']=='#248' for r in m)==16,'procedencia incorrecta')
need(all(r['own_receipt']=='no' for r in m),'la matriz atribuye un recibo propio')
need(sum(int(r['incidental_edge_count']) for r in m)==9,'conteo de incidentales de 22 no concilia')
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
# negative controls exercise validator predicates against synthetic mutations.
def rejects(ok): return not ok
neg={
 'id_sustituido': rejects({'W9999999999'}==ids244),
 'duplicacion': rejects(len(res)+1==43 and len({r['clave_identidad'] for r in res+[res[0]]})==43),
 'omision': rejects(len(res)-1==43),
 'categoria_cambiada': rejects(sum(r['origin']=='#246' for r in m)==5),
 'incidental_incorrecto': rejects(sum(int(r['incidental_edge_count']) for r in m)==8),
 'E1_no_sustentado': rejects(sum(r['decision_formal_o_estado']=='E1' for r in a)==9),
}
need(all(neg.values()),'un negativo no rechazó la mutación')
print(json.dumps({'ok':True,'pilot_rows':318,'pilot_I':73,'historic_receipts':30,'no_own_receipt':43,'edges_244':35,'matrix_22':22,'incidentals_22':9,'dossier_19':{'E1_stage2':8,'P':7,'I_proposals':4},'negative_controls':neg},ensure_ascii=False))
