from control import *
import copy
for t in [b'api_'+b'key=XXXX',b'Bear'+b'er '+b'0'*17,b'Authoriz'+b'ation:',b'a'+bytes([64])+b'example.invalid']:assert priv.search(t)
for a in [{'a':[1]},{'a':[0,0]},{'a':[True]},{'a':[]},{'a':[-1]},{'a':[0],'b':[0]},None,{}, {'attack':[0]}]:assert integridad(a)[0]!='INTEGRO'
assert integridad({'a':[0,2],'b':[1]})==('INTEGRO',3)
g=groups[0]
r={f:base[g[0]].get(f) for f in fields.split(',')}
d=dict(results=[r],meta=dict(count=1,page=1,per_page=100,cost_usd=.0001))
validar(d,g)
for key,val in [('id','https://openalex.org/W000'),('doi','10.0000/foo'),('publication_date','2027-01-01'),('authors',[]),('title','X'),('merged_ids',[g[0]]),('page',2),('count',2),('next_cursor','*')]:
 z=copy.deepcopy(d)
 (z['meta'] if key in ('merged_ids','page','count','next_cursor') else z['results'][0])[key]=val
 try:validar(z,g)
 except AssertionError:continue
 raise ValueError(key)
print('Controles negativos correctos')
for key,value in [('publication_date_precision','anulada'),('id',base[groups[-1][0]]['id'])]:
 z=copy.deepcopy(d);z['results'][0][key]=value
 try:validar(z,g)
 except AssertionError:continue
 raise ValueError(key)
