"""Cotejo local de las trece claves RQ-04 adicionales."""
from pathlib import Path
import sys, subprocess, argparse, hashlib, io, csv, re
from collections import defaultdict

D = Path(__file__).resolve().parent
B = '3bc76b1406fd1dd53ed22e84e9df8f7b629eda8c'
N = '94092c0597b72ea5ef545de3d4174cbf0dad66cc'
F = 'registro-investigacion/replicacion/fase-1-roles/'
A = F+'rq04-instancias-sensibilidad-20261227/'
P = F+'e05-rq218-trazas-20261227/pasajes.md'
pil = 'registro-investigacion/piloto.csv'
fuentes = [P,pil,A+'diseno.md',A+'evidencia.csv',A+'sensibilidad.csv',
 '02-bibliografia/SRC-0231.md','02-bibliografia/SRC-0232.md','02-bibliografia/SRC-0233.md',
 'ref/pub/owl/SRC-0176_hlaszny-ocs-ontology-v1-002.owl',
 F+'segunda-lectura-otras-20261226/decisiones.csv', F+'adenda-171-olas01-05-20261224/datos.json',
 F+'adenda-vinculos-documentales-69I-20261224/actas-conservadas/seguimiento-etapa-2-W4404868183-392.md',
 F+'cotejo-cuatro-textos-20261223/README.md','08-vacios-investigacion/actualizacion-sintesis-198i-20261226.md',
 '08-vacios-investigacion/sintesis-139i-residuales-pr04-20261226.md']
K = 'SRC-S-0001 SRC-S-1015 SRC-S-1032 SRC-S-1070 W137437123 W2400648181 W2519125769 W2737869184 W4283322020 W4404868183 W7165746909 W7167210501 W7213994258'.split()
def ok(cond,reason):
    if not cond: raise ValueError(reason)
def tabla(rows):
    f=io.StringIO()
    csv.writer(f,lineterminator='\n').writerows(rows)
    return f.getvalue().encode()
def datos(repo,archivo):
    m=[['commit','ruta','blob','sha256']]
    d={}
    for path in fuentes:
        c=N if path==P else B
        b=Path(archivo).read_bytes() if archivo and path==P else subprocess.check_output(['git','-C',str(repo),'show',c+':'+path])
        blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if path==P:ok(blob=='69f50c3d8275e4ba1d6ec6cf4ad2ed26cd18cb04','pasajes #432')
        m.append([c,path,blob,hashlib.sha256(b).hexdigest()])
        d[path]=b.decode('utf-8-sig')
    return d,tabla(m)
def rows(t):return list(csv.DictReader(io.StringIO(t)))
def trazar(d):
    sec=d[P].split('## RQ-04\n')[1].split('## RQ-05')[0]
    match=re.findall(r'^\| (\S+) \| \[(\S+)\]\([^)]+/piloto.csv#L(\d+)\) \| \[([^]]+)\]\([^)]+/26c237c859e02495e216b753a4dec8844c2ca6f5/([^#]+)#L(\d+)\) \| (.+) \|$',sec,re.M)
    ok(len(match)==20 and len({r[1] for r in match})==16,'dimensiones')
    prev={r['fuente'] for r in rows(d[A+'evidencia.csv'])}
    ok({r[0] for r in match}&prev=={'SRC-0001','SRC-0002','SRC-0003'},'cruce previo')
    result=defaultdict(list)
    for s,k,l,t,path,i,loc in match:
        if s in prev:continue
        ok(k in K and k in d[pil].splitlines()[int(l)-1],'línea de piloto')
        entrada,=[p for p in rows(d[pil]) if p['id']==k]
        ok(entrada['etapa2']=='I','sin I')
        ok(loc in d[path].splitlines()[int(i)-1],'ancla de uso')
        result[k].append((s,l,t,i,loc))
    ok(set(result)==set(K) and sum(map(len,result.values()))==17,'diferencia')
    return {k:[k,v[0][0],v[0][1],v[0][2],'+'.join(x[3] for x in v),' / '.join(x[4] for x in v)] for k,v in result.items()}
def calcular(d,control):
    refs=trazar(d)
    ok([r[0] for r in control]==K,'claves')
    for r in control:
        ok(r[:6]==refs[r[0]] and len(r)==9 and all(r),'procedencia')
        ok(r[6]=={'SRC-0198':'T','SRC-0185':'T_condicional'}.get(r[1],'control'),'atribución')
    base={x['prueba']:int(x['fichas_S']) for x in rows(d[A+'sensibilidad.csv']) if x['escenario']=='AHMC'}
    ok([base[j] for j in 'TOVDRG']==[11,8,3,0,0,0],'base')
    out=[['prueba_posterior','aporte_T','T','O','V','D','R','G']]
    for titulo,seleccion in [('base',[]),('función por petición',['T']),('solo estructural',['T_condicional']),('ambas',['T','T_condicional'])]:
        sel=[r[1] for r in control if r[6] in seleccion]
        out.append([titulo,' '.join(sel) or '-',base['T']+len(sel)]+[base[j] for j in 'OVDRG'])
    return tabla(out)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('repo')
    ap.add_argument('--pasajes')
    args=ap.parse_args()
    sums=(D/'SHA256SUMS').read_text().splitlines()
    ok(sorted(l[66:] for l in sums)==['README.md','control.csv','insumos.csv','variacion.csv','verificar.py'],'manifest')
    for l in sums:ok(l[:64]==hashlib.sha256((D/l[66:]).read_bytes()).hexdigest(),l[66:])
    d,m=datos(args.repo,args.pasajes)
    ok(m==(D/'insumos.csv').read_bytes(),'insumos')
    with (D/'control.csv').open(encoding='utf8') as f: c=list(csv.reader(f))[1:]
    ok(calcular(d,c)==(D/'variacion.csv').read_bytes(),'tabla')
    casos=[(0,0,'SRC-0001'),(2,4,'14'),(5,2,'510'),(4,6,'D'),(10,6,'T'),(9,8,'')]
    for i,j,v in casos:
        x=[a.copy() for a in c]
        x[i][j]=v
        try:calcular(d,x)
        except ValueError:continue
        raise ValueError('negativo aceptado')
    print('OK | 13 claves, 17 anclas, 4 variantes, 6 negativos')
if __name__=='__main__':main()
