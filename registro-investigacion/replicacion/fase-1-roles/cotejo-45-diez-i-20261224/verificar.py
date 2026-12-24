#!/usr/bin/env python3
"""Verificación offline y de solo lectura del corte dirigido de 45."""
import argparse,csv,hashlib,io,json
from pathlib import Path
from collections import Counter
BASE='670c6c3f428e27931715f3eae49b8afd7f4bc66c'
PILOT='registro-investigacion/piloto.csv'
SOURCES='02-bibliografia/fuentes.csv'
CAMPAIGN='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223'
SEM=CAMPAIGN+'/adjudicacion-semantica-1708.csv'
PLEN,FLEN=295484,68911
PH='8ddb860137ae72dd5374f8ee581e9e2f2d6e786b745a8266afe1cf6604998f30'
FH='29dd0f1315881d4f65eb12c7d18f7a04b828ddc239507df0f6bb52d0994bb8e5'
DH='af2e839bca5e7aca129817350ecbd2f334ba8781ba9bcfd30474fabc54a54dd2'; MH='52140f8d55d38b133c123f02d5adcc4a18b409702e3a1408e2eeb68fc0e0a436'; AH='3accea166fc4905c3ef58ff94c3d5aec2d64d94dbd000842197d35bf8b3a12ad'
I=set('W2963529363 W7167210501 W7225258514 W2073578776 W2080338380 W2727498108 W7225778180 W7251523862 W7220930677 W4404863412'.split())
PHEAD=['fecha','responsable','id','etapa1','motivo','etapa2','pendiente','duplicado_de','motivo_etapa2']
def require(p,m):
    if not p:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()
def parse(b):return list(csv.DictReader(io.StringIO(b.decode('utf8'),newline='')))
def totals(rows):return Counter(x["etapa2"] or x["etapa1"] for x in rows)
def cb(rows,quoting=csv.QUOTE_MINIMAL):
    s=io.StringIO(newline='');csv.writer(s,lineterminator='\r\n',quoting=quoting).writerows(rows);return s.getvalue().encode()
def additions(data):
    ad=cb([PHEAD]+data['rows'],csv.QUOTE_ALL)
    fs=[]
    for c in data['catalog']:
        pub=c.get('public')
        access='PDF público exacto, CC BY 4.0' if pub else 'Texto íntegro cotejado en custodia privada; republicación no acreditada'
        note=(pub['path']+' · '+pub['license']+' · SHA-256 '+pub['sha256']) if pub else c['custodia_limite']
        fs.append([c['src'],c['authors'],c['year'],c['title'],c['typ'],c['doi'],c['url'],'2026-12-24',access,'Incluida etapa 2',c['rq'],f"E-05 #131 · {c['wid']} · {c['edition']} · {c['loc']} · {c['limite']} · {note}"])
    return ad,cb(fs)
def verify(p,f,sem,m,d,ad,pdfs,raws):
    require(sha(p[:PLEN])==PH and sha(f[:FLEN])==FH,'prefijos históricos')
    require(sha(d)==DH and sha(m)==MH and sha(ad)==AH,'paquete fijo')
    require(blob(sem)=='7999906fc1e023f3b74896f4283880a66cc30673','blob semántico')
    data=json.loads(d);pe,fe=additions(data)
    require(pe==ad and p[PLEN:]==ad.split(b'\n',1)[1] and f[FLEN:]==fe,'apéndices exactos')
    old=parse(p[:PLEN]);whole=parse(p);srcold=parse(f[:FLEN]);src=parse(f);oldids={r['id'] for r in old}
    require(len(old)==len(oldids)==541 and len(whole)==len({r['id'] for r in whole})==551,'filas únicas')
    require(totals(old)==Counter({'I':99,'A':13,'E1':415,'D':3,'E2':11}),'saldo base')
    rows=parse(ad);require(len(rows)==10 and {r['id'] for r in rows}==I,'diez I exactas')
    require(all(r['etapa1']=='P' and r['etapa2']=='I' and r['motivo_etapa2'] and not r['pendiente'] and not r['duplicado_de'] for r in rows),'P histórica/I')
    require(whole==old+rows and totals(whole)==Counter({'I':109,'A':13,'E1':415,'D':3,'E2':11}),'saldo final')
    matrix=parse(m);mids={r['id'] for r in matrix};require(len(matrix)==len(mids)==45 and not mids&oldids,'45 disjuntas')
    require(Counter(r['estado_propuesto'] for r in matrix)==Counter({'I_PROPUESTA':10,'P_CONSERVADA':35}) and {r['id'] for r in matrix if r['estado_propuesto']=='I_PROPUESTA'}==I,'matriz')
    require(sum(r['estado_custodia']=='PDF_PRIVADO_VERIFICADO' for r in matrix)==11,'11 constancias de custodia previa')
    lookup={};rd=csv.DictReader(io.StringIO(sem.decode(),newline=''))
    for n,r in enumerate(rd,2):
        require(r['identidad'] not in lookup,'duplicado histórico')
        lookup[r['identidad']]=(n,rd.line_num,r)
    jsons={}
    for x in matrix:
        n,lin,r=lookup[x['id']]
        require(n==int(x['registro']) and lin==int(x['fila_fisica']) and r['decision_semantica']=='P' and r['id_openalex_respuesta']==x['id'],'identidad y localizadores históricos')
        require(r['doi_respuesta_primario']==x['doi']==r['doi_esperado'] and r['archivo_json']==x['json'] and r['lote']==x['lot'] and x['motivo'],'DOI/JSON/motivo')
        require(r['resumen_asignable_a_edicion']=='si' and sha(r['resumen_reconstruido'].encode())==x['sha256_resumen']==r['sha256_resumen_utf8'],'hash resumen')
        k=x['json']
        if k not in jsons:
            b=raws[k];jsons[k]=(sha(b),json.loads(b))
        h,obj=jsons[k]
        require(h==x['sha256_respuesta']==r['sha256_respuesta'],'hash JSON bruto')
        item=obj['results'][int(x['indice'])]
        require(item['id'].endswith('/'+x['id']) and item['doi'].lower().removeprefix('https://doi.org/')==x['doi'] and sum(y['id'].endswith('/'+x['id']) for y in obj['results'])==1,'índice exacto')
    require(len(jsons)==11,'11 JSON exactos')
    cats=data['catalog'];expected=[f'SRC-{i:04d}' for i in range(208,218)]
    require([c['src'] for c in cats]==expected and {c['wid'] for c in cats}==I,'fichas exactas')
    require(not set(expected)&{r['id'] for r in srcold} and [r['id'] for r in src[-10:]]==expected and len(src)==len({r['id'] for r in src}),'SRC únicas')
    norm=lambda x:x.lower().removeprefix('https://doi.org/').removeprefix('doi:')
    require(not {norm(c['doi']) for c in cats}&{norm(r['doi']) for r in srcold if r['doi']} and not any(w in str(r) for w in mids for r in srcold),'sin colisión DOI/ID')
    pubs={c['src']:c['public'] for c in cats if 'public' in c}
    require(set(pubs)=={'SRC-0216','SRC-0217'} and set(pdfs)==set(pubs),'PDF públicos exactos')
    for key,info in pubs.items():
        b=pdfs[key];require(info['license']=='CC BY 4.0' and info['license_url']=='https://creativecommons.org/licenses/by/4.0/' and info['path'].startswith('ref/pub/'+key+'_'),'licencia/ruta')
        require(b.startswith(b'%PDF-') and len(b)==info['bytes'] and sha(b)==info['sha256'],'PDF público exacto '+key)
    return {'base':BASE,'filas_base':541,'filas_propuesta':551,'definitivas':538,'pendientes':1808,'categorias':dict(totals(whole)),'matriz':dict(Counter(r['estado_propuesto'] for r in matrix)),'custodia_constancias':11,'json_brutos':11,'piloto_sha256':sha(p),'fuentes_sha256':sha(f),'piloto_blob':blob(p),'fuentes_blob':blob(f),'pdf_publicos':{k:{'sha256':v['sha256'],'bytes':v['bytes'],'path':v['path']} for k,v in pubs.items()}}
def negatives(p,f,s,m,d,a,pdfs,raws):
    cases=[('prefijo_piloto',b'X'+p[1:],f,s,m,d,a,pdfs,raws),('prefijo_fuentes',p,b'X'+f[1:],s,m,d,a,pdfs,raws),('apendice',p[:-1],f,s,m,d,a,pdfs,raws),('fuentes_apendice',p,f[:-1],s,m,d,a,pdfs,raws),('matriz',p,f,s,m.replace(b'P_CONSERVADA',b'I_PROPUESTA',1),d,a,pdfs,raws),('catalogo',p,f,s,m,d.replace(b'SRC-0208',b'SRC-0207',1),a,pdfs,raws),('etapa1',p,f,s,m,d,a.replace(b'"P"',b'"E1"',1),pdfs,raws),('dictamen',p,f,s,m,d,a.replace(b'"I"',b'"E2"',1),pdfs,raws),('PDF_omitido',p,f,s,m,d,a,{'SRC-0217':pdfs['SRC-0217']},raws),('PDF_alterado',p,f,s,m,d,a,dict(pdfs,**{'SRC-0216':b'X'+pdfs['SRC-0216'][1:]}),raws)]
    ans={}
    for k,*args in cases:
        try:verify(*args)
        except ValueError as e:ans[k]=str(e)
        else:raise RuntimeError('negativo aceptado '+k)
    return ans
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',default='.');ap.add_argument('--self-test',action='store_true');a=ap.parse_args()
    root=Path(a.repo);folder=Path(__file__).parent
    d=(folder/'datos.json').read_bytes();m=(folder/'matriz-45.csv').read_bytes()
    require(sha(d)==DH and sha(m)==MH,'paquete fijo')
    pdfs={c['src']:(root/c['public']['path']).read_bytes() for c in json.loads(d)['catalog'] if 'public' in c}
    raws={k:(root/CAMPAIGN/k).read_bytes() for k in {r['json'] for r in parse(m)}}
    args=((root/PILOT).read_bytes(),(root/SOURCES).read_bytes(),(root/SEM).read_bytes(),m,d,(folder/'adenda-piloto.csv').read_bytes(),pdfs,raws)
    out=verify(*args)
    if a.self_test:out['negativos']=negatives(*args)
    print(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
