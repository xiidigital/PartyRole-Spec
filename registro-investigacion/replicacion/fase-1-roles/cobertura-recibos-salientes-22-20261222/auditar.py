#!/usr/bin/env python3
"""Reproduce el cotejo local de recibos entrantes/trazas salientes de 22 I."""
from __future__ import annotations
import csv, json, hashlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
R5 = ROOT / 'citas-entrantes-r5-20261221'
EXPECTED_246_ORDER = (
    'W2272042402', 'W2740307432', 'W4405775388',
    'W4390048845', 'W4415421906', 'W4405931524',
)
EXPECTED_246 = set(EXPECTED_246_ORDER)

def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def loc(path, line):
    return f'{path.relative_to(ROOT)}:L{line}'

def add_target(targets, row, group, ident, doi, title, origin):
    targets.append({'grupo': group, 'id': ident, 'doi': doi or '', 'titulo': title,
                    'origen': origin})

def targets_load():
    targets=[]
    # #246 is an additive adjudication over the pilot. Its old
    # decision_formal_main field contains five pre-existing I rows, not the
    # six additions. Select the additions by their exact, reviewed IDs.
    p=ROOT/'../..'/'piloto.csv'
    pilot={}
    for r in read_csv(p):
        if r['id'] in EXPECTED_246 and r['etapa2']=='I':
            pilot[r['id']]=r
    if set(pilot)!=EXPECTED_246:
        raise ValueError(f'las altas exactas de #246 no concilian: {sorted(pilot)}')
    p=ROOT/'evaluacion-disposiciones-r4-d-20261222.csv'
    eval_rows={r['id_openalex']:r for r in read_csv(p)}
    if not EXPECTED_246 <= set(eval_rows):
        raise ValueError('faltan identidades #246 en la evaluación versionada')
    for ident in sorted(EXPECTED_246):
        r=eval_rows[ident]
        add_target(targets,r,ident,ident,r['doi_normalizado'],r['titulo'],'#246')

    p=ROOT/'formalizacion-e05-247-20261222/adjudicacion-formal-210.csv'
    rows=[r for r in read_csv(p) if r['decision_final']=='I']
    if len(rows)!=16:
        raise ValueError(f'#248 debe aportar exactamente 16 I, no {len(rows)}')
    for r in rows:
        provider=r['id_proveedor']
        ident=provider.rsplit('/',1)[-1] if provider.startswith('https://openalex.org/') else provider
        openalex=ident if ident.startswith('W') else ''
        key=openalex or r['doi']
        add_target(targets,r,key,ident,r['doi'],r['titulo'],'#248')
    return targets

def incidences_load():
    result=[]
    specs=[('R1','citas-entrantes-r1-20261218/pares-semilla-citante.csv','seed_openalex_id','citing_openalex_id','doi','title'),
           ('R3','citas-entrantes-r3-20261220/cribado-r3.csv','seed_id','citing_openalex_id','doi','title'),
           ('R4','citas-entrantes-r4-20261220/cribado-r4.csv','seed_id','citing_openalex_id','doi','title'),
           ('R5','citas-entrantes-r5-20261221/cribado-r5.csv','semilla_id','citante_id','doi_normalizado','titulo')]
    for round_id,rel,seed_key,cite_key,doi_key,title_key in specs:
        p=ROOT/rel
        for line,r in enumerate(read_csv(p),2):
            page=r.get('page') or r.get('pagina') or ''
            occurrence=r.get('ordinal') or r.get('position') or ''
            result.append({'round':round_id,'locator':loc(p,line),'seed':r[seed_key],
                           'citing':r[cite_key],'doi':r[doi_key],'title':r[title_key],
                           'page':str(page),'occurrence':str(occurrence)})
    p=ROOT/'citas-entrantes-r2-20261218/citing_pairs.jsonl'
    with p.open(encoding='utf8') as f:
        for line,s in enumerate(f,1):
            r=json.loads(s); w=r.get('citing_work',{})
            result.append({'round':'R2','locator':loc(p,line),'seed':r.get('seed_id',''),
                           'citing':w.get('openalex_id',''),'doi':w.get('doi',''),'title':w.get('title',''),
                           'page':str(r.get('page','')),'occurrence':str(r.get('position',''))})
    return result

def seeds_load():
    seeds={}
    p=ROOT/'citas-entrantes-r1-20261218/semillas-verificadas.csv'
    for n,r in enumerate(read_csv(p),2): seeds[r['openalex_id']]={'round':'R1','locator':loc(p,n),'complete':'yes; resumen-ronda1 y consultas-cites-ronda1 registran agotamiento'}
    m=json.loads((ROOT/'citas-entrantes-r2-20261218/seed_cites_manifest.json').read_text(encoding='utf8'))
    for s in m['seeds']:
        ident=s['identity_record']['openalex_id']
        qs=s.get('queries',[])
        complete=bool(qs) and all(q.get('http_status')==200 and q.get('complete') is True for q in qs)
        seeds[ident]={'round':'R2','locator':'citas-entrantes-r2-20261218/seed_cites_manifest.json','complete':'yes' if complete else 'consultar manifest/query records'}
    for round_id,rel in [('R3','citas-entrantes-r3-20261220'),('R4','citas-entrantes-r4-20261220'),('R5','citas-entrantes-r5-20261221')]:
        d=ROOT/rel/'datos'
        grouped={}
        for p in d.glob('*-p*.json'):
            r=json.loads(p.read_text(encoding='utf8')); ident=r['seed_id']; grouped.setdefault(ident,[]).append((p,r))
        for ident,pages in grouped.items():
            pages.sort(key=lambda x:x[1]['page'])
            declared=sum(int(r.get('declared_total') or 0) for _,r in pages[:1])
            returned=sum(int(r.get('returned_rows') or 0) for _,r in pages)
            complete=all(r.get('http_status')==200 for _,r in pages) and pages[-1][1].get('has_more') is False and declared==returned
            seeds[ident]={'round':round_id,'locator':' ; '.join(loc(p,1) for p,_ in pages),
                          'complete':f"{'yes' if complete else 'no'} (declared={declared}; returned={returned}; pages={len(pages)})"}
    return seeds

def outgoing_load():
    rows=[]; assessments={}
    p=ROOT/'salientes-30i-20261221/cohorte-30i.csv'
    for line,r in enumerate(read_csv(p),2):
        assessments[r['id']]={'locator':loc(p,line),'status':r['estado_saliente_en_este_corte'],'evidence':r['evidencia'],'limit':r['limite']}
    for rel,key in [('salientes-30i-20261221/referencias-dirigidas.csv','origen_id'),('salientes-inventario-20261221.csv','origen_id'),('salientes-cuatro-comparadores-20261221.csv','origen_id')]:
        p=ROOT/rel
        for line,r in enumerate(read_csv(p),2):
            if key in r:
                rows.append({'origin':r[key],'locator':loc(p,line),'status':r.get('estado','arista dirigida'),'evidence':r.get('evidencia_localizador') or r.get('localizador_cita_cuerpo',''),'limit':r.get('nota') or r.get('limite','')})
    # #241's later documentary addenda are Markdown tables, not in references-dirigidas.csv.
    import re
    for name in ['adenda-12-pares-documentales.md','adenda-seis-origenes.md','adenda-dos-origenes-finales.md']:
        p=ROOT/'salientes-30i-20261221'/name
        for line,text in enumerate(p.read_text(encoding='utf8').splitlines(),1):
            m=re.match(r'^\|\s*`(W\d+|SRC-\d+)`\s*\|\s*`(W\d+|SRC-\d+)`\s*\|\s*(.*?)\s*\|\s*$',text)
            if m:
                origin,dest,locator=m.groups()
                rows.append({'origin':origin,'locator':loc(p,line),'status':'arista saliente documentada en adenda de #241',
                             'evidence':f'destino exacto {dest}; {locator}','limit':'La tabla identifica una relación bibliográfica dirigida; no afirma revisión exhaustiva de bibliografía ni mención en cuerpo si no se localiza.'})
    return rows, assessments

def generate():
    targets=targets_load(); seeds=seeds_load(); incidences=incidences_load(); outgoing, assessments=outgoing_load()
    historical_path=ROOT/'salientes-30i-20261221/cohorte-30i.csv'
    historical={r['id'] for r in read_csv(historical_path)}
    if len(targets)!=22 or len({t['id'] for t in targets})!=22: raise ValueError(f'conjunto objetivo no es 22: {len(targets)}')
    output=[]
    for t in targets:
        keys={t['id']}
        if t['doi']: keys.add(t['doi'])
        if t['doi']: keys.add('https://doi.org/'+t['doi'])
        own=seeds.get(t['id'])
        hits=[x for x in incidences if (x['citing'] and x['citing'] in keys) or (x['doi'] and x['doi'] in keys)]
        out=[x for x in outgoing if x['origin']==t['id']]
        assessment=assessments.get(t['id'])
        if own and own['complete'].startswith('yes'): ownstate='RECIBO_PROPIO_COMPLETO'
        elif own: ownstate='RECIBO_PROPIO_PARCIAL_O_NO_VALIDADO'
        else: ownstate='SIN_RECIBO_PROPIO_EN_R1_R5'
        if len(out): outstate='TRAZA_SALIENTE_LOCALIZADA'
        else: outstate='SIN_ARISTA_SALIENTE_LOCALIZADA_EN_ARCHIVOS_VERSIONADOS'
        if own:
            raise ValueError(f"una de las 22 nuevas aparece como semilla propia: {t['id']}")
        if t['origen'] not in {'#246','#248'}:
            raise ValueError(f"procedencia no autorizada para matriz 22: {t['origen']}")
        incidentals=[]
        round_order={'R5':0,'R4':1,'R3':2,'R2':3,'R1':4}
        for h in sorted(hits,key=lambda item: (round_order[item['round']],item['locator'])):
            if not h['page'] or not h['occurrence']:
                raise ValueError(f"falta localizador físico de incidente: {h}")
            incidentals.append(f"{h['round']}:{h['seed']}:p{h['page']}/o{h['occurrence']}")
        identity=t['id'] if t['id'].startswith('W') else t['doi']
        output.append({'id_openalex':t['id'] if t['id'].startswith('W') else '',
          'clave_identidad':identity,'doi_exact':t['doi'],'origin':t['origen'],
          'own_receipt':'no','own_receipt_scope':'R1–R5 versionados',
          'incidental_edge_count':str(len(hits)),'incidental_locators':'; '.join(incidentals),
          'outgoing_trace':'sin traza propia demostrada en esta matriz',
          'decision_link':'adjudicación versionada; referencia preservada',
          'notes':'Una aparición incidental no equivale a recibo de citas propias.'})
    if len(output)!=22 or len({r['clave_identidad'] for r in output})!=22:
        raise ValueError(f'conjunto 22 duplicado/omitido: {len(output)}')
    if {r['clave_identidad'] for r in output if r['origin']=='#246'}!=EXPECTED_246:
        raise ValueError('el subconjunto #246 no contiene exactamente sus seis altas')
    output.sort(key=lambda r: (0 if r['origin']=='#246' else 1,
                               EXPECTED_246_ORDER.index(r['clave_identidad']) if r['origin']=='#246' else r['clave_identidad']))
    dest=OUT/'cotejo-22-recibos-y-salientes.csv'
    with dest.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(output[0]),lineterminator='\n');w.writeheader();w.writerows(output)
    corrected=ROOT/'consolidado-cierre-e05-20261222/matriz-22-corregida.csv'
    corrected.write_bytes(dest.read_bytes())
    counts=Counter(r['own_receipt'] for r in output)
    historical={r['id'] for r in read_csv(ROOT/'salientes-30i-20261221/cohorte-30i.csv')}
    newids={r['id_openalex'] for r in output if r['id_openalex']}
    report={'head_base':'3eadbb7225b0825cee9a43dbd916c45a14be4518','universe_distinct_works':22,'own_receipt_status':dict(counts),
      'historical_30_exact_identity_overlap':sorted(historical & newids),
      'historical_30_count':len(historical),'current_22_count':len(targets),'union_30_and_22_count':len(historical | {t['id'] for t in targets}),
      'net_new_identities_beyond_historical_30':len({t['id'] for t in targets}-historical),
      'works_with_incidental_occurrence':sum(int(r['incidental_edge_count'])>0 for r in output),
      'incidental_occurrences':sum(int(r['incidental_edge_count']) for r in output),
      'works_with_located_outgoing_trace':sum(r['outgoing_trace']=='TRAZA_SALIENTE_LOCALIZADA' for r in output),
      'coverage_limits':'Sólo recibos R1–R5 y trazas salientes locales versionadas al corte 2026-12-21; la ausencia de recibo/arista en estos archivos no prueba ausencia bibliográfica global. No se hicieron consultas ni búsquedas nuevas.'}
    (OUT/'resumen.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__': generate()
