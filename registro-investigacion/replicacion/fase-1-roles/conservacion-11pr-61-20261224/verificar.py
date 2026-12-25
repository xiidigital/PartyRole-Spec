#!/usr/bin/env python3
"""Verificación offline de la conservación parcial, sin Git, red ni adjudicación."""
import argparse,collections,copy,csv,hashlib,io,json,pathlib,re
BASE='f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b'
ANCHORS={
'inventario-origen.tsv':'9f9d390ff8f353b816f02d8783daa914b823e7db38892b2ad9edb625fce8a259',
'mapa-clasificacion-origen.tsv':'4544c734bff4863e97ddd7194c2146018c514c80553eef9f501dff94dcbb99b9',
'union-identidades-origen.tsv':'ec13a0038c9841cb684ae3e0f76ad85c146e5baa438050d1afc58cf8f746d64f'}
CATS={'EXACTO_CANDIDATO':40,'DERIVADO':10,'VERIFICADOR_ADAPTAR':3,'REFERENCIA':4,'RESCATE':4}
STATUS={'SIN_FILA':260,'E1':4,'I':22,'D':1,'A':3}
COMMON={'STATUS.md','incidencias/indice.md','registro-investigacion/bitacora-sesiones.md','ref/README.md','02-bibliografia/fuentes.csv','02-bibliografia/registro-fuentes.md'}
MICRO_EXPECTED=[50,58,91,92,93,96,109,236,256,284,369]
def req(x,msg):
    if not x: raise ValueError(msg)
def blob(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()
def safe(p):
    q=pathlib.PurePosixPath(p)
    req(p and not q.is_absolute() and '..' not in q.parts and '\\' not in p,'ruta insegura')
    return p
def tsv(b): return list(csv.DictReader(io.StringIO(b.decode('utf8')),delimiter='\t'))
def key(x): return (int(x['pr']),x['path'])
def objread(read,x):
    p=safe(x['ruta']); req(p.startswith('objetos/'),'fuera almacén')
    b=read(p); req(len(b)==x['bytes'] and blob(b)==x['blob_git'] and sha(b)==x['sha256'],'hash objeto')
    txt=b.decode('utf8')
    req(not re.search(r'/(?:workspace/shared|agent_notes/|tmp/partyrole|home/agent/)|[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}|authorization:\s*bearer\s+[\w.-]{8,}|x-amz-signature=|BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY',txt,re.I),'objeto con dato reservado')
    req(not re.search(r'"abstract_inverted_index"\s*:|/s/|as attorney.in.fact for|\b\d{10}-\d{2}-\d{6}\b|sec\.gov/Archives',txt,re.I),'índice o firma nominal')
    return b
def verify(m,objs,heads,common,union,read):
    req(m['base_auditoria']==BASE,'base auditoría')
    for p,h in ANCHORS.items(): req(sha(read(p))==h,'ancla '+p)
    inv=tsv(read('inventario-origen.tsv'));cl=tsv(read('mapa-clasificacion-origen.tsv'))
    a={(int(z['PR']),z['RUTA']):z for z in inv};b={(int(z['PR']),z['RUTA_ORIGEN']):z for z in cl}
    rows=m['rutas']; r={key(x):x for x in rows}
    req(len(rows)==len(r)==len(a)==len(b)==61 and r.keys()==a.keys()==b.keys(),'61 rutas exactas')
    req(len({x['blob'] for x in rows})==57,'57 blobs')
    req(collections.Counter(x['cat'] for x in rows)==CATS,'categorías')
    head={x['pr']:x for x in heads['heads']}
    req(heads['base_auditoria']==BASE and len(head)==11,'11 heads')
    used={};originals=collections.defaultdict(list);withobj=collections.Counter()
    for k,x in r.items():
        aa=a[k];bb=b[k]
        req(x['blob']==aa['BLOB_RAMA']==bb['BLOB_PUBLICO'] and x['head']==bb['HEAD'] and x['cat']==bb['CATEGORIA_PROVISIONAL'] and x['clase']==bb['CLASE_ORIGEN'],'origen exacto')
        req(head[x['pr']]['head']==x['head'] and head[x['pr']]['estado_auditoria']=='P1_ABIERTO','head o P1 histórico')
        req(x['adjudicacion']==bb['ADJUDICACION']=='NO_NUEVA_DECISION' and x['p1']=='ABIERTO','nueva decisión o falso cierre')
        originals[x['blob']].append((x['pr'],x['path'],x['categoria_final'],x['objeto_local']['ruta'] if x['objeto_local'] else None))
        y=x['objeto_local'];cat=x['cat']
        if cat=='EXACTO_CANDIDATO':
            req(x['categoria_final']=='CONSERVAR_EXACTO' and x['estado_copia_original']=='ARTEFACTO_VERSIONADO_EXACTO_NO_FUENTE' and y and y['blob_git']==x['blob'] and y['ruta'].startswith('objetos/exactos/'),'exacto falso')
        elif cat=='DERIVADO':
            req(x['categoria_final']=='NOTA_DERIVADA' and x['estado_copia_original']=='DERIVADO_NO_EQUIVALENTE' and y and y['blob_git']!=x['blob'] and y['ruta'].startswith('objetos/derivados/'),'derivado falso')
        elif cat=='RESCATE':
            req(x['categoria_final']=='REFERENCIA_RESCATE_SEPARADO' and not y and x['referencia_rescate'],'rescate duplicado')
        else:
            req(x['categoria_final']=='REFERENCIA_HISTORICA' and x['estado_copia_original']=='ORIGINAL_NO_INCLUIDO' and (not y or y['ruta'].startswith('objetos/referencias/') and y['blob_git']!=x['blob']),'referencia falsa')
        if y:
            p=y['ruta'];withobj[p]+=1
            if p not in used: used[p]=y;objread(read,y)
            else:req(y==used[p] and cat=='EXACTO_CANDIDATO','colisión destino')
    req(len(used)==50 and sum(withobj.values())==53,'50 objetos/53 rutas')
    req(collections.Counter(p.split('/')[1] for p in used)=={'exactos':37,'derivados':10,'referencias':3},'objetos por clase')
    req(sorted(v for v in withobj.values() if v>1)==[2,2,2],'deduplicación exacta')
    req(all(not p.lower().endswith('.pdf') for p in used),'PDF en consolidación')
    objmap={z['blob_original']:sorted((q['pr'],q['ruta'],q['estado'],q['objeto_local']) for q in z['rutas']) for z in objs['objetos']}
    req(len(objmap)==objs['originales_distintos']==57 and objs['objetos_locales']==50 and objmap=={k:sorted(v) for k,v in originals.items()},'grupo de blobs')
    req(common['base_auditoria']==BASE and len(common['rutas'])==6 and {z['ruta'] for z in common['rutas']}==COMMON,'maestros')
    req(all(z['estado']=='SIN_MODIFICACION_COMUN' and z['candidato'] is None for z in common['rutas']),'maestro modificado')
    raw=tsv(read('union-identidades-origen.tsv'));u=union['filas'];ur={x['w']:x for x in u}
    req(union['base_auditoria']==BASE and len(raw)==len(u)==len(ur)==290 and union['unicas']==290,'290 W')
    for z in raw:
        x=ur[z['W']];req((x['doi'] or '')==z['DOI'] and x['estado_piloto_en_corte_f6baddd']==z['ESTADO_PILOTO'] and x['origenes_pr_ordinal']==z['ORIGENES_PR_ORDINAL'] and x['accion']=='NINGUNA_NUEVA_DECISION','estado histórico alterado')
    req(collections.Counter(x['estado_piloto_en_corte_f6baddd'] for x in u)==STATUS and union['estado_piloto_snapshot']==STATUS,'estado piloto')
    return {'rutas':61,'blobs_originales':57,'heads':11,'exactas':40,'derivadas':10,'referencias_verificadores':3,'referencias':4,'rescates_separados':4,'objetos_locales':50,'objetos_exactos':37,'objetos_derivados':10,'notas_referencia':3,'unicas_W':290,'sin_fila_piloto':260,'existentes_definitivas':27,'existentes_A':3,'maestros_sin_cambio':6,'P1_abiertos':11,'decisiones_nuevas':0}
def extras(read,union):
    mar=json.loads(read('marco-preflight/referencias-alias.json'))['filas']
    req(len(mar)==13 and sum(x['alias_sin_copia_repetida'] for x in mar)==3,'marco')
    for x in mar:
        b=read(safe(x['destino']));req(len(b)==x['bytes'] and blob(b)==x['blob_git'] and sha(b)==x['sha256'],'hash marco')
    a=json.loads(read('anexos/R2-11/manifiesto-enlace.json'))
    req(a['estado']=='MICROANEXO_LOCAL_SEPARADO_SIN_NUEVA_DECISION' and len(a['archivos'])==5,'anexo')
    for f in a['archivos']:
        b=read(safe(f['ruta']));req(len(b)==f['bytes'] and blob(b)==f['git_blob'] and sha(b)==f['sha256'],'hash anexo')
    m=json.loads(read('anexos/R2-11/microanexo-R2-11-20261224.json'));r=m['registros']
    req(len(r)==11 and len({z['w'] for z in r})==11 and sorted(z['ordinal_r2'] for z in r)==MICRO_EXPECTED,'micro 11')
    req({z['w'] for z in r}<={x['w'] for x in union['filas']},'anexo fuera de unión')
    req(all(z['estado_nuevo_propuesto']=='P_NO_ADJUDICADO' and not any(z[k] for k in ['cambia_estado_historico','decision_formal','solicitud_texto','cierre_administrativo']) for z in r),'microanexo cambió decisión')
    req(m['conteos']['singleton_http200']==6 and m['conteos']['reevaluaciones_archivadas']==5 and m['conteos']['I_nuevas']==m['conteos']['E1_nuevas']==0,'recuento anexo')
    return {'marco_archivos':13,'marco_alias_sin_duplicar':3,'microanexo_archivos':5,'microanexo_P_ya_en_union':11}
def negatives(arg,read):
    tests=[('ruta',lambda m,o,h,c,u:m['rutas'][0].update(path='falsa')),('blob',lambda m,o,h,c,u:m['rutas'][0].update(blob='0'*40)),('head',lambda m,o,h,c,u:h['heads'][0].update(head='0'*40)),('duplicado',lambda m,o,h,c,u:m['rutas'][1].update(path=m['rutas'][0]['path'],pr=m['rutas'][0]['pr'])),('categoría',lambda m,o,h,c,u:m['rutas'][0].update(cat='RESCATE')),('grupo_blob',lambda m,o,h,c,u:o['objetos'][0]['rutas'].clear()),('rescate',lambda m,o,h,c,u:next(x for x in m['rutas'] if x['cat']=='RESCATE').update(objeto_local=m['rutas'][0]['objeto_local'])),('maestro',lambda m,o,h,c,u:c['rutas'][0].update(candidato='nuevo')),('W',lambda m,o,h,c,u:u['filas'][1].update(w=u['filas'][0]['w'])),('dictamen',lambda m,o,h,c,u:u['filas'][0].update(accion='I_NUEVA')),('P1',lambda m,o,h,c,u:m['rutas'][0].update(p1='CERRADO')),('colisión',lambda m,o,h,c,u:m['rutas'][1].update(objeto_local=m['rutas'][0]['objeto_local']))]
    for name,mutate in tests:
        a=copy.deepcopy(arg);mutate(*a)
        try:verify(*a,read)
        except (ValueError,KeyError,TypeError):pass
        else:raise AssertionError(name)
    return [n for n,_ in tests]
def main():
    p=argparse.ArgumentParser();p.add_argument('--paquete',type=pathlib.Path,required=True);p.add_argument('--self-test',action='store_true');x=p.parse_args()
    root=x.paquete.resolve()
    read=lambda p:(root/safe(p)).read_bytes()
    names=['mapa-rutas.json','objetos.json','heads.json','comunes.json','union-identidades.json']
    args=[json.loads(read(n)) for n in names]
    out=verify(*args,read);out.update(extras(read,args[-1]))
    integ=json.loads(read('integridad-paquete.json'))['archivos'];req(len({x['ruta'] for x in integ})==len(integ),'inventario duplicado')
    expected_paths={x['ruta'] for x in integ}|{'integridad-paquete.json'}
    actual_paths={f.relative_to(root).as_posix() for f in root.rglob('*') if f.is_file()}
    req(actual_paths in (expected_paths,expected_paths|{'resultado-verificacion.json'}),'archivos extra o faltantes')
    for f in integ:
        b=read(f['ruta']);req(len(b)==f['bytes'] and blob(b)==f['blob_git'] and sha(b)==f['sha256'],'integridad '+f['ruta'])
    out['archivos_anclados']=len(integ)
    if x.self_test:out['negativos']=negatives(args,read)
    print(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
