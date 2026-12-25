#!/usr/bin/env python3
"""Control local de conservación parcial; no recupera ni reconstruye fuentes."""
import argparse,collections,copy,hashlib,json,pathlib,re
def req(ok,msg):
    if not ok: raise ValueError(msg)
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def safe_path(p):
    q=pathlib.PurePosixPath(p)
    req(not q.is_absolute() and '..' not in q.parts and '\\' not in p,'ruta fuera de paquete')
    return p
def verify(m,read):
    req(m['schema']=='partyrole-conservacion-194-195-196-v1','schema')
    rows=m['rutas']
    req(len(rows)==33 and len({x['ruta_original'] for x in rows})==33,'33 únicas')
    req(collections.Counter(x['pr'] for x in rows)=={194:11,195:11,196:11},'PR por ruta')
    req(collections.Counter(x['estado'] for x in rows)=={'EXACTO_HISTORICO':22,'DERIVADO_PUBLICO':5,'REFERENCIA_SIN_COPIA':6},'clases')
    req(all(re.fullmatch(r'[a-f0-9]{40}',x['head_original']) and re.fullmatch(r'[a-f0-9]{40}',x['blob_original']) and x['p1']=='ABIERTO_NO_RESUELTO_COPIA_FUENTES_PRIMARIAS' for x in rows),'anclas y límites')
    def anchored(f):
        p=safe_path(f['path']);b=read(p)
        req(len(b)==f['bytes'] and blob(b)==f['blob_git'] and hashlib.sha256(b).hexdigest()==f['sha256'],'hash '+p)
        return b
    refs=anchored(m['referencias_archivo'])
    r=json.loads(refs)['referencias']
    req(len(r)==6 and len({x['ruta_original'] for x in r})==6,'referencias únicas')
    copied=set(); used_refs=set()
    banned_fields={'sha256_respuesta','sha256_control_privado','sha256_copia','bytes_copia','localizador_logico','inventario_privado','localizacion_custodia_privada','identificador_logico','inventario_logico','sha256_inventario_verificado','abstract_inverted_index','api_key'}
    def examine_derivative(v):
        if isinstance(v,dict):
            req(not (set(v)&banned_fields),'campo reservado')
            for z in v.values():examine_derivative(z)
        elif isinstance(v,list):
            for z in v:examine_derivative(z)
    hist_count=0
    for x in rows:
        y=x['resultado']
        if x['estado']=='REFERENCIA_SIN_COPIA':
            req(y['path']==m['referencias_archivo']['path'] and type(y['index']) is int and 1<=y['index']<=6,'índice referencia')
            v=r[y['index']-1]
            req(y['index'] not in used_refs,'referencia duplicada'); used_refs.add(y['index'])
            req((v['pr'],v['head'],v['ruta_original'],v['blob_git'])==(x['pr'],x['head_original'],x['ruta_original'],x['blob_original']),'referencia exacta')
            continue
        b=anchored(y);p=y['path'];req(p not in copied,'archivo duplicado');copied.add(p)
        txt=b.decode('utf-8')
        req(not re.search(r'/(?:workspace|tmp|home/agent|Users|private/var|agent_notes)/',txt),'ruta absoluta privada')
        req(not re.search(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',txt),'contacto')
        if x['estado']=='EXACTO_HISTORICO':
            req(p.startswith('historicos/') and blob(b)==x['blob_original'],'exacto')
            if p.endswith('/records.jsonl'):
                entries=[json.loads(z) for z in txt.splitlines() if z]
                req(len(entries)==30 and all(z['formal_inclusion']==('not_decided' if x['pr']==194 else 'not decided') for z in entries),'registros históricos no adjudicados')
                req(all(not ({'abstract_inverted_index','abstract','raw_private'}&set(z)) for z in entries),'no abstract íntegro')
                hist_count+=len(entries)
        else:
            req(x['estado']=='DERIVADO_PUBLICO' and p.startswith('derivados/') and blob(b)!=x['blob_original'],'derivado distinto')
            if p.endswith('.json'):examine_derivative(json.loads(txt))
    req(hist_count==90 and len(copied)==27 and len(used_refs)==6,'cobertura paquete')
    return {'rutas':33,'exactos':22,'derivados':5,'referencias':6,'archivos_conservacion':28,'records_historicos':90,'P1_abiertos':3,'fuentes_originales_recuperadas':0,'nuevas_decisiones':0}
def negatives(m,read):
    tests=[('exacto',lambda a:a['rutas'][0].update(blob_original='0'*40)),('P1',lambda a:a['rutas'][0].update(p1='RESUELTO')),('ruta',lambda a:a['rutas'][0]['resultado'].update(path='../fuera')),('duplicacion',lambda a:a['rutas'][1].update(ruta_original=a['rutas'][0]['ruta_original'])),('referencia',lambda a:next(x for x in a['rutas'] if x['estado']=='REFERENCIA_SIN_COPIA')['resultado'].update(index=99)),('clase',lambda a:next(x for x in a['rutas'] if x['estado']=='DERIVADO_PUBLICO').update(estado='EXACTO_HISTORICO'))]
    for n,change in tests:
        a=copy.deepcopy(m);change(a)
        try:verify(a,read)
        except (ValueError,KeyError): pass
        else:raise AssertionError(n)
    return [n for n,_ in tests]
def main():
    p=argparse.ArgumentParser();p.add_argument('--paquete',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');a=p.parse_args()
    root=a.paquete.resolve()
    m=json.loads((root/'manifiesto-preservacion.json').read_bytes())
    def read(p):return (root/safe_path(p)).read_bytes()
    out=verify(m,read)
    if a.self_test:out['negativos']=negatives(m,read)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
