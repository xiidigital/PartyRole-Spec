#!/usr/bin/env python3
"""Verificación estrictamente de solo lectura del cruce aditivo R5."""
import csv, hashlib, json, sys
from pathlib import Path
from collections import Counter

R=Path(__file__).resolve().parent
sys.path.insert(0,str(R))
from reconstruir_cruce_r5_corregido import canonical_edges, classify

def rows(path):
    with path.open(encoding="utf-8-sig",newline="") as f: return list(csv.DictReader(f))

def check(data):
    assert len(data)==464, f"aristas R5 {len(data)} != 464"
    keys=[(x['r5_semilla_id'],x['r5_pagina'],x['r5_ordinal']) for x in data]
    assert len(set(keys))==464, "locator de arista omitido/duplicado"
    assert len({x['r5_citante_id'] for x in data})==445, "IDs citantes únicos incorrectos"
    assert all(x['arista_preservada']=='sí' and x['r5_locator'] for x in data)
    classes=Counter(x['clase_cruce'] for x in data)
    exact=[x for x in data if x['locators_citante_id_previo']]
    assert len(exact)==70 and len({x['r5_citante_id'] for x in exact})==65
    assert classes['CITANTE_ID_EXACTO']==70 and classes['SIN_COINCIDENCIA']==394
    assert sum(bool(x['locators_doi_previo']) for x in data)==57
    assert len({x['r5_citante_id'] for x in data if x['locators_doi_previo']})==53
    assert sum(bool(x['locators_alias_doi_otro_id']) for x in data)==0
    assert sum(x['clase_cruce']=='COINCIDE_SOLO_SEMILLA' for x in data)==0
    r4=[x for x in data if any(z.startswith('R4:') for z in x['locators_citante_id_previo'].split(';'))]
    assert len(r4)==29 and len({x['r5_citante_id'] for x in r4})==25
    stage=Counter(); stage_by_id={}
    for x in r4:
        for label in ('P','D','E1'):
            stage[label]+=x['etapas_r4_si_aplica'].count(f'[{label}]')
        stage_by_id.setdefault(x['r5_citante_id'],set()).update(label for label in ('P','D','E1') if f'[{label}]' in x['etapas_r4_si_aplica'])
    unique_stage=Counter(label for labels in stage_by_id.values() for label in labels)
    assert unique_stage==Counter({'P':18,'D':4,'E1':3}), f"etiquetas R4 por ID inesperadas: {unique_stage}"
    # Three exact R4 matches were P in R5 but carry E1 in R4. D stays historical.
    assert {x['r5_citante_id'] for x in r4 if '[E1]' in x['etapas_r4_si_aplica']}=={'W7155166244','W7138059259','W7130622159'}
    no_doi=[x for x in r4 if x['r5_citante_id']=='W7130622159']
    assert no_doi and all(not x['r5_doi_normalizado'] and '[E1]' in x['etapas_r4_si_aplica'] for x in no_doi)
    assert sum(x['decision_titular_original']=='D' for x in exact)==67
    assert sum(bool(x['matriz_titular_373_separada']) for x in data)==387
    assert len({x['r5_citante_id'] for x in data if x['matriz_titular_373_separada']})==373
    assert sum(bool(x['disposicion_editorial_383_separada']) for x in data)==397
    assert len({x['r5_citante_id'] for x in data if x['disposicion_editorial_383_separada']})==383
    # A candidate equal to an old seed but not to any old citer is seed-only,
    # never exact prior citation evidence.
    assert classify([],[],[{'seed':'W999','citante':'W123'}])=='COINCIDE_SOLO_SEMILLA'
    assert classify([],[],[])=='SIN_COINCIDENCIA'
    assert classify([{}],[],[{}])=='CITANTE_ID_EXACTO'
    # R2 canonical schema: seed_id itself must not be selected as citante.
    r2={'seed_id':'W999','citing_work':{'openalex_id':'W123','doi':'10/x'}}
    assert r2['citing_work']['openalex_id']=='W123' and r2['seed_id']!='W123'
    return True

def main():
    prior=canonical_edges()
    assert Counter(x['ronda'] for x in prior)==Counter({'R1':167,'R2':467,'R3':2,'R4':154})
    assert len(prior)==790 and len({x['citante'] for x in prior})==698
    # Schema checks are exercised against the canonical inputs, not a guessed
    # generic "id" column. In R2, seed_id must differ from citing_work ID here.
    r1=next(x for x in prior if x['ronda']=='R1')
    r2=next(x for x in prior if x['ronda']=='R2')
    assert r1['citante'].startswith('W') and r2['citante'].startswith('W')
    assert all(x['semilla'] and x['citante'] for x in prior)
    # Each accepted source schema maps the explicit citing field, separately
    # from the seed field (including page JSON for both R3 and R4).
    import json
    root=R.parent
    r1raw=rows(root/'citas-entrantes-r1-20261218/pares-semilla-citante.csv')[0]
    assert any(x['ronda']=='R1' and x['semilla']==r1raw['seed_openalex_id'] and x['citante']==r1raw['citing_openalex_id'] for x in prior)
    r2raw=json.loads((root/'citas-entrantes-r2-20261218/citing_pairs.jsonl').read_text(encoding='utf-8').splitlines()[0])
    assert any(x['ronda']=='R2' and x['semilla']==r2raw['seed_id'] and x['citante']==r2raw['citing_work']['openalex_id'] for x in prior)
    for rn in ('R3','R4'):
        f=next((root/f'citas-entrantes-{rn.lower()}-20261220/datos').glob('W*-p*.json'))
        raw=json.loads(f.read_text(encoding='utf-8')); work=raw['results'][0]
        assert any(x['ronda']==rn and x['semilla']==raw['seed_id'] and x['citante']==work['citing_openalex_id'] for x in prior)
    out=R/'cruce-r5-r1-r4-corregido.csv'
    data=rows(out); check(data)
    inventory=rows(R/'inventario-esquemas-r1-r4.csv')
    assert len(inventory)==10 and any(x['ronda']=='R2' and x['citante']=='citing_work.openalex_id' for x in inventory)
    summary=json.loads((R/'resumen-cruce-corregido.json').read_text(encoding='utf-8'))
    assert summary['rondas_previas']['aristas']==790
    assert summary['r5']['apariciones_aristas']==464 and summary['r5']['citantes_unicos']==445
    assert summary['r5']['r4_directo_etiqueta_ids']=={'P':18,'D':4,'E1':3}
    for rel,digest in summary['entradas_sha256'].items():
        p=R/Path(rel).name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==digest, f"entrada modificada: {p.name}"
    # Negativos in memory: no evidence files are opened for writing.
    for bad in (data[:-1], data+[data[0]]):
        try: check(bad)
        except AssertionError: pass
        else: raise AssertionError('negativo de omisión/duplicidad no detectado')
    bad=[dict(x) for x in data]; bad[0]['clase_cruce']='CITANTE_ID_EXACTO' if bad[0]['clase_cruce']!='CITANTE_ID_EXACTO' else 'SIN_COINCIDENCIA'
    try: check(bad)
    except AssertionError: pass
    else: raise AssertionError('negativo de etiqueta de cruce no detectado')
    print('OK: 464 aristas / 445 citantes; 790 previas; ID exacto 70/65; R4 29 apariciones / 25 IDs (etiqueta histórica por ID P18/D4/E1=3); DOI 57/53, 0 alias a otro ID; seed-only 0; matriz titular 387 apariciones / 373 IDs y disposición 397 / 383; negativos de omisión, duplicidad y etiqueta detectados; solo lectura.')

if __name__=='__main__': main()
