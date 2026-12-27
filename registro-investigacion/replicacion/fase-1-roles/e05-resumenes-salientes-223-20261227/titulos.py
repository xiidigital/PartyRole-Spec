import json,os,re,subprocess,io,zipfile,csv,sys,collections,gzip,urllib.parse
from pathlib import Path
repo=sys.argv[1]
q=list(csv.DictReader(open('expediente/cola-segunda-etapa.csv')))
doi={x['doi'].lower():x['W'] for x in q}
ws={x['W'] for x in q}
assert len(ws)==len(doi)==223
def git(*args,**kw):return subprocess.check_output(['git','-C',repo,*args],**kw)
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
assert git('rev-parse','origin/main').decode().strip()=='50102689219d01c02e29168be8fb0da87d2b7d28'
assert not git('status','--porcelain') and not git('ls-files','--others')
obj=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=git('rev-list','--objects','--all','--reflog')).decode().splitlines()
p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=-1,stdout=-1)
w=csv.writer(sys.stdout)
w.writerow(['objeto','ruta','W_por_titulo'])
tit={r['title'].lower():r['id'].split('/')[-1] for l in open('meta/proyeccion.jsonl') for r in json.loads(l)['results'] if r['id'].split('/')[-1] in ws}
def scan(path,b):
 if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   for f in z.namelist():scan(path+'!'+f,z.read(f))
 if b.startswith(b'\x1f\x8b'):scan(path+'!',gzip.decompress(b))
 if len(b)<20:return
 batch.append((h,path,b))
 if sum(len(r[2]) for r in batch)>8000000:flush()
batch=[]
def flush():
 import bisect,itertools
 ends=list(itertools.accumulate(len(r[2])+1 for r in batch))
 proc=subprocess.run(['grep','-aibFoh','-f','titulos'],input=b'\n'.join(r[2] for r in batch),stdout=-1,env=dict(os.environ,LC_ALL='C'))
 assert proc.returncode in (0,1)
 for line in proc.stdout.split(b'\n'):
  if not line:continue
  idx,t=line.split(b':',1)
  obj,path,_=batch[bisect.bisect(ends,int(idx))]
  w.writerow([obj,path,tit[t.decode().lower()]])
 batch.clear()
print(collections.Counter(x.split()[0] for x in obj),file=sys.stderr)
for row in obj:
 typ,h,n,path=row.split(' ',3)
 if typ=='tree':continue
 p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
 raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
 scan(path,path.encode()+b'\n');scan(path,raw)
p.stdin.close();assert p.wait()==0

flush()
