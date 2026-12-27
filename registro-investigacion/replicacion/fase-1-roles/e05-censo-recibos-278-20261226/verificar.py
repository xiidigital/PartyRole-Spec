#!/usr/bin/env python3
"""Valida el censo congelado #394 a partir de blobs versionados; no consultas."""
import argparse,csv,hashlib,io,json,pathlib,re,subprocess,collections,copy
D=pathlib.Path(__file__).resolve().parent
MAN=json.loads((D/'manifest.json').read_text(encoding='utf-8'))
PR_PATHS={
382:'e05-dock-i-20261226',
383:'e05-capitulos-state-capability-20261226',
384:'e05-trece-dictamenes-20261226',
385:'e05-cinco-I-gestiones89-20261226',
387:'e05-seis-dictamenes-20261226',
388:'e05-dieciseis-gestiones97-20261226',
389:'e05-once-gestiones56-20261226',
390:'e05-once-gestiones65-20261226',
391:'e05-adenda-resumen-exacto-20261226',
393:'e05-siete-cribado420-20261226',
394:'e05-cinco-capitulos-fort-20261226'
}
PHASE='registro-investigacion/replicacion/fase-1-roles/'
INV=PHASE+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
SEM=PHASE+'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'
CENSO=PHASE+'e05-censo-recibos-220-20261226/recibos-220.csv'
PILOT='registro-investigacion/piloto.csv'
def check(ok,why):
    if not ok: raise ValueError(why)
def decode(b):
    return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline='')))
def load_csv(name):
    return decode((D/name).read_bytes())
def read_inputs(root,worktree):
    out={}
    for item in MAN['inputs']:
        p=item['path']
        b=(root/p).read_bytes() if worktree else subprocess.check_output(['git','-C',str(root),'show',MAN['commit']+':'+p])
        check(len(b)==item['bytes'], ('bytes',p))
        check(hashlib.sha256(b).hexdigest()==item['sha256'],('sha256',p))
        check(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==item['blob'],('git blob',p))
        out[p]=b
    return out
def validate(data,rows,pending,queue,reserves,search):
    p=decode(data[PILOT])
    c=decode(data[CENSO])
    inv={x['identidad']:x for x in decode(data[INV])}
    sem={x['identidad']:x for x in decode(data[SEM])}
    check(len(p)==855,'filas piloto')
    check(len(c)==220,'censo220')
    old={x['identidad_piloto']:x for x in c}
    check(len(old)==220,'censo220 identidades')
    check(sum(x['estado_recibo']=='TERMINAL' for x in c)==182,'terminales previos')
    check(len({x['w_controlado'] for x in c if x['estado_recibo']=='TERMINAL'})==182,'W terminales previos')
    check(sum(bool(x['estado_censo198']) for x in c)==198,'censo histórico 198')
    check(sum(x['estado_censo198']=='TERMINAL' for x in c)==178,'censo histórico 178 terminales')
    wanted=[(n,x) for n,x in enumerate(p,2) if x['etapa2']=='I']
    check(len(wanted)==len(rows)==278,'I 278')
    check(len({r['identidad'] for r in rows})==278,'identidades únicas')
    check([(int(r['ordinal_piloto394']),r['identidad']) for r in rows]==[(n,x['id']) for n,x in wanted],'pertenencia literal piloto y ordinales')
    origins={}
    for pr,folder in PR_PATHS.items():
        path=PHASE+folder+'/pilot-addendum.csv'
        for n,x in enumerate(decode(data[path]),2):
            if x['etapa2']=='I':
                check(x['id'] not in origins,'adenda duplicada')
                origins[x['id']]=(pr,path,n)
    check(len(origins)==58,'delta 58 literal')
    check(set(origins)=={r['identidad'] for r in rows}-set(old),'delta coincide exactamente')
    for (_,x),r in zip(wanted,rows):
        k=x['id'];o=old.get(k);v=inv.get(k,{});s=sem.get(k,{})
        if o:
            check(r['origen']=='CENSO220_PR380' and r['pr_origen']=='380',('origen histórico',k))
            for target,source in [('estado','estado_recibo'),('W_indice_controlado','w_controlado'),('estado_censo198','estado_censo198'),('observado','filas_observadas'),('declarado','total_declarado'),('W_relacionado_no_transferible','w_relacionado_no_transferible')]:
                check(r[target]==o[source],('traslado',k,target))
            check(r['traza']==o['ancla']+' · '+o['localizador'],('traza histórica',k))
            check(r['doi_historico']==v.get('doi',''),('doi histórico',k))
        else:
            pr,path,n=origins[k]
            check(r['origen']=='I_DELTA_POST380' and r['pr_origen']==str(pr),('origen delta',k))
            check(r['traza']==path+' · registro '+str(n),('traza delta',k))
            check(r['estado']=='SIN_RECIBO_ACREDITADO',('no fabricar recibo',k))
            check(not r['estado_censo198'] and not r['observado'] and not r['declarado'],('no fabricar totales',k))
            found=re.search(r'W\d+',x['motivo'])
            w=k if re.fullmatch(r'W[0-9]+',k) else s.get('id_openalex_respuesta') or v.get('id_openalex') or (found.group() if found else '')
            check(r['W_indice_controlado']==w,('W controlado',k))
            if k.startswith('SRC') and w:check(w in x['motivo'],('alias anclado en dictamen',k))
            check(r['doi_historico']==(v.get('doi') or s.get('doi_respuesta_primario','')),('DOI delta',k))
            if r['W_relacionado_no_transferible']:
                check(r['W_relacionado_no_transferible'] in x['motivo']+' '+x['motivo_etapa2'],('W relacionado no transferible',k))
        state=r['estado'];w=r['W_indice_controlado']
        expected='CONSERVAR_TERMINAL' if state=='TERMINAL' else ('RESERVA_NO_NUEVA_CONSULTA' if not w or state in ('INTENTO_DESCONOCIDO','HTTP_429','NO_EJECUTADA_TRAS_429','PARCIAL') else 'CANDIDATO_EXACTO_CONDICIONAL')
        check(r['proxima_accion']==expected,('reserva no reintentar',k))
    check(pending==[x for x in rows if x['estado']!='TERMINAL'] and len(pending)==96,'96 sin terminal')
    check(queue==[x for x in pending if x['proxima_accion']=='CANDIDATO_EXACTO_CONDICIONAL'] and len(queue)==71,'71 cola')
    check(reserves==[x for x in pending if x['proxima_accion']=='RESERVA_NO_NUEVA_CONSULTA'] and len(reserves)==25,'25 reservas')
    check(not ({x['identidad'] for x in queue}&{x['identidad'] for x in reserves}),'cola disjunta')
    check(len({x['W_indice_controlado'] for x in queue})==71,'W cola distintos')
    terminal={x['W_indice_controlado'] for x in rows if x['estado']=='TERMINAL'}
    check(not terminal&{x['W_indice_controlado'] for x in pending},'sin herencia terminal literal')
    delta=[x for x in rows if x['origen']=='I_DELTA_POST380']
    check([(x['identidad'],x['W_indice_controlado']) for x in search]==[(x['identidad'],x['W_indice_controlado']) for x in delta],'rastreo suplementario 58')
    expected_res=collections.Counter({'SIN_RECIBO_ACREDITADO':11,'SIN_W_EXACTO':3,'NO_EJECUTADA_TRAS_429':8,'HTTP_429':1,'PARCIAL':1,'INTENTO_DESCONOCIDO':1})
    check(collections.Counter(x['estado'] for x in reserves)==expected_res,'tipos de reserva')
    return {'I':len(rows),'terminal':len(terminal),'sin_terminal':len(pending),'cola':len(queue),'reservas':len(reserves),'delta':len(delta),'censo_anterior':len(c),'historico':'178/198'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True,type=pathlib.Path);ap.add_argument('--worktree',action='store_true',help='usar árbol de archivos congelado, comprobando hashes en vez de git show');ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    d=read_inputs(a.repo,a.worktree)
    r=load_csv('censo-278.csv');p=load_csv('sin-terminal-96.csv');q=load_csv('cola-w-condicional-71.csv');v=load_csv('reservas-25.csv');s=load_csv('rastreo-indiciario-58.csv')
    result=validate(d,r,p,q,v,s)
    if a.self_test:
        tests=[]
        for label,field,value in [('identidad','identidad','W999999999999'),('estado','estado','TERMINAL'),('W','W_indice_controlado','W999999999999'),('origen','pr_origen','999')]:
            bad=copy.deepcopy(r); index=next(i for i,x in enumerate(bad) if x['origen']=='I_DELTA_POST380');bad[index][field]=value
            try:validate(d,bad,p,q,v,s)
            except ValueError: tests.append(label)
            else:raise ValueError(('control negativo no rechazado',label))
        badq=copy.deepcopy(q);badq[0]=v[0]
        try:validate(d,r,p,badq,v,s)
        except ValueError:tests.append('reserva-en-cola')
        else:raise ValueError('reserva aceptada')
        result['negativos_rechazados']=tests
    print(json.dumps(result,ensure_ascii=False,sort_keys=True))
if __name__=='__main__':main()
