#!/usr/bin/env python3
"""Verificación offline del corte: solo lectura, no consulta ni custodia privada."""
import argparse,csv,hashlib,io,json
from pathlib import Path
from collections import Counter
BASE='803f003e2614f62f3362adae5c8de7ebcc5a6ef8'
PILOT='registro-investigacion/piloto.csv'
SOURCES='02-bibliografia/fuentes.csv'
SEM='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'
PLEN,FLEN=289407,62356
PH='e6866637c930a6f289ea26d24f9c65c3b8413655254cd8d6993ca0317e596d40'
FH='722e48fb50675d84960538e50a96602c018ae79ef028cedf8df3462117f9fdf9'
MH='4515162bcd46267939fb35a7135380ff4d5d8d66c3426e2a6dde930705b22b3a'
DH='9fc7bce6d9072a963fae963b48a90f162e2e543bbfbd5a32d8e9eddb8176e9b6'
AH='a50ad2e0854f5a792dc7e8b9999d822f13826a32fbf7fce8a63b835961886a3c'
I=set("W2514588022 W2735569652 W4210927892 W4417348094 W1529883528 W1972470233 W2010855491 W2017435659".split())
E=set("W2892520266 W4200336792 W4412959843 W4308578607".split())
RES=set("W7161224003 W2952245401 W2400648181 W2131590212".split())
PREV=set("W4410404941 W2497874741 W1911903701 W201563358".split())
PHEAD=['fecha','responsable','id','etapa1','motivo','etapa2','pendiente','duplicado_de','motivo_etapa2']
def require(p,m):
    if not p: raise ValueError(m)
def sha(b): return hashlib.sha256(b).hexdigest()
def blob(b): return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def parse(b): return list(csv.DictReader(io.StringIO(b.decode('utf8'),newline='')))
def totals(rows): return Counter(x["etapa2"] or x["etapa1"] for x in rows)
def csvbytes(rows,quoting=csv.QUOTE_MINIMAL):
    s=io.StringIO(newline='');csv.writer(s,lineterminator='\r\n',quoting=quoting).writerows(rows)
    return s.getvalue().encode('utf8')
def additions(data):
    ad=csvbytes([PHEAD]+data['rows'],csv.QUOTE_ALL)
    rows=[]
    for c in data['catalog']:
        pub=c.get('public')
        acceso='PDF editorial público exacto; CC BY 4.0' if pub else 'Texto íntegro cotejado en custodia privada; republicación no acreditada'
        conserva=(pub['path']+' · '+pub['license']+' · SHA-256 '+pub['sha256']) if pub else c['custodia_limite']
        rows.append([c['src'],c['authors'],c['year'],c['title'],c['typ'],c['doi'],c['url'],'2026-12-24',acceso,'Incluida etapa 2',c['rq'],f"E-05 #131 · {c['wid']} · {c['edition']} · {c['loc']} · {c['limite']} · {conserva}"])
    return ad,csvbytes(rows)
def verify(p,f,sem,m,d,ad,pdfs):
    require(sha(p[:PLEN])==PH and sha(f[:FLEN])==FH,'prefijos históricos')
    require(sha(m)==MH and sha(d)==DH and sha(ad)==AH,'paquete fijo')
    data=json.loads(d)
    pe,fe=additions(data)
    require(pe==ad and p[PLEN:]==ad.split(b'\n',1)[1] and f[FLEN:]==fe,'apéndices exactos')
    old=parse(p[:PLEN]);whole=parse(p);srcold=parse(f[:FLEN]);src=parse(f)
    oldids={x['id'] for x in old}
    require(len(old)==len(oldids)==529 and len(whole)==len({x['id'] for x in whole})==541,'filas únicas')
    require(totals(old)==Counter({'A':13,'D':3,'E1':415,'E2':7,'I':91}),'saldo base')
    require(PREV|RES<=oldids and not(oldids&(I|E)),'disyunción')
    require(all(x['etapa1']=='P' and x['etapa2']=='I' for x in old if x['id'] in PREV|RES),'ocho inclusiones anteriores')
    rows=parse(ad)
    require({r['id'] for r in rows if r['etapa2']=='I'}==I and {r['id'] for r in rows if r['etapa2']=='E2'}==E and len(rows)==12,'dictámenes exactos')
    require(all(r['etapa1']=='P' and r['motivo_etapa2'] and not any(r[k] for k in ('pendiente','duplicado_de')) for r in rows),'preserva P histórica')
    require(whole==old+rows and totals(whole)==Counter({'A':13,'D':3,'E1':415,'E2':11,'I':99}),'saldo final')
    cats=data['catalog']; expectedsrc=[f'SRC-{i:04d}' for i in range(200,208)]
    require([c['src'] for c in cats]==expectedsrc and {c['wid'] for c in cats}==I,'fichas exactas')
    require(not set(expectedsrc)&{c['id'] for c in srcold} and [r['id'] for r in src[-8:]]==expectedsrc and len(src)==len({r['id'] for r in src}),'SRC únicas')
    require(blob(sem)=='7999906fc1e023f3b74896f4283880a66cc30673','blob semántico')
    rd=csv.DictReader(io.StringIO(sem.decode('utf8'),newline=''));lookup={}
    for r in rd:
        if r['identidad'] in lookup: raise ValueError('identidad histórica duplicada')
        lookup[r['identidad']]=(rd.line_num,r)
    matrix=parse(m)
    require(len(matrix)==len({r['id'] for r in matrix})==171,'matriz exacta')
    require(Counter(x['estado_propuesto'] for x in matrix)==Counter({'INTEGRADA_269':4,'I_PROPUESTA':8,'E2_PROPUESTA':4,'P_CONSERVADA':155}),'saldo matriz')
    for key,expected in [('INTEGRADA_269',RES),('I_PROPUESTA',I),('E2_PROPUESTA',E)]:
        require({r['id'] for r in matrix if r['estado_propuesto']==key}==expected,'identidades matriz')
    for x in matrix:
        n,r=lookup[x['id']]
        require(n==int(x['fila_fisica']) and r['decision_semantica']=='P' and r['id_openalex_respuesta']==x['id'],'fila P histórica')
        require(r['doi_respuesta_primario']==x['doi'] and r['archivo_json']==x['json_archivado'] and x['motivo'],'DOI/JSON/motivo')
        require(r['resumen_asignable_a_edicion']=='si' and sha(r['resumen_reconstruido'].encode())==x['sha256_resumen']==r['sha256_resumen_utf8'],'huella resumen')
    norm=lambda s:s.lower().removeprefix('https://doi.org/').removeprefix('doi:')
    newdoi={norm(lookup[x][1]['doi_respuesta_primario']) for x in I|E if lookup[x][1]['doi_respuesta_primario']}
    require(not newdoi&{norm(c['doi']) for c in srcold if c['doi']} and not any(w in str(c) for w in I|E for c in srcold),'sin colisión DOI/ID')
    pubs={c['src']:c['public'] for c in cats if 'public' in c}
    require(set(pubs)=={'SRC-0202','SRC-0203'} and set(pdfs)==set(pubs),'PDF públicos exactos')
    for srcid,info in pubs.items():
        b=pdfs[srcid]
        require(info['license']=='CC BY 4.0' and info['license_url']=='https://creativecommons.org/licenses/by/4.0/' and info['path'].startswith('ref/pub/'+srcid+'_'),'licencia/ruta pública')
        require(b.startswith(b'%PDF-') and len(b)==info['bytes'] and sha(b)==info['sha256'],'PDF público exacto '+srcid)
    require(sum(x['estado_custodia']=='PDF_PRIVADO_VERIFICADO' for x in matrix)==30,'30 constancias de custodia; no revalida archivos privados')
    return {'base':BASE,'filas_base':529,'filas_propuesta':541,'definitivas':528,'pendientes':1818,'categorias':dict(totals(whole)),'matriz':dict(Counter(x['estado_propuesto'] for x in matrix)),'prefijo_sha256':PH,'piloto_sha256':sha(p),'fuentes_sha256':sha(f),'piloto_blob':blob(p),'fuentes_blob':blob(f),'custodia_constancias':30,'pdf_publicos':{k:{'sha256':v['sha256'],'bytes':v['bytes'],'path':v['path']} for k,v in pubs.items()}}
def negatives(p,f,s,m,d,a,pdfs):
    cases=[('prefijo_piloto',b'X'+p[1:],f,s,m,d,a),('prefijo_fuentes',p,b'X'+f[1:],s,m,d,a),('fila_omitida',p[:-1],f,s,m,d,a),('SRC_adulterada',p,f[:-1],s,m,d,a),('matriz_adulterada',p,f,s,m.replace(b'P_CONSERVADA',b'I_PROPUESTA',1),d,a),('catalogo_adulterado',p,f,s,m,d.replace(b'SRC-0200',b'SRC-0199',1),a),('etapa1_adulterada',p,f,s,m,d,a.replace(b'"P"',b'"E1"',1)),('dictamen_intercambiado',p,f,s,m,d,a.replace(b'"I"',b'"E2"',1))]
    out={}
    for k,*args in cases:
        try: verify(*args,pdfs)
        except ValueError as exc: out[k]=str(exc)
        else: raise RuntimeError('negativo aceptado '+k)
    for k,bad in [('PDF_publico_omitido',{'SRC-0203':pdfs['SRC-0203']}),('PDF_publico_alterado',dict(pdfs,**{'SRC-0202':b'X'+pdfs['SRC-0202'][1:]}))]:
        try: verify(p,f,s,m,d,a,bad)
        except ValueError as exc: out[k]=str(exc)
        else: raise RuntimeError('negativo aceptado '+k)
    return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',default='.');ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    root=Path(a.repo);folder=Path(__file__).parent
    d=(folder/'datos.json').read_bytes()
    require(sha(d)==DH,'catálogo fijo')
    pdfs={c['src']:(root/c['public']['path']).read_bytes() for c in json.loads(d)['catalog'] if 'public' in c}
    args=((root/PILOT).read_bytes(),(root/SOURCES).read_bytes(),(root/SEM).read_bytes(),(folder/'matriz-171.csv').read_bytes(),d,(folder/'adenda-piloto.csv').read_bytes(),pdfs)
    result=verify(*args)
    if a.self_test:result['negativos']=negatives(*args)
    print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__':main()
