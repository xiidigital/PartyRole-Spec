#!/usr/bin/env python3
"""Verifica el paquete desde la raíz del repositorio y corre negativos locales."""
from __future__ import annotations
import csv, io, json, subprocess, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
sys.path.insert(0,str(HERE))
import reproducir as rep

def readcsv(raw): return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
def fail_if_invalid(fn, label):
    try: fn()
    except (AssertionError,ValueError,KeyError,IndexError): return label
    raise AssertionError('El control negativo no detectó: '+label)

def validate_refs(rows, expected):
    assert rows, 'sin referencias'
    keys=[(r.get('source_id'),r.get('ordinal')) for r in rows]
    assert len(keys)==len(set(keys)), 'ordinal duplicado'
    expected_keys={(r['source_id'],str(r['ordinal'])) for r in expected}
    assert set(keys)==expected_keys, 'omisión, ordinal extra o pérdida de procedencia'
    by={(r['source_id'],str(r['ordinal'])):r for r in expected}
    for r in rows:
        k=(r.get('source_id'),r.get('ordinal')); source=by[k]
        assert r.get('source_work_id')==source['source_work_id'], 'origen alias/ID alterado'
        assert r.get('page_pdf')==str(source['page_pdf']), 'localizador físico alterado'
        assert r.get('raw_reference')==source['raw_reference'], 'contenido o procedencia alterados'
        assert rep.doi_norm(r.get('raw_reference',''))==r.get('doi_normalizado',''), 'DOI literal/normalizado discordante'
        assert r.get('doi_literal','')==rep.doi_literal(r.get('raw_reference','')), 'DOI literal no deriva de la referencia'

expected_refs=[]
def validate_matches(rows, expected, inputs):
    keys=[(r.get('source_id'),r.get('ordinal'),r.get('target_identity')) for r in rows]
    assert len(keys)==len(set(keys)), 'duplicidad de arista/identidad'
    exp=[(r['source_id'],str(r['ordinal']),r['target_identity']) for r in expected]
    actual=[(r.get('source_id'),r.get('ordinal'),r.get('target_identity')) for r in rows]
    assert set(actual)==set(exp) and len(actual)==len(exp), 'omisión, adición o identidad ambigua'
    refs={(r['source_id'],str(r['ordinal'])):r for r in expected_refs}
    for r in rows:
        src=(r['source_id'],r['ordinal']); rr=refs[src]
        assert int(r['page_pdf'])==int(rr['page_pdf']), 'locator de arista no preservado'
        assert rep.norm(r['target_title']) in rep.norm(rr['raw_reference']), 'título completo no está en la cita'
        if r['target_doi'] and rr['doi_normalizado']:
            assert r['target_doi']==rr['doi_normalizado'], 'DOI de destino discordante del literal impreso'
        if r['target_identity']=='W4200230695 / DOI:10.3233/ao-210256':
            assert r['target_doi']=='10.3233/ao-210256', 'DOI de destino UFO no fijado'
    # IDs cercanos no son aliases por semejanza textual: SRC-029 es la tesis; SRC-0029 es PROV-O.
    pd=inputs['inventario_1969']; sources=inputs['fuentes']
    thesis=[x for x in pd if x.get('identidad')=='SRC-029']
    prov=[x for x in sources if x.get('id')=='SRC-0029']
    assert len(thesis)==1 and thesis[0].get('id_openalex')=='W2108234081'
    assert len(prov)==1 and rep.norm(prov[0].get('title',''))==rep.norm('PROV-O: The PROV Ontology')
    assert rep.norm(thesis[0].get('titulo',''))!=rep.norm(prov[0].get('title','')), 'alias ambiguo SRC-029/SRC-0029'
    # Los demás IDs destino se recalculan contra el catálogo/PD, con título completo.
    catalog={x['id']:x for x in sources}
    ids_to_titles={'SRC-0061':'Shapes Constraint Language (SHACL)','SRC-0074':'SKOS Simple Knowledge Organization System Reference','SRC-0029':'PROV-O: The PROV Ontology','SRC-0023':'The Organization Ontology'}
    for ident,title in ids_to_titles.items(): assert ident in catalog and rep.norm(catalog[ident]['title'])==rep.norm(title), 'destino de catálogo alterado '+ident
    w439=[x for x in pd if x.get('identidad')=='W4392988614']
    assert len(w439)==1 and rep.norm(w439[0].get('titulo',''))==rep.norm('Processes as variable embodiments') and w439[0].get('decision_actual')=='P'
    ufo=[x for x in inputs['salientes342_68'] if rep.doi_norm(x.get('raw_reference',''))=='10.3233/ao-210256']
    assert ufo, 'falta ancla DOI UFO previa'
    # IDs de origen se cotejan contra las fichas versionadas fijadas.
    source_ids={x[0]:x[1] for x in rep.SOURCES}
    assert source_ids=={'SRC-0237':'W7225471760','SRC-0239':'W7239505276','SRC-0241':'W7239705695'}
    # Cada repetición del mismo destino debe conservar su origen; no es un edge duplicate.
    ufo_sources={r['source_work_id'] for r in rows if r['target_identity']=='W4200230695 / DOI:10.3233/ao-210256'}
    assert ufo_sources=={wid for _,wid,_ in rep.SOURCES}, 'aristas UFO omitidas o fusionadas'

def main():
    generated=rep.build()
    for name,raw in generated.items():
        path=HERE/name
        assert path.exists(), 'falta archivo: '+name
        assert path.read_bytes()==raw, 'salida/manifiesto cambiado: '+name
    global expected_refs
    expected_refs=readcsv(generated['referencias-100.csv'])
    expected_matches=readcsv(generated['coincidencias-identidad.csv'])
    expected_audit=readcsv(generated['auditoria-pares-previos.csv'])
    inputs_raw={k:rep.git_bytes(p) for k,p in rep.INPUT_PATHS.items()}
    inputs={}
    for k,raw in inputs_raw.items():
        if rep.INPUT_PATHS[k].endswith('.csv'): inputs[k]=rep.read_csv(raw)
        elif rep.INPUT_PATHS[k].endswith('.json'): inputs[k]=json.loads(raw)
    refs=readcsv(generated['referencias-100.csv']); matches=readcsv(generated['coincidencias-identidad.csv'])
    validate_refs(refs,expected_refs); validate_matches(matches,expected_matches,inputs)
    audit=readcsv(generated['auditoria-pares-previos.csv'])
    assert audit==expected_audit, 'conteo o cruce de expedientes previos cambiado'
    # Verificación explícita de solapamientos, sin sumar entradas como obras.
    a={(r['origen_id'],r['destino_id']) for r in inputs['pr241_13']}
    b={(r['origen_id'],r['destino_id']) for r in inputs['pr241_38']}
    c={(r['origin_id'],r['destination_id']) for r in inputs['salientes43_58']}
    assert len(a)==len(inputs['pr241_13']) and len(b)==len(inputs['pr241_38']) and len(c)==len(inputs['salientes43_58'])
    assert a<=b and len(a & b)==len(a)
    assert not (b & c)
    assert len(b|c)==len(b)+len(c)
    assert not any(r['coincide_con_38_pr241']!='no' for r in inputs['salientes43_cruce58'])
    assert len(matches)==len({(r['source_id'],r['ordinal'],r['target_identity']) for r in matches})
    assert not any(r['target_identity']=='SRC-S-0635' for r in matches), 'coincidencia parcial se convirtió en identidad'
    for sid,ordn in [('SRC-0237','16'),('SRC-0241','24'),('SRC-0241','29')]:
        assert not any(r['source_id']==sid and r['ordinal']==ordn and r['target_identity']=='SRC-S-0635' for r in matches), 'se aceptó título parcial como identidad'
    assert len(matches)<=len(refs), 'más identidades enlazadas que referencias'
    covered=[r for r in matches if r['estado_par_previo']=='YA_CUBIERTO']
    covered_pairs={(r['source_work_id'],'W4200230695') for r in covered}
    receipt_pairs={(r['citing_openalex_id'],r['seed_id']) for r in inputs['salientes43_entrantes']}
    derived_covered={(src,dst) for src,dst in covered_pairs if (src,dst) in receipt_pairs}
    assert covered_pairs==derived_covered and all(r['localizador_previo'] for r in covered), 'saldo de pares previos no coincide con recibo R3'
    for key,wid in [('recibo_entrante_a_0237','W7225471760'),('recibo_entrante_a_0239','W7239505276'),('recibo_entrante_a_0241','W7239705695')]:
        receipt=inputs[key]
        assert receipt['seed_id']==wid and receipt['http_status']==200 and receipt['declared_total']==0 and not receipt['results'], 'recibo entrante a fuente no es cero confirmado'
    assert not covered or all(r['target_identity']=='W4200230695 / DOI:10.3233/ao-210256' for r in covered)
    # Mutaciones negativas: omisión, duplicidad, DOI falso, alias ambiguo, conteo, localizador/procedencia.
    tests=[]
    tests.append(fail_if_invalid(lambda:validate_refs(refs[:-1],expected_refs),'omisión de referencia'))
    dup=refs+[dict(refs[0])]
    tests.append(fail_if_invalid(lambda:validate_refs(dup,expected_refs),'duplicación de referencia'))
    baddoi=[dict(x) for x in refs]; baddoi[0]['doi_literal']='10.9999/falso'
    tests.append(fail_if_invalid(lambda:validate_refs(baddoi,expected_refs),'DOI no sustentado'))
    lost=[dict(x) for x in refs]; lost[0]['source_id']=''
    tests.append(fail_if_invalid(lambda:validate_refs(lost,expected_refs),'pérdida de procedencia'))
    badpage=[dict(x) for x in refs]; badpage[0]['page_pdf']='999'
    tests.append(fail_if_invalid(lambda:validate_refs(badpage,expected_refs),'localizador/página alterados'))
    omit=[dict(x) for x in matches[:-1]]
    tests.append(fail_if_invalid(lambda:validate_matches(omit,expected_matches,inputs),'omisión de par'))
    dupmatch=matches+[dict(matches[0])]
    tests.append(fail_if_invalid(lambda:validate_matches(dupmatch,expected_matches,inputs),'duplicación de arista'))
    amb=[dict(x) for x in matches]; thesisrow=next(x for x in amb if x['target_identity']=='SRC-029 / W2108234081'); thesisrow['target_identity']='SRC-0029'
    tests.append(fail_if_invalid(lambda:validate_matches(amb,expected_matches,inputs),'alias de identidad ambiguo'))
    changed_audit=[dict(x) for x in audit]; changed_audit[0]['registros']=str(int(changed_audit[0]['registros'])+1)
    tests.append(fail_if_invalid(lambda: (_ for _ in ()).throw(AssertionError()) if changed_audit!=expected_audit else None,'conteo histórico alterado'))
    print(f'PASS: salidas reproducidas desde blobs Git fijados; {len(refs)} referencias; {sum(bool(r["doi_normalizado"]) for r in refs)} DOI; {len(matches)} pares de referencia exactos; {len(covered)} ya cubiertos y {len(matches)-len(covered)} sin cobertura previa; {len(refs)-len(matches)} sin conciliación.')
    print(f'PASS: {len(a)}/{len(b)} intersección exacta; {len(c)}/{len(b)} disjuntos; unión {len(b|c)}; {len(covered)} aristas citante→semilla preexistentes identificadas.')
    print('PASS: negativos rechazados ('+', '.join(tests)+').')

if __name__=='__main__': main()
