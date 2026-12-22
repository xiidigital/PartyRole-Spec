#!/usr/bin/env python3
"""Reproduce el cotejo local de recibos entrantes/trazas salientes de 22 I."""
from __future__ import annotations
import csv, json, hashlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
R5 = ROOT / 'citas-entrantes-r5-20261221'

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
    p=ROOT/'formalizacion-e05-247-20261222/adjudicacion-formal-210.csv'
    for r in read_csv(p):
        if r['decision_final']=='I':
            ident=r['id_proveedor']
            if ident.startswith('https://openalex.org/'):
                ident=ident.rsplit('/',1)[-1]
            add_target(targets,r,r['grupo'],ident,r['doi'],r['titulo'],'#248 formalización adjudicada')
    p=ROOT/'evaluacion-disposiciones-r4-d-20261222.csv'
    for r in read_csv(p):
        if r['decision_formal_main']=='I':
            add_target(targets,r,r['id_openalex'],r['id_openalex'],r['doi_normalizado'],r['titulo'],'#246 formalización adjudicada')
    p=ROOT/'../..'/'piloto.csv'
    for r in read_csv(p):
        if r['id']=='W2740307432' and r['etapa2']=='I':
            candidates=read_csv(ROOT/'citas-entrantes-r4-20261220/cribado-r4.csv')
            title=next((x['title'] for x in candidates if x['citing_openalex_id']==r['id']),'')
            add_target(targets,r,r['id'],r['id'],'',title,'#246 formalización adjudicada; DOI vacío en piloto')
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
            result.append({'round':round_id,'locator':loc(p,line),'seed':r[seed_key],
                           'citing':r[cite_key],'doi':r[doi_key],'title':r[title_key]})
    p=ROOT/'citas-entrantes-r2-20261218/citing_pairs.jsonl'
    with p.open(encoding='utf8') as f:
        for line,s in enumerate(f,1):
            r=json.loads(s); w=r.get('citing_work',{})
            result.append({'round':'R2','locator':loc(p,line),'seed':r.get('seed_id',''),
                           'citing':w.get('openalex_id',''),'doi':w.get('doi',''),'title':w.get('title','')})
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
        output.append({'grupo':t['grupo'],'origen_formalizacion':t['origen'],'id_openalex_o_proveedor':t['id'],'doi_exacto':t['doi'],'titulo':t['titulo'],
          'recibo_propio':ownstate,'localizador_recibo_propio':own['locator'] if own else '',
          'estado_integridad_recibo':own['complete'] if own else 'No se consultó como semilla en los cinco paquetes versionados; no equivale a cero citas.',
          'apariciones_incidentales':str(len(hits)),
          'locators_incidentales':' | '.join(f"{h['round']} {h['locator']} (semilla {h['seed']}; citante {h['citing']}; DOI {h['doi']})" for h in hits),
          'traza_saliente':outstate,
          'evaluacion_del_corte_saliente': f"{assessment['status']} — {assessment['locator']} — {assessment['limit']}" if assessment else 'No está entre las fuentes evaluadas en cohorte-30i.',
          'localizador_o_limite_saliente':' | '.join(f"{x['locator']} ({x['status']}; {x['evidence']}; {x['limit']})" for x in out) if out else 'Sin match exacto en aristas de referencias-dirigidas, salientes-inventario ni salientes-cuatro-comparadores; alcance limitado a esos archivos/corte.'})
    output.sort(key=lambda r:r['grupo'])
    dest=OUT/'cotejo-22-recibos-y-salientes.csv'
    with dest.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(output[0]),lineterminator='\n');w.writeheader();w.writerows(output)
    counts=Counter(r['recibo_propio'] for r in output)
    report={'head_base':'3eadbb7225b0825cee9a43dbd916c45a14be4518','universe_distinct_works':22,'own_receipt_status':dict(counts),
      'historical_30_exact_identity_overlap':sorted(historical & {t['id'] for t in targets}),
      'historical_30_count':len(historical),'current_22_count':len(targets),'union_30_and_22_count':len(historical | {t['id'] for t in targets}),
      'net_new_identities_beyond_historical_30':len({t['id'] for t in targets}-historical),
      'works_with_incidental_occurrence':sum(int(r['apariciones_incidentales'])>0 for r in output),
      'incidental_occurrences':sum(int(r['apariciones_incidentales']) for r in output),
      'works_with_located_outgoing_trace':sum(r['traza_saliente']=='TRAZA_SALIENTE_LOCALIZADA' for r in output),
      'coverage_limits':'Sólo recibos R1–R5 y trazas salientes locales versionadas al corte 2026-12-21; la ausencia de recibo/arista en estos archivos no prueba ausencia bibliográfica global. No se hicieron consultas ni búsquedas nuevas.'}
    (OUT/'resumen.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(json.dumps(report,ensure_ascii=False,indent=2))

if __name__=='__main__': generate()
