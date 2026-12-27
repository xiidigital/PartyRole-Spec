#!/usr/bin/env python3
"""Adendas externas, sin red ni modificación de maestros."""
from pathlib import Path
import argparse,csv,hashlib,json,io,re,subprocess,unicodedata
H=Path(__file__).resolve().parent
M=json.loads((H/'manifest.json').read_text());I=M['insumos_git']
P=argparse.ArgumentParser();P.add_argument('--base',type=Path,help='checkout exacto #415; defecto git show');P.add_argument('--complemento',type=Path,help='adenda documental SESsION hipotética exacta');P.add_argument('--citantes',type=Path,help='opcional archivo privado de metadatos exactos');P.add_argument('--resumen25',type=Path,help='opcional archivo privado de índice de resúmenes');P.add_argument('--criba25',type=Path,help='tabla de criba archivada exacta');P.add_argument('--originales',type=Path,help='opcional directorio privado de 2 PDF originales');a=P.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def read(k):
 x=I[k];b=(a.base/x['path']).read_bytes() if a.base else subprocess.check_output(['git','show',M['base']+':'+x['path']]);assert sha(b)==x['sha256'] and blob(b)==x['blob'],k;return b
def table(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'),newline='')))
def ext(p,k):b=p.read_bytes();assert sha(b)==M['insumos_externos'][k];return b
d=lambda x:re.sub(r'^https?://(?:dx\.)?doi\.org/','',(x or '').lower().strip()).removeprefix('doi:')
tn=lambda x:re.sub(r'[^\w]+',' ',x.casefold()).strip()
norm=lambda x:' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',x).casefold()))
cat=table(read('catalogo'));pilot=table(read('piloto'));inv=table(read('inventario'));frozen=table(read('frozen379'));saldo=table(read('saldo'))
assert len(cat)==394 and len(pilot)==872 and sum(x['etapa2']=='I' for x in pilot)==289 and len(saldo)==1653
D=lambda x:x['etapa1'] in ('E1','D') or x['etapa2'] in ('I','E1','E2','D')
S={x['identidad'] for x in saldo};n=len(S&{x['id'] for x in pilot if D(x)});assert n==103 and 2346-1653+n==796 and 1653-n==1550
u={x['id_openalex'].strip() or 'doi:'+d(x['doi']) for x in inv}|{x['id'] for x in frozen};assert len(u)==2346
r1=table(read('r1'));r2=[json.loads(l) for l in read('r2').decode().splitlines()];dest=table(read('destinos'))
l=table((H/'ledger-2.csv').read_bytes());c=table((H/'catalog-addendum.csv').read_bytes());p=table((H/'pilot-addendum.csv').read_bytes());assert len(l)==len(c)==len(p)==2
assert {x['W'] for x in l}=={'W2042468128','W2128189640'}
assert [x['id'] for x in c]==['SRC-0413','SRC-0414'];assert cat[-1]['id']=='SRC-0411'
# Conditional reservation intentionally leaves slot 0412 for the separate documentary addition.
for r,x,y in zip(l,c,p):
 w=r['W'];dd=d(r['DOI']);assert w not in u and 'doi:'+dd not in u
 assert not any(q['id_openalex']==w or d(q['doi'])==dd or tn(q['titulo'])==tn(r['titulo']) for q in inv)
 assert not any(q['id']==w or d(q['id'])==dd for q in pilot)
 assert not any(d(q['doi'])==dd or tn(q['title'])==tn(r['titulo']) for q in cat)
 assert not any(q['citing_openalex_id']==w or d(q['doi'])==dd for q in r1)
 assert not any(q['citing_work']['openalex_id']==w or d(q['citing_work']['doi'])==dd for q in r2)
 assert r['delta_fijo']=='0' and r['propuesta']=='I_PARCIAL_EXTERNA_RATIFICADA' and r['cotejo']=='DOBLE_COTEJO_RATIFICADO'
 assert r['origen']==w and r['destino']=='W2171156193' and r['semilla']=='SRC-0406'
 assert x['id']==r['SRC_condicional'] and d(x['doi'])==dd and y['id']==w and y['etapa1']=='P' and y['etapa2']=='I'
 assert r['sha256'] in x['notes'] and r['sha256'] in y['motivo'] and not y['duplicado_de']
 if a.originales:
  b=(a.originales/(w+'.pdf')).read_bytes();assert b.startswith(b'%PDF') and len(b)==int(r['bytes']) and sha(b)==r['sha256']
assert len(pilot+p)==874 and sum(x['etapa2']=='I' for x in pilot+p)==291 and len({x['id'] for x in pilot+p})==874 and len(S&{x['id'] for x in pilot+p if D(x)})==103
assert len({x['id'] for x in cat+c})==396
if a.complemento:
 z=table(ext(a.complemento,'SESsION_adenda_hipotetica'));assert len(z)==1 and z[0]['id']=='SRC-PENDIENTE' and z[0]['status']=='Documental complementaria fuera E-05'
 z[0]['id']='SRC-0412';assert len(cat+z+c)==397 and len({x['id'] for x in cat+z+c})==397
 print('PASS catálogo hipotético: complemento 0412 + candidatas 0413/0414, 397 fuentes. No integración afirmada.')
if a.citantes:
 j=json.loads(ext(a.citantes,'citantes_S0406'))['results']
 for r,k in zip(l,[27,15]):
  x=j[k];assert x['id'].endswith('/'+r['W']) and d(x['doi'])==d(r['DOI']) and tn(x['title'])==tn(r['titulo'])
if a.criba25:
 j=table(ext(a.criba25,'criba25_publica'))
 for r in l:
  x=next(x for x in j if x['W']==r['W']);assert x['prioridad']=='A'
if a.resumen25:
 j=json.loads(ext(a.resumen25,'resumen25_raw'))['results']
 for r,k,expected,tokens in zip(l,[17,13],['1afd58b16b108aa17460aa2e182862ff910a0428834b2237aaba4aea3ba6b799','81cb60a80238a51b61f1f3f850262b5dfd82f782e06111541935d78b10f6381d'],[43,120]):
  x=j[k];assert x['id'].endswith('/'+r['W']) and d(x['doi'])==d(r['DOI']) and tn(x['title'])==tn(r['titulo'])
  v=x['abstract_inverted_index'];words=[None]*(max(i for vv in v.values() for i in vv)+1)
  for word,ii in v.items():
   for i in ii:assert words[i] is None;words[i]=word
  aa=norm(' '.join(words));assert len(aa.split())==tokens and sha(aa.encode())==expected
  if a.originales:
   f=a.originales/(r['W']+'.pdf')
   if k==17:
    z=subprocess.check_output(['pdftotext','-f','1','-l','1','-layout',str(f),'-']).decode().split('Abstract',1)[1].split('1 INTRODUCTION',1)[0]
    zz=norm(z);assert len(zz.split())==84 and sha(zz.encode())=='4fc6b0eab073ad92d2f73085f939e972fd9677fcee130cb3c0f2f479a06caa63' and zz!=aa
   else:
    z=subprocess.check_output(['pdftotext','-f','1','-l','1','-x','0','-y','0','-W','306','-H','792',str(f),'-']).decode().split('Abstract—')[1].split('Index Terms')[0]
    zz=norm(z);assert zz==aa
for line in (H/'SHA256SUMS').read_text().splitlines():
 h,f=line.split('  ',1);assert sha((H/f).read_bytes())==h
print('PASS: 2 I externas propuestas; global I291/piloto874. Histórica 796/2346,1550 intacta. Maestros no escritos.')
