#!/usr/bin/env python3
"""Cotejo público offline de 40 prioridades, sin acceso a índices privados ni red."""
import argparse,copy,hashlib,json,pathlib,re,collections
ROOT='registro-investigacion/replicacion/fase-1-roles/ronda-entrantes-dirigida-40W-20261224'
GLOBAL='registro-investigacion/replicacion/fase-1-roles/adenda-recibos-r7-completa-20261224'
BASE='2ab2f3e297847b7dce369339f731c356db570160'
PILOT='7f0f78a838926bec3b2faf55d3f7967f57e8eadf'
SRC='3bbcd85ed3b2a97e29a144be2f26ec41a5418466'
IDS=["W2084906084","W1994565131","W7152552949","W2901632706","W2528502439","W29352583","W2062654161","W2481570975","W1532604569","W1570187036","W3027774442","W7124302606","W1559670061","W4298353313","W2498832706","W2346200335","W7236910813","W4236044882","W145407305","W7225903001","W7212018717","W4318823652","W3206502377","W4416812369","W3204895867","W2761790679","W4388897636","W7242570535","W7164335454","W4406833997","W4226106827","W4297445808","W4414360995","W7221621533","W7225145700","W2057686232","W2915781629","W1968665676","W2567241418","W2518383704"]
NULL=set(["W1994565131","W2901632706","W2528502439","W29352583","W2481570975","W1559670061","W2498832706","W2346200335","W4236044882","W145407305","W4318823652","W3206502377","W3204895867","W4388897636","W2915781629","W1968665676","W2518383704"])
ABSENT={'W4298353313','W7236910813','W2761790679','W2567241418'}
def req(x,msg):
    if not x:raise ValueError(msg)
def load(p):return json.loads(p.read_bytes())
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def norm(x):return (x or '').strip().lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/')
def privacy(x):
    if isinstance(x,dict):
        for k,v in x.items():
            req(k not in {'abstract','abstract_inverted_index','index_sha','sha256_index','sha256_projection','raw_private','api_key','next_cursor'},'campo privado')
            privacy(v)
    elif isinstance(x,list):
        for z in x:privacy(z)
    elif isinstance(x,str):
        req(not any(t in x for t in ['/work'+'space/','/agent_'+'notes/','api_'+'key=','Authorization: '+'Bearer']),'ruta/credencial privada')
def verify(m,rows,read_raw,global_pairs,global_cross):
    privacy(m);privacy(rows)
    req(m['schema']=='partyrole-R7-40-cotejo-publico-v1' and m['base']==BASE and m['cutoff']=='2026-12-12' and m['selection_unchanged'] is True,'alcance')
    req(m['base_pilot_blob']==PILOT and m['base_sources_blob']==SRC and m['selection_base_commit']=='9a96882f4da3861f0ea50de3ae032fd1d8a87129' and m['selection_base_tree']=='0de10c4bb5a8cdb6a9597f803239903ad29d0b3c','anclas')
    req([x['w'] for x in rows]==IDS and [x['position'] for x in rows]==list(range(1,41)),'40 IDs/orden')
    req([x['group'] for x in rows]==[g for g in 'ABCD' for _ in range(10)],'cuatro grupos')
    req(len({x['w'] for x in rows})==40 and {x['w'] for x in rows if x['index']=='NULO'}==NULL and all(x['index'] in ('PRESENTE','NULO') for x in rows),'índices/matriz')
    req({x['w'] for x in rows if not x['doi_archived']}==ABSENT and len({norm(x['doi_archived']) for x in rows if x['doi_archived']})==36,'DOI ausentes')
    pairs={(x[0],x[1],x[2],x[3],x[4],x[5]) for x in global_pairs['rows']}
    cross={x['w']:x for x in global_cross['rows']}
    used=set();blobs=set()
    for x in rows:
        w=x['w'];req(x['estado_cientifico']=='P_NO_ADJUDICADO' and x['http']==200 and norm(x['doi_observed'])==norm(x['doi_archived']),'identidad/estado')
        req(re.fullmatch(r'\d{4}-\d{2}-\d{2}',x['publication_date']) and x['publication_date']<=m['cutoff'],'corte')
        req(w in cross and cross[w]['known_exact'] is False,'candidato provisional')
        req(bool(x['reason']) and bool(x['question']) and x['origins'],'pregunta/evidencia')
        for o in x['origins']:
            path=o['path'];g=o['group'];req(path==f"{ROOT}/raw/{g}/{o['seed']}-p{o['page']}.json",'ruta exacta')
            b=read_raw(path);req(blob(b)==o['blob_git'],'blob origen')
            q=json.loads(b);a=q['data']['results'] if g=='G3' else q['results'];i=o['ordinal']
            req(isinstance(i,int) and 1<=i<=len(a),'ordinal')
            z=a[i-1];wid=(z.get('id') or z.get('citing_openalex_id') or '').rsplit('/',1)[-1]
            req((wid,norm(z['doi']),z['title'],z['publication_year'])==(w,norm(x['doi_archived']),x['title'],x['year']),'identidad/captura')
            k=(o['seed'],w,norm(x['doi_archived']),o['page'],i,g)
            req(k in pairs and k not in used,'arista origen');used.add(k);blobs.add(path)
    req(len(used)==41 and len(blobs)==13,'41 orígenes 13 páginas')
    f=collections.Counter(x['gestion_ficha'] for x in rows);req(f=={'NO_INTENTADA':16,'FICHA_VERIFICADA':4,'CERRADA_FICHA_INACCESIBLE_HERRAMIENTA':17,'FICHA_IMPEDIDA_ANTIBOT':1,'FICHA_RESTRINGIDA_SAGE':1,'HTML_VISIBLE':1},'gestiones ficha separadas')
    req(collections.Counter(x['gestion_texto'] for x in rows)=={'NO_INTENTADO':38,'TEXTO_INTEGRO_PRIVADO_P_DOCUMENTAL':1,'HTML_VISIBLE_SIN_CUSTODIA':1},'sin nuevos cierres texto')
    req(m['proposal']['w']=='W7152552949' and m['proposal']['status']=='P_DOCUMENTAL_NO_ADJUDICADA','P documental no adjudicada')
    req(m['counts']=={'http200':40,'index_present':23,'index_null':17,'p_historicas':40,'e1':0,'e2':0,'i_formal':0,'doi_absent':4,'known_work_origin_refs':41,'raw_origin_blobs':13,'source_ficha_error_tool':17,'source_ficha_restricted':1,'source_ficha_antibot':1,'source_ficha_verified':4,'source_html_visible':1,'new_admin_text_closures':0,'admin_cumulative_previous':115,'admin_cumulative_current':117,'proposal_I_partial':0},'conteos')
    return m['counts']
def negatives(m,rows,read,ps,cs):
    tests=[('W',lambda a,b:b[0].update(w='W0')),('ordinal',lambda a,b:b[0]['origins'][0].update(ordinal=0)),('doi',lambda a,b:b[0].update(doi_observed='10.0/error')),('cutoff',lambda a,b:b[0].update(publication_date='2027-01-01')),('index',lambda a,b:b[0].update(index='NULO')),('promote',lambda a,b:b[0].update(estado_cientifico='I')),('gestion',lambda a,b:b[0].update(gestion_texto='CERRADO_ADMIN')),('privacidad',lambda a,b:b[0].update(abstract_inverted_index={})),('blob',lambda a,b:b[0]['origins'][0].update(blob_git='0'*40)),('propuesta',lambda a,b:a['proposal'].update(status='I')),('ancla',lambda a,b:a.update(base_pilot_blob='0'*40))]
    for name,mutate in tests:
        a,b=copy.deepcopy((m,rows));mutate(a,b)
        try:verify(a,b,read,ps,cs)
        except (ValueError,KeyError):pass
        else:raise AssertionError(name)
    return [x[0] for x in tests]
def main():
    p=argparse.ArgumentParser();p.add_argument('--expediente',type=pathlib.Path,required=True);p.add_argument('--repo',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    req(blob((a.repo/'registro-investigacion/piloto.csv').read_bytes())==PILOT and blob((a.repo/'02-bibliografia/fuentes.csv').read_bytes())==SRC,'piloto/fuentes intactos')
    m=load(a.expediente/'manifiesto.json');rows=load(a.expediente/'matriz-parte1.json')['rows']+load(a.expediente/'matriz-parte2.json')['rows']
    ps=load(a.repo/GLOBAL/'aristas-global-R7.json');cs=load(a.repo/GLOBAL/'cruce-candidatos-R7.json');read=lambda p:(a.repo/p).read_bytes()
    out=dict(verify(m,rows,read,ps,cs))
    if a.self_test:out['negatives']=negatives(m,rows,read,ps,cs)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
