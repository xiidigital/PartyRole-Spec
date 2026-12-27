from control import *
import copy
def rechazo(fn,*args):
 try:fn(*args)
 except (AssertionError,TypeError,KeyError):return
 raise ValueError('Mutación aceptada')
w='W111'
x={'W':w,'DOI':'10.1000/x','titulo':'A','anio':2020}
r=dict(id='https://openalex.org/W111',doi='https://doi.org/10.1000/x',title='A',publication_year=2020)
o=dict(r,referenced_works=[])
assert verificar_saliente(o,x)==[]
for k,v in [('id','https://openalex.org/W222'),('doi','10.1000/y'),('title','B'),('publication_year',2021),('referenced_works',None)]:
 rechazo(verificar_saliente,dict(o,**{k:v}),x)
rechazo(verificar_saliente,r,x)
m=dict(filtros=dict(referenced_works=w,to_publication_date='2026-12-12'),per_page=100,timed_out=False,count=1,cursor_sha256=None)
assert validar_entrada(m,[r],w,set(),1)==[w]
for mm,rs,ws in [(m,[],set()),(m,[r],{w}),(m,[r,r],set()),(dict(m,timed_out=True),[r],set()),(dict(m,filtros={}),[r],set()),(dict(m,count=2),[r],set())]:rechazo(validar_entrada,mm,rs,w,ws,1)
for b in [b'api_'+b'key=x',b'Bear'+b'er '+b'0'*17,b'x'+bytes([64])+b'example.invalid',b'Authoriz'+b'ation:']:assert priv.search(b)
print('OK · identidad, ausencia, duplicidad, filtros, total, privacidad')
rechazo(verificar_saliente,dict(o,referenced_works=['W222']),x)
rechazo(validar_entrada,dict(m,per_page=25),[r],w,set(),1)
rechazo(validar_entrada,dict(m,cursor_sha256='cursor',count=0),[],w,set(),0)
assert validar_entrada(dict(m,count=0),[],w,set(),0)==[]
x0=dict(x,DOI='')
assert verificar_saliente(dict(o,doi=None),x0)==[]
rechazo(verificar_saliente,o,x0)
print('20 controles negativos y dos fronteras vacías verificadas')
