#!/usr/bin/env python3
"""Control local de disposición documental; no consulta fuentes ni Git."""
import argparse
import collections
import copy
import csv
import hashlib
import io
import json
from pathlib import Path

FIELDS = ('clave','origen','nivel_evidencia','accion_documental_no_dictamen',
          'estado_piloto_congelado','marca_inventario_historica','ancla_publica','fila_csv')
DEFINITIVAS = {'I','E1','E2','D'}

def req(test,msg):
    if not test:
        raise ValueError(msg)

def sha(b):
    return hashlib.sha256(b).hexdigest()

def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()

def parse(b):
    return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))

def canonical_rows(rows):
    return ''.join(json.dumps({k:str(v) for k,v in x.items()},ensure_ascii=False,
                              sort_keys=True,separators=(',',':'))+'\n'
                   for x in sorted(rows,key=lambda x:x['clave'])).encode()

def verify(rows,m,inv,pil):
    req(len(rows)==1791,'conteo 1791')
    req(all(tuple(x)==FIELDS for x in rows),'campos')
    keys=[x['clave'] for x in rows]
    req(len(set(keys))==len(keys),'clave duplicada')
    req(keys==sorted(keys),'orden canónico')
    i={x['identidad']:(n,x) for n,x in enumerate(inv,2)}
    p={x['id']:(n,x) for n,x in enumerate(pil,2)}
    req(len(i)==len(inv)==1969 and len(p)==len(pil)==572,'identidad fuente')
    ext=set(m['externas_fuera_del_universo'])
    req(ext=={'W4415532933','W3154360074','W7152552949','W7225742120'},'externas')
    req(all(k in p and p[k][1]['etapa2']=='I' for k in ext),'cuatro I externas')
    hist={k:x for k,(_,x) in p.items() if k not in ext}
    definitive={k for k,x in hist.items() if (x['etapa2'] or x['etapa1']) in DEFINITIVAS}
    universe=set(i)|set(hist)
    req(len(hist)==568 and len(universe)==2346 and len(definitive)==555,'universo/definitivas')
    req(set(keys)==universe-definitive,'identidad exacta de saldo')
    origins=collections.Counter(x['origen'] for x in rows)
    req(origins=={'UNION1659':1659,'COMPLEMENTO132':132},'partición')
    for g in origins:
        sub=[x for x in rows if x['origen']==g]
        req(collections.Counter(x['nivel_evidencia'] for x in sub)==m['niveles_por_origen'][g],'nivel')
        req(collections.Counter(x['accion_documental_no_dictamen'] for x in sub)==m['acciones_por_origen'][g],'acción')
    for x in rows:
        k=x['clave']; a=k in hist and hist[k]['etapa2']=='A'
        req(x['estado_piloto_congelado']==('A' if a else 'SIN_FILA'),'estado piloto')
        req((a or k not in hist),'sin definitiva')
        n,src=p[k] if a else i[k]
        req(x['ancla_publica']==('PILOTO_CONGELADO' if a else 'INVENTARIO1969') and int(x['fila_csv'])==n,'ancla fila')
        mark='NO_APLICA' if a else ('D_NO_FORMAL' if src['decision_actual']=='D' else 'P')
        req(x['marca_inventario_historica']==mark,'marca inventario')
    req(collections.Counter(x['estado_piloto_congelado'] for x in rows)=={'A':13,'SIN_FILA':1778},'13 A')
    req(collections.Counter(x['marca_inventario_historica'] for x in rows)=={'P':1737,'D_NO_FORMAL':41,'NO_APLICA':13},'marcas históricas')
    expected={'universo':2346,'piloto_total':572,'piloto_historico':568,'inventario_total':1969,'definitivas_historicas':555,'pendientes_historicos':1791,'A_formales_preexistentes':13,'P_pendientes_sin_fila':1778,'D_historicos_no_formales_en_inventario':41}
    req(m['conteos']==expected and m['origenes']==dict(origins) and m['interseccion_1659_132']==0 and m['decisiones_nuevas']==0,'conteos manifiesto')
    req(sha(('\n'.join(keys)+'\n').encode())==m['identidades_sha256'],'huella identidades')
    req(sha(canonical_rows(rows))==m['filas_canonicas_sha256'],'huella filas')
    delta=m['delta_condicional']
    req(set(delta['identidades'])=={'W4411095839','W4389238056'} and set(delta['identidades'])<=set(keys),'delta')
    req(delta['propuesta']=='E1' and delta['proyeccion_si_ambas_E1_formales_exactas']=={'definitivas_historicas':557,'pendientes_historicos':1789},'delta proyección')
    return {'universo':len(universe),'definitivas_historicas':len(definitive),'saldo':len(rows),
            'origenes':dict(origins),'interseccion':0,'A_formales':13,'sin_fila':1778,
            'D_no_formales':41,'decisiones_nuevas':0}

def tests(rows,m,inv,pil):
    neg=[]
    cases={}
    x=copy.deepcopy(rows);x[0]['clave']=x[1]['clave'];cases['duplicado']=(x,m)
    n=copy.deepcopy(m);n['conteos']['pendientes_historicos']=1790;cases['ajuste_conteo']=(rows,n)
    cases['eliminacion']=(rows[1:],m)
    x=copy.deepcopy(rows);x[0]['clave']='W999999999999';x.sort(key=lambda v:v['clave']);cases['identidad_erronea']=(x,m)
    x=copy.deepcopy(rows);x[0]['fila_csv']=str(int(x[0]['fila_csv'])+1);cases['fila_ancla_erronea']=(x,m)
    x=copy.deepcopy(rows);x[0]['accion_documental_no_dictamen']='I';cases['dictamen_nuevo']=(x,m)
    for name,(rr,mm) in cases.items():
        try:verify(rr,mm,inv,pil)
        except (ValueError,KeyError):neg.append(name)
        else:raise AssertionError('negativo no rechazado: '+name)
    return neg

def main():
    a=argparse.ArgumentParser()
    a.add_argument('--paquete',type=Path,required=True)
    a.add_argument('--inventario',type=Path,required=True)
    a.add_argument('--piloto-congelado',type=Path,required=True)
    a.add_argument('--piloto-post288',type=Path,required=True)
    a.add_argument('--ledger',type=Path)
    a.add_argument('--semantica',type=Path)
    a.add_argument('--self-test',action='store_true')
    z=a.parse_args()
    m=json.loads((z.paquete/'manifiesto.json').read_text(encoding='utf-8'))
    b=(z.paquete/m['csv']['file']).read_bytes()
    req(len(b)==m['csv']['bytes'] and sha(b)==m['csv']['sha256'] and blob(b)==m['csv']['git_blob'],'integridad CSV')
    inv=z.inventario.read_bytes();pil=z.piloto_congelado.read_bytes()
    req(blob(inv)==m['anclas']['INVENTARIO1969']['blob'],'ancla inventario exacta')
    req(blob(pil)==m['anclas']['PILOTO_CONGELADO']['blob'],'ancla piloto congelado exacta')
    res=verify(parse(b),m,parse(inv),parse(pil))
    res['anclas_bytes']=['INVENTARIO1969','PILOTO_CONGELADO']
    res['anclas_documentales_sin_bytes']=[]
    for key,path in [('LEDGER_REFERENCIA_HISTORICA',z.ledger),('SEMANTICA_REFERENCIA_HISTORICA',z.semantica)]:
        if path is None:res['anclas_documentales_sin_bytes'].append(key)
        else:
            req(blob(path.read_bytes())==m['anclas'][key]['blob'],'ancla '+key)
            res['anclas_bytes'].append(key)
    admin=json.loads((z.paquete/m['delta_administrativo']['file']).read_text(encoding='utf-8'))
    por_clave={x['identidad']:x for x in parse(inv)}
    keys={x['clave'] for x in parse(b)}
    rr=admin['registros']
    req(admin['snapshot_filas']==1791 and admin['efecto_saldo']==admin['decisiones_nuevas']==0 and len(rr)==4,'delta administrativo')
    expected={'SRC-S-0275':(1,200),'W4413038758':(1,403),'W3047838942':(0,None),'W4391508806':(0,None)}
    req({x['clave']:(x['aperturas'],x['http']) for x in rr}==expected,'delta administrativo identidades/HTTP')
    for x in rr:
        q=por_clave[x['clave']]
        req(x['clave'] in keys and x['w']==q['id_openalex'] and x['doi']==q['doi'],'delta administrativo ancla')
        req(x['estado']=='P_SIN_DECISION_NUEVA' and not(x['pdf_verificado'] or x['licencia_documento_verificada'] or x['lectura_conceptual']),'delta administrativo estado')
    res['delta_administrativo']={'aperturas':2,'diferidas_sin_apertura':2,'efecto_saldo':0}
    post=z.piloto_post288.read_bytes()
    req(blob(post)==m['anclas']['PILOTO_POST288']['blob'],'ancla piloto post288')
    post_rows=parse(post)
    delta=json.loads((z.paquete/m['delta_real']['file']).read_text(encoding='utf-8'))
    old={x['id']:x for x in parse(pil)}
    new={x['id']:x for x in post_rows}
    expected_delta={'W4411095839':('P','E1'),'W4389238056':('E1','')}
    req(len(old)==572 and len(new)==len(post_rows)==574 and all(new.get(k)==v for k,v in old.items()),'filas anteriores post288')
    req(set(new)-set(old)==set(expected_delta) and set(expected_delta)<=keys,'delta claves #288')
    req({k:(new[k]['etapa1'],new[k]['etapa2']) for k in expected_delta}==expected_delta,'E1 etapa #288')
    req({x['clave']:(x['etapa1'],x['etapa2']) for x in delta['registros']}==expected_delta and all(x['decision']=='E1' for x in delta['registros']),'delta declarado')
    req(delta['piloto_antes_blob']==blob(pil) and delta['piloto_despues_blob']==blob(post) and delta['main']==m['anclas']['PILOTO_POST288']['base'],'delta anclas')
    req(delta['historico_antes']=={'definitivas':555,'pendientes':1791} and delta['historico_despues']=={'definitivas':557,'pendientes':1789} and delta['efecto_nuevo_expediente']==0,'delta saldo')
    req(delta['filas_antes']==572 and delta['filas_despues']==574 and delta['filas_previas_modificadas']==delta['filas_previas_eliminadas']==0,'delta recuento')
    res['anclas_bytes'].append('PILOTO_POST288')
    res['delta_real']={'main':delta['main'],'PR':288,'E1_formales_previas':2,'saldo_post288':1789,'snapshot_conservado':1791,'decisiones_nuevas_en_este_expediente':0}
    if z.self_test:res['negativos_rechazados']=tests(parse(b),m,parse(inv),parse(pil))
    print(json.dumps(res,ensure_ascii=False,sort_keys=True,indent=2))

if __name__=='__main__':main()
