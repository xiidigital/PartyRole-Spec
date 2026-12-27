#!/usr/bin/env python3
"""Censo saliente delta #380→#394. Sin red; los blobs fuente se leen de git local."""
import argparse,csv,hashlib,io,json,pathlib,re,subprocess,collections,copy
D=pathlib.Path(__file__).resolve().parent
M=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
P='registro-investigacion/replicacion/fase-1-roles/'
PILOT='registro-investigacion/piloto.csv'
CAT='02-bibliografia/fuentes.csv'
INV=P+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
SEM=P+'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'
CENSO=P+'e05-censo-recibos-220-20261226/recibos-220.csv'
FROZEN=P+'e05-salientes-indexadas-198-20261226/pilot-frozen-568-derived.csv'
OUT363=P+'e05-salientes-indexadas-198-20261226/full-intersection-v2-w1241.csv'
EDGE367=P+'e05-entrantes-cruce173-20261226/directed-edge-crosswalk.csv'
U367=P+'e05-entrantes-cruce173-20261226/unique-work-crosswalk.csv'
CSV0780=P+'e05-relaciones-pendientes-20261219/datos/openalex-02.csv'
def ck(v,msg):
    if not v: raise ValueError(msg)
def csvb(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def table(p):return csvb((D/p).read_bytes())
def wnorm(x):return (x or '').rsplit('/',1)[-1]
def package():
    c=table('censo-salientes-58.csv');r=table('registros-raw-59.csv');e=table('aristas-salientes-4.csv')
    ck(len(c)==len({x['identidad'] for x in c})==58,'58 identidades')
    ck(len({x['W_indice'] for x in c})==58,'58 W distintos')
    ck(len(r)==59,'59 registros exactos')
    by=collections.defaultdict(list)
    for x in r:by[x['W_indice']].append(x)
    ck(len(by)==57,'57 W con objeto exacto')
    ck(set(by)=={x['W_indice'] for x in c}-{ 'W2803977648'},'sin otro W')
    ck(collections.Counter(x['estado_campo'] for x in c)=={'CAMPO_AUSENTE_EN_RAW_EXACTO':55,'LISTA_EXPLICITA_VACIA':1,'LISTA_EXPLICITA_NO_VACIA':1,'SOLO_METADATO_CSV_Y_RECIBO_SIN_OBJETO_RAW':1},'estados')
    for x in c:
        w=x['W_indice'];ls=by[w]
        ck(int(x['n_manifestaciones_raw'])==len(ls),('n manifestaciones',w))
        if x['estado_campo']=='CAMPO_AUSENTE_EN_RAW_EXACTO':
            ck(len(ls)==1 and ls[0]['campo_explicito']=='NO' and not x['n_W_distintos'],'ausente no cero')
        elif x['estado_campo']=='SOLO_METADATO_CSV_Y_RECIBO_SIN_OBJETO_RAW':
            ck(w=='W2803977648' and not ls and not x['n_W_distintos'],'sólo metadatos')
        else:
            ck(len(ls)==2 and all(v['campo_explicito']=='SI' for v in ls),'dos testimonios')
            ck(ls[0]['destinos_W']==ls[1]['destinos_W'],'listas idénticas')
            refs=list(filter(None,ls[0]['destinos_W'].split(';')))
            ck(int(x['n_W_distintos'])==len(set(refs)),'no sumar dos testimonios')
            ck((x['estado_campo']=='LISTA_EXPLICITA_VACIA')==(not refs),'diferenciar vacío')
    expected=by['W2123694583'][0]['destinos_W'].split(';')
    ck(len(e)==4 and [x['destino_W'] for x in e]==expected,'aristas exactas')
    ck(all(x['origen_W']=='W2123694583' and x['origen_historico']=='SRC-025' and int(x['ordinal_ref0'])==i for i,x in enumerate(e)),'origen/ordinal')
    ck(sum(x['clave_cohorte_exacta']=='SRC-029' for x in e)==1,'1 enlace cohorte')
    ck(sum(x['estado_397']=='I' for x in e)==1,'1 I')
    ck(sum(x['estado_397']=='SIN_ENLACE_EXACTO' for x in e)==3,'3 no enlace')
    return c,r,e
def load(repo,worktree):
    data={}
    for x in M['raws']+M['cross']:
        ref=x['ref'];path=x['path'];key=(ref,path)
        b=(repo/ref/path).read_bytes() if worktree else subprocess.check_output(['git','-C',str(repo),'show',ref+':'+path])
        ck(len(b)==x['bytes'],('tamaño',path))
        ck(hashlib.sha256(b).hexdigest()==x['sha256'],('sha256',path))
        ck(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==x['blob'],('blob',path))
        data[key]=b
    return data
def verify_inputs(data,c,r,e):
    b394=M['base_394'];b397=M['base_397']
    pilot=csvb(data[b394,PILOT]);later=csvb(data[b397,PILOT]);inv=csvb(data[b394,INV]);sem=csvb(data[b394,SEM])
    dInv={x['identidad']:x for x in inv};dSem={x['identidad']:x for x in sem}
    c220={x['identidad_piloto'] for x in csvb(data[b394,CENSO])}
    expected=[(str(i),x['id'],x) for i,x in enumerate(pilot,2) if x['etapa2']=='I' and x['id'] not in c220]
    ck([(x['ordinal_piloto394'],x['identidad']) for x in c]==[(i,k) for i,k,_ in expected],'delta desde piloto')
    for a,(_,k,x) in zip(c,expected):
        y=dInv.get(k,{});z=dSem.get(k,{});m=re.search(r'W\d+',x['motivo'])
        w=k if re.fullmatch(r'W\d+',k) else z.get('id_openalex_respuesta') or y.get('id_openalex') or (m.group() if m else '')
        ck(a['W_indice']==w,('W exacto controlado',k))
    wanted={x['W_indice'] for x in c}
    rebuilt=[]
    for f in M['raws']:
        o=json.loads(data[b394,f['path']].decode('utf-8'))
        if f.get('kind')=='receipt-summary-only':
            ck('referenced_works' not in o.get('campos_conservados',[]),'recibo limitado')
            continue
        direct=f.get('kind')=='direct-work'
        items=[o] if direct else o['results']
        ck(len(items)==f['records'],'cantidad resultados fuente')
        ck(sum('referenced_works' in a for a in items)==f['reference_field_count'],'presencia campo')
        for i,a in enumerate(items):
            w=wnorm(a.get('id'))
            if w not in wanted:continue
            raw=a.get('referenced_works')
            explicit='referenced_works' in a
            ck(not explicit or isinstance(raw,list),'campo lista explícita')
            rebuilt.append({'W_indice':w,'ruta_blob':f['path'],'blob_git':f['blob'],'sha256_raw':f['sha256'],'ordinal0':str(i),'doi_indice':a.get('doi') or '','campo_explicito':'SI' if explicit else 'NO','n_referencias':str(len(raw)) if explicit else '','destinos_W':';'.join(wnorm(v) for v in (raw or [])),'formato':'direct-work' if direct else 'results-array'})
    ck(rebuilt==r,'reproducción literal raw 59')
    refs=[x for x in rebuilt if x['W_indice']=='W2123694583' and x['campo_explicito']=='SI']
    ck(len(refs)==2 and refs[0]['destinos_W']==refs[1]['destinos_W'],'dos testimonios lista exacta')
    ck([x['destino_W'] for x in e]==refs[0]['destinos_W'].split(';'),'aristas contra raw exacto')
    searchcsv=csvb(data[b394,CSV0780])
    ck(len([x for x in searchcsv if wnorm(x['id_proveedor'])=='W2803977648' and x['ordinal']=='27' and x['doi']=='10.7282/t3xw4p07'])==1,'SRC-S-0780 CSV')
    frozen={x['id'] for x in csvb(data[b394,FROZEN])}
    cohort=frozen|set(dInv)
    ck(len(cohort)==2346,'cohorte fija')
    alias=collections.defaultdict(set)
    for x in inv:
        if x['id_openalex']:alias[x['id_openalex']].add(x['identidad'])
    for x in sem:
        if x['id_openalex_respuesta'] and x['doi_match_kind'] in {'PRIMARY_EXACT','ID_ONLY'}:alias[x['id_openalex_respuesta']].add(x['identidad'])
    p394={x['id']:x for x in pilot};p397={x['id']:x for x in later}
    exp363=csvb(data[b394,OUT363]);exp367=csvb(data[b394,EDGE367]);u367=csvb(data[b394,U367])
    catalog=csvb(data[b394,CAT])
    for row in e:
        w=row['destino_W'];matches=(alias[w]|({w} if w in cohort else set()))&cohort
        ck(matches==({'SRC-029'} if w=='W2108234081' else set()),('cohorte destino exacto',w))
        if matches:
            k=next(iter(matches));ck(p394[k]['etapa2']==p397[k]['etapa2']=='I','SRC029 I ambas bases')
        else:
            ck(w not in p394 and w not in p397,('destino sin identidad piloto',w))
            ck(not any(w==wnorm(y['url']) for y in catalog),('destino sin URL catálogo literal',w))
        m363=[y for y in exp363 if y['referenced_work_id']==w]
        m367=[y for y in exp367 if y['seed_id']==w and y['citing_openalex_id']=='W2123694583']
        ck(bool(m363)==(w=='W2108234081'),'exposición 363')
        ck(bool(m367)==(w=='W2108234081'),'exposición 367')
        ck(not any(y['citing_openalex_id']==w for y in u367),'no confundir destino con conjunto citantes 367')
        if m363:ck(m363[0]['current_official_status']=='P' and m363[0]['indexed_reference_appearances']=='4','P en corte363')
        if m367:ck(m367[0]['fixed_status']=='P','P citante en corte367')
def main():
    a=argparse.ArgumentParser()
    a.add_argument('--repo',type=pathlib.Path,help='repo local con objetos Git de #394 y #397')
    a.add_argument('--base',type=pathlib.Path,help='árbol local exacto con subdirectorios <ref>/<path>, sin git ni red')
    a.add_argument('--package-only',action='store_true',help='solo coherencia de tablas, no verificación de raws')
    a.add_argument('--self-test',action='store_true',help='negativos de pertenencia, campo y arista; requiere blobs exactos')
    args=a.parse_args()
    c,r,e=package()
    if not args.package_only:
        ck((args.repo is None)!=(args.base is None),'usar exactamente --repo o --base para verificar objetos exactos')
        data=load(args.base or args.repo,args.base is not None)
        verify_inputs(data,c,r,e)
    if args.self_test:
        ck(not args.package_only,'self-test requiere objetos exactos')
        for label,table_name,field,value in [('identidad','c','identidad','SRC-INVALIDA'),('campo','r','campo_explicito','SI'),('destino','e','destino_W','W999999999999')]:
            cc,rr,ee=copy.deepcopy(c),copy.deepcopy(r),copy.deepcopy(e)
            {'c':cc,'r':rr,'e':ee}[table_name][0][field]=value
            try:verify_inputs(data,cc,rr,ee)
            except ValueError:pass
            else:raise ValueError(('control negativo no rechazado',label))
    print(json.dumps({'modo':'SOLO_TABLAS_NO_RAW' if args.package_only else 'BLOBS_Y_REGENERACION','identidades':58,'objetos_W':57,'registros':59,'listas_explicitas':2,'no_vacia':1,'vacia':1,'campo_ausente':55,'solo_csv':1,'aristas':4,'enlace_I':1,'sin_enlace':3,'par_previo_367':1,'consultas_nuevas':0,'negativos_rechazados':['identidad','campo','destino'] if args.self_test else []},sort_keys=True))
if __name__=='__main__':main()
