import csv, io, hashlib, json, pathlib, collections, argparse
BASE='2bf9661979b79dfdfdbb36d2205638010dd94c34'
PILOTO='registro-investigacion/piloto.csv'
FUENTES='02-bibliografia/fuentes.csv'
PH='23afec3a121741e432c3fc5b20fecc13509ddb84bf0c61db881bc2e44935e3ba'
FH='7f31dce4223d6b79a5c91a1d36db387a6da6cea394dac94083473b824fbcad40'
PLEN=287259
FLEN=60195
EXPECTED={'W7161224003':'SRC-0196','W2952245401':'SRC-0197','W2400648181':'SRC-0198','W2131590212':'SRC-0199'}
BLOCKED={'W4410404941','W2497874741','W1911903701','W201563358'}
def sha(b): return hashlib.sha256(b).hexdigest()
def rows(b): return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline='')))
def ensure(ok,msg):
    if not ok: raise ValueError(msg)
def csvbytes(rows):
    s=io.StringIO(newline=''); csv.writer(s,lineterminator='\r\n').writerows(rows)
    return s.getvalue().encode('utf-8')
def extensions(data):
    ensure({d['w']:d['src'] for d in data}==EXPECTED and len(data)==4,'identidades exactas')
    ensure(not {d['w'] for d in data}&BLOCKED,'bloque ajeno')
    p=[]; f=[]
    for d in data:
        ensure(len(d['sha'])==64 and len(d['abstract'])==64 and d['bytes']>0 and d['pages']>0,'metadatos')
        p.append(['2026-12-24','César Benjamín',d['w'],'P',f"E-05: lectura dirigida exacta {d['lot']}/cribado-1467.csv:{d['row']}; {d['src']}; adenda olas 01–05.",'I','','',d['page']+': '+d['reason']+' '+d['src']+'.'])
        f.append([d['src'],d['authors'],d['year'],d['title'],d['type'],d['doi'],d['url'],'2026-12-24','Texto íntegro de fuente legítima, custodia privada; sin binario en repositorio','Incluida etapa 2',d['rq'],f"E-05 #131; {d['w']}; {d['page']}; SHA-256 {d['sha']}."])
    return csvbytes(p),csvbytes(f)
def verify(p,f,data):
    pe,fe=extensions(data)
    ensure(sha(p[:PLEN])==PH and sha(f[:FLEN])==FH,'prefijo histórico')
    ensure(p[PLEN:]==pe and f[FLEN:]==fe,'apéndices exactos')
    old=rows(p[:PLEN]); new=rows(p); src=rows(f)
    ensure(len(old)==525 and len(new)==529 and len({r['id'] for r in new})==529,'conteos/duplicados')
    ensure({r['id'] for r in old[-4:]}==BLOCKED and all(r['etapa1']=='P' and r['etapa2']=='I' for r in old[-4:]),'cuatro I previas preservadas')
    ensure([r['id'] for r in rows(f[:FLEN])[-4:]]==['SRC-0192','SRC-0193','SRC-0194','SRC-0195'],'SRC previas preservadas')
    ensure([r['id'] for r in new[-4:]]==list(EXPECTED),'orden/salto')
    ensure(not any(r['id'] in EXPECTED for r in old),'identidad ya adjudicada')
    ensure(all(r['etapa1']=='P' and r['etapa2']=='I' for r in new[-4:]),'transición')
    count=collections.Counter((r['etapa1'],r['etapa2']) for r in new)
    ensure(count=={('E1',''):374,('P','I'):91,('P','E1'):41,('P','A'):13,('P','E2'):7,('D',''):3},'saldos')
    ensure(len({r['id'] for r in src})==len(src),'SRC duplicado')
    ensure([r['id'] for r in src[-4:]]==list(EXPECTED.values()),'SRC exactos')
    return {'base':BASE,'filas':529,'definitivas':516,'I':91,'pendientes_universo':1830,'piloto_sha256':sha(p),'fuentes_sha256':sha(f),'prefijo_sha256':PH,'ids':list(EXPECTED)}
def negatives(p,f,d):
    checks=[('prefijo',b'X'+p[1:],f,d),('anterior_4I',p[:PLEN-1]+b'X'+p[PLEN:],f,d),('SRC_previas',p,f[:FLEN-1]+b'X'+f[FLEN:],d),('apendice',p[:-1],f,d),('fuentes',p,f+b'X',d),('bloque_ajeno',p,f,[dict(d[0],w='W4410404941')]+d[1:]),('duplicado',p,f,[d[0],d[0]]+d[2:]),('orden',p,f,list(reversed(d)))]
    ans={}
    for name,pp,ff,dd in checks:
        try: verify(pp,ff,dd)
        except ValueError as e: ans[name]=str(e)
        else: raise RuntimeError('negativo aceptado '+name)
    return ans
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repo',default='.'); ap.add_argument('--self-test',action='store_true'); a=ap.parse_args()
    d=json.loads((pathlib.Path(__file__).parent/'datos.json').read_text())
    root=pathlib.Path(a.repo)
    p=(root/PILOTO).read_bytes(); f=(root/FUENTES).read_bytes()
    result=verify(p,f,d)
    if a.self_test: result['negativos']=negatives(p,f,d)
    print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))
if __name__=='__main__': main()
