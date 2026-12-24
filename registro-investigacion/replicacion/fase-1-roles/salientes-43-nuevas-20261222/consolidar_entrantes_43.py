#!/usr/bin/env python3
"""Consolida en pares dirigidos las capturas OpenAlex exactas de las 43 identidades."""
from __future__ import annotations
import csv, hashlib, json, subprocess, io
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
DATA=ROOT/"citas-entrantes-43"
INPUT=ROOT/"semillas-43.csv"
OUT_COVER=ROOT/"cobertura-entrante-43.csv"
OUT_PAIRS=ROOT/"pares-entrantes-43.csv"
OUT_SUMMARY=ROOT/"saldo-entrante-43.json"
CUTOFF="2026-12-12"
MAIN="d117a831bae1e5917a1c2f6238a41db7457834b7"
REPO=ROOT.parents[3]

def rows(path):
    with path.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def write(path, items, fields):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n");w.writeheader();w.writerows(items)
def gitcsv(path):
    b=subprocess.check_output(["git","show",f"{MAIN}:{path}"],cwd=REPO)
    return list(csv.DictReader(io.StringIO(b.decode("utf-8-sig"),newline="")))
def main():
    seeds=rows(INPUT); assert len(seeds)==43 and len({x['pilot_id'] for x in seeds})==43
    resol=json.loads((DATA/"resoluciones-doi.json").read_text(encoding="utf-8"))
    by_doi={r['doi_requested']:r for r in resol['records']}
    covers=[]; pairs=[]; statuses=Counter(); page_total=0; raw_total=0; unique_citers=set(); first_work={}
    for seed in seeds:
        doi=seed['doi']; wid=(seed.get('id_openalex') or '').strip(); resolution=None
        if not wid:
            resolution=by_doi.get(doi); assert resolution, f"falta resolución DOI exacta: {doi}"
            assert resolution.get('identity_exact') is True and resolution.get('http_status')==200, f"DOI sin resolución exacta: {doi}"
            wid=resolution['returned_openalex_id']; assert wid.startswith('W')
        pages=[]; n=1
        while True:
            path=DATA/f"{wid}-p{n}.json"; assert path.exists(), f"falta página {wid} p{n}"
            d=json.loads(path.read_text(encoding='utf-8'))
            assert d['seed_id']==wid and d['pilot_id']==seed['pilot_id'] and d['page']==n
            assert d['http_status']==200 and d['filter']==f"cites:{wid},to_publication_date:{CUTOFF}"
            assert d['per_page']==100 and d['select']=="id,doi,title,publication_year,authorships"
            assert d['request_url_without_credentials'].startswith('https://api.openalex.org/works?')
            assert 'Authorization' not in d['request_url_without_credentials'] and 'api_key' not in d['request_url_without_credentials']
            compact=json.dumps({'meta':{'count':d['declared_total']},'results':d['results']},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
            assert hashlib.sha256(compact).hexdigest()==d['sanitized_page_sha256']
            assert d['returned_rows']==len(d['results'])
            if pages: assert d['declared_total']==pages[0]['declared_total']
            for ordinal,x in enumerate(d['results'],1):
                assert x['citing_openalex_id'].startswith('W') and x['title']
                pairs.append({'seed_id':wid,'pilot_id':seed['pilot_id'],'doi':doi,'page':n,'ordinal':ordinal,'citing_openalex_id':x['citing_openalex_id'],'citing_doi':x['doi'],'citing_title':x['title'],'citing_publication_year':x['publication_year'],'citing_authors_json':json.dumps(x['authors'],ensure_ascii=False,separators=(',',':')),'sanitized_page_sha256':d['sanitized_page_sha256']})
                unique_citers.add(x['citing_openalex_id'])
                first_work.setdefault(x['citing_openalex_id'],x)
            pages.append(d); page_total+=1; raw_total+=d['returned_rows']
            if not d['has_more']: break
            n+=1
        count=pages[0]['declared_total']
        assert sum(p['returned_rows'] for p in pages)==count, (wid,count,sum(p['returned_rows'] for p in pages))
        covers.append({'cohort':seed['cohort'],'pilot_id':seed['pilot_id'],'doi':doi,'openalex_id':wid,'id_resolution':'versionado' if seed.get('id_openalex') else 'HTTP 200 exact DOI, DOI concordante','doi_resolution_http':resolution.get('http_status','') if resolution else '', 'pages':len(pages),'declared_total':count,'returned_rows':sum(p['returned_rows'] for p in pages),'status':'completa','cutoff':CUTOFF,'first_request_cdmx':pages[0]['started_cdmx'],'last_request_cdmx':pages[-1]['completed_cdmx']})
    assert len(covers)==43 and all(r['status']=='completa' for r in covers)
    assert len({(x['seed_id'],x['citing_openalex_id']) for x in pairs})==len(pairs)
    write(OUT_COVER,covers,list(covers[0]))
    write(OUT_PAIRS,pairs,list(pairs[0]) if pairs else ['seed_id','pilot_id'])
    pilot=gitcsv('registro-investigacion/piloto.csv'); pilot_by_id=defaultdict(list)
    for row in pilot: pilot_by_id[row.get('id','')].append(row)
    prior=defaultdict(set)
    sources=[
      ('R1','registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/obras-citantes-unicas.csv','citing_openalex_id'),
      ('R2','registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/crosswalk-181.csv','citing_openalex_id'),
      ('R3','registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r3-20261220/cribado-r3.csv','citing_openalex_id'),
      ('R4','registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv','citing_openalex_id'),
      ('R5','registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r5-20261221/cribado-r5.csv','citante_id'),
    ]
    for label,path,key in sources:
        for old in gitcsv(path):
            wid=(old.get(key) or '').strip()
            if wid: prior[wid].add(label)
    cross=[]
    for wid in sorted(first_work):
        p=pilot_by_id.get(wid,[]); assert len(p)<=1,(wid,len(p))
        meta=first_work[wid]
        cross.append({'citing_openalex_id':wid,'citing_doi':meta['doi'],'citing_title':meta['title'],'citing_publication_year':meta['publication_year'],'incoming_pair_occurrences':sum(x['citing_openalex_id']==wid for x in pairs),'exact_pilot_id_match':'sí' if p else 'no','pilot_id':p[0].get('id','') if p else '', 'pilot_etapa1':p[0].get('etapa1','') if p else '', 'pilot_etapa2':p[0].get('etapa2','') if p else '', 'exact_prior_citation_id_match':'sí' if prior.get(wid) else 'no','prior_rounds':';'.join(sorted(prior.get(wid,set()))),'disposition':'ya existe en piloto por ID exacto' if p else 'ya aparece en cita previa por ID exacto; no reabrir aquí' if prior.get(wid) else 'candidato pendiente de cribado; no se adjudica con la recepción'})
    write(ROOT/'cruce-identidades-entrantes.csv',cross,list(cross[0]))
    summary={'cutoff':CUTOFF,'scope':'exactamente 43 I de semillas-43.csv; no se cribaron resultados ni se expandieron semillas','seed_identities':len(covers),'exact_doi_resolutions':len(by_doi),'complete_seeds':len(covers),'partial_or_error_seeds':0,'pages_http_200':page_total,'incoming_directed_pairs':raw_total,'unique_citing_openalex_ids_across_seeds':len(unique_citers),'multi_page_seeds':[x['openalex_id'] for x in covers if x['pages']>1],'exact_id_comparison':{'pilot_rows':len(pilot),'citing_ids_matching_pilot':sum(bool(pilot_by_id.get(w)) for w in first_work),'citing_ids_matching_prior_R1_R5':sum(bool(prior.get(w)) for w in first_work),'citing_ids_new_to_exact_local_id_sets':sum(not pilot_by_id.get(w) and not prior.get(w) for w in first_work),'prior_rounds_compared':[x[0] for x in sources],'identity_rule':'OpenAlex ID exacto; DOI/título no crean equivalencias'},'filters':'cites:{OpenAlex ID},to_publication_date:2026-12-12','hash_basis':'SHA-256 de JSON sanitizado canónico (meta.count y results); no se conservan cursores opacos ni credenciales','no_title_resolution':True,'stage2_screening':'pendiente; la recepción no determina elegibilidad'}
    OUT_SUMMARY.write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,sort_keys=True))
if __name__=='__main__':main()
