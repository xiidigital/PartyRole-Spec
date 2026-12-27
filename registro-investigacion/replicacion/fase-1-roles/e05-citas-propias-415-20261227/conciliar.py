"""Cobertura condicional entre las dos capturas. Solo lectura."""
from control import *
from collections import Counter
import sys
if not __debug__:raise ValueError('Requiere aserciones')
a=Path(sys.argv[1]);b=Path(__file__).resolve().parent
def read(d,n,h):
 p=d/n;assert sha(p.read_bytes())==h
 return tabla(p)
x=read(a,'censo-291.csv','ec0e81615e048c5b0b99698f6cc32e82dd3604f3daa741ae2296983ace2c13de')
y=read(b,'censo-292-solo-orea.csv','6e40d15bea6399519481ab9e994db043de94994522baba227943420b6107cb53')
assert y[:289]==x[:289] and [j['w'] for j in x[289:]]==[j['w'] for j in y[289:-1]]
assert all(z['entrante']==z['saliente']=='FUERA_DEL_EXPEDIENTE' for z in y[289:-1])
z=x+y[-1:]
assert len({r['piloto']for r in z})==len(z)==292
assert sum(r['entrante']=='TERMINAL'for r in z)==275 and sum(r['saliente'].startswith('LISTA_')for r in z)==276
p=read(a,'pares.csv','c7a07f33e496874b5d3fe498603417c4d096f7f3f628c9a9fd2056f06ace37d2')
q=read(b,'pares.csv','d0e51f4e7bab66789a0756b28b99af4352e6fcea92225b77a894b53945bae55c')
assert len({(r['origen'],r['destino'])for r in p+q})==len(p+q)==163
assert Counter(r['sentido'] for r in p+q)==dict(saliente=138,entrante=25)
assert len({r['contraparte'] for r in p+q})==160
assert sum(int(r['previo_5757'])for r in p)+sum(int(r['previo_43'])for r in q)==3
print('Proyección conjunta sobre #419 · 275/292 entrantes, 276/292 salientes, 163 pares, 160 contrapartes. Sin altas ni integración presumida.')
