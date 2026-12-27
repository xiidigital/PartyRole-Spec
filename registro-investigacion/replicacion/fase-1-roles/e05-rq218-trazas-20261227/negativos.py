"""Mutaciones de índices en memoria. Sin acceso a originales."""
from reproducir import frozen,products,check,tags,J,S,T,H,P,C,L,FIVE,DELTA
import json
import csv
import io

d = frozen()
baseline = products(d)
check(tags('No RQ05;')==set() and tags('RQ de trazabilidad')==set(),'no imputar')
check(tags('RQ03–06')==tags('RQ-03/04/05/06')=={'RQ-03','RQ-04','RQ-05','RQ-06'},'rangos')
cases = []


def replace(path,old,new,why):
    check(old in d[path],old)
    cases.append((path,d[path].replace(old,new,1),why))


def change(path,key,value,field,new,why):
    rows = list(csv.DictReader(io.StringIO(d[path],newline='')))
    item, = [row for row in rows if row[key]==value]
    item[field] = new
    f = io.StringIO(newline='')
    w = csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
    cases.append((path,f.getvalue(),why))


replace(J,'"SRC-0001"','"SRC-0002"','capas')
replace(J,'"SRC-0001"','"W2749216932"','capas')
change(DELTA,'W','W3135312249','W','SRC-0001','capas')
change(P,'id','W3003391406','etapa2','P','capas')
change(C,'id','SRC-0327','notes','sin identidad','versión')
change(C,'id','SRC-0219','related_rq','RQ-05','etiquetas #225')
change(P,'id','W4404868183','motivo_etapa2','','sin ancla')
change(P,'id','W4206325157','motivo_etapa2','lectura sin página','localizador piloto')
replace(H,'piloto.csv#L15)','piloto.csv#L16)','ancla residual')
replace(S,'piloto.csv#L638)','piloto.csv#L637)','ficha 52')
replace(T,'piloto.csv#L730)','piloto.csv#L731)','adenda 20')
replace(FIVE,'No RQ05;','RQ05;','negación')
a = json.loads(d[L])
a['filas'][0]['ordinal_69'] = 2
cases.append((L,json.dumps(a),'puntero histórico'))
for path,text,expected in cases:
    try:
        products({**d,path:text})
    except ValueError as exc:
        check(str(exc)==expected,(expected,str(exc)))
    else:
        raise RuntimeError('alteración aceptada '+expected)
check(products(d)==baseline,'efecto lateral')
print(len(cases),'mutaciones rechazadas. Negación, ausencia de número y rangos verificados.')
