from verificar import *
from copy import deepcopy
t=json.loads((D/'recibos.jsonl').read_text().splitlines()[0]);g=t['ids'];c=json.loads((D/'capacidad.json').read_bytes());t0=c['fin_utc']
n=0
def rechazo(fn,*a):
 global n
 try:fn(*a)
 except (AssertionError,KeyError,TypeError,IndexError,ValueError):n+=1;return
 raise ValueError('Mutación no rechazada')
for k,v in [('http',429),('terminal',False),('lote',2),('ids',list(reversed(g))),('alias',{'W1':'W2'}),('siguiente','x'),('n',24),('X-RateLimit-Cost-USD','.01'),('inicio_utc',t0),('sha256_peticion','0'*64)]:
 rechazo(revisar,dict(t,**{k:v}),g,1,t0)
for v in [[],g+[g[0]],g[:1]*2,['W1&select=extra']]:rechazo(ruta,v)
r={k:None for k in fields.split(',')};r['id']=g[0]
m=dict(count=1,page=1,per_page=25,cost_usd=.0001)
d=dict(results=[r],meta=m)
validar(d,g)
for k,v in [('next_cursor','siguiente'),('count',3),('timed_out',True),('cost_usd',1),('per_page',100)]:rechazo(validar,dict(d,meta=dict(m,**{k:v})),g)
for x in [dict(r,extra=1),dict(r,id='W2039048406'),{'id':g[0]}]:rechazo(validar,dict(d,results=[x]),g)
rechazo(validar,dict(results=[r,r],meta=dict(m,count=2)),g)
for b in [b'Api_'+b'Key=x',b'Bear'+b'er '+b'a'*16,b'a'+bytes([64])+b'example.invalid',b'Authoriz'+b'ation:']:assert priv.search(b);n+=1
for date,prec,expected in [('2026-12-12','day','HASTA_CORTE'),('2026-12-13','day','POSTCORTE'),('2026-12-01','month','CRUZA_CORTE'),('2026-01-01','year','CRUZA_CORTE'),('1999-01-01',None,'SIN_PRECISION'),('2025-02-29','day','INVALIDA')]:assert fecha(date,prec)==expected
print('OK',n,'negativos y 6 fechas')
