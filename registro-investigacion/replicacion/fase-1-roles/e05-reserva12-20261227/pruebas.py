from verificar import *
from copy import deepcopy
if not __debug__:raise ValueError('No usar -O')
a=[rows(D/'cola.csv'),obj(D/'capacidad.json'),obj(D/'recibo.json'),obj(D/'previo.json')]
assert len(validar(*a))==12
def rechazo(i,k,v):
 t=deepcopy(a);t[i][k]=v
 try:validar(*t)
 except (AssertionError,ValueError,KeyError):return
 raise ValueError(k)
for k,v in [('conservado',True),('estado','TERMINAL'),('ids',a[2]['ids'][1:]),('n',12),('http',429),('sha256_peticion','0'*64),('sha256_original','0'*64),('inicio_utc',a[1]['fin_utc']),('X-RateLimit-Cost-USD','1')]:rechazo(2,k,v)
rechazo(1,'autenticada',False);rechazo(1,'daily_remaining_usd',0)
rechazo(3,'control',a[3]['control'][::-1]);rechazo(0,0,a[0][1])
print('OK · 13 controles negativos')
