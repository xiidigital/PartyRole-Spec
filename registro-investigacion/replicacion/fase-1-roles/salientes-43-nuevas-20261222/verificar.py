#!/usr/bin/env python3
"""Verificador offline e independiente del expediente de salientes-43."""
import csv, io, json, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

OUT=Path(__file__).resolve().parent
ROOT=Path(__file__).resolve().parents[4]
MAIN='8143925a40c3157b96a46313f1eb6dd7de0d78a2'
P249='98d86b54fd9ea936cbdb37fbde5b14e67faad0df'
P='registro-investigacion/replicacion/fase-1-roles/'
P249DIR=P+'consolidado-cierre-e05-20261222/'

def readcsv(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def gitblob(rev,path):return subprocess.check_output(['git','show',f'{rev}:{path}'],cwd=ROOT)
def blobrows(rev,path):return list(csv.DictReader(io.StringIO(gitblob(rev,path).decode('utf-8-sig'),newline='')))
def normdoi(x):return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def fail_if(condition,msg):
    if condition:raise AssertionError(msg)

def validate(sources,historical,receipts,bibs,edges,pilot):
    fail_if(len(sources)!=43,'conteo de orígenes no es 43')
    expected={'#244':21,'#246':6,'#248':16}
    fail_if(dict(Counter(r['cohort'] for r in sources))!=expected,'saldo de cohortes incorrecto')
    idkeys=[r['id_openalex'] for r in sources if r['id_openalex']]
    doikeys=[normdoi(r['doi_exact']) for r in sources if normdoi(r['doi_exact'])]
    fail_if(len(set(idkeys))!=len(idkeys),'ID OpenAlex duplicado entre orígenes')
    fail_if(len(set(doikeys))!=len(doikeys),'DOI duplicado entre orígenes')
    fail_if(any(not x for x in doikeys),'DOI vacío')
    hist_ids={r['openalex_id'] for r in historical if r.get('openalex_id')}
    fail_if(len(historical)!=30 or len(hist_ids)!=30,'corte histórico no contiene 30 IDs únicos')
    # Direct intersection is only asserted on shared identifier namespaces; do not infer equivalence from titles.
    cross=set(idkeys)&hist_ids
    fail_if(cross,'intersección directa de IDs entre 43 y corte histórico')
    pby=defaultdict(list)
    for r in pilot:pby[r['id']].append(r)
    fail_if(len(pilot)!=318 or sum(r['etapa2']=='I' for r in pilot)!=73,'corte piloto no es 318/73I')
    for r in sources:
        matches=pby[r['pilot_id']]
        fail_if(len(matches)!=1 or matches[0]['etapa2']!='I',f"origen no enlaza una única I de piloto: {r['pilot_id']}")
        if r['id_openalex']:fail_if(r['id_openalex']!=r['pilot_id'],f"ID distinto al pilot_id: {r['pilot_id']}")
        else:fail_if(normdoi(r['doi_exact'])!=normdoi(r['pilot_id']),f"DOI distinto al pilot_id: {r['pilot_id']}")
    sid={r['pilot_id'] for r in sources}
    fail_if(any(r['citing_openalex_id'] not in sid for r in receipts),'recibo con citante fuera de los 43')
    fail_if(len(receipts)!=44,'no hay 44 apariciones de recibo')
    rc=Counter(r['round'] for r in receipts)
    # Every exact locator must point to the stated citing→seed pair in the fixed main artifacts.
    for r in receipts:
        loc=r['artifact_locator']
        if ':L' in loc and loc.endswith(tuple(str(n) for n in range(10))):
            path,lin=loc.rsplit(':L',1); lines=gitblob(MAIN,path).decode('utf-8-sig').splitlines()
            obj=json.loads(lines[int(lin)-1])
            fail_if(obj.get('citing_work',{}).get('openalex_id')!=r['citing_openalex_id'] or obj.get('seed_id')!=r['seed_openalex_id'],f"localizador R2 no respalda arista: {loc}")
        else:
            m=re.search(r'^(.*\.json):results\[(\d+)\]$',loc)
            fail_if(not m,f"localizador no reconocido: {loc}")
            obj=json.loads(gitblob(MAIN,m.group(1)))
            row=obj['results'][int(m.group(2))]
            fail_if(row.get('citing_openalex_id')!=r['citing_openalex_id'] or obj.get('seed_id')!=r['seed_openalex_id'],f"localizador JSON no respalda arista: {loc}")
        fail_if(r['source_locator']!=f"{r['round']}:{r['seed_openalex_id']}:p{r['page']}/o{r['occurrence']}",f"localizador lógico incorrecto: {r['source_locator']}")
    invraw=gitblob(MAIN,P+'salientes-inventario-20261221.csv')
    inv=blobrows(MAIN,P+'salientes-inventario-20261221.csv')
    # Current source records are one physical line each; assert the stored physical locator resolves exactly.
    physical=invraw.decode('utf-8-sig').splitlines()
    inv_by_line={}
    for line_no,line in enumerate(physical[1:],2):
        fields=next(csv.reader([line]))
        inv_by_line[line_no]=fields
    inv_src={r['origen_id'] for r in inv if r.get('tipo_coincidencia')=='exacta'}
    bkeys=[(r['origen_id'],r['destino_titulo'],r['destino_doi'],r['destino_ids'],r['localizador_bibliografia']) for r in bibs]
    fail_if(len(bibs)!=22 or len(set(bkeys))!=22,'bibliografía exacta no conserva 22 entradas únicas')
    source_ids={r['pilot_id'] for r in sources}
    fail_if({r['origen_id'] for r in bibs}!={'W1495712467','W2790823473','W2399729479','W2189000686'},'orígenes bibliográficos inesperados')
    for r in bibs:
        exact=[x for x in inv if (x.get('origen_id'),x.get('destino_titulo'),x.get('destino_doi'),x.get('destino_ids'))==(r['origen_id'],r['destino_titulo'],r['destino_doi'],r['destino_ids']) and x.get('tipo_coincidencia')=='exacta']
        fail_if(len(exact)!=1,f"entrada bibliográfica no coincide una vez con inventario: {r}")
        fail_if(not r['source_csv_line'] or int(r['source_csv_line'])<2,'falta línea física inventario')
        row_fields=inv_by_line[int(r['source_csv_line'])]
        expected_fields=[r[k] for k in ['origen','origen_id','destino_titulo','destino_doi','destino_ids','anio','localizador_bibliografia','localizador_cuerpo','tipo_coincidencia','nota']]
        fail_if(row_fields!=expected_fields,f"línea física no corresponde a la referencia de la fila: {r['source_csv_line']}")
    manifest=json.loads(gitblob(MAIN,P+'salientes-inventario-20261221.json'))
    sources_manifest={r['id']:r for r in manifest['fuentes']}
    need={'W1495712467':7,'W2790823473':3,'W2399729479':5,'W2189000686':7}
    for oid,n in need.items():
        x=sources_manifest[oid]
        fail_if(x['resultado_exacto_inventario']!=n or not re.fullmatch('[0-9a-f]{64}',x['sha256']),f'manifiesto de bibliografía incompleto: {oid}')
    fail_if(sum(need.values())!=22,'totales manifiesto no son 22')
    fail_if(len(edges)!=58,'pares únicos no son 58')
    edge_required={'destination_pilot_match','destination_pilot_etapa1','destination_pilot_etapa2','destination_duplicate_of','target_status'}
    fail_if(not edge_required.issubset(edges[0]),'faltan estado de elegibilidad/duplicado del destino')
    for edge in edges:
        if edge['destination_pilot_match']:
            matched=pby[edge['destination_pilot_match']]
            fail_if(len(matched)!=1 or edge['destination_pilot_etapa1']!=matched[0]['etapa1'] or edge['destination_pilot_etapa2']!=matched[0]['etapa2'] or edge['destination_duplicate_of']!=matched[0]['duplicado_de'],f"estado del destino no coincide con piloto: {edge['destination_id']}")
    pairkeys=[(r['origin_id'],r['destination_id']) for r in edges]
    fail_if(len(set(pairkeys))!=58,'pares dirigidos duplicados')
    origin_ids={r['origin_id'] for r in edges}
    fail_if(len(origin_ids)!=27,'orígenes con traza debe ser 27')
    fail_if(len(source_ids-origin_ids)!=16,'orígenes sin traza local debe ser 16')
    evidence_by_pair=defaultdict(set)
    for r in edges:
        ev=json.loads(r['evidence_json'])
        fail_if(not ev,'arista sin evidencia')
        for e in ev:evidence_by_pair[(r['origin_id'],r['destination_id'])].add(e['kind'])
    both=sum({'recibo_cita_saliente','bibliografia_exacta'}<=v for v in evidence_by_pair.values())
    fail_if(both!=8,'solapamiento entre capas debe ser 8 pares')
    fail_if(44+22-both!=58,'unión de pares falla')
    coverage=Counter(r['bibliography_coverage'] for r in readcsv(OUT/'semillas-43.csv'))
    fail_if(coverage!=Counter({'completa':4,'parcial':23,'ausente':16}),f'cobertura bibliográfica inesperada {coverage}')
    cohort_by_id={r['pilot_id']:r['cohort'] for r in sources}
    receipt_cohorts=Counter(cohort_by_id[r['citing_openalex_id']] for r in receipts)
    fail_if(receipt_cohorts!=Counter({'#244':35,'#246':9}),f'saldo incidental por cohorte {receipt_cohorts}')
    return True

def negatives(base):
    import copy
    sources=copy.deepcopy(base)
    hist=readcsv(OUT/'historicos-30.csv')
    receipts=readcsv(OUT/'aristas-incidentes-35.csv')+readcsv(OUT/'incidencias-incidentales-22.csv')
    bib=readcsv(OUT/'bibliografia-exacta-22.csv')
    edges=readcsv(OUT/'pares-salientes-unicos.csv')
    pilot=blobrows(MAIN,'registro-investigacion/piloto.csv')
    cases=[]
    x=copy.deepcopy(sources);x.pop();cases.append(('omisión de origen',x,receipts,bib,edges))
    x=copy.deepcopy(sources);x.append(copy.deepcopy(x[0]));cases.append(('duplicación de origen',x,receipts,bib,edges))
    x=copy.deepcopy(sources);x[0]['id_openalex']='W0000000000';cases.append(('sustitución de ID',x,receipts,bib,edges))
    x=copy.deepcopy(sources);x[0]['doi_exact']='10.0000/sustituido';cases.append(('sustitución DOI',x,receipts,bib,edges))
    x=copy.deepcopy(sources);x[0]['cohort']='#248' if x[0]['cohort']!='#248' else '#244';cases.append(('cambio de cohorte',x,receipts,bib,edges))
    x=copy.deepcopy(sources);x[0]['pilot_id']='SRC-0001';cases.append(('sustitución por histórico',x,receipts,bib,edges))
    x=copy.deepcopy(receipts);x[0]['citing_openalex_id'],x[0]['seed_openalex_id']=x[0]['seed_openalex_id'],x[0]['citing_openalex_id'];cases.append(('dirección invertida',sources,x,bib,edges))
    x=copy.deepcopy(edges);x.append(copy.deepcopy(x[0]));cases.append(('par duplicado',sources,receipts,bib,x))
    x=copy.deepcopy(edges);x.pop();cases.append(('par omitido',sources,receipts,bib,x))
    x=copy.deepcopy(edges);x[0]['origin_id']='W0000000000';cases.append(('origen de par sustituido',sources,receipts,bib,x))
    passed=[]
    for label,ss,rr,bb,ee in cases:
        try: validate(ss,hist,rr,bb,ee,pilot)
        except (AssertionError,KeyError,IndexError,ValueError):passed.append(label)
        else:raise AssertionError(f'control negativo no detectado: {label}')
    return passed

def main():
    src=readcsv(OUT/'fuentes-43.csv');hist=readcsv(OUT/'historicos-30.csv')
    receipts=readcsv(OUT/'aristas-incidentes-35.csv')+readcsv(OUT/'incidencias-incidentales-22.csv')
    bib=readcsv(OUT/'bibliografia-exacta-22.csv');edges=readcsv(OUT/'pares-salientes-unicos.csv')
    pilot=blobrows(MAIN,'registro-investigacion/piloto.csv')
    # Provenance snapshots must remain byte-identical to fixed repository objects.
    expected={OUT/'fuentes-43.csv':gitblob(P249,P249DIR+'43-sin-recibo-propio.csv'),OUT/'historicos-30.csv':gitblob(P249,P249DIR+'historicos-30-recibo-propio.csv'),OUT/'aristas-incidentes-35.csv':gitblob(P249,P249DIR+'aristas-incidentes-35.csv'),OUT/'incidencias-incidentales-22.csv':gitblob(P249,P249DIR+'incidencias-incidentales-22.csv')}
    for p,b in expected.items():assert p.read_bytes()==b,f'snapshot no coincide: {p.name}'
    validate(src,hist,receipts,bib,edges,pilot)
    controls=negatives(src)
    print(json.dumps({'resultado':'OK','fuentes':len(src),'receipts':len(receipts),'bibliografias':len(bib),'pares_unicos':len(edges),'controles_negativos':controls},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
