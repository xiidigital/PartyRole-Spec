import subprocess,re,io,zipfile,gzip,csv,sys,urllib.parse
from pathlib import Path
rev='19379adacd7490c4e023a47e3b04d973aad4eeae'
def git(*args,**kw):return subprocess.check_output(['git','-C',sys.argv[1],*args],**kw)
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
objects=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=git('rev-list','--objects',rev)).decode().splitlines()
p=subprocess.Popen(['git','-C',sys.argv[1],'cat-file','--batch'],stdin=-1,stdout=-1)
w=csv.writer(sys.stdout,lineterminator='\n');w.writerow(['objeto','ruta','identidad','indicio'])
targets={'W4381888725':'10.1093/oso/9780197574799.001.0001','W50216991':'10.3233/978-1-58603-923-3-121','W2108234081':''}
def scan(path,b):
 if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   for f in z.namelist():scan(path+'!'+f,z.read(f))
 if b.startswith(b'\x1f\x8b'):scan(path+'!',gzip.decompress(b))
 b=b.lower()
 for k,d in targets.items():
  if k.lower().encode() not in b and not (d and d.encode() in b):continue
  s=urllib.parse.unquote(b.decode(errors='ignore')).replace('\\/','/')
  a='(?:'+re.escape(k.lower())+('|'+re.escape(d) if d else '')+r')(?![\d.][0-9])'
  codes=[]
  if re.search('cites:(?:https://openalex.org/)?'+a,s):codes.append('CITES')
  if re.search(r'/works/(?:https://doi.org/|doi:)?'+a,s):codes.append('SINGLETON')
  if 'referenced_works' in s:codes.append('COOCURRENCIA')
  if codes:w.writerow([h,path,k,'|'.join(codes)])
n=0
for row in objects:
 typ,h,size,path=row.split(' ',3)
 if typ=='tree':continue
 p.stdin.write((h+'\n').encode());p.stdin.flush();p.stdout.readline()
 raw=p.stdout.read(int(size));assert p.stdout.read(1)==b'\n'
 scan(path,raw);n+=1
p.stdin.close();assert p.wait()==0
print(n,file=sys.stderr)
