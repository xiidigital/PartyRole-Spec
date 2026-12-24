#!/usr/bin/env python3
"""Enriquece obras R4 por ID OpenAlex; conserva recibo sin copiar resúmenes."""
from __future__ import annotations
import argparse,csv,hashlib,json,os,urllib.parse,urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'resumenes'
CHUNK=40
SELECT='id,doi,title,publication_year,abstract_inverted_index'
def now(): return datetime.now(ZoneInfo('America/Mexico_City')).isoformat(timespec='seconds')
def reconstruct(index):
    if not index: return ''
    words=['']*(max(max(pos) for pos in index.values())+1)
    for word,positions in index.items():
        for position in positions: words[position]=word
    return ' '.join(words)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('batch',type=int,choices=(1,2,3));args=ap.parse_args()
    with (ROOT/'cribado-r4.csv').open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    ids=list(dict.fromkeys(r['citing_openalex_id'] for r in rows if r['stage1_decision']=='P'))
    start=(args.batch-1)*CHUNK; requested=ids[start:start+CHUNK]
    if not requested: raise SystemExit('lote vacío; sin solicitud')
    outpath=DATA/f'lote-{args.batch:02}.json'
    if outpath.exists(): raise SystemExit(f'{outpath.name} ya existe; no se sobrescribe')
    key=os.environ.get('OPENALEX_API_KEY')
    if not key: raise SystemExit('OPENALEX_API_KEY no configurada; sin solicitud')
    params={'filter':'to_publication_date:2026-12-12,ids.openalex:'+'|'.join(requested),'select':SELECT,'per_page':'100','cursor':'*'}
    url='https://api.openalex.org/works?'+urllib.parse.urlencode(params)
    start_time=now();req=urllib.request.Request(url,headers={'Authorization':'Bearer '+key,'Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=90) as response: status=response.status; payload=json.load(response)
    end_time=now();results=[]; excerpts=[]
    for work in payload.get('results',[]):
        wid=work['id'].rsplit('/',1)[-1]; abstract=reconstruct(work.get('abstract_inverted_index') or {})
        digest=hashlib.sha256(abstract.encode()).hexdigest() if abstract else ''
        results.append({'openalex_id':wid,'doi':work.get('doi') or '', 'title':work.get('title') or '', 'publication_year':work.get('publication_year'),'abstract_available':bool(abstract),'abstract_words':len(abstract.split()),'abstract_sha256':digest})
        excerpt=' '.join(abstract.split()[:20]) if abstract else '[resumen ausente]'
        excerpts.append((wid,work.get('title') or '',excerpt))
    receipt={'batch':args.batch,'requested_ids':requested,'http_status':status,'started_cdmx':start_time,'completed_cdmx':end_time,'filter':params['filter'],'select':SELECT,'per_page':100,'cursor_label':'*','declared_total':(payload.get('meta') or {}).get('count'),'returned_rows':len(results),'results':results}
    DATA.mkdir(parents=True,exist_ok=True);outpath.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'HTTP {status}; requested {len(requested)}; declared {receipt["declared_total"]}; returned {len(results)}; abstracts {sum(x["abstract_available"] for x in results)}; receipt {outpath.name}')
    for wid,title,excerpt in excerpts: print(f'{wid}\t{title}\t{excerpt}')
    return 0 if status==200 and {r['openalex_id'] for r in results}==set(requested) else 2
if __name__=='__main__': raise SystemExit(main())
