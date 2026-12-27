"""Desde la raíz del repositorio con los insumos de #433."""
from pathlib import Path
import hashlib,json,csv
d=Path(__file__).resolve().parent
f=Path('registro-investigacion/replicacion/fase-1-roles')
def check(x):
    if not x: raise ValueError('inconsistencia de evidencia')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
    with p.open(encoding='utf8',newline='') as h:return list(csv.DictReader(h))
def table(pattern):return read(next(f.glob(pattern)))
m=json.loads((d/'manifest.json').read_text())
for path,h in m['insumos'].items():check(sha(Path(path).read_bytes())==h)
for path,h in m['paquete'].items():check(sha((d/path).read_bytes())==h)
ids=(d/'ids.txt').read_text().split()
C=read(d/'comparables.csv')
K={x['piloto']:x for x in table('e05-rq218*/claves.csv')}
A=table('e05-indice*adenda*/*.csv')
B=table('e05-indice*delta*/*.csv')
shared={x['fuente_catalogo'] for x in A}|{x['SRC'] for x in B}|{x['fuente'] for x in table('rq04-inst*/evidencia.csv')}|{x['SRC'] for x in K.values() if 'RQ-04' in x['RQ_localizada']}
shared.discard('')
blocked={x['identidad'] for x in A}|{x['W'] for x in B}|{x['clave'] for x in table('rq04-peticiones*/control.csv')}
with open('registro-investigacion/piloto.csv',newline='') as p:P=list(csv.reader(p))
M=json.loads(next(f.glob('adenda-vinc*/matriz-vinculos-69.json')).read_text())['filas'][4]
check(M['id_piloto']=='W7138911676' and M['doi_documentado']=='10.1007/978-981-96-5290-7_8' and not M['vinculo_maestro_exacto'])
check(next(x for x in table('rq04-inst*/sensibilidad.csv') if x['escenario']=='AHMC' and x['prueba']=='V')['fuentes_S']=='0297 0406 0416')
def test(keys,c):
    check(len(set(keys))==len(keys)==66 and not blocked.intersection(keys))
    skip=set()
    for key in keys:
        check(key in K)
        k=K[key]
        check('RQ-04' in k['RQ_ficha_o_dictamen'] and 'RQ-04' not in k['RQ_localizada'])
        if k['SRC'] in shared:
            skip.add(key)
            continue
        y=P[int(k['registro_csv'])-1]
        check(y[2]==key and y[5]=='I' and sha(y[8].encode())==k['sha256_motivo_etapa2'])
    check(skip=={'W4381888725'})
    check(len(c)==4 and {i['clave'] for i in c}==set(m['casos']))
    for i in c:
        key=i['clave']
        check(key in keys and key not in skip and i['registro_piloto']==K[key]['registro_csv'])
        check([i['ancla'],i['localizador'],' '.join(i[t].split()[0] for t in 'TOVDRG')]==m['casos'][key])
        check(i['ancla'].split('#')[0] in m['insumos'])
test(ids,C)
def negative(k,c):
    try:test(k,c)
    except ValueError:return
    raise RuntimeError('mutación aceptada')
negative(ids[:-1]+ids[:1],C)
negative(ids[:-1]+['W137437123'],C)
negative(ids[:-1]+['W3006834538'],C)
for field,value in [('clave','W4381888725'),('ancla','02-bibliografia/SRC-0182.md'),('registro_piloto','16'),('localizador','§8'),('V','S'),('D','S'),('R','S'),('G','S')]:
    negative(ids,[dict(C[0],**{field:value})]+C[1:])
print('66 claves, 1 reserva, 65 motivos cotejados, 4 comparables, 11 negativos rechazados')
