#!/usr/bin/env python3
"""Reproduce los recibos exactos de dos series propias y el cruce de identidades, sin red."""
import argparse, csv, hashlib, json, re, pathlib, copy
from decimal import Decimal
from datetime import datetime
BASE='45848885118c9fdc60ef25aca403d022a635e02e'
ANCHORS=[["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/aristas-global-R7.json","4c1a1e769d9856ed825ecf574550634abdcdf4dd"],["registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224/cruce-candidatos-R7.json","4707c32197148985a9252ef395f3ecd983a84eb9"],["registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv","f281d75879a8c94e7334468c3f952f7e4f6a0953"],["registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/piloto-base-379-snapshot.csv","4b1f4e06e9bf4c76b010d68db78035dd2f310d50"],["registro-investigacion/piloto.csv","bbf050474ea2fa0aa7abb9629c36f5fab110a193"],["02-bibliografia/fuentes.csv","a8d7d232e373b12fb55703135096e7df351c3971"]]
PTH='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-dos-I-20261224'
SEEDS=[('W4415532933','10.1093/polsoc/puaf032','SRC-0227',2),('W3154360074','10.3390/su13084363','SRC-0228',20)]
FIELDS=['seed','w','doi','year','title','page','ordinal','series','status','prior_R7_match','historical_exact_match']
EXPECTED_W=["W4415533913","W7225742120","W4379473626","W4407900090","W7161739266","W7167574803","W4413900575","W4399672262","W7117678144","W4407374027","W4395001137","W4413418454","W3217457980","W3201632605","W4409737924","W4411302713","W7118725981","W7158984450","W7203456346","W7211920420","W7239975200","W7241748923"]
EXPECTED_DOI=["10.1093/polsoc/puaf035","10.55845/stpq9549","10.3389/fpos.2023.1190610","10.1007/978-3-031-71807-6_8","10.1108/jpbafm-10-2024-0213","10.3390/foods15132408","10.1016/j.pubrev.2025.102623","10.1016/j.jclepro.2024.142907","10.3390/urbansci10010015","10.54660/ijsser.2024.3.1.110-125","10.3390/socsci13040225","10.1201/9781003479666","10.1556/204.2021.00021","10.1007/978-3-030-87010-2_20","10.36517/contextus.2025.94475","10.5463/thesis.1213","10.55677/ijhrsss/02-2026-vol03i01","10.15126/thesis.902061","10.3390/books978-3-7258-4401-2-10","10.1016/j.actpsy.2026.107775",None,None]
COVERAGE={'historical_279_snapshot':{'terminal_W':117,'unambiguous_edition':116,'denominator_I':118},'current_post_282_before':{'terminal_W':117,'unambiguous_edition':116,'denominator_I':120},'after_new_verified_own':{'terminal_W':119,'unambiguous_edition':118,'denominator_I':120}}
def req(c, msg):
    if not c: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def gitblob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def norm(d):return (d or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/').removeprefix('doi:') or None
def clean(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k.lower() not in {'abstract','abstract_inverted_index','next_cursor','cursor','api_key','authorization','access_token','credential','email','phone','affiliations','institutions','raw_private_path'},'forbidden payload field')
            clean(v)
    elif isinstance(x,list):
        for v in x:clean(v)
    elif isinstance(x,str):
        req(not re.search(r'/workspace/|/agent_notes/|api_key=|Bearer\s+\S+|https?://[^ ]*token=',x,re.I),'private path or credential')
def read_csv(p):return list(csv.DictReader(p.read_text(encoding='utf-8').splitlines()))
def verify(repo,pkg,m,e,raw_overrides=None):
    clean(m);clean(e)
    req(m['schema']=='partyrole-R7-own-receipts-two-I-public-v1' and m['base']==BASE,'schema/base')
    req([[a['path'],a['blob']] for a in m['anchors']]==ANCHORS,'anchor declaration')
    for name,b in ANCHORS:req(gitblob((repo/name).read_bytes())==b,'anchor bytes '+name)
    g=json.loads((repo/ANCHORS[0][0]).read_text());c=json.loads((repo/ANCHORS[1][0]).read_text())
    req(g['fields']==['seed','w','doi_normalized','page','ordinal','series'],'prior edge schema')
    req(len(g['rows'])==1920 and len(c['rows'])==1897,'prior R7 counts')
    gw={r[1] for r in g['rows']}; gd={norm(r[2]) for r in g['rows'] if r[2]}
    cw={r['w'] for r in c['rows']}; cd={norm(r['doi']) for r in c['rows'] if r['doi']}
    req(len(gw)==1897 and gw==cw and not ({s[0] for s in SEEDS}&{r[0] for r in g['rows']}),'own-series prior absence and W tally')
    hist,base,pilot,sources=[read_csv(repo/x[0]) for x in ANCHORS[2:]]
    req(len(hist)==1969 and len(base)==379,'historical anchors')
    # Identificadores OpenAlex exactos en campos de identidad o notas; límites del token DOI,
    # no subcadenas ni afirmación de similitud de títulos.
    datasets={name:'\n'.join(str(v) for row in data for v in row.values() if v is not None) for name,data in [('historical1969',hist),('historical379',base),('current_pilot',pilot),('current_sources',sources)]}
    identity_sets={name:(set(re.findall(r'(?<![A-Za-z0-9])W\d+(?![0-9])',data,re.I)),{x.lower().rstrip('.') for x in re.findall(r'(?<![A-Za-z0-9])10\.\d{4,9}/[^\s"<>;,|]+',data,re.I)}) for name,data in datasets.items()}
    def match(data,w,d):
        ids,dois=identity_sets[data]
        if w in {x.upper() for x in ids}:return True
        # Búsqueda rápida de identificadores y respaldo de límites para DOI presentes en notas.
        return bool(d and (d in dois or re.search(r'(?<![A-Za-z0-9])'+re.escape(d)+r'(?![A-Za-z0-9_/.-])',datasets[data],re.I)))
    scope=m['scope'];req(scope['cutoff']=='2026-12-12' and scope['select']=='id,doi,title,publication_year,authorships' and scope['physical_requests']==2 and scope['keyless'] is True and scope['credential_used'] is False and scope['new_searches']==0 and scope['per_page']==100,'scope')
    req([(x['w'],x['doi'],x['src']) for x in scope['seed_identities']]==[s[:3] for s in SEEDS],'exact seeds')
    req(len(m['receipts'])==2 and e['fields']==FIELDS,'receipt/edge schema')
    rows=[];spent=Decimal(0)
    for rec,(seed,d,src,n) in zip(m['receipts'],SEEDS):
        path=f'raw/{seed}-p001.json'
        req(rec['file']==path and rec['seed']==seed and rec['seed_doi']==d,'receipt identity')
        b=(raw_overrides or {}).get(path)
        if b is None:b=(pkg/path).read_bytes()
        req(len(b)==rec['file_bytes'] and sha(b)==rec['file_sha256'],'raw bytes')
        a=json.loads(b);clean(a)
        req(a['seed_id']==seed and a['seed_doi']==d and a['seed_src']==src,'raw identity')
        req(a['page']==1 and a['filter']==f'cites:{seed},to_publication_date:2026-12-12' and a['select']==scope['select'] and a['per_page']==100,'raw scope')
        req(a['http_status']==rec['http']==200 and a['terminal'] is rec['terminal'] is True and a['has_more'] is False and a['status']=='TERMINAL' and a['cursor_value_persisted'] is rec['cursor_value_persisted'] is False and a['keyless'] is True,'terminal HTTP')
        req(a['declared_total']==a['returned_rows']==rec['total']==rec['returned']==len(a['results'])==n,'page count')
        req(a['response_body_sha256']==rec['source_body_sha256'] and a['response_body_bytes']==rec['source_body_bytes'] and len(a['response_body_sha256'])==64,'captured body metadata')
        req(a['started_cdmx']==rec['started_cdmx'] and a['completed_cdmx']==rec['completed_cdmx'] and datetime.fromisoformat(a['started_cdmx'])<datetime.fromisoformat(a['completed_cdmx']),'timestamps')
        req(a['budget_headers']==rec['budget_headers'] and a['budget_headers']['x-ratelimit-prepaid-remaining-usd']=='0','free budget')
        spent+=Decimal(a['budget_headers']['x-ratelimit-cost-usd'])
        req(sha(canon({'meta':{'count':n},'results':a['results']}))==a['sanitized_page_sha256']==rec['sanitized_page_sha256'],'canonical sanitized bytes')
        ip=[r for r in pilot if r['id']==seed]; fs=[r for r in sources if r['id']==src]
        req(len(ip)==1 and ip[0]['etapa2']=='I' and len(fs)==1 and norm(fs[0]['doi'])==d and 'Incluida etapa 2'==fs[0]['status'],'formal I seed')
        for k,item in enumerate(a['results'],1):
            req(set(item)=={'citing_openalex_id','doi','title','publication_year','authors'},'public metadata only')
            w=item['citing_openalex_id']; doi=norm(item['doi'])
            req(re.fullmatch(r'W\d+',w) and (doi is None or doi.startswith('10.')) and isinstance(item['authors'],list) and all(isinstance(s,str) for s in item['authors']),'raw bibliographic identity')
            req(w not in gw and w not in cw and (doi is None or doi not in gd|cd),'prior R7 exact match')
            req(not any(match(ds,w,doi) for ds in datasets),'historical/current exact match')
            rows.append([seed,w,doi,item['publication_year'],item['title'],1,k,'R7-two-new-own-20261224','P_PROVISIONAL',False,False])
    req(e['rows']==rows and [r[1] for r in rows]==EXPECTED_W and [r[2] for r in rows]==EXPECTED_DOI,'exact ordered edge projection')
    req(len(rows)==len({(r[0],r[1]) for r in rows})==len({r[1] for r in rows})==22,'distinct pairs/W')
    req(len({r[2] for r in rows if r[2]})==20 and sum(r[2] is None for r in rows)==2,'missing DOI')
    req(spent==Decimal('0.0002'),'reported free budget cost')
    req(all(m['coverage'][k]==v for k,v in COVERAGE.items()) and len(m['coverage']['pending'])==2 and m['coverage']['historical_universe']==2346 and m['coverage']['historical_pending']==1791 and m['coverage']['historical_decisions']==555 and m['coverage']['total_definitives']==557 and m['coverage']['total_I']==120,'coverage and freeze')
    ct=m['counts']
    for k,v in {'terminal_series':2,'physical_requests':2,'new_pairs':22,'new_distinct_W_against_prior_R7':22,'doi_exact':20,'doi_absent':2,'duplicate_pairs':0,'exact_prior_R7_match_W_or_DOI':0,'exact_historical_current_match_W_or_DOI':0,'provisional_P_new':22,'global_pairs_before':1920,'global_pairs_after_reconciled':1942,'global_W_before':1897,'global_W_after_reconciled':1919,'cost_usd_provider_reported':0.0002,'prepaid_remaining_usd':0,'keyless_budget_remaining_usd':0.0998}.items():req(ct[k]==v,'count '+k)
    return {'base':BASE,'anchors_verified':len(ANCHORS),'own_series_terminal':2,'pairs_new':22,'W_distinct_new':22,'doi_present':20,'doi_absent':2,'exact_matches_R7_or_historical_current':0,'provisional_P':22,'total_pairs_reconciled':1942,'total_W_reconciled':1919,'coverage':COVERAGE,'provider_cost_free_usd':'0.0002','historical_denominator_unchanged':2346,'formal_selection_change':False,'limit':'HTTP y huella de respuesta original son metadatos observados en la captura, no obtenidos de nuevo independientemente; no se afirma novedad ni elegibilidad'}
def selftest(repo,pkg,m,e):
    tests=[('wrong_W',lambda a,b:b['rows'][0].__setitem__(1,'W999')),('wrong_DOI',lambda a,b:b['rows'][0].__setitem__(2,'10.0/fake')),('invented_DOI',lambda a,b:b['rows'][-1].__setitem__(2,'10.0/fake')),('reordered',lambda a,b:b['rows'].reverse()),('duplicate',lambda a,b:b['rows'].append(b['rows'][0])),('formal_I',lambda a,b:b['rows'][0].__setitem__(8,'I')),('coverage',lambda a,b:a['coverage']['after_new_verified_own'].update(denominator_I=122)),('historical_denominator',lambda a,b:a['coverage'].update(historical_universe=2368)),('raw_hash',lambda a,b:a['receipts'][0].update(file_sha256='0'*64)),('terminal',lambda a,b:a['receipts'][0].update(terminal=False)),('wrong_anchor',lambda a,b:a['anchors'][0].update(blob='0'*40)),('credential',lambda a,b:a.update(api_key='forbidden'))]
    done=[]
    for label,mut in tests:
        a,b=copy.deepcopy(m),copy.deepcopy(e);mut(a,b)
        try:verify(repo,pkg,a,b)
        except (ValueError,KeyError,IndexError):done.append(label)
        else:raise AssertionError('negative accepted '+label)
    # La comprobación de bytes auténticos falla si se altera incluso un metadato, incluida la marca terminal.
    path=m['receipts'][0]['file'];raw=(pkg/path).read_bytes().replace(b'"terminal": true',b'"terminal":false')
    try:verify(repo,pkg,m,e,{path:raw})
    except ValueError:done.append('raw_bytes_tampered')
    else:raise AssertionError('raw tamper accepted')
    return done
def main():
    p=argparse.ArgumentParser(); p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--package',type=pathlib.Path);p.add_argument('--self-test',action='store_true'); a=p.parse_args()
    pkg=a.package or a.repo/PTH;m=json.loads((pkg/'manifiesto.json').read_text());e=json.loads((pkg/'aristas-nuevas.json').read_text());out=verify(a.repo,pkg,m,e)
    if a.self_test:out['negative_tests_rejected']=selftest(a.repo,pkg,m,e)
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__':main()

