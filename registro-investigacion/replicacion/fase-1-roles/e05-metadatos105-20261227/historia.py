"""Lectura de Git en el corte exacto, sin red. Salida CSV por objeto y clave."""
import csv,hashlib,sys,io,re,gzip,zipfile,subprocess,collections
from pathlib import Path
base='2811d84545f05453845c55cdc190e69bc28be9e5'
root=Path(__file__).resolve().parent
def git(*a,**kw):return subprocess.check_output(['git','-C',sys.argv[1],*a],**kw)
assert git('rev-parse','--is-shallow-repository').strip()==b'false'
plan=(root/'plan.csv').read_bytes()
assert hashlib.sha256(plan).hexdigest()=='b96a86f45bfa3085b07351bb44cb3e323633dfd30b754de9d50a6cf52406676f'
ids={r['W'][1:].encode() for r in csv.DictReader(io.StringIO(plan.decode()))}
assert len(ids)==105
objs=git('rev-list','--objects',base)
assert hashlib.sha256(b''.join(sorted(l.split()[0]+b'\n' for l in objs.splitlines()))).hexdigest()=='67426362d4a39672cf1e4abb7bc1db4079690db1e97da0374930de4d63ad8c25'
batch=git('cat-file','--batch-check=%(objecttype) %(objectname) %(objectsize) %(rest)',input=objs).decode().splitlines()
p=subprocess.Popen(['git','-C',sys.argv[1],'cat-file','--batch'],stdin=-1,stdout=-1)
out=csv.writer(sys.stdout,lineterminator='\n');out.writerow(['objeto','ruta','W','prefijo_W','apariciones'])
def scan(path,b):
 if b.startswith(b'PK') and zipfile.is_zipfile(io.BytesIO(b)):
  with zipfile.ZipFile(io.BytesIO(b)) as z:
   for f in z.infolist():
    if not f.is_dir():scan(path+'!'+f.filename,z.read(f))
 if b.startswith(b'\x1f\x8b'):scan(path+'!',gzip.decompress(b))
 if b'\x00' in b:b=b.replace(b'\x00',b'')
 hits=collections.Counter((s,t)for s,t in re.findall(rb'([wW]?)([0-9]{7,})',b)if t in ids)
 for (s,t),n in sorted(hits.items()):out.writerow([h,path,'W'+t.decode(),int(bool(s)),n])
print(collections.Counter(r.split()[0]for r in batch),file=sys.stderr)
for l in batch:
 typ,h,n,path=l.split(' ',3)
 if typ=='tree':continue
 p.stdin.write((h+'\n').encode());p.stdin.flush();assert p.stdout.readline().split()[1].decode()==typ
 raw=p.stdout.read(int(n));assert p.stdout.read(1)==b'\n'
 scan(path,path.encode()+b'\n');scan(path,raw)
p.stdin.close();assert p.wait()==0
