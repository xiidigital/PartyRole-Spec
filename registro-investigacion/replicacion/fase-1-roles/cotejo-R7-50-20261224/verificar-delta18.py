#!/usr/bin/env python3
"""Verifica 18 cotejos R7 delta contra los artefactos públicos de #279, sin red."""
import argparse, collections, copy, hashlib, json, pathlib, re
ROOT = 'registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224'
BASE = 'f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b'
PILOT = '7f0f78a838926bec3b2faf55d3f7967f57e8eadf'
SOURCES = '3bbcd85ed3b2a97e29a144be2f26ec41a5418466'
EDGES = 'edbe03cac8070ec301db1b46fc36409c765333d8'
CROSS = '4707c32197148985a9252ef395f3ecd983a84eb9'
MANIFEST = '75498be4552b6a6e02ffa3a0eda1240365014413'
WS = ('W4309402490','W4399833154','W4309582251','W4251428292','W2984378917',
      'W3003297155','W4385389275','W4214904612','W4399832682','W4405605259',
      'W4413303295','W4399825693','W7138942915','W7167026317','W7223913198',
      'W4406947263','W3036931324','W4402233520')
EXPECTED = {'rows':18,'origins':18,'raw_pages':10,'singleton_http200':18,
            'identity_exact':18,'abstract_present_contiguous':18,'doi':17,'without_doi':1,
            'primary_route_attempts':6,'editorial_text_accessed':2,'other_primary_fiche_attempts':4,
            'closed_text':0,'formal_P':18,'formal_I':0,'formal_E1':0}
ROUTE_STATES = {'NO_RUTA_INTENTADA':12,'HTML_EDITORIAL_NC_ND_P':1,'FICHA_REPO_AAM':1,
                'FICHA_TIMEOUT':1,'FICHA_VERSION_NO_ACREDITADA':1,'PDF_LECTURA_NO_CUSTODIA':1,
                'FICHA_HTTP202_VACIA':1}
def req(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def canonical(x): return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def doi(x): return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def read(repo,path): return (repo/path).read_bytes()
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k.casefold() not in {'private_file','private_path','raw_sha256','api_key','authorization','authorization_header','credential','access_token','token','next_cursor','cursor','email','phone','abstract','abstract_inverted_index'},'campo privado o protegido')
            privacy(v)
    elif isinstance(x,list):
        for y in x: privacy(y)
    elif isinstance(x,str):
        req(not re.search(r'/work' r'space/|/agent_' r'notes/|/t' r'mp/|api_' r'key=|Bearer\s+\S+',x,re.I),'ruta privada o secreto')
def verify(repo,matrix):
    privacy(matrix)
    req(matrix['schema']=='partyrole-R7-delta18-cotejo-publico-v1','schema')
    req(matrix['base']==BASE and matrix['r7_source']==ROOT,'ancla de preparación')
    req(matrix['public_anchors']=={'manifest_blob':MANIFEST,'edges_blob':EDGES,'cross_blob':CROSS,
                                   'pilot_blob':PILOT,'sources_blob':SOURCES},'ancla de manifiesto')
    for p,b in [('registro-investigacion/piloto.csv',PILOT),('02-bibliografia/fuentes.csv',SOURCES),
                (ROOT+'/manifiesto.json',MANIFEST),(ROOT+'/aristas-delta.json',EDGES),(ROOT+'/cruce-candidatos-R7.json',CROSS)]:
        req(blob(read(repo,p))==b,'blob de base público '+p)
    mani=json.loads(read(repo,ROOT+'/manifiesto.json'))
    delta=json.loads(read(repo,ROOT+'/aristas-delta.json'))
    cross=json.loads(read(repo,ROOT+'/cruce-candidatos-R7.json'))
    req(sha(read(repo,ROOT+'/aristas-delta.json'))==mani['artifacts']['aristas-delta.json'],'SHA de aristas')
    req(sha(read(repo,ROOT+'/cruce-candidatos-R7.json'))==mani['artifacts']['cruce-candidatos-R7.json'],'SHA de cruce')
    req(delta['fields']==['seed','w','doi_normalized','page','ordinal','series'],'esquema de arista')
    req(len(delta['rows'])==1360 and len(cross['rows'])==1897,'tablas históricas R7')
    rows=matrix['rows']; req(len(rows)==18 and tuple(r['w'] for r in rows)==WS,'alcance/orden')
    req(tuple(r['position'] for r in rows)==tuple(range(1,19)),'posiciones')
    docs={}; origin_count=0
    for r in rows:
        w=r['w'];o=r['origin'];s=r['singleton']
        req(r['scientific_status']=='P_NO_ADJUDICADO','P formal invariante')
        req(r['primary_route']['closed_text'] is False,'sin cierres administrativos de texto')
        req(s['http']==200 and s['identity_exact'] is True and s['abstract_index']=='PRESENTE_CONTIGUO'
            and type(s['abstract_positions']) is int and s['abstract_positions']>0,'indicadores singleton')
        req(bool(r['paraphrase'].strip()) and bool(r['question'].strip()),'paráfrasis/pregunta')
        req(o['raw']==f"raw/{o['seed']}-p{o['page']:03d}.json",'ruta raw')
        match=[e for e in mani['pages'] if e['seed']==o['seed'] and e['page']==o['page']]
        req(len(match)==1,'página única')
        e=match[0]; req(e['path']==o['raw'] and e['http']==200,'fuente de página')
        if o['raw'] not in docs:
            b=read(repo,ROOT+'/'+o['raw']); req(blob(b)==o['raw_git_blob'],'blob raw')
            req(sha(b)==e['sha256_file']==o['raw_sha256_file'],'SHA de archivo raw')
            j=json.loads(b)
            if e['schema']=='projected': q=j;series='R7-completion'
            elif e['schema']=='envelope': q={'meta':{'count':j['declared_total']},'results':j['results']};series='R7-four-own'
            else: raise ValueError('esquema raw')
            req(sha(canonical(q))==e['sha256_canonical']==o['raw_sha256_canonical'],'SHA canónico raw')
            docs[o['raw']]=(q,series,o['raw_git_blob'],o['raw_sha256_file'],o['raw_sha256_canonical'])
        q,series,gb,sf,sc=docs[o['raw']]
        req((gb,sf,sc)==(o['raw_git_blob'],o['raw_sha256_file'],o['raw_sha256_canonical']),'anclas de página coherentes')
        req(series==o['series'] and 1<=o['ordinal']<=len(q['results']),'ordinal/esquema')
        a=q['results'][o['ordinal']-1]; aw=(a.get('id') or a.get('citing_openalex_id')).rsplit('/',1)[-1]
        req(aw==w and doi(a['doi'])==doi(r['doi']) and a['title']==r['title'] and a['publication_year']==r['year'],'identidad de origen')
        ed=[p for p in delta['rows'] if p[0]==o['seed'] and p[1]==w and p[3]==o['page'] and p[4]==o['ordinal']]
        req(ed==[[o['seed'],w,doi(r['doi']),o['page'],o['ordinal'],series]],'arista delta exacta')
        c=[x for x in cross['rows'] if x['w']==w]
        req(len(c)==1,'pertenencia al cruce')
        c=c[0]
        req(c['doi']==doi(r['doi']) and c['known_exact'] is False and c['prior_candidate_ref'] is None
            and c['status']=='P_NO_ADJUDICADO','estado provisional')
        req(r['historical_cross']=={'known_exact':False,'prior_candidate_ref':None},'reporte de cruce')
        req(any(x['seed']==o['seed'] and x['page']==o['page'] and x['ordinal']==o['ordinal'] for x in c['delta_origins']),'origen en cruce')
        origin_count+=1
    req(len({r['w'] for r in rows})==18 and len({doi(r['doi']) for r in rows if r['doi']})==17,'deduplicación')
    req([r['w'] for r in rows if r['doi'] is None]==['W3003297155'],'DOI ausente preservado')
    routes=collections.Counter(r['primary_route']['state'] for r in rows)
    req(dict(routes)==ROUTE_STATES,'distinción de rutas')
    req(rows[0]['scientific_candidate']=='I_PARCIAL_PLAUSIBLE_REVISION_INDEPENDIENTE_P_NO_ADJUDICADA'
        and rows[0]['documentary_status']=='P_DOCUMENTAL_NC_ND_SIN_COPIA_PUBLICA_NI_DERIVADO','propuesta no inclusión')
    req(rows[13]['documentary_status']=='P_CONTEXTO_PDF_SIN_CUSTODIA_DURABLE','sin afirmación de custodia')
    counts=dict(EXPECTED)
    counts.update(rows=len(rows),origins=origin_count,raw_pages=len(docs),
                  doi=sum(r['doi'] is not None for r in rows),without_doi=sum(r['doi'] is None for r in rows),
                  primary_route_attempts=len(rows)-routes['NO_RUTA_INTENTADA'],
                  editorial_text_accessed=routes['HTML_EDITORIAL_NC_ND_P']+routes['PDF_LECTURA_NO_CUSTODIA'],
                  other_primary_fiche_attempts=sum(v for k,v in routes.items() if k.startswith('FICHA_')),
                  closed_text=sum(r['primary_route']['closed_text'] for r in rows))
    req(counts==EXPECTED==matrix['counts'],'conteos')
    return {'verified_public_origins':18,'raw_pages':10,'same_public_base':True,'counts':counts,
            'singleton_limit':'Los indicadores y paráfrasis reportan lectura dirigida; no se copian respuestas singleton. La verificación pública coteja identidad y origen archivados en #279, no el acceso textual ni el resumen.',
            'formal_selection_change':False}
def negative(repo,original):
    tests=[('wrong_W',lambda x:x['rows'][0].update(w='W999')),
           ('wrong_DOI',lambda x:x['rows'][0].update(doi='10.0/fake')),
           ('wrong_year',lambda x:x['rows'][0].update(year=9999)),
           ('wrong_ordinal',lambda x:x['rows'][0]['origin'].update(ordinal=3)),
           ('bad_raw_hash',lambda x:x['rows'][0]['origin'].update(raw_sha256_file='0'*64)),
           ('duplicate',lambda x:x['rows'].append(copy.deepcopy(x['rows'][0]))),
           ('formal_I',lambda x:x['rows'][0].update(scientific_status='I')),
           ('false_closed_text',lambda x:x['rows'][14]['primary_route'].update(closed_text=True)),
           ('private_payload',lambda x:x['rows'][0].update(private_file='forbidden')),
           ('base_pilot',lambda x:x['public_anchors'].update(pilot_blob='0'*40)),
           ('missing_doi_invented',lambda x:x['rows'][5].update(doi='10.0/fake'))]
    passed=[]
    for name,mut in tests:
        x=copy.deepcopy(original);mut(x)
        try:verify(repo,x)
        except (ValueError,KeyError,IndexError):passed.append(name)
        else:raise AssertionError('negativo aceptado: '+name)
    return passed
def main():
    p=argparse.ArgumentParser();p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--matrix',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    m=json.loads(a.matrix.read_bytes());out=verify(a.repo,m)
    if a.self_test:out['negative_tests']=negative(a.repo,m)
    print(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
