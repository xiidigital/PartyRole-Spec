"""Historial de objetos Git de la cabeza revisada de #412. Sin red."""
from pathlib import Path
import json,sys,hashlib,re,subprocess,gzip,zipfile,io,csv,collections,urllib.parse
BASE='3b5507b787d6cfa843d1ace1bcec9f7a6a1de010'
def historial(repo,ws,dois):
 def git(*args,**kw):return subprocess.check_output(['git','-C',repo,*args],**kw)
 assert git('rev-parse','--is-shallow-repository').strip()==b'false'
 blobs=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=git('rev-list','--objects',BASE)).decode().splitlines()
 p=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=-1,stdout=-1)
 hits=collections.defaultdict(set)
 rx=re.compile(rb'(?i)10\.\d{4,9}(?:/|%2f|\\/)[^\s"<>]{1,220}')
 def scan(b):
  if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
   with zipfile.ZipFile(io.BytesIO(b)) as z:
    for f in z.namelist():scan(z.read(f))
  if b.startswith(b'\x1f\x8b'):scan(gzip.decompress(b))
  for w in set(re.findall(rb'[wW][0-9]+',b)):
   x=w.decode().upper()
   if x in ws:hits[x,'W'].add(h)
  if b'10.' in b:
   for s in set(rx.findall(b)):
    s=urllib.parse.unquote(s.decode(errors='ignore')).casefold().replace('\\/','/')
    for token in {s,s.rstrip('.,;:)]}'),s.split(',')[0],s.split('|')[0],s.split('?')[0]}:
     for w in dois.get(token,()):hits[w,'DOI'].add(h)
 for row in blobs:
  typ,h,n,path=row.split(' ',3)
  if typ=='tree':continue
  p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
  raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
  scan(path.encode());scan(raw)
 p.stdin.close();assert p.wait()==0
 return dict(objetos=dict(collections.Counter(x.split()[0] for x in blobs)),base=BASE,indicios=[[w,k,len(s),min(s)] for (w,k),s in sorted(hits.items())])
if __name__=='__main__':
 repo,pub,priv=map(Path,sys.argv[1:4])
 proy=json.loads((pub/'proyeccion.json').read_bytes())
 ws=set(sum(proy.values(),[]));d=collections.defaultdict(set)
 for f in proy:
  o=json.loads((priv/f).read_bytes())
  for r in o.get('results',[o]):
   if r['doi']:d[r['doi'].lower().removeprefix('https://doi.org/')].add(r['id'].split('/')[-1])
 print(json.dumps(historial(repo,ws,d),indent=1))
