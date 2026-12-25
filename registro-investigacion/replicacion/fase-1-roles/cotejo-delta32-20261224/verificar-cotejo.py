#!/usr/bin/env python3
"""Verificación offline del cotejo D1-D4; no recupera resúmenes privados."""
import argparse,copy,hashlib,json,pathlib,re
ROOT='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224'
BASE='2ab2f3e297847b7dce369339f731c356db570160'
PILOT='0fda838ace9a4b303c3047d87e380a99fb1c89c7'
SRC='c6ee304a60e97d2ca829b0fd3cdb5785dfa07af2'
ORIGIN_SHA='a099bec19b320f33f9b0dcad2d6831151762eca462b9bc5345bdb3e79da96e96'
IDS=["W2902424406","W2971637180","W3009073673","W3093871035","W3110643341","W3162690128","W3209383957","W4205720882","W4283323291","W4360852434","W4385811479","W4409343588","W4412159093","W4415532933","W7125908909","W7147129703","W7151996271","W7162776069","W7165566469","W7166334594","W7166853155","W7167884784","W7208837624","W7210725957","W7213007562","W7213393690","W7216214186","W7220198780","W7221053523","W7224627655","W7242627120","W7250069198"]
NULL={'W3209383957','W7167884784','W7250069198'}
ABSENT={'W2902424406','W3093871035','W7220198780'}
ADMIN={'W3093871035','W4385811479','W7213007562'}
def req(x,msg):
    if not x:raise ValueError(msg)
def load(path):return json.loads(path.read_bytes())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def norm(x):return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k not in {'abstract','abstract_inverted_index','index_sha','sha256_index','sha256_projection','raw_private','api_key','next_cursor'},'campo privado')
            privacy(v)
    elif isinstance(x,list):
        for y in x:privacy(y)
    elif isinstance(x,str):
        req(not any(t in x for t in ['/'+'workspace/','/'+'agent_notes/','api_'+'key=','Authorization: Bearer']),'ruta/credencial privada')
def verify(m,read_raw,delta,cross):
    privacy(m)
    req(m['schema']=='partyrole-delta-32-cotejo-publico-v1' and m['base']==BASE and m['source_selection_sha256']==ORIGIN_SHA and m['cutoff']=='2026-12-12','alcance')
    req(m['base_pilot_blob']==PILOT and m['base_sources_blob']==SRC and m['selection_unchanged'] is True,'anclas')
    rows=m['rows'];req([x['w'] for x in rows]==IDS and [x['position'] for x in rows]==list(range(1,33)),'32 IDs/orden')
    req(len({x['w'] for x in rows})==32,'unicidad')
    req([x['group'] for x in rows]==[f'D{i}' for i in range(1,5) for j in range(8)],'grupos')
    req({x['w'] for x in rows if x['index']=='NULO'}==NULL and all(x['index'] in ('PRESENTE','NULO') for x in rows),'índice')
    req({x['w'] for x in rows if not x['doi_archived']}==ABSENT and len({norm(x['doi_archived']) for x in rows if x['doi_archived']})==29,'DOI ausentes preservados')
    allowed=set((x[0],x[1],x[2],x[3],x[4]) for x in delta['rows'])
    c={x['w']:x for x in cross['rows']};used=set()
    for x in rows:
        w=x['w'];r=x['raw_origin'];p=r['path']
        req(x['estado_cientifico']=='P_NO_ADJUDICADO' and x['http']==200,'no promover ni interpretar impedimento')
        req(re.fullmatch(r'\d{4}-\d{2}-\d{2}',x['publication_date']) and x['publication_date']<=m['cutoff'],'fecha de corte')
        req(norm(x['doi_observed'])==norm(x['doi_archived']),'DOI observado/archivado')
        req(p==f"{ROOT}/raw/{r['seed']}-p{r['page']:03d}.json",'localizador exacto')
        b=read_raw(p);req(blob(b)==r['blob_git'],'blob Git origen')
        z=json.loads(b);n=r['ordinal'];req(isinstance(n,int) and 1<=n<=len(z['results']),'ordinal')
        o=z['results'][n-1];wid=(o.get('id') or o.get('citing_openalex_id') or '').rsplit('/',1)[-1]
        req((wid,norm(o['doi']),o['title'],o['publication_year'])==(w,norm(x['doi_archived']),x['title'],x['year']),'identidad/DOI/título/año')
        key=(r['seed'],w,norm(x['doi_archived']),r['page'],n)
        req(key in allowed and key not in used,'arista delta exacta/no repetición');used.add(key)
        req(w in c and c[w]['known_exact'] is False and c[w]['prior_candidate_ref'] is None,'prioridad delta provisional')
        req(bool(x['reason']) and bool(x['question']),'pregunta/evidencia insuficiente')
    req({x['w'] for x in rows if x['estado_gestion_texto']=='CERRADO_ADMIN_SIN_TEXTO_INTEGRO_VERIFICABLE'}==ADMIN,'cierres administrativos')
    req(all(x.get('referencia_gestion')=='#131 comment 8049331052' for x in rows if x['w'] in ADMIN),'referencia cierre')
    req(next(x for x in rows if x['w']=='W4415532933')['estado_gestion_texto']=='PROPUESTA_I_PARCIAL_PENDIENTE_REVISION','propuesta no adjudicada')
    req('no se ratifica E1' in next(x for x in rows if x['w']=='W7210725957')['reason'],'E1 retirada')
    expected={'lookup':32,'http200':32,'index_present':29,'index_null':3,'p':32,'e1':0,'e2':0,'i':0,'admin_closed':3,'admin_cumulative':115,'prior_32_deferred':1327}
    req(m['counts']==expected,'conteos')
    return {'identity_origins':len(used),'raw_blobs':len({x['raw_origin']['path'] for x in rows}),**expected,'denominator_unchanged':True}
def negatives(m,read_raw,delta,cross):
    mutations=[('ID',lambda z:z['rows'][0].update(w='W0')),('ordinal',lambda z:z['rows'][0]['raw_origin'].update(ordinal=0)),('DOI',lambda z:z['rows'][0].update(doi_observed='10.0/wrong')),('cutoff',lambda z:z['rows'][0].update(publication_date='2027-01-01')),('index',lambda z:z['rows'][0].update(index='NULO')),('promote',lambda z:z['rows'][0].update(estado_cientifico='I')),('admin',lambda z:z['rows'][0].update(estado_gestion_texto='CERRADO_ADMIN_SIN_TEXTO_INTEGRO_VERIFICABLE')),('privacy',lambda z:z['rows'][0].update(abstract_inverted_index={})),('hash',lambda z:z['rows'][0]['raw_origin'].update(blob_git='0'*40))]
    for name,mut in mutations:
        a=copy.deepcopy(m);mut(a)
        try:verify(a,read_raw,delta,cross)
        except (ValueError,KeyError):pass
        else:raise AssertionError(name)
    return [x[0] for x in mutations]
def main():
    p=argparse.ArgumentParser();p.add_argument('--expediente',type=pathlib.Path,required=True);p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    req(blob((a.repo/'registro-investigacion/piloto.csv').read_bytes())==PILOT and blob((a.repo/'02-bibliografia/fuentes.csv').read_bytes())==SRC,'piloto/fuentes intactos')
    m=load(a.expediente/'matriz.json');d=load(a.repo/ROOT/'aristas-delta.json');c=load(a.repo/ROOT/'cruce-candidatos-R7.json')
    read=lambda path:(a.repo/path).read_bytes()
    out=verify(m,read,d,c)
    if a.self_test:out['negative_tests']=negatives(m,read,d,c)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
