#!/usr/bin/env python3
"""Construye y verifica, sin red, el cruce de cola R4 contra main."""
import csv, hashlib, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
QUEUE=ROOT/'cola-r4-cotejada-20261220.csv'
RAW=ROOT/'citas-entrantes-r4-20261220'/'cribado-r4.csv'
PILOT=ROOT.parents[2]/'registro-investigacion'/'piloto.csv'
OUT=ROOT/'cola-r4-resuelta-main-20261221.csv'
REPORT=ROOT/'cola-r4-resuelta-main-20261221.json'
LOC=re.compile(r'^([A-Z0-9]+) p(\d+):(\d+)$')
PASSAGE=re.compile(r'(§|\bpp?\.?\s*\d|\bfig(?:ura)?\.?|\btabla\b|https?://)',re.I)
DOI_RE=re.compile(r'10\.\d{4,9}/[^\s,;)]+',re.I)
EXPECTED={
 'registro-investigacion/replicacion/fase-1-roles/cola-r4-cotejada-20261220.csv':'be741f9a27d2c05dfdcbb1fe496d6202a705a7b1d532f5eaa20f88cce2252c88',
 'registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv':'8453d6024540467deac36602a377bb5f3edaaefd1910bb79f9637456cba607a9',
 'registro-investigacion/piloto.csv':'12ae8515a3b03db21524f605b7bf42ca39a880beab74e016bd5fd6eca60f39df',
}

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def doi(value):
    v=(value or '').strip().lower()
    v=re.sub(r'^https?://(?:dx\.)?doi\.org/','',v)
    return v.removeprefix('doi:').strip()
def validate(queue,raw,pilot):
    if len(queue)!=86 or len({r['id_openalex'] for r in queue})!=86:raise ValueError('cola incompleta o IDs repetidos')
    rawby=defaultdict(list)
    for r in raw:rawby[r['citing_openalex_id']].append(r)
    pilotby={r['id']:r for r in pilot}
    doi_pilot=defaultdict(list)
    for row in pilot:
        text=' '.join(str(v or '') for v in row.values())
        for match in DOI_RE.findall(text):doi_pilot[doi(match)].append(row)
    out=[]
    for q in queue:
        ident=q['id_openalex']; expected_doi=doi(q['doi_reportado'])
        refs=[x.strip() for x in q['localizadores_r4'].split(';') if x.strip()]
        hits=[]
        for ref in refs:
            m=LOC.fullmatch(ref)
            if not m:raise ValueError(f'{ident}: locator inválido {ref}')
            seed,page,ordinal=m.groups()
            hit=next((r for r in raw if r['seed_id']==seed and r['page']==page and r['ordinal']==ordinal),None)
            if not hit or hit['citing_openalex_id']!=ident:raise ValueError(f'{ident}: procedencia no coincide {ref}')
            if expected_doi and doi(hit['doi']) and doi(hit['doi'])!=expected_doi:raise ValueError(f'{ident}: DOI no coincide {ref}')
            hits.append(hit)
        main=pilotby.get(ident)
        doi_hits=doi_pilot.get(expected_doi,[]) if expected_doi else []
        if main and doi_hits and main['id'] not in {r['id'] for r in doi_hits}:
            raise ValueError(f'{ident}: colisión de DOI contra otra fila del instrumento')
        if not main and len(doi_hits)==1:main=doi_hits[0]
        if main:
            stage=main.get('etapa2','')
            reason=(main.get('motivo_etapa2') or '').strip()
            status='I_MAIN_REUTILIZABLE' if stage=='I' and PASSAGE.search(reason) else ('A_MAIN_ABIERTA' if stage=='A' else 'ETAPA2_MAIN_SIN_LOCALIZADOR')
            doi_match=bool(expected_doi and expected_doi in {doi(x) for x in DOI_RE.findall(' '.join(str(v or '') for v in main.values()))})
            match=('ID_OPENALEX' if main['id']==ident else 'DOI_NORMALIZADO')+'; DOI '+('coincide' if doi_match else 'sin coincidencia en fila')
        else:
            stage=reason='';status='SIN_DECISION_ETAPA2_MAIN';match='sin coincidencia exacta por ID en piloto.csv'
        out.append({'id_openalex':ident,'doi_normalizado':expected_doi,'titulo':q['titulo'],'apariciones_r4':q['apariciones_r4'],'localizadores_r4':q['localizadores_r4'],'cribado_titular_r4':q['cribado_titular_r4'],'cribado_aditivo_r4':q['cribado_aditivo_r4'],'decision_main':stage,'estado_reutilizacion':status,'tipo_cruce':match,'motivo_etapa2_main':reason})
    if Counter(r['cribado_aditivo_r4'] for r in out)!=Counter({'P':20,'D':43,'E1':23}):raise ValueError('distribución aditiva no coincide con main')
    if sum(int(r['apariciones_r4']) for r in out)!=87:raise ValueError('apariciones R4 no suman 87')
    return out
def main():
    paths=[QUEUE,RAW,PILOT]
    before={str(p.relative_to(ROOT.parents[2])):sha(p) for p in paths}
    if before!=EXPECTED:raise ValueError('huellas de entradas no corresponden al corte fijado')
    q,raw,pilot=(read(p) for p in paths)
    rows=validate(q,raw,pilot)
    counts=Counter(r['estado_reutilizacion'] for r in rows)
    if sum(counts.values())!=86:raise ValueError('conteo de disposiciones incorrecto')
    fields=list(rows[0])
    with OUT.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
    negative=[]
    for case in ('omision','duplicacion'):
        altered=[dict(r) for r in q]
        if case=='omision':altered.pop()
        else:altered.append(dict(altered[0]))
        try:validate(altered,raw,pilot)
        except ValueError:negative.append(case+' detectada')
        else:raise ValueError('falló control negativo '+case)
    after={str(p.relative_to(ROOT.parents[2])):sha(p) for p in paths}
    if before!=after:raise ValueError('cambió una entrada durante la generación')
    report={'source_sha256':before,'rows':len(rows),'appearances':sum(int(r['apariciones_r4']) for r in rows),'additive_labels':dict(Counter(r['cribado_aditivo_r4'] for r in rows)),'main_dispositions':dict(counts),'main_I_reusable_ids':[r['id_openalex'] for r in rows if r['estado_reutilizacion']=='I_MAIN_REUTILIZABLE'],'open_A_ids':[r['id_openalex'] for r in rows if r['estado_reutilizacion']=='A_MAIN_ABIERTA'],'negative_controls':negative,'formal_inclusions_added':0}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
