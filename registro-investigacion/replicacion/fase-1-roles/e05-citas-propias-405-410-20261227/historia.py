import re,subprocess,io,zipfile,csv,sys,collections,gzip,urllib.parse
from pathlib import Path
repo=sys.argv[1]
q=list(csv.DictReader(open(Path(repo)/'registro-investigacion/replicacion/fase-1-roles/e05-ronda-externa-6-20261227/ledger-6.csv')))
doi={x['DOI'].lower():x['W'] for x in q}
ws={x['W'] for x in q}
assert len(ws)==len(doi)==6
def git(*args,**kw):return subprocess.check_output(['git','-C',repo,*args],**kw)
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
assert git('rev-parse','origin/main').decode().strip()=='6b6a2e6f7b7183a3edce35e2a68bd455bee1c2fe'
assert not git('status','--porcelain') and not git('ls-files','--others')
obj=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=git('rev-list','--objects','--all','--reflog')).decode().splitlines()
p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=-1,stdout=-1)
w=csv.writer(sys.stdout)
w.writerow(['objeto','ruta','W','DOI'])
def scan(path,b):
 if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   for f in z.namelist():scan(path+'!'+f,z.read(f))
 if b.startswith(b'\x1f\x8b'):scan(path+'!',gzip.decompress(b))
 a={s.decode().upper() for s in re.findall(rb'[wW][0-9]+',b)}&ws
 d=set()
 if b'10.' in b:
  for s in re.findall(rb'10\.\d{4,9}(?:/|%2[fF]|\\/)[^\s"<>]{1,180}',b):
   s=urllib.parse.unquote(s.decode(errors='ignore')).lower().replace('\\/','/')
   for i in range(7,len(s)+1):
    if s[:i] in doi:d.add(doi[s[:i]])
 if a or d:w.writerow([h,path,'|'.join(sorted(a)),'|'.join(sorted(d))])
print(collections.Counter(x.split()[0] for x in obj),file=sys.stderr)
for row in obj:
 typ,h,n,path=row.split(' ',3)
 if typ=='tree':continue
 p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
 raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
 scan(path,path.encode()+b'\n');scan(path,raw)
p.stdin.close();assert p.wait()==0
