"""Integridad pública y pruebas negativas sin red."""
import sys,hashlib,csv,io,json,copy
from pathlib import Path
p=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError()
for line in (p/'SHA256SUMS').read_text().splitlines():
 h,k=line.split('  ');assert hashlib.sha256((p/k).read_bytes()).hexdigest()==h,k
def t(n):return list(csv.DictReader((p/(n+'.csv')).open()))
def check(P,I,F,L):
 assert len(P)==5757 and len(I)==5747 and len(F)==2346 and len(L)==5
 pairs=set();idx={r['W']:r for r in I};fixed={r['identidad']:r for r in F}
 assert len(idx)==5747 and len(fixed)==2346
 for r in P:
  pair=(r['citante'],r['citado']);assert pair not in pairs;pairs.add(pair)
  for a in r['anclas'].split('|'):
   s=a.split('-')[0];i=int('-0.json#' not in a);assert pair[i]==s and a in idx[pair[1-i]]['anclas'].split('|')
  assert bool(r['previo_fuentes'])==(r['previo_captura']=='1')
 assert sum(bool(r['previo_fuentes']) for r in P)==16
 assert sum(r['estado408']=='EXACTA' for r in I)==48
 assert sum(r['estado'] in ['P','A'] for r in F)==1552
 assert sum(bool(r['W_directa']) for r in F)==19
 assert {r['W'] for r in L}=={r['W'] for r in I if r['saldo']}=={'W2522026380','W4285227395','W45942704','W4415322676','W2266140952'}
 for r in L:
  w=r['W'];assert fixed[w]['estado']==r['estado']=='P' and fixed[w]['W_directa']==w and r['ancla']==idx[w]['anclas']
  assert (w,r['ancla'].split('-')[0]) in pairs
 assert len(fixed['W4242412395']['W_indicio_titulo'].split('|'))==10 and not fixed['W4242412395']['W_directa']
data=list(map(t,['pares','identidades','cohorte','prioridades']))
check(*data)
for i,key,val in [(0,'citante','W0'),(0,'anclas','W0-1.json#1'),(0,'previo_captura','1' if not data[0][0]['previo_fuentes'] else '0'),(1,'W',data[1][1]['W']),(2,'W_directa','W0' if not data[2][0]['W_directa'] else ''),(3,'estado','I'),(3,'ancla','W0-1.json#2'),(3,'W','W4242412395')]:
 d=copy.deepcopy(data);d[i][0][key]=val
 try:check(*d)
 except (AssertionError,KeyError):continue
 raise AssertionError(key)
print('Integridad y ocho negativos OK')
