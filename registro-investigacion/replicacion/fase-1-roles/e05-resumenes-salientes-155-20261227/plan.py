import csv,json,zipfile,hashlib,re,io,collections,datetime
from pathlib import Path
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(io.StringIO(b.decode())))
def lines(b):return list(map(json.loads,b.splitlines()))
hashes=['0fb5cf97eaa4fa59eae698ac2f4b6a4fc7da6b5f3ecf00174dd6b6662f8c8d25', '35c965be4f90897d0329664fa2b0515386179205332b8c3a078c1b16c3ea363e', 'c235bc4d42511435c50f687911c1d78fafd8847146ebf1dbb2fb08c3f0edd7a3', 'a5ce03a3517fb6162aa239f7270b3d59042157df31c79dc46553e853d3841edc', '535ec26b3897a81a0d52768257dd13eda603ebbf98922ae521721cb30417df8d']
for i,h in enumerate(hashes):assert sha(Path('in%d.zip'%i).read_bytes())==h
a,b,d,e,c=[zipfile.ZipFile('in%d.zip'%i) for i in range(5)]
q=rows(a.read('expediente/cola-segunda-etapa.csv'))
txt=a.read('expediente/cola-segunda-etapa-W.txt')
assert sha(txt)=='5c76e6ce39c46b208f42b479c01d86e10fac40901aef4e98775d67c17b492400'
ws=txt.decode().splitlines()
assert ws==[x['W'] for x in q] and len(set(ws))==len(set(x['doi'] for x in q))==155
prev1=e.read('expediente/cola-segunda-etapa-W.txt').decode().splitlines()
prev2=d.read('expediente/cola-490-W.txt').decode().splitlines()
assert len(prev1)==223 and len(prev2)==490 and len(set(ws+prev1+prev2))==868
old={k for t in lines(c.read('recibos.jsonl')) for k in t['ids']}
assert not set(ws)&old and set(prev1+prev2)<=old
allrows=rows(a.read('expediente/cribado-1916.csv'))
assert len(allrows)==1916 and len([r for r in allrows if r['clasificacion']=='DIRECTA'])==169
assert sorted([x for x in allrows if x["accion"]=="SEGUNDA_ETAPA_ABSTRACT_CONDICIONAL"],key=lambda x:ws.index(x["W"]))==q
rc=lines(b.read('recibos.jsonl'))
pro=lines(b.read('proyeccion.jsonl'))
assert len(pro)==len(rc)==25 and sum(len(l['results']) for l in pro)==2206
for i,(r,l) in enumerate(zip(rc,pro),71):assert r['lote']==i==l['lote'] and r['terminal'] and not r['alias'] and r['n']==len(l['results'])
meta={r['W']:r for r in rows(b.read('cotejo.csv'))}
def norm(t):return re.sub(r'\W','',(t or '').lower())
titles=collections.defaultdict(set);dois=collections.Counter()
for l in pro+lines(c.read('proyeccion.jsonl')):
 for r in l['results']:
  titles[norm(r['title'])].add(r['id'].split('/')[-1]);dois[r['doi']]+=1
reserve={k:'Ficha Crossref previa con DOI exacto. Alcance del campo incierto.' for k in 'W4317369380 W2940627813 W3090222160 W4392409079'.split()}




base={}
sensitive=re.compile(r'\b(?:weapon\w*|missile\w*|attack\w*|militar\w*|drone\w*|surveillance|exploits?|malware|terroris\w*|combat\w*|bomb\w*|gun\w*|firearm\w*|bioweapon\w*|ransomware|warfare|cyberattack\w*|vulnerabilit\w*|pathogen\w*|explosive\w*|intrusion\w*|phishing|poisoning|weaponization)\b',re.I)
for x in q:
 k=x['W'];i=int(x['lote'])-71;j=int(x['indice_resultado']);r=pro[i]['results'][j];m=meta[k]
 assert 0<=i<25 and k in rc[i]['ids'] and x['bandera_reserva_sensible']=='NO' and x['clasificacion']=='DIRECTA'
 assert m['cruce']=='SIN_CRUCE_LOCAL' and m['corte']=='HASTA_CORTE' and m['estado']=='EXACTA' and not any(m[f] for f in ['alias','alertas','cohorte','piloto','claves_DOI','otras_W_mismo_DOI','claves_titulo'])
 assert r['id']=='https://openalex.org/'+k and r['doi']=='https://doi.org/'+x['doi'] and x['doi'].startswith('10.') and dois[r['doi']]==1
 assert x['fecha']==r['publication_date']<='2026-12-12' and x['precision']==r['publication_date_precision']
 assert not any(r[f] for f in ('is_xpac','is_pulled','is_retracted')) and not sensitive.search(r['title'])
 others=titles[norm(r['title'])]-{k}
 if others:reserve[k]='Título normalizado compartido con '+','.join(sorted(others))
 base[k]=r
assert reserve.keys()<=base.keys()
ids=[k for k in ws if k not in reserve]
groups=[ids[i:i+100] for i in range(0,len(ids),100)]
fields='id,doi,title,publication_date,publication_date_precision,abstract_inverted_index'
routes=['/works?filter=ids.openalex:'+'|'.join(g)+'&per_page=100&page=1&corpus=core&select='+fields for g in groups]
assert len(groups)<=2
if __name__=='__main__':print(len(ids),list(map(len,groups)),reserve)
