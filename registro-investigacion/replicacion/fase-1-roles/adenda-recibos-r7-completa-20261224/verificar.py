#!/usr/bin/env python3
"""Verificación offline de adenda R7; biblioteca estándar, no escritura/red."""
import argparse,collections,copy,hashlib,json,pathlib,re
SEEDS={'W2514588022':1440,'W4397028772':6,'W7111828212':1,'W7134024130':3,'W7160988562':10}
PRIOR='registro-investigacion/replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224'
PREV_SHA='bae65e8e11b0655c4417d34d5f0fc8e3503d20a42f7950766e7b25eda824c804'
PILOT='0fda838ace9a4b303c3047d87e380a99fb1c89c7'
SOURCES='c6ee304a60e97d2ca829b0fd3cdb5785dfa07af2'
FIELDS=['seed','w','doi_normalized','page','ordinal','series']
def req(ok,msg):
    if not ok:raise ValueError(msg)
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def doi(s):return (s or '').lower().strip().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def load(p):return json.loads(p.read_bytes())
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k.lower() not in {'api_key','authorization_header','credential','access_token','next_cursor','cursor','raw_affiliation_strings','affiliations','institutions','orcid','email','phone'},'campo privado no permitido')
            if k=='cursor_value_persisted':req(v is False,'cursor persistido')
            privacy(v)
    elif isinstance(x,list):
        for i in x:privacy(i)
    elif isinstance(x,str):
        req('/workspace/' not in x and 'api_key=' not in x.lower() and not re.search(r'Bearer\s+\S+',x,re.I),'ruta/credencial no permitida')
def read_prior(repo):
    prior=[]
    for i in range(1,8):
        rows=load(repo/PRIOR/'tablas'/f'pares-parte{i}.json')
        prior.extend([[q['seed'],q['w'],doi(q['doi']),q['page'],q['ordinal'],q['g']] for q in rows])
    return prior
def base_check(pilot,sources):
    req(blob(pilot)==PILOT and blob(sources)==SOURCES,'piloto/fuentes no idénticos a base')
def verify(root,m,prior,delta_doc,global_doc):
    privacy(m);privacy(delta_doc);privacy(global_doc)
    req(m['authorization']=='Sentinel_a425d797850c8191b8ea2660f0f68370' and m['cutoff']=='2026-12-12','alcance/corte')
    req(m['base_pilot_blob']==PILOT and m['base_sources_blob']==SOURCES,'huellas base')
    req(m['physical_requests']==19 and m['cost_usd']==0.0019 and m['no_selection_change'] is True,'presupuesto/alcance')
    req(m['prior_snapshot']=={'total':1440,'rows':100,'canonical_sha256':PREV_SHA,'page_status':'partial at #277'},'snapshot previo')
    req(m['first_page_comparison']['canonical_hash_equal'] and m['first_page_comparison']['ordered_id_doi_equal'] and m['first_page_comparison']['new_total']==1440,'primera página')
    req(len(prior)==560 and len({tuple(x[:2]) for x in prior})==560,'previas únicas')
    req(len(m['pages'])==19,'páginas')
    pg=collections.defaultdict(list);new=[]
    for e in m['pages']:
        seed=e['seed'];p=e['page'];req(seed in SEEDS,'semilla no autorizada')
        req(e['filter']==f'cites:{seed},to_publication_date:2026-12-12' and e['select']==m['select']=='id,doi,title,publication_year,authorships','filtro/select')
        req(e['path']==f'raw/{seed}-p{p:03d}.json','ruta')
        req(e['mode']==('cursor=*' if p==1 else 'cursor=opaque_preceding_response_in_memory'),'cursor/continuidad')
        req(e['continuity_verified_in_memory']==(p>1),'continuidad')
        b=(root/e['path']).read_bytes();req(sha(b)==e['sha256_file'],'SHA archivo')
        j=json.loads(b);privacy(j)
        if e['schema']=='projected':
            req(seed=='W2514588022' and set(j)=={'meta','results'},'esquema serie completa')
            q=j;series='R7-completion'
            for x in q['results']:
                req(set(x)=={'id','doi','title','publication_year','authorships'},'campos resultado')
                for a in x['authorships']:req(set(a)=={'author'} and set(a['author'])=={'id','display_name'},'autoría mínima')
        elif e['schema']=='envelope':
            req(seed!='W2514588022' and j['seed_id']==seed and j['page']==p and j['filter']==e['filter'] and j['select']==e['select'] and j['http_status']==200 and j['has_more']==e['has_more'] and j['cursor_value_persisted'] is False,'envelope')
            q={'meta':{'count':j['declared_total']},'results':j['results']};series='R7-four-own'
            for x in q['results']:req(set(x)=={'citing_openalex_id','doi','title','publication_year','authors'},'campos 4 nuevas')
        else:raise ValueError('esquema')
        req(sha(canonical(q))==e['sha256_canonical'],'SHA canónico')
        n=len(q['results']);req(e['http']==200 and n==e['rows'] and q['meta']['count']==e['total']==SEEDS[seed] and 0<n<=100,'HTTP/total/filas')
        if seed=='W2514588022' and p==1:req(e['sha256_canonical']==PREV_SHA,'hash parcial previa')
        pg[seed].append((p,n,e['has_more'],e['terminal']))
        for i,x in enumerate(q['results'],1):
            w=(x.get('id') or x.get('citing_openalex_id') or '').rsplit('/',1)[-1]
            req(re.fullmatch(r'W[0-9]+',w) is not None,'ID citante')
            new.append([seed,w,doi(x['doi']),p,i,series])
    req(set(pg)==set(SEEDS),'cinco semillas')
    for seed,e in pg.items():
        e.sort()
        req(len(e)==(15 if seed=='W2514588022' else 1),'páginas por semilla')
        req([x[0] for x in e]==list(range(1,len(e)+1)) and sum(x[1] for x in e)==SEEDS[seed],'secuencia/total')
        req(all(x[2] and not x[3] for x in e[:-1]) and not e[-1][2] and e[-1][3],'terminal')
    req(len(new)==1460 and len({tuple(x[:2]) for x in new})==1460,'pares capturados')
    prev_first=[x[:5] for x in prior if x[0]=='W2514588022']
    first=[x[:5] for x in new if x[0]=='W2514588022' and x[3]==1]
    req(first==prev_first and len(first)==100,'100 previas orden/DOI')
    oldset={tuple(x[:2]) for x in prior};delta=[x for x in new if tuple(x[:2]) not in oldset]
    req(len(delta)==1360 and len(new)-len(delta)==100,'delta sin duplicar primera página')
    req(delta_doc=={'fields':FIELDS,'rows':delta} and global_doc=={'fields':FIELDS,'rows':prior+delta},'aristas delta/global')
    whole=prior+delta;req(len(whole)==len({tuple(x[:2]) for x in whole})==1920,'pares globales R7')
    ws={x[1] for x in whole};byw=collections.defaultdict(set);bydoi=collections.defaultdict(set)
    for x in whole:
        if x[2]:byw[x[1]].add(x[2]);bydoi[x[2]].add(x[1])
    req(len(ws)==1897 and len(bydoi)==1685 and len(ws-set(byw))==212 and all(len(v)==1 for v in byw.values()) and all(len(v)==1 for v in bydoi.values()),'W/DOI exactos; no alias por título')
    req(m['coverage']=={'included':118,'historical_own':73,'previous_terminal_W':39,'new_terminal_W':5,'terminal_W':117,'unambiguous_edition':116,'missing_terminal_W':['ECGI exact edition'],'ambiguous_edition':['W2056265290']},'cobertura')
    return {'physical_requests':19,'captured_pairs':1460,'delta_pairs':1360,'global_R7_pairs':1920,'global_R7_W':len(ws),'global_R7_doi':len(bydoi),'global_R7_no_doi':len(ws-set(byw)),'terminal_W':117,'unambiguous_editions':116,'historical_dedup':'separate archival reconciliation; not eligibility'}
def read_prior_candidates(repo):
    refs=[]
    for i in range(1,9):
        for j,c in enumerate(load(repo/PRIOR/'tablas'/f'candidatos-parte{i}.json'),1):
            refs.append((c['w'],doi(c['doi']),c['known'],i,j))
    return refs
def verify_cross(root,m,delta,whole,prior_refs):
    cross=load(root/'cruce-candidatos-R7.json');privacy(cross)
    req(cross['source_archival_differential_manifest_sha256']==m['historical_dedup']['independent_manifest_sha256']=='e1e2a6a6e1d101dd5946f86313d0883d086d8faa75b37ebf0290afc7ad9a6c65','anclaje cruce independiente')
    prev={w:(d,k,part,i) for w,d,k,part,i in prior_refs}
    req(len(prev)==538 and sum(x[1] for x in prev.values())==39,'candidatos previos')
    by=collections.defaultdict(list);allw={x[1]:x[2] for x in whole['rows']}
    for seed,w,d,p,i,_ in delta['rows']:by[w].append((seed,p,i))
    rows=cross['rows'];req(len(rows)==len({x['w'] for x in rows})==1897 and {x['w'] for x in rows}==set(allw),'universo cruce')
    known=0;added=0
    for c in rows:
        w=c['w'];req(c['doi']==allw[w],'DOI cruce')
        req(sorted((o['seed'],o['page'],o['ordinal']) for o in c['delta_origins'])==sorted(by[w]),'orígenes delta')
        if w in prev:
            d,k,part,i=prev[w];req(c['prior_candidate_ref']=={'part':part,'ordinal':i} and c['known_exact']==k and c['doi']==d,'cruce previo')
        else:
            req(c['prior_candidate_ref'] is None and c['known_exact'] is False,'novedad provisional no exacta');added+=1
        known+=int(c['known_exact'])
    req(known==39 and added==1359 and len(rows)-known==1858,'saldo cruce')
    req(m['historical_dedup']['known_exact_W']==39 and m['historical_dedup']['provisional_no_exact_match_W']==1858 and m['historical_dedup']['global_novelty_not_asserted'] is True,'saldo manifest')
    return {'known_exact_W':known,'provisional_no_exact_match_W':len(rows)-known,'new_to_R7_W':added}

def negatives(root,m,prior,delta,whole):
    tests=[('cutoff',lambda a,b,c:a.update(cutoff='2026-12-13')),('wrong_seed',lambda a,b,c:a['pages'][0].update(seed='W999')),('terminal',lambda a,b,c:a['pages'][-1].update(terminal=False)),('total',lambda a,b,c:a['pages'][1].update(total=1441)),('duplicate_first100',lambda a,b,c:b['rows'].append(prior[0])),('privacy',lambda a,b,c:a.update(next_cursor='forbidden')),('hash',lambda a,b,c:a['pages'][0].update(sha256_canonical='0'*64))]
    for name,mut in tests:
        a,b,c=copy.deepcopy((m,delta,whole));mut(a,b,c)
        try:verify(root,a,prior,b,c)
        except (ValueError,KeyError):pass
        else:raise AssertionError(name)
    try:base_check(b'changed',b'changed')
    except ValueError:pass
    else:raise AssertionError('base mutation')
    return [t[0] for t in tests]+['base_mutation']
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--expediente',type=pathlib.Path,required=True);ap.add_argument('--repo',type=pathlib.Path,required=True);ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    root=a.expediente;repo=a.repo
    base_check((repo/'registro-investigacion/piloto.csv').read_bytes(),(repo/'02-bibliografia/fuentes.csv').read_bytes())
    prior=read_prior(repo);m=load(root/'manifiesto.json');delta=load(root/'aristas-delta.json');whole=load(root/'aristas-global-R7.json')
    for name,h in m['artifacts'].items():req(sha((root/name).read_bytes())==h,'SHA tabla')
    out=verify(root,m,prior,delta,whole)
    out.update(verify_cross(root,m,delta,whole,read_prior_candidates(repo)))
    if a.self_test:out['negative_tests']=negatives(root,m,prior,delta,whole)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
