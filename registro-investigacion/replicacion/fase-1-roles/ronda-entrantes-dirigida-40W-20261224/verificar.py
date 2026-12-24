#!/usr/bin/env python3
"""Verificador offline de la ronda de 40 W, sin red ni escritura."""
import argparse,hashlib,json,pathlib,re,collections,copy,csv,io
def req(x,msg):
    if not x:raise ValueError(msg)
def sha(x):return hashlib.sha256(x).hexdigest()
def blob(x):return hashlib.sha1(b'blob '+str(len(x)).encode()+b'\0'+x).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def doi(x):return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def w(x):return x.rsplit('/',1)[-1]
def path_ok(p):return not pathlib.PurePosixPath(p).is_absolute() and '..' not in pathlib.PurePosixPath(p).parts
def load(r,p):req(path_ok(p),'ruta relativa');return json.loads(r.joinpath(p).read_bytes())
def extract(g,j):
    if g=='G1':return {'meta':{'count':j['declared_total']},'results':j['results']}
    if g=='G3':return j['data']
    return j
def pairkey(p):return (p['g'],p['seed'],p['page'],p['ordinal'],p['w'],doi(p['doi']),p['title'],str(p['year']) if p['year'] is not None else '',p['sha'],p['raw'])
def valida_ecgi(ec,scope):
    z=ec['resolution']['sanitized'];s=scope['ecgi']
    req(ec['resolution']['doi_requested']==s['doi'] and ec['seed']['doi_edicion']==s['doi'] and ec['seed']['expected_year']==s['year'],'ECGI solicitud exacta')
    req(sha(canonical(z))==ec['resolution']['sha256_sanitized'],'ECGI huella')
    req(z['id']=='https://openalex.org/W4236438084' and z['title']==s['title'] and z['authors']==['Paul L. Davies'],'ECGI identidad')
    req(doi(z['doi'])=='10.1017/9781108554442.013' and z['publication_year']==2019 and z['type']=='book-chapter','Cambridge DOI/año/tipo')
    req(z['primary_location']['version']=='publishedVersion' and doi(z['primary_location']['landing_page_url'])==doi(z['doi']),'ubicación primaria')
    req(any(doi(l['landing_page_url'])==s['doi'] and l['version']=='submittedVersion' for l in z['locations']),'ECGI ubicación secundaria')
    req(ec['resolution']['http']==200 and ec['result']['citation_requests']==0 and ec['result']['own_receipts']==0 and ec['result']['identity']=='EDITION_MISMATCH','ECGI discordancia')
def proyeccion(g,x):
    if g=='G1':
        req(set(x)=={'citing_openalex_id','doi','title','publication_year','authors'} and all(isinstance(a,str) for a in x['authors']),'proyección G1')
    else:
        req(set(x)=={'id','doi','title','publication_year','authorships'},'proyección bibliográfica')
        for a in x['authorships']:
            if g in ('G2','G3'):
                req(set(a)<=({'author','author_position'} if g=='G2' else {'author'}) and set(a['author'])<={'id','display_name'},'proyección autor reducida')
            else:
                req(set(a)<={'acted_on_behalf_of','affiliations','author','author_position','contributor_roles','countries','institutions','is_corresponding','raw_affiliation_strings','raw_author_name','raw_orcid'},'authorships original')
def verify(r,m,globalx,repo):
    scope=load(r,'alcance-autorizado.json')
    req(sha(canonical(scope))=='8cb46e349bfca088db1d8e310dc2cdb77e088ff530a2e23b3936649091b80f92','alcance independiente congelado')
    req(m['groups']==scope['groups'] and m['authorization']==scope['authorization'] and m['frozen_main']==scope['base'],'cola autorizada no coincide')
    req(m['base_main']=='11cb3914a394ad66d6d3a86824cf91d189ee451a','base')
    req(m['authorization']=='Sentinel_ad9805322b2481918184b63b62d72046','autorización exacta')
    req(m['cutoff']=='2026-12-12' and m['select']=='id,doi,title,publication_year,authorships','protocolo')
    expected={(g['id'],p['wid']) for g in scope['groups'] for p in g['seeds']}
    req(len(expected)==40 and len(m['pages'])==40 and {(p['group'],p['seed']) for p in m['pages']}==expected,'40 semillas exactas')
    req(not {p['seed'] for p in m['pages']} & {'W4397028772','W7111828212','W7134024130','W7160988562'},'cuatro I nuevas no autorizadas aquí')
    req(m['physical_request_count']==43,'42? 40 + dos recapturas + una resolución')
    pairs=[];counts=collections.Counter();term=0;partial=[];zero=0;physical=1;ambiguous=[];terminal_ids=set()
    seed_info={x['wid']:x for g in scope['groups'] for x in g['seeds']}
    for p in m['pages']:
        g,seed=p['group'],p['seed'];path=p['path'];expected_path=f'raw/{g}/{seed}-p1.json'
        req(path==expected_path and p['page']==1,'ruta/ordinal de página')
        req(p['mode']==('page=1' if g=='G1' else 'cursor=*'),'modo real')
        b=r.joinpath(path).read_bytes();j=json.loads(b);z=extract(g,j)
        req(sha(b)==p['sha256_file'],'hash archivo saneado')
        if p.get('sha256_archived_file'):req(sha(b)==p['sha256_archived_file'],'hash archivado original')
        req(sha(canonical(z))==p['sha256_canonical'],'hash canónico')
        n=len(z['results']);req(n==p['rows'] and p['total']==z['meta']['count'] and p['http']==200,'HTTP/filas/total')
        req(n<=100 and n<=p['total'],'máximo página')
        req(p['terminal']==(not p['has_more'] and n==p['total']),'terminal no acreditada')
        term+=int(p['terminal']);zero+=int(p['terminal'] and not n);physical+=1
        if p['terminal']:terminal_ids.add(seed)
        sr=seed_info[seed]; discrep=bool(sr['doi_archived'] and sr['doi_edition'] and doi(sr['doi_archived'])!=doi(sr['doi_edition']))
        req(discrep==bool(p.get('edition_discrepancy')),'discrepancia edición declarada')
        if discrep:
            ed=p['edition_discrepancy'];req(seed=='W2056265290' and doi(ed['doi_archived'])==doi(sr['doi_archived'])=='10.3724/sp.j.1001.2009.00041' and doi(ed['doi_editorial'])==doi(sr['doi_edition'])=='10.3724/sp.j.1001.2009.03334','discrepancia exacta')
            if p['terminal']:ambiguous.append(seed)
        if not p['terminal']:partial.append((seed,n,p['total']))
        if p.get('recollection'):physical+=1
        if g=='G1':
            req(j['filter']==f'cites:{seed},to_publication_date:2026-12-12' and j['page']==1 and j['http_status']==200 and j['has_more']==p['has_more'],'envelope G1')
        if g=='G3':
            req(j['filter']==f'cites:{seed},to_publication_date:2026-12-12' and j['page']==1 and j['http']==200 and j['has_more']==p['has_more'],'envelope G3')
        for i,x in enumerate(z['results'],1):
            proyeccion(g,x)
            wid=w(x.get('id') or x.get('citing_openalex_id') or '')
            req(re.fullmatch(r'W[0-9]+',wid) is not None,'W citante')
            pairs.append((g,seed,1,i,wid,doi(x.get('doi')),x.get('title'),str(x['publication_year']) if x.get('publication_year') is not None else '',p['sha256_canonical'],path))
        counts[g]+=n
    req(physical==43 and counts=={'G1':136,'G2':15,'G3':232,'G4':117,'G5':60},'conteo físico/grupos')
    req(term==39 and partial==[('W2514588022',100,1440)],'parcial no terminal')
    req(zero==7 and ambiguous==['W2056265290'],'ceros reales/edición ambigua')
    pairrows=[];candidates=[]
    for a in globalx['artifacts']:
        b=r.joinpath(a['path']).read_bytes();req(sha(b)==a['sha256_file'],'huella tabla')
        rr=json.loads(b);req(len(rr)==a['rows'],'filas tabla')
        (pairrows if '/pares-' in a['path'] else candidates).extend(rr)
    req(collections.Counter(map(pairkey,pairrows))==collections.Counter(pairs),'560 pares verificables contra raw')
    req(len(pairs)==len({(p[1],p[4]) for p in pairs})==560,'pares únicos')
    by=collections.defaultdict(list)
    for p in pairs:by[p[4]].append(p)
    req(len(by)==538 and len(candidates)==538 and len({x['w'] for x in candidates})==538,'dedup W')
    known=0
    for c in candidates:
        origins=sorted((o['g'],o['seed'],o['page'],o['ordinal'],o['raw'],o['sha']) for o in c['origins'])
        expected=sorted((p[0],p[1],p[2],p[3],p[9],p[8]) for p in by[c['w']])
        req(origins==expected,'procedencia candidata')
        req(all(doi(c['doi'])==p[5] and c['title']==p[6] and (str(c['year']) if c['year'] is not None else '')==p[7] for p in by[c['w']]),'DOI/título/año candidato')
        req(not c['doiCollision'] and not c['wVariant'],'colisión declarada')
        req(c['known']==bool(c['hits'] or c['history']),'clasificación de cruce archivado')
        for h in c['hits']+c['history']:
            req(c['w']==h.get('w') or (doi(c['doi']) and doi(c['doi'])==doi(h.get('doi'))),'evidencia identidad, no título')
        known+=int(c['known'])
    req(known==39 and len({doi(c['doi']) for c in candidates if doi(c['doi'])})==470 and sum(not c['doi'] for c in candidates)==68,'cruce y DOI')
    req(sum(c['title'] is None for c in candidates)==1,'título nulo conservado')
    ec=load(r,m['ecgi']['path']);z=ec['resolution']['sanitized']
    valida_ecgi(ec,scope)
    req(repo is not None,'checkout/base de contraste requerido')
    req(blob(repo.joinpath('registro-investigacion/piloto.csv').read_bytes())==m['base_pilot_blob'] and blob(repo.joinpath('02-bibliografia/fuentes.csv').read_bytes())==m['base_sources_blob'],'piloto/fuentes base intactos')
    pilot=list(csv.DictReader(io.StringIO(repo.joinpath('registro-investigacion/piloto.csv').read_text(),newline='')))
    inc={x['id'] for x in pilot if x['etapa2']=='I'}
    hist={x['wid'] for x in scope['existing_receipts'] if x['wid'] not in scope['excluded_from_I']}
    hk={x['pilot_key'] for x in scope['existing_receipts'] if x['wid'] not in scope['excluded_from_I']}
    req(len(hist)==len(hk)==73 and hk<=inc and not hist&terminal_ids and terminal_ids<=inc,'histórico y altas')
    req(len(inc)==118 and set(scope['newer_not_queried'])<=inc,'118 I')
    own=len(hist)+len(terminal_ids); exact=own-len(ambiguous)
    definite=sum((x['etapa2'] or x['etapa1']) in {'I','E1','E2','D'} for x in pilot)
    req(definite==555 and len(pilot)==568,'conteos base')
    return {'first_pages':len(m['pages']),'physical_requests':physical,'terminal':term,'partial':partial,'zero_real':zero,'pairs':len(pairs),'unique_W':len(by),'doi_present':470,'doi_absent':68,'known_exact':known,'provisional_no_exact_match':len(by)-known,'historical_own':len(hist),'new_terminal_own_W':len(terminal_ids),'own_W_total':own,'own_exact_edition_unambiguous':exact,'missing_own_W':len(inc)-own,'missing_or_ambiguous_edition':len(inc)-exact,'four_later_I_not_queried':len(scope['newer_not_queried']),'included_unchanged':len(inc),'definitive_unchanged':definite,'pending_unchanged':2346-definite}

def main():
    p=argparse.ArgumentParser();p.add_argument('--expediente',required=True,type=pathlib.Path);p.add_argument('--repo',required=True,type=pathlib.Path);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    r=a.expediente;m=load(r,'manifiesto.json');g=load(r,'cruce-global.json')
    out=verify(r,m,g,a.repo)
    if a.self_test:
        negatives=[]
        for name,mut in [('parcial_terminal',lambda x:x['pages'][18].update(terminal=True)),('hash_raw',lambda x:x['pages'][0].update(sha256_canonical='0'*64)),('modo_real',lambda x:x['pages'][0].update(mode='cursor=*')),('semilla_fuera_scope',lambda x:x['pages'][0].update(seed='W4397028772')),('llamada_fisica',lambda x:x.update(physical_request_count=42)),('cola_mutada_coherente',lambda x:(x['groups'][0]['seeds'][0].update(wid='W000001'),x['pages'][0].update(seed='W000001',path='raw/G1/W000001-p1.json'))),('omitir_discrepancia',lambda x:next(p for p in x['pages'] if p['seed']=='W2056265290').pop('edition_discrepancy')),('cero_inventado',lambda x:x['pages'][1].update(rows=0,total=0))]:
            bad=copy.deepcopy(m);mut(bad)
            try:verify(r,bad,g,a.repo)
            except (ValueError,KeyError):negatives.append(name)
            else:raise AssertionError(name)
        scope=load(r,'alcance-autorizado.json');ec=load(r,'resolucion-ECGI.json')
        bad=copy.deepcopy(ec);bad['resolution']['sanitized']['doi']=scope['ecgi']['doi'];bad['resolution']['sha256_sanitized']=sha(canonical(bad['resolution']['sanitized']))
        try:valida_ecgi(bad,scope)
        except ValueError:negatives.append('ECGI_DOI_equivocado')
        else:raise AssertionError('ECGI')
        try:proyeccion('G1',{'authors':[],'citing_openalex_id':'W1','doi':None,'title':None,'publication_year':2020,'email':'sintético'})
        except ValueError:negatives.append('proyeccion_exceso')
        else:raise AssertionError('proyección')
        out['negatives']=negatives
    print(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
