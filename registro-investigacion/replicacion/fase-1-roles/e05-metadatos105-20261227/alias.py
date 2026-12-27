"""Cruce adicional de DOI y títulos normalizados tras capturar. Requiere custodia y Git local."""
from control import *
import tempfile,gzip,zipfile,unicodedata,os
def norm(b):
 return b.lower().translate(None,remove)
remove=bytes(i for i in range(256) if i not in b'abcdefghijklmnopqrstuvwxyz0123456789')
def raw(x):return norm(x.encode())
def doikey(x):return (x or '').lower().removeprefix('https://doi.org/')
def doc(b):return b.lower().replace(b'%2f',b'/').replace(b'\\/',b'/').replace(b'%5f',b'_').replace(b'%2e',b'.')
def run(repo,cust):
 pats=[collections.defaultdict(set),collections.defaultdict(set)]
 for t in map(json.loads,(D/'recibos.jsonl').read_text().splitlines()):
  b=(cust/f"{t['lote']}.json").read_bytes();assert sha(b)==t['sha256_original']
  idx,am=validar(json.loads(b),t['ids']);assert not am
  for w,z in idx.items():
   if z['doi']:pats[0][doikey(z['doi']).encode()].add(w)
   if z['title']:pats[1][raw(z['title'])].add(w)
 assert min(len(k) for p in pats for k in p)>=12
 def git(*a,**kw):return subprocess.check_output(['git','-C',repo,*a],**kw)
 objs=git('rev-list','--objects',B)
 batch=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=objs).decode().splitlines()
 p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=-1,stdout=-1)
 hits=set();ix=[]
 with tempfile.TemporaryDirectory() as tmp:
  procs=[];outputs=[]
  for j,pat in enumerate(pats):
   src=Path(tmp,str(j));src.write_bytes(b'\n'.join(sorted(pat))+b'\n')
   out=tempfile.TemporaryFile();outputs.append(out)
   procs.append(subprocess.Popen(['grep','-aFon','-f',str(src)],env={**os.environ,'LC_ALL':'C'},stdin=-1,stdout=out))
  def scan(path,b):
   if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
     for f in z.infolist():
      if not f.is_dir():scan(path+'!'+f.filename,z.read(f))
   if b.startswith(b'\x1f\x8b'):scan(path+'!',gzip.decompress(b))
   ix.append((h,path));b=path.encode()+b'\n'+b.replace(b'\0',b'')
   if b'10.' in b:procs[0].stdin.write(doc(b).replace(b'\n',b' '))
   procs[0].stdin.write(b'\n')
   procs[1].stdin.write(norm(b)+b'\n')
  for row in batch:
   typ,h,n,path=row.split(' ',3)
   if typ=='tree':continue
   p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
   b=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
   scan(path,b)
  p.stdin.close();assert p.wait()==0
  for i,pr in enumerate(procs):
   pr.stdin.close();assert pr.wait() in (0,1)
   out=outputs[i];out.seek(0)
   for l in out:
    num,key=l.rstrip(b'\n').split(b':',1)
    for w in pats[i][key]:hits.add((w,['DOI_LITERAL','TITULO_ASCII'][i],*ix[int(num)-1]))
 wr=csv.writer(sys.stdout,lineterminator='\n');wr.writerow(['W','indicio','objeto','ruta']);wr.writerows(sorted(hits))
if __name__=='__main__':run(sys.argv[1],Path(sys.argv[2]))
