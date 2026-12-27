import re,subprocess,io,zipfile,csv,sys,collections,gzip,urllib.parse
from pathlib import Path
repo=sys.argv[1]
ws={'W3006834538'}
q=[{'titulo':'A conceptual model for multipoints of view analysis of complex systems'}]
def git(*args,**kw):return subprocess.check_output(['git','-C',repo,*args],**kw)
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
base='ab1cab4c319399e546dabf5b7e5d8e89a6699bb2'
assert git('rev-parse',base+'^{commit}').decode().strip()==base
obj=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=git('rev-list','--objects',base)).decode().splitlines()
p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=-1,stdout=-1)
w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(['objeto','ruta','W','DOI','titulo'])
def scan(path,b):
 if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   for f in z.namelist():scan(path+'!'+f,z.read(f))
 if b.startswith(b'\x1f\x8b'):scan(path+'!',gzip.decompress(b))
 low=b.lower().replace(b'%2f',b'/').replace(b'\\/',b'/').replace(b'%2e',b'.')
 a={k for k in ws if k.lower().encode() in low}
 d=set()
 t={'W3006834538' for x in q if x['titulo'].lower().encode() in low}
 if a or d or t:w.writerow([h,path,'|'.join(sorted(a)),'|'.join(sorted(d)),'|'.join(sorted(t))])
print(collections.Counter(x.split()[0] for x in obj),file=sys.stderr)
for row in obj:
 typ,h,n,path=row.split(' ',3)
 if typ=='tree':continue
 p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
 raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
 scan(path,path.encode()+b'\n');scan(path,raw)
p.stdin.close();assert p.wait()==0
