#!/usr/bin/env python3
"""Verifica 32 prioridades R7 previas en archivos ya publicados, sin red."""
import argparse,copy,hashlib,json,pathlib,re,collections
ROOT='registro-investigacion/replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224'
GLOBAL='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224'
BASE='f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b'
PILOT='7f0f78a838926bec3b2faf55d3f7967f57e8eadf'
SOURCES='3bbcd85ed3b2a97e29a144be2f26ec41a5418466'
PAIRS='4c1a1e769d9856ed825ecf574550634abdcdf4dd'
CROSS='4707c32197148985a9252ef395f3ecd983a84eb9'
IDS=["W3154360074","W2104715133","W46271963","W2130459723","W1989527951","W2579310569","W3203047360","W4399397079","W2980175121","W3186669890","W3108232653","W4311978995","W2790173191","W4405576847","W7166522089","W3163043501","W7124311656","W4388616197","W7217849651","W7124247147","W7140293925","W2740641254","W2161809262","W2895420967","W26878444","W2166599531","W4405107172","W3090340260","W1891679838","W2984263942","W4393369388","W4393107254"]
NULL=set(["W46271963","W2130459723","W1989527951","W3186669890","W4388616197","W7140293925","W2895420967","W26878444","W1891679838","W4393107254"])
ABSENT=set(["W2790173191","W7217849651","W2740641254","W2984263942"])
EXPECTED_COUNTS={"http200":32,"index_present":22,"index_null":10,"p_historicas":32,"e1":0,"e2":0,"i_formal":0,"doi_absent":4,"known_work_origin_refs":34,"raw_origin_blobs":11,"source_ficha_error_tool":6,"source_ficha_verified":2,"source_ficha_not_attempted":24,"text_exact_private_candidate":1,"text_route_closed_http403":1,"text_route_closed_nonpdf":1,"text_not_attempted":29,"new_admin_text_closures":2,"admin_cumulative_previous":117,"admin_cumulative_current":119,"proposal_I_partial":1,"disjoint_prior":97,"disjoint_other_delta":18}
EXPECTED_PREVIOUS=[{"path":"registro-investigacion/replicacion/fase-1-roles/cotejo-prioridades25-20261224/matriz.json","blob_git":"bc9963f853cdc9ea5ae09e3adfcd1f407bd1e0aa"},{"path":"registro-investigacion/replicacion/fase-1-roles/cotejo-delta32-20261224/matriz.json","blob_git":"b9984ed6343f49b8b5fbb6bedbba57949e557733"},{"path":"registro-investigacion/replicacion/fase-1-roles/cotejo-R7-40-20261224/matriz-parte1.json","blob_git":"f8b6509cb21a487b4ed51d6ba0a7777c26385cb7"},{"path":"registro-investigacion/replicacion/fase-1-roles/cotejo-R7-40-20261224/matriz-parte2.json","blob_git":"5816582c01208eda916c247ace4af79b45ad2ffe"}]
EXPECTED_OTHER_DELTA=json.loads("[{\"w\":\"W4309402490\",\"doi\":\"10.1017/9781009306164\"},{\"w\":\"W4399833154\",\"doi\":\"10.1093/oso/9780197641194.003.0007\"},{\"w\":\"W4309582251\",\"doi\":\"10.1007/s11115-022-00680-3\"},{\"w\":\"W4251428292\",\"doi\":\"10.1596/32621\"},{\"w\":\"W2984378917\",\"doi\":\"10.1093/scipol/scz046\"},{\"w\":\"W3003297155\",\"doi\":null},{\"w\":\"W4385389275\",\"doi\":\"10.1111/dpr.12737\"},{\"w\":\"W4214904612\",\"doi\":\"10.51744/crpp1\"},{\"w\":\"W4399832682\",\"doi\":\"10.1093/oso/9780197641194.003.0005\"},{\"w\":\"W4405605259\",\"doi\":\"10.1093/oso/9780197784198.003.0004\"},{\"w\":\"W4413303295\",\"doi\":\"10.1080/09614524.2025.2544025\"},{\"w\":\"W4399825693\",\"doi\":\"10.1093/oso/9780197758854.003.0008\"},{\"w\":\"W7138942915\",\"doi\":\"10.5281/zenodo.19115003\"},{\"w\":\"W7167026317\",\"doi\":\"10.32492/jpp.v10i1.10106\"},{\"w\":\"W7223913198\",\"doi\":\"10.21203/rs.3.rs-10927135/v1\"},{\"w\":\"W4406947263\",\"doi\":\"10.1109/access.2025.3536095\"},{\"w\":\"W3036931324\",\"doi\":\"10.1080/23276665.2020.1753222\"},{\"w\":\"W4402233520\",\"doi\":\"10.1111/gove.12897\"}]")
def req(condition,msg):
    if not condition: raise ValueError(msg)
def decode(b): return json.loads(b)
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def norm(x): return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k not in {'abstract','abstract_inverted_index','index_sha','sha256_index','sha256_projection','response_sha256','raw_private','index_hash_private','projection_hash','api_key','next_cursor'},'campo privado')
            privacy(v)
    elif isinstance(x,list):
        for v in x: privacy(v)
    elif isinstance(x,str):
        req(not any(z in x for z in ['/workspace/','/agent_notes/','api_key=','Authorization: Bearer']),'ruta o credencial privada')
def read_anchored(read,path,sha):
    b=read(path); req(blob(b)==sha,'blob anclado: '+path); return b
def compare_identifiers(xs,ys):
    a={x['w'] for x in xs}; b={x['w'] for x in ys}
    d={norm(x.get('doi_archived',x.get('doi'))) for x in xs if x.get('doi_archived',x.get('doi'))}
    e={norm(x.get('doi_archived',x.get('doi'))) for x in ys if x.get('doi_archived',x.get('doi'))}
    req(not (a&b or d&e),'solape de identidad')
def verify(m,rows,read):
    privacy(m); privacy(rows)
    req(m['schema']=='partyrole-R7-previas32-cotejo-publico-v1' and m['base']==BASE and m['cutoff']=='2026-12-12' and m['selection_unchanged'] is True,'alcance/base')
    req((m['base_pilot_blob'],m['base_sources_blob'],m['global_pairs_blob'],m['global_cross_blob'])==(PILOT,SOURCES,PAIRS,CROSS),'anclas')
    read_anchored(read,'registro-investigacion/piloto.csv',PILOT)
    read_anchored(read,'02-bibliografia/fuentes.csv',SOURCES)
    req(m['previous_matrices']==EXPECTED_PREVIOUS and m['disjoint_delta18']==EXPECTED_OTHER_DELTA,'alcance otros grupos')
    prior=[]
    for x in m['previous_matrices']:
        j=decode(read_anchored(read,x['path'],x['blob_git']))
        prior.extend({'w':y['w'],'doi':y.get('doi_archived',y.get('doi_esperado'))} for y in j['rows'])
    req(len(prior)==97 and len({x['w'] for x in prior})==97,'97 anteriores')
    req(len(m['disjoint_delta18'])==18 and len({x['w'] for x in m['disjoint_delta18']})==18,'18 disjuntos')
    compare_identifiers(rows,prior); compare_identifiers(rows,m['disjoint_delta18'])
    gp=decode(read_anchored(read,GLOBAL+'/aristas-global-R7.json',PAIRS))
    gc=decode(read_anchored(read,GLOBAL+'/cruce-candidatos-R7.json',CROSS))
    pairs={tuple(x[:6]) for x in gp['rows']}
    cross={x['w']:x for x in gc['rows']}
    req([x['w'] for x in rows]==IDS and [x['position'] for x in rows]==list(range(1,33)),'32 identidades/orden')
    req([x['group'] for x in rows]==['A']*11+['B']*11+['C']*10,'grupos')
    req(len({x['w'] for x in rows})==32 and {x['w'] for x in rows if x['index']=='NULO'}==NULL and all(x['index'] in ('PRESENTE','NULO') for x in rows),'estados de índice')
    req({x['w'] for x in rows if not x['doi_archived']}==ABSENT and len({norm(x['doi_archived']) for x in rows if x['doi_archived']})==28,'DOI ausentes')
    used=set(); paths=set()
    for x in rows:
        w=x['w'];req(x['estado_cientifico']=='P_NO_ADJUDICADO' and x['http']==200 and norm(x['doi_observed'])==norm(x['doi_archived']),'P e identidad')
        req(re.fullmatch(r'\d{4}-\d{2}-\d{2}',x['publication_date']) and x['publication_date']<=m['cutoff'] and int(x['publication_date'][:4])==x['year'],'fecha/corte')
        req(w in cross and cross[w]['known_exact'] is False,'cruce provisional')
        req(bool(x['reason']) and bool(x['question']) and bool(x['source_note']) and x['origins'],'evidencia/paráfrasis')
        for o in x['origins']:
            p=o['path']; g=o['group']; req(p==f"{ROOT}/raw/{g}/{o['seed']}-p{o['page']}.json",'ruta exacta')
            b=read_anchored(read,p,o['blob_git']); q=decode(b)
            a=q['data']['results'] if g=='G3' else q['results']; i=o['ordinal'];req(type(i) is int and 1<=i<=len(a),'ordinal')
            z=a[i-1];wid=(z.get('id') or z.get('citing_openalex_id') or '').rsplit('/',1)[-1]
            req((wid,norm(z['doi']),z['title'],int(z['publication_year']))==(w,norm(x['doi_archived']),x['title'],x['year']),'identidad/captura')
            k=(o['seed'],w,norm(x['doi_archived']),o['page'],i,g)
            req(k in pairs and k not in used,'arista exacta'); used.add(k); paths.add(p)
    req(len(used)==34 and len(paths)==11,'34 orígenes/11 blobs')
    ficha=collections.Counter(x['gestion_ficha'] for x in rows)
    texto=collections.Counter(x['gestion_texto'] for x in rows)
    req(ficha=={'NO_INTENTADA':24,'FICHA_VERIFICADA':2,'CERRADA_FICHA_INACCESIBLE_HERRAMIENTA':6},'gestiones de ficha')
    req(texto=={'NO_INTENTADO':29,'TEXTO_INTEGRO_PRIVADO_I_PARCIAL_PROPUESTA':1,'CERRADO_ADMIN_INTENTO_PDF_HTTP403':1,'CERRADO_ADMIN_INTENTO_PDF_HTTP200_NO_PDF':1},'gestiones texto')
    req(rows[0]['w']=='W3154360074' and rows[0]['gestion_texto']=='TEXTO_INTEGRO_PRIVADO_I_PARCIAL_PROPUESTA','propuesta pendiente')
    req(rows[6]['w']=='W3203047360' and rows[6]['gestion_texto']=='CERRADO_ADMIN_INTENTO_PDF_HTTP403','cierre texto 1')
    req(rows[10]['w']=='W3108232653' and rows[10]['gestion_texto']=='CERRADO_ADMIN_INTENTO_PDF_HTTP200_NO_PDF','cierre texto 2')
    req(m['proposal']['w']=='W3154360074' and m['proposal']['status']=='I_PARCIAL_PROPUESTA_NO_ADJUDICADA','sin I formal')
    req(m['counts']==EXPECTED_COUNTS,'conteos finales')
    return dict(m['counts'])
def negatives(m,rows,read):
    tests=[('W',lambda a,b:b[0].update(w='W0')),
      ('ordinal',lambda a,b:b[0]['origins'][0].update(ordinal=0)),
      ('DOI',lambda a,b:b[0].update(doi_observed='10.0/error')),
      ('corte',lambda a,b:b[0].update(publication_date='2027-01-01')),
      ('index',lambda a,b:b[0].update(index='NULO')),
      ('promocion',lambda a,b:b[0].update(estado_cientifico='I')),
      ('ficha-texto',lambda a,b:b[11].update(gestion_texto='CERRADO_ADMIN_INTENTO_PDF_HTTP403')),
      ('privacidad',lambda a,b:b[0].update(abstract_inverted_index={})),
      ('blob',lambda a,b:b[0]['origins'][0].update(blob_git='0'*40)),
      ('solape-delta',lambda a,b:a['disjoint_delta18'][0].update(w=b[0]['w'])),
      ('propuesta',lambda a,b:a['proposal'].update(status='I_FORMAL')),
      ('administrativo',lambda a,b:a['counts'].update(admin_cumulative_current=125))]
    for name,mutate in tests:
        a,b=copy.deepcopy((m,rows));mutate(a,b)
        try: verify(a,b,read)
        except (ValueError,KeyError): pass
        else: raise AssertionError(name)
    return [n for n,_ in tests]
def main():
    p=argparse.ArgumentParser();p.add_argument('--expediente',type=pathlib.Path,required=True);p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    m=decode((a.expediente/'manifiesto-previas32.json').read_bytes())
    rows=decode((a.expediente/'matriz-previas-parte1.json').read_bytes())['rows']+decode((a.expediente/'matriz-previas-parte2.json').read_bytes())['rows']
    read=lambda p:(a.repo/p).read_bytes()
    out=verify(m,rows,read)
    if a.self_test:out['negatives']=negatives(m,rows,read)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
