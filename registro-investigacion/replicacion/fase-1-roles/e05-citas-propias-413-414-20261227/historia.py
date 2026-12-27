import re,subprocess,io,zipfile,csv,sys,collections,gzip,urllib.parse
from pathlib import Path
repo=sys.argv[1]
q=list(csv.DictReader(open(Path(repo)/'registro-investigacion/replicacion/fase-1-roles/e05-ronda-externa-2-20261227/ledger-2.csv')))
doi={x['DOI'].lower():x['W'] for x in q}
ws={x['W'] for x in q}
assert len(ws)==len(doi)==2
def git(*args,**kw):return subprocess.check_output(['git','-C',repo,*args],**kw)
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
base='2358c70737a664cb6e1ba7c2302f43a46e5b1af6'
assert git('rev-parse',base+'^{tree}')==git('rev-parse','HEAD^{tree}') or git('merge-base','--is-ancestor',base,'HEAD')==b''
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
 d={v for k,v in doi.items() if k.encode() in low}
 t={x['W'] for x in q if x['titulo'].lower().encode() in low}
 if a or d or t:w.writerow([h,path,'|'.join(sorted(a)),'|'.join(sorted(d)),'|'.join(sorted(t))])
print(collections.Counter(x.split()[0] for x in obj),file=sys.stderr)
for row in obj:
 typ,h,n,path=row.split(' ',3)
 if typ=='tree':continue
 p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
 raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
 scan(path,path.encode()+b'\n');scan(path,raw)
p.stdin.close();assert p.wait()==0
