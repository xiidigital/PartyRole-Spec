#!/usr/bin/env python3
"""Verificación offline: referencias salientes documentales de cuatro I.
Usar un checkout/replica de los blobs congelados tras #285; no usa Git, red ni originales privados."""
import argparse,csv,hashlib,html,io,json,re,unicodedata
from pathlib import Path

def demand(c,msg):
    if not c: raise ValueError(msg)
def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def norm(v):return re.sub(r'^https?://(?:dx\.)?doi\.org/','',(v or '').strip().lower())
def compact(s):
    t=unicodedata.normalize('NFKC',html.unescape(re.sub(r'<[^>]*>',' ',s or ''))).lower()
    return ''.join(c for c in t if c.isalnum())
def parse(path,b):
    if path.endswith('.csv'):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
    return json.loads(b)
def cross(doi,d):
    inv=[dict(w=x['id_openalex'],identidad=x['identidad'],decision=x['decision_actual']) for x in d['inventory'] if norm(x['doi'])==doi]
    fs=[]
    for x in d['sources']:
        if norm(x['doi'])==doi:
            m=re.search(r'\bW\d+\b',x['notes'])
            fs.append(dict(src=x['id'],w=m.group() if m else None,status=x['status']))
    cs=[dict(w=x['w'],status=x['status']) for x in d['r7cross']['rows'] if norm(x['doi'])==doi]
    e=[dict(seed=x[0],w=x[1]) for x in d['r7edges']['rows'] if norm(x[2])==doi]
    ne=[dict(seed=x[0],w=x[1],status=x[8]) for x in d['newedges']['rows'] if norm(x[2])==doi]
    rr=[dict(w=x['w'],status=x.get('status') or x.get('estado_cientifico') or x.get('disposition')) for x in d['r8']['rows'] if norm(x.get('doi') or x.get('doi_archived'))==doi]
    w={x['w'] for x in inv+fs+cs+e+ne+rr if x['w']}
    ps=[dict(id=x['id'],decision=x['etapa2'] or x['etapa1']) for x in d['pilot'] if norm(x['id'])==doi or x['id'] in w]
    return dict(status='COINCIDENCIA_EXACTA_ARCHIVADA' if any([inv,fs,cs,e,ne,rr,ps]) else 'SIN_COINCIDENCIA_EXACTA_EN_CORTES_NO_ELEGIBLE',inventory=inv,sources=fs,pilot=ps,r7cross=cs,r7edges=e,newedges=ne,r8=rr)
def verify(m,root):
    d={}
    demand(m['historical']==dict(universe=2346,decisions=555,pending=1791),'histórico congelado')
    demand(m['current']==dict(decisions=559,I=122,pilotRows=572,sourceRows=217),'saldo separado')
    for k,a in m['anchors'].items():
        b=(root/a['path']).read_bytes()
        demand(blob(b)==a['blob'],f'blob congelado incorrecto {k}')
        d[k]=parse(a['path'],b)
    demand(len(d['pilot'])==572 and len(d['sources'])==217 and len(d['inventory'])==1969,'maestros')
    demand(sum((x['etapa2'] or x['etapa1']) in {'I','E1','E2','D'} for x in d['pilot'])==559 and sum((x['etapa2'] or x['etapa1'])=='I' for x in d['pilot'])==122,'saldo maestros')
    demand(len(d['r7cross']['rows'])==1897 and len(d['r7edges']['rows'])==1920 and len(d['newedges']['rows'])==22 and len(d['r8']['rows'])==3,'cortes R7/R8')
    demand({x['src'] for x in m['sources']}=={'SRC-0227','SRC-0228','SRC-0229','SRC-0230'} and len(m['sources'])==4,'cuatro semillas ya I')
    ctr={'rows':0,'bibliographic':0,'unresolved':0,'doiOccurrences':0,'noDoi':0}
    ledger={}; keys=set()
    for s in m['sources']:
        b=(root/s['derivative']).read_bytes()
        demand(blob(b)==s['blob'] and sha(b)==s['sha256'],'identidad derivado '+s['src'])
        t=b.decode()
        demand(sum(x['id']==s['src'] and norm(x['doi'])==norm(s['doi']) for x in d['sources'])==1,'fuente formal')
        demand(sum(x['id']==s['w'] and (x['etapa2'] or x['etapa1'])=='I' for x in d['pilot'])==1,'piloto I')
        for r in s['refs']:
            ctr['rows']+=1
            k=(s['src'],r['id']);demand(k not in keys,'arista documental duplicada');keys.add(k)
            demand(r['w_printed'] is None,'W no impreso; no inventar')
            if r['title']:
                ctr['bibliographic']+=1
                anchor='id="'+r['reference_anchor']+'"'
                start=t.find(anchor);demand(start>=0,'ancla bibliografía')
                end='</section>' if s['src']=='SRC-0230' else '</div>' if s['src']=='SRC-0227' else '</ol>'
                stop=t.find(end,start);demand(stop>=0,'límite de referencias')
                segment=t[start:stop]
                demand(compact(r['title']) in compact(segment),'título en referencia exacta')
            else:
                ctr['unresolved']+=1
                demand(r['id']=='SIN_ENLACE_KORULA' and r['doi'] is None and 'Korula and co-authors (2018)' in t and r['cross']['status']=='MENCION_NO_RESUELTA','mención ambigua no resuelta')
            if s['src']=='SRC-0229' and r['id']=='ref24':demand(r['year']==2003 and '405–441, 2003.' in t,'año impreso Dubnick')
            if r['doi']:
                ctr['doiOccurrences']+=1
                doi=norm(r['doi']);key='DOI:'+doi
                demand(doi in segment.lower() and r['key']==key,'DOI impreso y clave')
                cr=cross(doi,d);demand(r['cross']==cr,'cruce reproducido')
                if key not in ledger:ledger[key]=dict(doi=r['doi'],edges=[],cross=cr)
                ledger[key]['edges'].append(dict(src=s['src'],ref=r['id']))
            else:
                if r['title']:ctr['noDoi']+=1
                demand(r['key']=='NO_ID:'+s['src']+':'+r['id'],'no unir sin DOI/W')
                demand(r['cross']['status']==('NO_EVALUABLE_SIN_DOI_W' if r['title'] else 'MENCION_NO_RESUELTA'),'sin identidad deducida')
    demand(ctr==dict(rows=32,bibliographic=31,unresolved=1,doiOccurrences=18,noDoi=13),'cardinalidades')
    demand(ledger==m['ledger'] and len(ledger)==17,'deduplicación exacta preserva procedencia')
    matches=[x for x in ledger.values() if x['cross']['status']=='COINCIDENCIA_EXACTA_ARCHIVADA']
    demand(len(matches)==2 and sum(len(x['edges']) for x in matches)==3,'dos DOI conocidos tres aristas')
    demand(ledger['DOI:10.1177/0002716216688272']['cross']['inventory'][0]['decision']=='P','P no adjudicada')
    demand(ledger['DOI:10.1093/polsoc/puaf032']['cross']['pilot'][0]['decision']=='I','I ya integrada')
    return dict(**ctr,uniqueDoi=17,matchedDoi=2,matchedEdges=3,unmatchedDoi=15,noDecision=0)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path)
    p.add_argument('--manifest',type=Path,default=Path(__file__).with_name('salientes.json'));a=p.parse_args()
    b=a.manifest.read_bytes()
    demand(sha(b)=='d9ab6a7e485cdba807b1f47119cd34ceb3137aa43a2ef7e62351915b2747fd56','manifiesto congelado')
    print(json.dumps(verify(json.loads(b),a.repo),ensure_ascii=False,sort_keys=True))
