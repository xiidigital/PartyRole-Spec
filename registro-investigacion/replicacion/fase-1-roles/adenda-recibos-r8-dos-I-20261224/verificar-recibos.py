#!/usr/bin/env python3
"""Verificación offline de dos recibos propios R8; no ejecuta solicitudes."""
import argparse,csv,json,hashlib,pathlib,re,copy
from decimal import Decimal
BASE='b85e3464dcf8b084d1c6816d213c6329a5c0f578'
ANCHORS=[["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/aristas-global-R7.json","4c1a1e769d9856ed825ecf574550634abdcdf4dd"],["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/cruce-candidatos-R7.json","4707c32197148985a9252ef395f3ecd983a84eb9"],["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/manifiesto.json","75498be4552b6a6e02ffa3a0eda1240365014413"],["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224/aristas-nuevas.json","b915dff3454ab519a19f6db0ee886114b1516681"],["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224/manifiesto.json","785d833a770fb65fc238499c5cc89320fee5995e"],["registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv","f281d75879a8c94e7334468c3f952f7e4f6a0953"],["registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/piloto-base-379-snapshot.csv","4b1f4e06e9bf4c76b010d68db78035dd2f310d50"],["registro-investigacion/piloto.csv","a7a5369a95c78b47ab14dc11ddc3f26adcfc6010"],["02-bibliografia/fuentes.csv","80d19973c126d4c9b467e3cf7ffdec021c060507"]]
ROOT='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r8-dos-I-20261224'
SEEDS=[('W7152552949','10.48550/arxiv.2604.07204','SRC-0229',1),('W7225742120','10.55845/stpq9549','SRC-0230',0)]
def req(v,msg):
    if not v:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def canon(j):return json.dumps(j,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def doi(x):return (x or '').strip().lower().removeprefix('https://doi.org/') or None
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k.lower() not in {'abstract','abstract_inverted_index','cursor','next_cursor','api_key','authorization','email','phone','affiliations','institutions'},'campo prohibido')
            privacy(v)
    elif isinstance(x,list):
        for v in x:privacy(v)
    elif isinstance(x,str):
        req(not re.search(r'/workspace/|/agent_notes/|api_key=|Bearer\s+\S+',x,re.I),'dato privado')
def verify(repo,pkg,m,e):
    privacy(m);privacy(e)
    req(m['schema']=='partyrole-R8-own-receipts-two-I-public-v1' and m['base']==BASE,'base')
    req([[x['path'],x['blob']] for x in m['anchors']]==ANCHORS,'anclas')
    for p,b in ANCHORS:req(blob((repo/p).read_bytes())==b,'ancla física '+p)
    p=[repo/a[0] for a in ANCHORS]
    old,cross,man279,add,man284=[json.loads(a.read_text()) for a in p[:5]]
    req(len(old['rows'])==1920 and len(cross['rows'])==1897 and len(add['rows'])==22,'R7 previo')
    oldrows=old['rows']+add['rows']; ws={r[1] for r in oldrows}; ds={doi(r[2]) for r in oldrows if r[2]}
    req(len({(r[0],r[1]) for r in oldrows})==1942 and len(ws)==1919,'unión previa')
    req(not ({s[0] for s in SEEDS}&({r[0] for r in oldrows}|{r['seed'] for r in man279['pages']}|{r['seed'] for r in man284['receipts']})),'ausencia de serie propia anterior en anclas')
    hist,base,pilot,src=[list(csv.DictReader(a.read_text().splitlines())) for a in p[5:9]]
    req(len(hist)==1969 and len(base)==379,'histórico')
    text='\n'.join(str(v) for rows in (hist,base,pilot,src) for row in rows for v in row.values() if v is not None)
    scope=m['scope'];req(scope['cutoff']=='2026-12-12' and scope['select']=='id,doi,title,publication_year,authorships' and scope['per_page']==100 and scope['physical_requests']==2 and scope['keyless'] is True and scope['credential_used'] is False and scope['additional_searches']==0,'alcance')
    req(len(m['receipts'])==2,'dos recibos')
    rows=[];cost=Decimal(0)
    for rec,(w,d,s,n) in zip(m['receipts'],SEEDS):
        req(rec['seed']==w and doi(rec['seed_doi'])==d and rec['seed_src']==s and rec['file']==f'raw/{w}-p001.json','identidad recibo')
        b=(pkg/rec['file']).read_bytes(); req(sha(b)==rec['file_sha256'] and len(b)==rec['file_bytes'],'raw físico')
        a=json.loads(b);privacy(a)
        req(a['seed_id']==w and doi(a['seed_doi'])==d and a['seed_src']==s and a['page']==1 and a['filter']==f'cites:{w},to_publication_date:2026-12-12' and a['select']==scope['select'] and a['per_page']==100,'alcance raw')
        req(a['http_status']==rec['http']==200 and a['terminal'] is rec['terminal'] is True and a['has_more'] is False and a['cursor_value_persisted'] is rec['cursor_value_persisted'] is False and a['keyless'] is True,'terminal')
        req(a['declared_total']==a['returned_rows']==rec['total']==rec['returned']==len(a['results'])==n,'total incluso cero')
        req(sha(canon({'meta':{'count':n},'results':a['results']}))==a['sanitized_page_sha256']==rec['sanitized_page_sha256'],'huella canónica')
        req(a['response_body_sha256']==rec['source_body_sha256'] and a['response_body_bytes']==rec['source_body_bytes'] and a['started_cdmx']==rec['started_cdmx'] and a['completed_cdmx']==rec['completed_cdmx'],'metadatos captura')
        req(a['budget_headers']==rec['budget_headers'] and a['budget_headers']['x-ratelimit-prepaid-remaining-usd']=='0','cuota gratuita')
        cost+=Decimal(a['budget_headers']['x-ratelimit-cost-usd'])
        x=[r for r in pilot if r['id']==w];y=[r for r in src if r['id']==s]
        req(len(x)==len(y)==1 and x[0]['etapa2']=='I' and y[0]['status']=='Incluida etapa 2' and doi(y[0]['doi'])==d,'I formal')
        if w=='W7152552949':req(y[0]['url']=='https://arxiv.org/abs/2604.07204v1' and 'v1 única' in y[0]['notes'],'edición documental v1; no índice por versión')
        for i,r in enumerate(a['results'],1):
            req(set(r)=={'citing_openalex_id','doi','title','publication_year','authors'},'metadatos públicos')
            cw=r['citing_openalex_id'];cd=doi(r['doi'])
            req(cw not in ws and cd not in ds and not any(c['w']==cw or doi(c['doi'])==cd for c in cross['rows']),'coincidencia R7')
            req(not re.search(r'(?<![A-Za-z0-9])'+re.escape(cw)+r'(?![0-9])',text,re.I) and not re.search(r'(?<![A-Za-z0-9])'+re.escape(cd)+r'(?![A-Za-z0-9_/.-])',text,re.I),'coincidencia histórica/vigente')
            rows.append([w,cw,cd,r['publication_year'],r['title'],1,i,'R8-two-new-own-20261224','P_PROVISIONAL',False,False])
    req(e['fields']==['seed','w','doi','year','title','page','ordinal','series','status','prior_R7_match','historical_exact_match'] and e['rows']==rows and len(rows)==1 and rows[0][1:3]==['W7213368648','10.3390/safety12050117'],'arista única')
    req(cost==Decimal('0.0002'),'coste')
    c=m['counts'];req(c=={'terminal_series':2,'physical_requests':2,'zero_terminal_series':1,'new_pairs':1,'new_distinct_W':1,'doi_exact':1,'doi_absent':0,'duplicate_pairs':0,'exact_prior_R7_match':0,'exact_historical_current_match':0,'provisional_P_new':1,'cost_usd_provider_reported':0.0002,'prepaid_remaining_usd':0,'keyless_budget_remaining_usd':0.0996,'global_pairs_before':1942,'global_pairs_after':1943,'global_W_before':1919,'global_W_after':1920},'conteos')
    cv=m['coverage'];req(cv['snapshot_284']=={'terminal_W':119,'unambiguous_edition':118,'denominator_I':120} and cv['post_285_before_receipts']=={'terminal_W':119,'unambiguous_edition':118,'denominator_I':122} and cv['after_receipts']=={'terminal_W':121,'unambiguous_edition_conservative':119,'edition_if_correspondence_accepted':120,'denominator_I':122} and len(cv['pending'])==3 and cv['historical_universe']==2346 and cv['historical_definitives']==555 and cv['historical_pending']==1791 and cv['total_definitives']==559 and cv['total_I']==122,'cobertura')
    return {'base':BASE,'anchors_verified':len(ANCHORS),'terminal_series':2,'zero_terminal_series':1,'pairs_new':1,'W_new':1,'P_provisional':1,'global_pairs':1943,'global_W':1920,'coverage':cv,'formal_selection_change':False,'limit':'Huella original y HTTP son observaciones de captura; no se reconsulta. Índice W no acredita precisión por versión arXiv.'}
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--package',type=pathlib.Path);p.add_argument('--self-test',action='store_true');a=p.parse_args();pkg=a.package or a.repo/ROOT
    m=json.loads((pkg/'manifiesto.json').read_text());e=json.loads((pkg/'aristas-nuevas.json').read_text());out=verify(a.repo,pkg,m,e)
    if a.self_test:
        tests=[('W',lambda m,e:e['rows'][0].__setitem__(1,'W999')),('DOI',lambda m,e:e['rows'][0].__setitem__(2,'10.0/falso')),('ordinal',lambda m,e:e['rows'][0].__setitem__(6,2)),('duplicado',lambda m,e:e['rows'].append(e['rows'][0])),('I',lambda m,e:e['rows'][0].__setitem__(8,'I')),('cero_terminal',lambda m,e:m['receipts'][1].update(total=1)),('terminal',lambda m,e:m['receipts'][1].update(terminal=False)),('hash',lambda m,e:m['receipts'][0].update(file_sha256='0'*64)),('edicion',lambda m,e:m['coverage']['after_receipts'].update(unambiguous_edition_conservative=120)),('denominador',lambda m,e:m['coverage'].update(historical_universe=2347)),('ancla',lambda m,e:m['anchors'][0].update(blob='0'*40)),('privado',lambda m,e:m.update(api_key='prohibido'))];done=[]
        for name,mut in tests:
            x,y=copy.deepcopy(m),copy.deepcopy(e);mut(x,y)
            try:verify(a.repo,pkg,x,y)
            except (ValueError,KeyError,IndexError):done.append(name)
            else:raise AssertionError('mutación aceptada '+name)
        out['negative_tests_rejected']=done
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
