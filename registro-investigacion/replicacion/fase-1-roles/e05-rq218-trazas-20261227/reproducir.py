"""Recuperación de anclas explícitas. Solo documentos propios de #430."""
import csv
import hashlib
import io
import json
import os
import re
import subprocess
import sys
from collections import defaultdict, Counter
from pathlib import Path

BASE = '26c237c859e02495e216b753a4dec8844c2ca6f5'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
F = 'registro-investigacion/replicacion/fase-1-roles/'
A = F+'e05-indice-rq-adenda60-20261226/'
B = '02-bibliografia/'
V = '08-vacios-investigacion/'
P = 'registro-investigacion/piloto.csv'
C = B+'fuentes.csv'
J = A+'conjuntos218.json'
S = V+'actualizacion-sintesis-198i-20261226.md'
H = V+'sintesis-139i-residuales-pr04-20261226.md'
T = V+'adenda-20i-posteriores-354-20261226.md'
X = F+'conservacion-11pr-61-20261224/objetos/exactos/31289592b3425ad068554709f2b43960b9e61421.md'
Y = F+'evaluacion-conjunta-etapa2-calidad-20261219.md'
W = F+'e05-w300-fuera-universo-20261226/README.md'
L = F+'adenda-vinculos-documentales-69I-20261224/matriz-vinculos-69.json'
DELTA = F+'e05-indice-rq-delta14-422-20261227/delta-14.csv'
FIVE = F+'adenda-e05-225-siete-dictamenes-20261224/01-fichas-inclusion.md'
R = A+'indice-rq-adenda60.csv'
URL = 'https://github.com/xiidigital/PartyRole-Spec/blob/'+BASE+'/'


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def frozen():
    paths = [P,C,J,S,H,T,X,Y,W,L,R,DELTA,FIVE,B+'semillas.md',B+'pases-piloto.md',
             '00-proyecto/preguntas-investigacion.md','registro-investigacion/corte-parcial-v1/citas.csv']
    for i in range(180,256):
        if i not in [190,191,218,219,220,221,222,242,244]:
            paths.append(B+f'SRC-{i:04}.md')
    return {p:subprocess.check_output(['git','show',BASE+':'+p],cwd=ROOT,
            env=dict(os.environ,GIT_NO_LAZY_FETCH='1')).decode() for p in paths}


def table(s, key, count):
    rd = csv.DictReader(io.StringIO(s,newline=''))
    out = {}
    for i,r in enumerate(rd,2):
        k = r[key]
        check(k and k not in out and None not in r,'clave repetida o fila inválida')
        out[k] = dict(r,line=rd.line_num,ordinal=i)
    check(len(out)==count,'tamaño '+key)
    return out


def tags(text):
    # Notación abreviada de los dictámenes. La negación de SRC-0219 no es una etiqueta.
    text = text.replace('No RQ05;', '').replace('RQ0','RQ-0').replace('RQ-03–06','RQ-03–RQ-06')
    found = set()
    for m in re.finditer(r'RQ-0([1-9])((?:/(?:RQ-)?0[1-9])*)(?:–RQ-0([1-9]))?',text):
        n,chain,end = m.groups()
        found.update(range(int(n),int(end or n)+1))
        found.update(map(int,re.findall(r'0([1-9])',chain)))
    return {f'RQ-{n:02}' for n in found}


def csv_bytes(header, rows):
    out = io.StringIO(newline='')
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(header.split())
    writer.writerows(rows)
    return out.getvalue().encode()


def build(d):
    groups = json.loads(d[J])
    check({k:len(v) for k,v in groups.items()}==dict(a7=7,a52=52,a139=139,a20=20),'grupos')
    owner = {x:g for g,keys in groups.items() for x in keys}
    p = table(d[P],'id',875)
    cat = table(d[C],'id',402)
    ids = set(owner)
    inc = {k for k,r in p.items() if r['etapa2']=='I'}
    later = set(table(d[R],'identidad',60)) | set(table(d[DELTA],'W',14))
    check(len(ids)==218 and len(later)==74 and not ids & later and ids|later==inc==
          set(table(d['registro-investigacion/corte-parcial-v1/citas.csv'],'piloto',292)),'capas')
    historic = {r['id_piloto']:r for r in json.loads(d[L])['filas']}
    check(len(historic)==69 and historic.keys()<=ids,'69')
    def line(path,n):
        return d[path].splitlines()[n-1]
    residual = re.findall(r'^\| `([^`]+)` .*?piloto.csv#L([0-9]+)',d[H],re.M)
    check(len(residual)==139 and {k for k,n in residual}==set(groups['a139'])
          and all(int(n)==p[k]['line'] for k,n in residual),'139 históricas')
    src = {}
    traces = []
    def link(k,s):
        check(k in ids and s in cat and k not in src and s not in src.values(),'vínculo')
        src[k] = s
    def add(k,kind,path,i,qs,locator=''):
        check(qs and k in ids and p[k]['motivo_etapa2'].strip(),'sin ancla')
        check(line(path,i).strip(),'línea')
        for q in sorted(qs):
            traces.append((k,q,kind,path,i,locator))
    for k in owner:
        check(k in line(P,p[k]['line']),'línea piloto')
        m = p[k]['motivo_etapa2']
        if tags(m):
            add(k,'dictamen',P,p[k]['line'],tags(m))
    # Las tres semillas se ordenan por la cabecera, no por el tema de la RQ.
    b = B+'semillas.md'
    for j,k in enumerate(groups['a7'][:3],2):
        check(k in line(b,38).split('|')[j],'columna semilla')
        link(k,k)
        for i in range(40,44):
            parts = line(b,i).split('|')
            check(parts[j].strip(),'celda vacía')
            add(k,'matriz',b,i,tags(parts[1]),'columna '+k)
    for i in [15,31,39,47,63]:
        b = B+'pases-piloto.md'
        k = re.search(r'W\d+',line(b,i-6 if i!=15 else 7)).group()
        add(k,'pase',b,i,tags(line(b,i)),'evidencia en la misma sección')
    link('W4405285128','SRC-0313')
    # El expediente B1 distingue propuestas pasadas y pendientes.
    for path,ns in [(X,[7,8,12,13,14]),(Y,[14,15,16,18])]:
        for i in ns:
            text = line(path,i)
            k = re.search(r'W\d+',text.split('|')[1]).group()
            add(k,'lectura previa',path,i,tags(text),'fila de evaluación')
    check(cat['SRC-0172']['doi'].lower() in line(X,12).lower(),'Springer')
    link('W1577370705','SRC-0172')
    # Las 52 etiquetas existentes se mantienen como referencia diferenciada.
    for i in range(58,110):
        cols = line(S,i).split('|')
        s,k = re.findall(r'\[([^]]+)\]',cols[1])
        check(owner[k]=='a52' and f"piloto.csv#L{p[k]['line']})" in cols[1]
              and f"fuentes.csv#L{cat[s]['line']})" in cols[1] and cols[4].strip(),'ficha 52')
        link(k,s)
        check(tags(cols[3])==tags(cat[s]['related_rq']),'RQ ficha 52')
        add(k,'índice 52',S,i,tags(cols[3]))
    # Solo las menciones con localizador dentro de la sección identificada.
    by_src = {s:k for k,s in src.items() if owner[k]=='a52'}
    for i,heading in [(18,16),(26,24),(30,24),(34,32),(42,40)]:
        for s,loc in re.findall(r'(SRC-\d{4}), ((?:§|defs\.|líneas |tablas |pp\.)[^;)]+)',line(S,i)):
            if loc=='líneas OWL consignadas':
                continue
            add(by_src[s],'síntesis localizada',S,i,tags(line(S,heading)),loc)
    for i,h in [(19,17),(21,17),(25,23),(27,23),(31,29),(33,29),(37,35),(39,35)]:
        matches = re.findall(r'(W\d+) \(\[([^]]+)\]\(\.\./registro-investigacion/piloto.csv#L(\d+)\)',line(H,i))
        check(len(matches)==line(H,i).count('piloto.csv#'),'pasajes residuales')
        for k,loc,n in matches:
            check(owner[k]=='a139' and int(n)==p[k]['line'],'ancla residual')
            add(k,'síntesis localizada',H,i,tags(line(H,h)),loc)
    for k in groups['a139']:
        refs = re.findall(r'\bSRC-\d{4}\b',p[k]['motivo'])
        if not refs:
            continue
        s, = refs
        check(k in cat[s]['notes'],'sin remisión recíproca')
        link(k,s)
        path = B+s+'.md'
        if path not in d:
            continue
        check(s in d[path] and (k in d[path] or (k=='SRC-S-0259' and
              all('W2114270507' in x for x in [p[k]['motivo'],d[path],cat[s]['notes']]))),'ficha')
        for i,l in enumerate(d[path].splitlines(),1):
            qs = tags(l)
            if not qs:
                continue
            if l.startswith('|'):
                cols = [v.strip() for v in l.split('|')]
                check(tags(cols[4])==qs,'celda RQ')
                add(k,'interpretación' if 'Interpretación' in cols[2] else 'pasaje de ficha',
                    path,i,qs,cols[3])
            else:
                add(k,'ficha',path,i,qs)
    for j in range(5):
        s = f'SRC-{218+j:04}'
        start = 3+14*j
        k, = [k for k,x in src.items() if x==s]
        check(line(FIVE,start).startswith('## '+s+' ') and
              cat[s]['doi'].lower() in line(FIVE,start+2).lower(),'ficha #225')
        qs = tags(line(FIVE,start+10).split('):')[0])
        check(qs==tags(cat[s]['related_rq']),'etiquetas #225')
        add(k,'ficha',FIVE,start+10,qs,line(FIVE,start+6).split('** ')[-1])
    for i,k in enumerate(groups['a20'],9):
        check('['+k+']' in line(T,i) and f"piloto.csv#L{p[k]['line']})" in line(T,i),'adenda 20')
        if k=='W3003391406':
            check(k in line(W,5) and 'SRC-0012' in line(W,5),'Toyoshima')
            link(k,'SRC-0012')
        elif k in cat:
            link(k,k)
        elif re.search(r'\bSRC-\d{4}\b',p[k]['motivo']):
            s, = re.findall(r'\bSRC-\d{4}\b',p[k]['motivo'])
            link(k,s)
        else:
            choices = [s for s,r in cat.items() if k in r['notes']]
            if k=='W7157077791':
                check(set(choices)=={'SRC-0310','SRC-0327'} and 'arXiv:2604.23090v1' in
                      cat['SRC-0327']['notes'] and 'no se equipara con CEUR' in cat['SRC-0327']['notes'],'versión')
                choices = ['SRC-0327']
            s, = choices
            link(k,s)
    for i in range(32,36):
        for k in set(re.findall(r'W\d+|SRC-\d{4}',line(T,i))):
            check(owner[k]=='a20','síntesis 20')
            add(k,'síntesis por clave',T,i,tags(line(T,i)))
    check(all('No RQ05;' in text for text in [p['W2051409319']['motivo_etapa2'],line(FIVE,27)])
          and not any(k=='W2051409319' and q=='RQ-05' for k,q,*_ in traces),'negación')
    check(src.keys().isdisjoint(historic) and src.keys()|historic.keys()==ids,'rutas de identidad')
    check(all(r['localizador'] and r['manifestacion'] for r in historic.values()),'ancla histórica')
    check(all(re.search(r'§|pp?\.? *[0-9]|fig|tabla|def|cap\.|sec\.|líneas|OWL ll\.',p[k]['motivo_etapa2'],re.I)
              for k in ids),'localizador piloto')
    check(len(set(traces))==len(traces),'duplicado')
    return owner,src,p,cat,historic,traces


def products(d):
    owner,src,p,cat,hist,traces = build(d)
    questions = [f'RQ-{n:02}' for n in range(1,10)]
    indexed = defaultdict(set)
    contexts = defaultdict(set)
    targeted = defaultdict(set)
    direct = defaultdict(set)
    anchor = []
    for k,q,kind,path,i,loc in sorted(traces,key=lambda x:(x[1],x[0],x[3],x[4])):
        target = (contexts if kind.startswith('síntesis') else indexed)
        target[k].add(q)
        if kind in ('pasaje de ficha','matriz','síntesis localizada'):
            targeted[k].add(q)
        if kind=='pasaje de ficha':
            direct[k].add(q)
        anchor.append([q,k,kind,path+'#L'+str(i),loc])
    labels = {k:tags(cat[src[k]]['related_rq']) if k in src else set() for k in owner}
    def join(s):
        return ';'.join(sorted(s))
    def where(k):
        if k in src:
            return C+'#L'+str(cat[src[k]]['line'])
        return L+'#/filas/'+str(int(hist[k]['ordinal_69'])-1)
    rows = []
    check(all(json.loads(d[L])['filas'][int(v['ordinal_69'])-1]['id_piloto']==k
              for k,v in hist.items()),'puntero histórico')
    for k,g in owner.items():
        m = p[k]['motivo_etapa2']
        marker = re.search(r'\bCap\. *[0-9]+|§+\s*[\dIVX]+(?:\.\d+)*|\b(?:pp?|págs?)\.?\s*(?:impresas?\s*|físicas?\s*)?\d+|ll\.\d+|[Ff]ig(?:ura)?\.?\s*\d+|figs\. *[0-9]+|defs\. *[0-9]+|Tabla1',m)
        check(marker,k+' sin indicio de pasaje')
        rows.append([g,k,src.get(k,''),where(k),p[k]['ordinal'],P+'#L'+str(p[k]['line']),
                     marker.group(),join(indexed[k]),join(contexts[k]),join(labels[k]),
                     join(targeted[k]),sha(m.encode())])
    result = {'claves.csv':csv_bytes('grupo piloto SRC referencia_fuente registro_csv dictamen_y_limite primera_marca RQ_ficha_o_dictamen RQ_uso_sintesis RQ_catalogo RQ_localizada sha256_motivo_etapa2',rows),
              'anclas.csv':csv_bytes('RQ piloto origen ancla localizador_o_columna',anchor)}
    check(len(src)==149 and len(rows)==218,'correspondencias')
    measures = []
    for q in questions+['alguna']:
        def has(t,k):
            return q in t[k] if q!='alguna' else bool(t[k])
        def selected(t):
            return {k for k in owner if has(t,k)}
        a,b,c,e,f = map(selected,(indexed,contexts,labels,targeted,direct))
        measures.append([q,len(a),len(b),len(b-a),len(c-(a|b)),len(a|b|c),218-len(a|b|c),
                         len(e),len(f),sum(owner[k]!='a52' for k in a|b)])
    result['resumen.csv'] = csv_bytes('pregunta ficha_o_dictamen uso_sintesis solo_sintesis_sin_ficha solo_catalogo con_alguna_traza sin_traza_en_recorte localizada pasaje_ficha fuera_de_52_sin_solo_catalogo',measures)
    md=['# Pasajes por pregunta · Selección de anclas explícitas','',
        'Cada enlace abre una fila de evidencia, una celda de la matriz de semillas o una referencia localizada dentro de una síntesis. La segunda columna abre el dictamen y sus límites. Los localizadores se mantienen en el nivel documental de la fuente de origen. Véanse los [criterios del índice](README.md).','']
    for q in questions:
        chosen=[r for r in anchor if r[0]==q and r[2] in ('pasaje de ficha','matriz','síntesis localizada')]
        if not chosen:
            continue
        md.extend(['## '+q,'','| Fuente o clave | Dictamen | Procedencia | Pasaje o columna |','|---|---|---|---|'])
        for _,k,kind,ref,loc in chosen:
            md.append(f"| {src.get(k,k)} | [{k}]({URL}{P}#L{p[k]['line']}) | [{kind}]({URL}{ref}) | {loc} |")
        md.append('')
    result['pasajes.md']=('\n'.join(md).rstrip()+'\n').encode()
    return result


if __name__=='__main__':
    inputs = frozen()
    out = products(inputs)
    manifest = dict(base=BASE,insumos={k:sha(v.encode()) for k,v in inputs.items()},
                    resultados={k:sha(v) for k,v in out.items()},
                    archivos={k:sha((HERE/k).read_bytes()) for k in ['README.md','reproducir.py','negativos.py']})
    out['manifest.json']=(json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode()
    for path,b in out.items():
        if sys.argv[1:]==['--generar']:
            (HERE/path).write_bytes(b)
        else:
            check((HERE/path).read_bytes()==b,path)
    print(len(inputs),'insumos. 218 claves y 74 controles de separación.')
