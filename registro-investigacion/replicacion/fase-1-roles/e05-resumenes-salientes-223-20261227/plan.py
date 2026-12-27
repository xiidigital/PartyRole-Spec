import csv,json,zipfile,hashlib,re,io,collections,datetime
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def lines(b):return list(map(json.loads,b.splitlines()))
hashes=['a5ce03a3517fb6162aa239f7270b3d59042157df31c79dc46553e853d3841edc','535ec26b3897a81a0d52768257dd13eda603ebbf98922ae521721cb30417df8d','35c965be4f90897d0329664fa2b0515386179205332b8c3a078c1b16c3ea363e']
for f,h in zip(['in0.zip','in1.zip','extra1.zip'],hashes):assert sha(Path(f).read_bytes())==h
a,b,c=map(zipfile.ZipFile,['in0.zip','in1.zip','extra1.zip'])
q=rows(a.read('expediente/cola-segunda-etapa.csv'))
txt=a.read('expediente/cola-segunda-etapa-W.txt')
assert sha(txt)=='0c1cf903f0b3e1203fe4ee2cdb1e148cf47c390944d6d1263bfd46a27ef4fa81'
ws=txt.decode().splitlines()
assert ws==[x['W'] for x in q] and len(set(ws))==len(set(x['doi'] for x in q))==223
assert not set(ws).intersection((b.read('reserva-70.txt')+b'\n'+b.read('no-ejecutadas-71-95.txt')).decode().splitlines())
rc=lines(b.read('recibos.jsonl'))[:69]
pro=lines(b.read('proyeccion.jsonl'))
assert len(pro)==len(rc)==69 and sum(len(l['results']) for l in pro)==6849
for i,(r,l) in enumerate(zip(rc,pro),1):assert r['lote']==i==l['lote'] and r['terminal'] and not r['alias'] and r['n']==len(l['results'])
meta={r['W']:r for r in rows(b.read('cotejo.csv'))}
def norm(t):return re.sub(r'\W','',(t or '').lower())
titles=collections.defaultdict(set);dois=collections.Counter()
for l in pro+lines(c.read('proyeccion.jsonl')):
 for r in l['results']:
  titles[norm(r['title'])].add(r['id'].split('/')[-1]);dois[r['doi']]+=1
reserve={k:'Crossref GET DOI previo, resolución 10 DOI' for k in 'W1826812870 W1898986177 W2046624378 W2098519670'.split()}
reserve['W4392464141']='Crossref GET 429 previo, resolución 10 DOI'
reserve.update({k:'Ficha anterior Crossref 03 excedente, alcance del campo no certificado' for k in 'W1499298391 W2083036104 W2801979509'.split()})
reserve['W2618190022']='Título de W4236044882 en citantes, edición sin resolver'
reserve['W2088953799']='Separar IAT de DALT W1577370705 antes de lectura'
base={}
sensitive=re.compile(r'\b(?:weapon\w*|missile\w*|attack\w*|militar\w*|drone\w*|surveillance|exploits?|malware|terroris\w*|combat\w*|bomb\w*|gun\w*|firearm\w*|bioweapon\w*|ransomware|warfare)\b',re.I)
for x in q:
 k=x['W'];i=int(x['lote'])-1;j=int(x['indice_resultado']);r=pro[i]['results'][j];m=meta[k]
 assert 0<=i<69 and k in rc[i]['ids'] and x['bandera_reserva_sensible']=='NO' and x['clasificacion']=='DIRECTA'
 assert m['cruce']=='SIN_CRUCE_LOCAL' and m['corte']=='HASTA_CORTE' and m['estado']=='EXACTA' and not any(m[f] for f in ['alias','alertas','cohorte','piloto','claves_DOI','otras_W_mismo_DOI','claves_titulo'])
 assert r['id']=='https://openalex.org/'+k and r['doi']=='https://doi.org/'+x['doi'] and x['doi'].startswith('10.') and dois[r['doi']]==1
 assert x['fecha']==r['publication_date']<='2026-12-12' and x['precision']==r['publication_date_precision']
 assert not any(r[f] for f in ('is_xpac','is_pulled','is_retracted')) and not sensitive.search(r['title'])
 others=titles[norm(r['title'])]-{k}
 if others:reserve[k]='Título normalizado compartido con '+','.join(sorted(others))
 base[k]=r
assert len(reserve)==13 and reserve.keys()<=base.keys()
ids=[k for k in ws if k not in reserve]
groups=[ids[i:i+100] for i in range(0,len(ids),100)]
fields='id,doi,title,publication_date,publication_date_precision,abstract_inverted_index'
routes=['/works?filter=ids.openalex:'+'|'.join(g)+'&per_page=100&page=1&corpus=core&select='+fields for g in groups]
assert len(groups)<=3
if __name__=='__main__':print(len(ids),list(map(len,groups)),reserve)
