"""Corte v1. Python 3.9+, biblioteca estándar y Git local, sin resolver enlaces."""
import argparse
import csv
import hashlib
import io
import json
import os
import subprocess
from collections import Counter
from pathlib import Path

BASE = '059b9adadd83736bbd2b179e86ba03e088183885'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
F = 'registro-investigacion/replicacion/fase-1-roles/'
C = 'e05-censo-17-16-20261227/'
U = 'e05-citas-propias-413-414-20261227/'
V = 'e05-citas-propias-415-20261227/'
S = 'e05-saldo419-posibles-20261227/'
PATHS = {
    'piloto': 'registro-investigacion/piloto.csv',
    'catalogo': '02-bibliografia/fuentes.csv',
    'propuesta': 'registro-investigacion/propuesta-corte-parcial-131.md',
    'protocolo': '01-protocolo-investigacion/protocolo-investigacion.md',
    'enmiendas': '01-protocolo-investigacion/enmiendas.md',
    'estado': 'STATUS.md',
    'inicio': F+'e05-salientes-indexadas-198-20261226/piloto-congelado-572.csv',
    'inv': F+'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv',
    'cohorte': F+'e05-cruce-5757-adenda52-20261227/salida/cohorte.csv',
    'enlaces': F+'conciliacion-saldo1653-20261226/conciliacion-96.csv',
    'saldo': F+S+'saldo/proyeccion-1549-SOLO-SI-419.csv',
    'base420': F+S+'README.md',
    'nota425': F+'ronda-cobertura-parcial-no-saturacion.md',
    'licencias': F+'e05-reservas-licencia43-20261227/ledger-43.csv',
    'externas': F+'e05-275-dos-controles-20261227/README.md',
    'reservas': F+C+'reservas-17.csv',
    'c289': F+C+'censo-289.csv',
    'c291': F+U+'censo-291.csv',
    'orea': F+V+'censo-292-solo-orea.csv',
    'rec2': F+U+'recibos.jsonl',
    'rec1': F+V+'recibos.jsonl',
    'delta': F+'e05-indice-rq-delta14-422-20261227/delta-14.csv',
}
PA = {'P','A'}
NEW = {'SRC-S-0234':'E2','W2408441917':'D','W3006834538':'I'}
ROUTES = {
    'CERRADA_RUTA_O_GESTION_SIN_NUEVA_VIA_ACREDITADA': 'ruta',
    'CERRADA_RUTA_LITERAL_HTTP_TERMINAL_NUEVA': 'ruta',
    'CIERRE_DOCUMENTAL_HISTORICO_OTRO_LIMITE': 'otro',
    'NO_NUEVO_CIERRE_A': 'A',
    'NO_CIERRE_ACCESO': 'sin_cierre',
}


def check(ok, label):
    if not ok:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def data():
    raw = {k: subprocess.check_output(['git','show',BASE+':'+p],cwd=ROOT,
                                     env=dict(os.environ,GIT_NO_LAZY_FETCH='1'))
           for k,p in PATHS.items()}
    tables = {}
    for k,p in PATHS.items():
        s = raw[k].decode('utf-8-sig')
        if p.endswith('.csv'):
            tables[k] = list(csv.DictReader(io.StringIO(s,newline='')))
        elif p.endswith('.jsonl'):
            tables[k] = [json.loads(l) for l in s.splitlines()]
    return raw,tables


def index(rows, field, n):
    d = {r[field]:r for r in rows}
    check(len(rows)==len(d)==n and all(d), 'unicidad '+field)
    return d


def export(header, rows):
    s = io.StringIO(newline='')
    w = csv.writer(s,lineterminator='\n')
    w.writerow(header.split())
    w.writerows(rows)
    return s.getvalue().encode()


def citations(t, inc, reverse):
    old = index(t['c289'],'piloto',289)
    c = index(t['c291'],'piloto',291)
    o = index(t['orea'],'piloto',292)
    plus = {'W2042468128','W2128189640'}
    last = {'W3006834538'}
    check(c.keys()==old.keys()|plus and o.keys()==c.keys()|last==inc,'universo I')
    check(all(old[k]==c[k]==o[k] for k in old),'antecedentes 289')
    for k in plus:
        check(o[k]['entrante']==o[k]['saliente']=='FUERA_DEL_EXPEDIENTE'
              and o[k]['w']==k,'marcadores ajenos')
    c.update({k:o[k] for k in last})
    for group,ids in [('rec2',plus),('rec1',last)]:
        receipts = index(t[group],'archivo',2*len(ids))
        for k in ids:
            check(c[k]==dict(piloto=k,w=k,entrante='TERMINAL',saliente='LISTA_NO_VACIA'),
                  'nuevas I')
            for i,code in enumerate(['LISTA','TERMINAL']):
                r = receipts.get(f'{k}-{i}.json',{})
                check(r.get('estado')==code and r['observadas']>=int(i==0),'recibo '+k)
    check(all(c[k]['w'] for k in c if c[k]['entrante']=='TERMINAL'
              or c[k]['saliente'].startswith('LISTA_')), 'campo acreditado sin W')
    check(Counter(r['saliente'] for r in c.values())==dict(
        LISTA_NO_VACIA=268, LISTA_VACIA=8, SIN_W_PROPIA=14,
        EXCLUIDA_INTENTO_DESCONOCIDO=1, EXCLUIDA_HTTP_429=1),'tipo de lista')
    ws = [r['w'] for r in c.values() if r['w']]
    check(len(ws)==len(set(ws))==278,'W propias')
    missing = index(t['reservas'],'piloto',17)
    incoming = {k for k,r in c.items() if r['entrante']=='TERMINAL'}
    outgoing = {k for k,r in c.items() if r['saliente'] in {'LISTA_VACIA','LISTA_NO_VACIA'}}
    check(inc-incoming==missing.keys() and all(c[k][f]==r[f] for k,r in missing.items()
          for f in ('entrante','saliente')), 'reservas')
    check((len(incoming),len(outgoing),len(incoming & outgoing))==(275,276,275)
          and outgoing-incoming=={'SRC-029'}, 'cruce de campos')
    check(len(incoming & reverse.keys())==254 and len(outgoing & reverse.keys())==255
          and c['SRC-029']['w']=='W2108234081','capas de citas')
    detail = []
    for k,r in sorted(c.items()):
        detail.append((k,reverse.get(k,''),'fija' if k in reverse else 'externa',
                       r['w'],r['entrante'],r['saliente'],int(k in incoming),
                       int(k in outgoing),'orea' if k in last else 'c291'))
    return export('piloto clave_fija capa W entrante saliente terminal lista ancla',detail)


def build(t):
    p = index(t['piloto'],'id',875)
    index(t['catalogo'],'id',402)
    initial = index(t['inicio'],'id',572)
    inv = index(t['inv'],'identidad',1969)
    hist = index(t['cohorte'],'identidad',2346)
    ext = set('W3154360074 W4415532933 W7152552949 W7225742120'.split())
    check(ext<=initial.keys() and (initial.keys()-ext)|inv.keys()==hist.keys(),'cohorte')
    check(len((initial.keys()-ext) & inv.keys())==191,'solapamiento')
    links = index(t['enlaces'],'identidad_historica',96)
    check(links.keys()<=hist.keys(),'enlace ajeno')
    keys = {k:k for k in hist}
    for k,r in links.items():
        dest = r['identidad_piloto']
        rule = r['tipo_enlace']
        expected = k if rule=='literal' else inv[k][{'inventario_W':'id_openalex',
                                                      'inventario_DOI':'doi'}[rule]]
        check(dest==expected and dest in p and (p[dest]['etapa2'] or p[dest]['etapa1'])
              ==r['dictamen_piloto'],'enlace de identidad')
        keys[k]=dest
    rev = {v:k for k,v in keys.items()}
    check(len(rev)==2346,'colisión de claves')
    s = index(t['saldo'],'clave',1549)
    fixed = {k:NEW.get(k,r['estado']) for k,r in hist.items()}
    check(all(hist[k]['estado']=='P' for k in NEW),'estados históricos')
    check({k for k in hist if fixed[k]!=hist[k]['estado']}==NEW.keys(),'delta')
    check({k for k,v in fixed.items() if v in PA}==s.keys(),'saldo exacto')
    check(Counter(fixed.values())==dict(P=1538,A=11,I=267,E1=490,E2=30,D=10),'estados')
    decisions = Counter()
    inc = set()
    for k,r in p.items():
        state = r['etapa2'] or r['etapa1']
        if state=='I':
            inc.add(k)
        if state=='D':
            check(r['duplicado_de'] in p and p[r['duplicado_de']]['etapa1']!='D','destino D')
        check(r['motivo_etapa2'] if r['etapa2'] else r['motivo'],'fundamento')
        if k in rev:
            check(fixed[rev[k]]==state,'piloto / cohorte')
        decisions[('fija' if k in rev else 'externa',r['etapa1'],r['etapa2'])]+=1
    check(all(keys[k] in p or v=='P' for k,v in fixed.items()),'decisión sin piloto')
    check(len(inc)==292 and len(inc & rev.keys())==267,'capas de I')
    for k,r in index(t['delta'],'W',14).items():
        check(k in inc and r['capa']==('FIJA' if k in rev else 'EXTERNA'),'delta 14')
    reasons = Counter()
    for k,r in s.items():
        reason = r['motivo_cientifico_actual']
        check(r['estado_414']==fixed[k] and reason.startswith(fixed[k]+'_'),'razón')
        reasons[(fixed[k],reason,ROUTES[r['cierre_acceso_actual']],r['manejo_admin_actual'])]+=1
    check(Counter(ROUTES[r['cierre_acceso_actual']] for r in s.values())
          ==dict(ruta=365,otro=25,A=11,sin_cierre=1148),'gestiones')
    places = index(t['licencias'],'ordinal',43)
    check(len({r['clave'] for r in places.values()})==42 and
          all(fixed.get(r['clave'])==r['estado']=='P' for r in places.values()),'licencias')
    check(not {'W2137901434','W2054509941'} & (hist.keys()|p.keys()),'externas #426')
    check(Counter(r['motivo_cientifico_actual'] for r in s.values())=={
        'P_EVIDENCIA_TEXTUAL_INSUFICIENTE':668,
        'P_SIN_CAUSAL_CIENTIFICA_ADICIONAL_DOCUMENTADA':398,
        'P_SIN_RESUMEN_ASIGNABLE':298,'P_RESERVA_ALCANCE':44,
        'P_D_HISTORICA_INSUFICIENTE_NO_FORMAL':41,
        'P_CUSTODIA_PREVIA_SIN_NUEVO_DICTAMEN':30,
        'P_RESERVA_EDICION':29,'P_LECTURA_NO_CERTIFICADA':29,
        'P_RESERVA_MANIFESTACION_RELACIONADA':1,'A_PREEXISTENTE':11}, 'razones')
    check(Counter(r['tipo_enlace'] for r in links.values())==
          dict(literal=90,inventario_W=4,inventario_DOI=2),'tipos de enlace')
    check(sum(k in p for k in rev)==815 and sum(k in p and v=='P'
          for k,v in fixed.items())==7,'filas del piloto fijo')
    rows = [(k,fixed[k],keys[k] if keys[k] in p else '',s.get(k,{}).get('motivo_cientifico_actual',''),
             s.get(k,{}).get('cierre_acceso_actual','')) for k in sorted(hist)]
    return {
        'razones.csv':export('estado razon grupo gestion claves',[(*k,n) for k,n in sorted(reasons.items())]),
        'piloto-por-etapa.csv':export('capa etapa1 etapa2 filas',[(*k,n) for k,n in sorted(decisions.items())]),
        'citas.csv':citations(t,inc,rev),
        'claves.csv':export('clave estado id_piloto razon_saldo gestion_saldo',rows),
    }


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--generar',action='store_true')
    parser.add_argument('--detalle',type=Path)
    args = parser.parse_args()
    raw,tables = data()
    out = build(tables)
    manifest = dict(base=BASE,fecha='2026-12-27',aprobacion='https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8114557051',
                    insumos={k:dict(ruta=PATHS[k],sha256=sha(b)) for k,b in raw.items()},
                    salidas={k:sha(b) for k,b in out.items()},
                    codigo={k:sha((HERE/k).read_bytes()) for k in ('reproducir.py','negativos.py','README.md')})
    detail = out.pop('claves.csv')
    out['manifest.json']=(json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode()
    for name,b in out.items():
        if args.generar:
            (HERE/name).write_bytes(b)
        else:
            check((HERE/name).read_bytes()==b,name)
    if args.detalle:
        with args.detalle.open('xb') as file:
            file.write(detail)
    print('2346 fijas, 797 definitivas, 1549 P/A, 267 + 25 I, 275 terminales, 276 listas')
