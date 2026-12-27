import json
from verificar import D,rows,validar
a=rows(D/'ledger-513.csv');q=rows(D/'prioridades-5.csv');m=json.loads((D/'resumen.json').read_text())
assert validar(a,q,m)
def no(label,rows0,q0):
 try:validar(rows0,q0,m)
 except (AssertionError,KeyError,ValueError):print('RECHAZO',label)
 else:raise AssertionError(label)
def mutate(i,k,v):
 b=[dict(r) for r in a];b[i][k]=v;return b
i=next(i for i,r in enumerate(a) if r['disposicion']=='PRIORIDAD_CONDICIONAL')
no('W duplicada',mutate(i,'W',a[0]['W']),q)
no('prioridad sin DOI',mutate(i,'doi_presente','0'),q)
no('variante en prioridad',mutate(i,'otras_W_titulo','W111'),q)
b=[dict(x) for x in q];b[0]['origen_2']=b[0]['origen_1'];no('origen duplicado',a,b)
no('consulta previa localizada',mutate(i,'antecedentes_localizados','1'),q)
