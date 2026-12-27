#!/usr/bin/env python3
"""Validación offline del censo congelado. No consulta proveedores."""
import argparse,csv,hashlib,io,json,pathlib,re,subprocess,collections
P=pathlib.Path(__file__).resolve().parent
def require(c,msg):
    if not c: raise ValueError(msg)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def table(b): return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
def read(n):return table((P/n).read_bytes())
def keyed(rows,k):
    d={x[k]:x for x in rows};require(len(d)==len(rows),'Identidad duplicada '+k);return d
def w(x):return str(x).rsplit('/',1)[-1]
def check_w(v):return bool(re.fullmatch(r'W[0-9]+',v))
def verify(inp, delta, arcs, full, queue, d402, projection=None):
    c=keyed(table(inp['censo278']),'identidad');h=keyed(table(inp['coverage198']),'pilot_id')
    h170=keyed(table(inp['hist170']),'identidad');p58=keyed(table(inp['post58']),'identidad')
    require(len(c)==278 and len(h)==198 and len(h170)==170 and len(p58)==58,'Cardinalidad censo fuente')
    require(set(h170)=={k for k,v in h.items() if v['metadata_status']=='NO_EXPLICIT_REFERENCED_WORKS_FIELD_FOUND'},'Histórico 170 no coincide')
    require(not(set(h)&set(p58)) and set(h)|set(p58)<=set(c),'Cortes inválidos')
    d=keyed(delta,'identidad'); f=keyed(full,'identidad'); q=keyed(queue,'identidad')
    require(set(d)==set(c)-set(h)-set(p58) and len(d)==22,'Delta 22 literal')
    require(set(f)==set(c),'Consolidado 278 literal')
    cws={v['W_indice_controlado']:k for k,v in c.items() if v['W_indice_controlado']}
    require(len(cws)==264,'W controladas no únicas')
    copies=[json.loads(inp[k]) for k in ('modeling','modelling')]
    expected_arcs=[]; expected_stats=collections.Counter()
    for k,x in d.items():
        t=c[k]; wr=t['W_indice_controlado']
        require(x['W']==wr and x['doi_historico']==t['doi_historico'],'W/DOI delta incorrecta')
        st=x['estado']
        if not wr: require(st=='SIN_W_PROPIO','W sin identidad mal clasificada')
        elif st=='LISTA_EXPLICITA_NO_VACIA':
            idx={'W3003391406':32,'W2108234081':28}[wr]
            z=[o['results'][idx] for o in copies]
            require(all(w(v['id'])==wr and 'referenced_works' in v and isinstance(v['referenced_works'],list) and v['referenced_works'] for v in z),'Identidad/lista no acreditada')
            require(z[0]['referenced_works']==z[1]['referenced_works'],'Listas distintas')
            refs=[w(v) for v in z[0]['referenced_works']]
            require(all(check_w(v) for v in refs) and len(refs)==len(set(refs))==int(x['n_destinos']),'Lista inválida')
            require(x['sha256']==sha(inp['modeling']) and x['segunda_sha256']==sha(inp['modelling']),'Huella de lista')
            expected_arcs.extend((k,wr,v,str(i),cws.get(v,''),sha(inp['modeling']),f'$.results[{idx}]') for i,v in enumerate(refs,1))
        elif st=='CAMPO_AUSENTE_EN_RAW_EXACTO':
            path,loc=x['localizador'].rsplit(' ',1); name=path.rsplit('/',1)[-1];idx=int(re.fullmatch(r'\$\.results\[(\d+)\]',loc).group(1))
            z=json.loads(inp[name])['results'][idx]
            require(w(z['id'])==wr and 'referenced_works' not in z and sha(inp[name])==x['sha256'],'Campo/identidad raw incorrectos')
            if t['doi_historico']:require(z.get('doi','').removeprefix('https://doi.org/')==t['doi_historico'],'DOI raw incorrecto')
        elif st=='CAMPO_AUSENTE_EN_PROYECCION_NO_RAW_PROPIO':
            # La pertenencia W se reproduce desde censo versionado; el objeto local
            # es opcional, no se intenta afirmar falta absoluta de campo en el repo.
            require(check_w(wr) and x['localizador'].startswith('projection.json '),'Proyección no acreditable')
            if projection:
                idx=int(re.fullmatch(r'projection\.json \$\.pilot\[(\d+)\]',x['localizador']).group(1));z=json.loads(projection)['pilot'][idx]
                require(w(z['id'])==wr and 'referenced_works' not in z and sha(projection)==x['sha256'],'Proyección local alterada')
        else:raise ValueError('Estado delta desconocido')
        expected_stats[st]+=1
    require(expected_stats=={'LISTA_EXPLICITA_NO_VACIA':2,'CAMPO_AUSENTE_EN_RAW_EXACTO':10,'CAMPO_AUSENTE_EN_PROYECCION_NO_RAW_PROPIO':7,'SIN_W_PROPIO':3},'Desglose delta22')
    akeys=('identidad','W_origen','W_destino','ordinal','cohorte_I','sha256_raw','localizador')
    require([tuple(a[k] for k in akeys) for a in arcs]==expected_arcs,'Aristas no reproducidas exactamente')
    require(len(arcs)==251 and len({(a['W_origen'],a['W_destino']) for a in arcs})==251 and len({a['W_destino'] for a in arcs})==249,'Cardinalidad aristas')
    inv=collections.defaultdict(list)
    for x in table(inp['inventory']):
        if x['id_openalex']:inv[w(x['id_openalex'])].append(x['identidad'])
    pairs=collections.defaultdict(set)
    names={'r1':'registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv','r2':'registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl','five':'registro-investigacion/replicacion/fase-1-roles/e05-entrantes-cinco-20261226/citing-pairs.csv'}
    for n in ('r1','five'):
        for r in table(inp[n]):pairs[(r['citing_openalex_id'],r.get('seed_id') or r.get('seed_openalex_id'))].add(names[n])
    for line in inp['r2'].splitlines():
        r=json.loads(line);pairs[(r['citing_work']['openalex_id'],r['seed_id'])].add(names['r2'])
    for a in arcs:
        require(a['cohorte_fija']=='|'.join(inv[a['W_destino']]),'Inventario exacto no reproducido')
        require(a['par_previo_local']=='|'.join(sorted(pairs[a['W_origen'],a['W_destino']])),'Par histórico no reproducido')
    for k,t in c.items():
        if k in h:group='HIST198'; st=h[k]['metadata_status']
        elif k in p58:group='POST380_58';st=p58[k]['estado_campo']
        else:group='DELTA22';st=d[k]['estado']
        wr=t['W_indice_controlado']
        explicit=st in ('EXPLICIT_NONEMPTY_LIST','EXPLICIT_EMPTY_LIST','LISTA_EXPLICITA_NO_VACIA','LISTA_EXPLICITA_VACIA')
        cond=('YA_LISTA_EXPLICITA' if explicit else 'RESERVA_SIN_W' if not wr else 'RESERVA_NO_CONSULTA' if t['estado'] in ('HTTP_429','INTENTO_DESCONOCIDO','PARCIAL') else 'W_CANDIDATA_CONDICIONAL_SALIENTE')
        require(f[k]==dict(identidad=k,W=wr,grupo=group,estado=st,condicion=cond),'Consolidado no reproducido '+k)
    require(collections.Counter(v['condicion'] for v in full)=={'YA_LISTA_EXPLICITA':32,'RESERVA_SIN_W':14,'RESERVA_NO_CONSULTA':2,'W_CANDIDATA_CONDICIONAL_SALIENTE':230},'Conteos de cola')
    require(set(q)=={k for k,v in f.items() if v['condicion']=='W_CANDIDATA_CONDICIONAL_SALIENTE'},'Cola pertenencia')
    require(len({x['W'] for x in queue})==230,'Cola duplicada')
    for k,x in q.items():require(x==dict(f[k],sha256_censo278=sha((P/'censo-salientes-278.csv').read_bytes())),'Huella/cola incorrecta')
    require(len(d402)==1 and d402[0]['identidad']=='W3135312249' and 'W3135312249' not in cws,'Delta402 no disjunto')
    dd=d402[0]; z=json.loads(inp['OPENALEX-ID-08.json'])['results'][90]
    require(w(z['id'])==dd['W'] and dd['doi_indice']==z['doi'].removeprefix('https://doi.org/') and 'referenced_works' not in z and dd['sha256_raw']==sha(inp['OPENALEX-ID-08.json']) and dd['git_blob']==blob(inp['OPENALEX-ID-08.json']),'Delta402 raw no reproducido')
    require(any(r['id']==dd['identidad'] and r['etapa2']=='I' for r in table(inp['pilot402'])),'Delta402 no inclusión')
    return {'insumos':len(inp),'delta22':len(d),'aristas':len(arcs),'censo':len(c),'cola':len(q),'delta402':1,'proyeccion_local_verificada':bool(projection),'resultado':'OK'}
def main():
    ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(required=True);g.add_argument('--base',type=pathlib.Path);g.add_argument('--repo',type=pathlib.Path);ap.add_argument('--projection',type=pathlib.Path);ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    m=json.loads((P/'manifest.json').read_text()); inp={}
    for x in m['insumos']:
        b=(a.base/x['ref']/x['path']).read_bytes() if a.base else subprocess.check_output(['git','-C',str(a.repo),'show',x['ref']+':'+x['path']])
        require(len(b)==x['bytes'] and sha(b)==x['sha256'] and blob(b)==x['blob'],'Insumo alterado '+x['key']);inp[x['key']]=b
    pr=a.projection.read_bytes() if a.projection else None
    if pr:require(sha(pr)==m['observacion_local_no_git']['sha256'],'SHA proyección local')
    args=[inp,read('censo-22.csv'),read('aristas-251.csv'),read('censo-salientes-278.csv'),read('cola-230.csv'),read('delta-402.csv'),pr]
    result=verify(*args)
    if a.self_test:
        import copy
        tests=[]
        for name,i,k,v in [('identidad',1,'W','W1'),('destino',2,'W_destino','W1'),('cola_reserva',4,'W','W50216991'),('delta402',5,'W','W1')]:
            arg=list(args); arg[i]=copy.deepcopy(arg[i]);arg[i][0][k]=v
            try:verify(*arg)
            except ValueError:tests.append(name)
            else:raise ValueError('Control negativo aceptado '+name)
        result['controles_negativos']=tests
    print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
